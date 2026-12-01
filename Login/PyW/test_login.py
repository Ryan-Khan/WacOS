import unittest
from LOGIN import lock_command

class LockCommandTests(unittest.TestCase):
    def test_windows(self):
        self.assertEqual(lock_command("win32"), ["rundll32.exe", "user32.dll,LockWorkStation"])
    def test_linux_session(self):
        self.assertEqual(lock_command("linux", "3", lambda _: "/usr/bin/loginctl"), ["loginctl", "lock-session", "3"])
    def test_linux_missing_session(self):
        self.assertIsNone(lock_command("linux", None, lambda _: "/usr/bin/loginctl"))
    def test_linux_missing_tool(self):
        self.assertIsNone(lock_command("linux", "3", lambda _: None))
    def test_unknown(self):
        self.assertIsNone(lock_command("unknown"))

if __name__ == "__main__":
    unittest.main()
