# SleepTimer

SleepTimer is a small Windows utility to schedule shutdowns with a system tray icon.

## Features

- Prompt for shutdown time in minutes on launch
- Tray icon with right-click menu:
  - Cancel Shutdown
  - Exit
- Built as a standalone EXE with PyInstaller
- Works on Windows 10/11

## Requirements

- Python 3.12+
- Packages:
  - pystray
  - pillow
  - tkinter (built-in)

## Usage

1. Run with Python:

```bash
python SleepTimer.py