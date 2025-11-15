import sys
import os
import subprocess
import pystray
from PIL import Image
import tkinter as tk
from tkinter import simpledialog

# ---------------- Utilities ----------------
def resource_path(relative_path):
    if getattr(sys, "frozen", False):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

def set_shutdown_timer(minutes):
    try:
        seconds = int(minutes) * 60
        if seconds <= 0:
            raise ValueError
        subprocess.run("shutdown -a", shell=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(f"shutdown -s -t {seconds}", shell=True)
        tray.notify(f"Shutdown scheduled in {minutes} minutes")
    except:
        tray.notify("Invalid input!")

# ---------------- Tray Functions ----------------
def cancel_shutdown(icon, item):
    subprocess.run("shutdown -a", shell=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    icon.notify("Shutdown canceled")

def on_quit(icon, item):
    icon.stop()
    sys.exit()

# ---------------- Input Dialog ----------------
root = tk.Tk()
root.withdraw()
minutes = simpledialog.askstring("Sleep Timer", "Enter delay in minutes:")

# ---------------- Tray Setup ----------------
icon_path = resource_path("clock.ico")
image = Image.open(icon_path)

tray = pystray.Icon("SleepTimer", image, "Sleep Timer", menu=pystray.Menu(
    pystray.MenuItem("Cancel Shutdown", cancel_shutdown),
    pystray.MenuItem("Exit", on_quit)
))

# ---------------- Set Timer ----------------
if minutes:
    set_shutdown_timer(minutes)

tray.run()
