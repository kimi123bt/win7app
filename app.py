import tkinter as tk
from pynput import mouse, keyboard
from PIL import ImageGrab
import datetime
import time
import threading
import os
import sys
import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# ПОДЕСУВАЊА
MOJ_PIN = "3227"
BOT_TOKEN = "9073512375:AAG6NfwAOQwvFd99Kr58JvuFmLzSFfS3loY"
CHAT_ID = "2060592459"

ODLOZUVANJE_START = 5
VREME_ZA_FAKANJE = 3

aktivirano = False
faten = False
lock = threading.Lock()

def dobi_pateka():
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))

def isprati_na_telegram(pateka_slika):
    try:
        url = f"https://telegram.org{BOT_TOKEN}/sendPhoto"
        with open(pateka_slika, "rb") as slika:
            payload = {
                "chat_id": CHAT_ID,
                "caption": "⚠️ ВНИМАНИЕ! Детектирана е активност на твојот компјутер!"
            }
            files = {"photo": slika}
            requests.post(url, data=payload, files=files, timeout=15, verify=False)
    except Exception:
        pass

def napravi_screenshot():
    try:
        vreme = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        ime_fajl = os.path.join(dobi_pateka(), f"dokaz_{vreme}.png")
        slika = ImageGrab.grab()
        slika.save(ime_fajl)
        
        threading.Thread(target=isprati_na_telegram, args=(ime_fajl,), daemon=True).start()
    except Exception:
        pass

def start_nadzor():
    global aktivirano
    time.sleep(ODLOZUVANJE_START)
    aktivirano = True

def proces_fakanje():
    time.sleep(VREME_ZA_FAKANJE)
    napravi_screenshot()
    root.after(0, prikazi_blokada)

def aktiviraj_zamka():
    global faten
    with lock:
        if not aktivirano or faten:
            return
        faten = True
    
    threading.Thread(target=proces_fakanje, daemon=True).start()

def prikazi_blokada():
    root.deiconify()
    root.attributes("-fullscreen", True)
    root.attributes("-topmost", True)
    try:
        root.attributes("-alpha", 0.85)
    except Exception:
        pass
    root.configure(bg="black")
    root.focus_force()
    entry_pin.focus_force()

def proveri_pin(event=None):
    if entry_pin.get() == MOJ_PIN:
        root.destroy()
        os._exit(0)
    else:
        lbl_status.config(text="ПОГРЕШЕН ПИН! Обиди се повторно.", fg="red")
        entry_pin.delete(0, tk.END)

def on_move(x, y):
    aktiviraj_zamka()

def on_click(x, y, button, pressed):
    aktiviraj_zamka()

def on_press(key):
    aktiviraj_zamka()

root = tk.Tk()
root.withdraw()
root.protocol("WM_DELETE_WINDOW", lambda: None)

frame = tk.Frame(root, bg="#1e1e1e", padx=40, pady=40, bd=2, relief="ridge")
frame.place(relx=0.5, rely=0.5, anchor="center")

lbl_naslov = tk.Label(frame, text="КОМПЈУТЕРОТ Е ЗАКЛУЧЕН!", font=("Arial", 20, "bold"), fg="white", bg="#1e1e1e")
lbl_naslov.pack(pady=10)

lbl_info = tk.Label(frame, text="Детектирана е неовластена активност.\nВнесете ПИН за да продолжите:", font=("Arial", 12), fg="#cccccc", bg="#1e1e1e")
lbl_info.pack(pady=10)

entry_pin = tk.Entry(frame, show="*", font=("Arial", 18), justify="center", width=10)
entry_pin.pack(pady=10)
entry_pin.bind("<Return>", proveri_pin)

btn_otkluci = tk.Button(frame, text="ОТКЛУЧИ", font=("Arial", 12, "bold"), bg="#d9534f", fg="white", padx=20, pady=5, command=proveri_pin)
btn_otkluci.pack(pady=10)

lbl_status = tk.Label(frame, text="", font=("Arial", 10, "bold"), bg="#1e1e1e")
lbl_status.pack(pady=5)

threading.Thread(target=start_nadzor, daemon=True).start()

m_listener = mouse.Listener(on_move=on_move, on_click=on_click)
k_listener = keyboard.Listener(on_press=on_press)
m_listener.start()
k_listener.start()

root.mainloop()
