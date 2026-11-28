import unittest
from pathlib import Path

from vinek_greeter.cli import daily_message, interactive_allowed, load_config


class GreeterTests(unittest.TestCase):
    def test_ssh_and_ci_are_silent(self):
        self.assertFalse(interactive_allowed({"SSH_CONNECTION": "x", "TERM": "xterm"}, True))
        self.assertFalse(interactive_allowed({"CI": "1", "TERM": "xterm"}, True))
        self.assertFalse(interactive_allowed({"TERM": "xterm"}, False))
        self.assertTrue(interactive_allowed({"TERM": "xterm"}, True))

    def test_daily_message_is_stable(self):
        self.assertEqual(daily_message(["a", "b", "c"]), daily_message(["a", "b", "c"]))

    def test_config_loads(self):
        path = Path(__file__).parents[1] / "greeter/greeter.toml"
        self.assertIs(load_config(path)["display"]["silent"], False)


if __name__ == "__main__":
    unittest.main()

