# Stretch Reminder

A simple Python tool to help you maintain a healthy workspace habit by reminding you to stand up and stretch every 30 minutes.

## Features
- Automated popup notifications using `tkinter`.
- Stays on top of other windows to ensure you don't miss it.
- Configurable reminder intervals.

## How it Works
The script runs a background loop that waits for a specified duration (default 30 minutes) and then triggers a system popup window.

## Installation & Usage
1. Ensure you have Python installed.
2. Clone this repository.
3. Run the script:
   ```bash
   python script.py
   ```
4. To test with a shorter interval (e.g., 1 minute):
   ```bash
   python script.py 1
   ```

## Built With
- Python
- Tkinter (Standard Library)
