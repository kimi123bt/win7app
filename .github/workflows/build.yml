name: Build Win7 32-bit EXE
on: [push]

jobs:
  build:
    runs-on: windows-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python 3.8 (32-bit)
        uses: actions/setup-python@v5
        with:
          python-version: '3.8.10'
          architecture: 'x86'
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install pynput pillow requests pyinstaller==5.13.2
      - name: Build EXE
        run: |
          pyinstaller --onefile --noconsole app.py
      - name: Upload EXE
        uses: actions/upload-artifact@v4
        with:
          name: Win7-32bit-App
          path: dist/app.exe
