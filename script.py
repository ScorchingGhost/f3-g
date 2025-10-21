"""Wait 5 seconds, then send a single F3+G keypress to the active window.

Usage:
  python script.py

The script prints a short countdown so you can focus the target window.
"""

from __future__ import annotations

import time
import sys

try:
	import pyautogui
except Exception:  # pragma: no cover - helpful message if dependency missing
	pyautogui = None


def main(delay: float = 5.0) -> int:
	"""Wait `delay` seconds and send F3+G once.

	Returns 0 on success, non-zero on error.
	"""
	if pyautogui is None:
		print("Missing dependency: pyautogui is not installed.")
		print("Install dependencies with: python -m pip install -r requirements.txt")
		return 2

	print(f"Focusing: you have {delay:.0f} seconds to focus the target window.")
	print("Press Ctrl+C to cancel.")

	try:
		for remaining in range(int(delay), 0, -1):
			print(f"  Sending in {remaining}...", end="\r")
			time.sleep(1)
		# final short sleep for any fractional part
		frac = delay - int(delay)
		if frac:
			time.sleep(frac)

		print("\nSending F3 + G now...")

		# Hold F3, press G, then release F3 to simulate F3+G
		pyautogui.keyDown('f3')
		# small pause to ensure the OS registers the hold
		time.sleep(0.05)
		pyautogui.press('g')
		pyautogui.keyUp('f3')

		print("Done.")
		return 0
	except KeyboardInterrupt:
		print("Cancelled by user.")
		return 1
	except Exception as exc:
		print(f"Error sending keys: {exc}")
		return 3


if __name__ == '__main__':
	# allow optional command-line argument to override the delay
	try:
		delay_arg = float(sys.argv[1]) if len(sys.argv) > 1 else 5.0
	except ValueError:
		print("Invalid delay argument; must be a number (seconds).")
		sys.exit(2)

	sys.exit(main(delay_arg))
