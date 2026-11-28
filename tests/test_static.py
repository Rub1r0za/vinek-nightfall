import json
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]


class StaticTests(unittest.TestCase):
    def test_json_files_parse(self):
        json.loads((ROOT / "missions/vinek_missions/seed.json").read_text())
        json.loads((ROOT / "config/swaync/config.json").read_text())

    def test_forbidden_mutating_commands_absent_from_scripts(self):
        forbidden = ("mkfs", "wipefs", "fdisk", "cfdisk", "pacman -S", "pacman -R", "dd if=", "systemctl enable", "reboot", "shutdown")
        paths = [ROOT / "install.sh", ROOT / "uninstall.sh", *sorted((ROOT / "scripts").glob("*"))]
        for path in paths:
            if path.is_file():
                text = path.read_text()
                self.assertFalse(any(item in text for item in forbidden), f"unsafe token in {path}")

    def test_hyprland_is_lua_target(self):
        text = (ROOT / "config/hypr/hyprland.lua").read_text()
        self.assertIn("hl.config", text)
        self.assertIn("hl.bind", text)
        self.assertFalse((ROOT / "config/hypr/hyprland.conf").exists())


if __name__ == "__main__":
    unittest.main()
