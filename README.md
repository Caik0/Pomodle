# 🍅 Pomodle - Pomodoro App

A desktop Pomodoro application built with Python using a CustomTkinter-based interface.

---

## Features

- Pomodoro timer (Work / Break / Long Break)
- Automatic cycle system
- Customizable sounds for each state

---

## Technologies

- Python 3.13+
- CustomTkinter
- Pillow
- PyInstaller (build)

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Caik0/pomodle.git
cd pomodle
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the application
```bash
python main.py
```
### Build (executable)

```bash
pyinstaller --onefile --windowed \
--name Pomodle \
--icon=assets/img/tomato.png \
--add-data "assets:assets" \
--collect-all PIL \
main.py
```
