# F3+G autopresser

Small Python script that waits a configurable number of seconds (default 5) and then sends a single F3+G keypress to the active window.

Requirements

- Python 3.8+
- Windows: run from PowerShell and focus the target window before the countdown finishes.

Install

```powershell
python -m pip install -r requirements.txt
```

Run

```powershell
python script.py    # wait 5 seconds then send F3+G
python script.py 10 # wait 10 seconds then send
```

Safety

- Use with care: the script will send input to whichever window is active.
- You can cancel during the countdown with Ctrl+C.
