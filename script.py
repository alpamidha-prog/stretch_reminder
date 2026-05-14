import tkinter as tk
from tkinter import messagebox
import time
import threading
import sys

def show_reminder():
    """Create and show the popup window."""
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    
    # Make the popup appear on top of everything
    root.attributes("-topmost", True)
    
    messagebox.showinfo("Stretch Reminder", "Time to stand up and stretch! Take a 5-minute break.")
    
    root.destroy()

def reminder_loop(interval_minutes):
    """Loop that triggers the reminder every interval_minutes."""
    print(f"Stretch reminder started. Next reminder in {interval_minutes} minutes.")
    while True:
        time.sleep(interval_minutes * 60)
        show_reminder()

if __name__ == "__main__":
    # Default interval is 30 minutes, but can be set via command line argument for testing
    try:
        if len(sys.argv) > 1:
            interval = float(sys.argv[1])
        else:
            interval = 30.0
    except ValueError:
        interval = 30.0

    # If interval is very small (like 0.1), run it once immediately for verification
    if interval < 1:
        print("Test mode: Showing reminder immediately...")
        show_reminder()
        print(f"Then starting loop with {interval} minutes interval.")

    # Run the reminder loop in the main thread (or a background thread if needed)
    try:
        reminder_loop(interval)
    except KeyboardInterrupt:
        print("\nReminder stopped. Have a healthy day!")
