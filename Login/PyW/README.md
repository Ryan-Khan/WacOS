# Modern WacOS welcome screen

Run `python LOGIN.py` with Python 3 and Tkinter installed. F11 toggles fullscreen; Escape leaves fullscreen. Choose a local PNG or GIF wallpaper. The image is displayed at its original size.

This is a visual welcome preview, not a secure lock screen or replacement desktop. No credentials are requested or stored. On Windows, Lock device requests the native Windows lock screen; on Linux it requests locking the current logind session when supported. On macOS use the native lock shortcut. Always confirm the host is actually locked before leaving the device unattended.

Run `python -m unittest discover -s Login/PyW -p 'test_*.py'` from the repository root to test command selection. Manual GUI and OS authentication tests are still required.
