"""Run with python3 -m unittest. No actual desktop changes."""
import datetime as dt
import json
from pathlib import Path
import runpy
import tempfile
import tomllib
import unittest
from unittest.mock import patch

root = Path(__file__).resolve().parent
api = runpy.run_path(str(root / "ember"))
phase = api["phase"]


def luminance(color):
    rgb = bytes.fromhex(color[1:])
    def linear(x):
        s = x / 255
        return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4
    return sum(w * linear(x) for w, x in zip((0.2126, 0.7152, 0.0722), rgb))


class EmberTests(unittest.TestCase):
    def test_palette(self):
        colors = tomllib.loads((root / "theme/colors.toml").read_text())
        bg = luminance(colors["background"])
        for role, color in colors.items():
            if role == "mode":
                continue
            self.assertTrue(color.endswith("00"), role)
            if "background" not in role and role != "selection":
                ratio = (luminance(color) + .05) / (bg + .05)
                self.assertGreaterEqual(ratio, 7 if role == "foreground" else 3, role)
        print("Text contrast %.2f:1" % ((luminance(colors["foreground"])+.05)/(bg+.05)))

    def test_boundaries(self):
        for time, night in [("06:59", True), ("07:00", False), ("20:59", False),
                            ("21:00", True), ("23:59", True)]:
            now = dt.datetime.fromisoformat("2026-01-03T" + time)
            self.assertEqual(phase(now, "21:00", "07:00")[1], night)
            self.assertEqual(phase(now, "07:00", "21:00")[1], not night)
        with self.assertRaises(ValueError):
            phase(now, "21:00", "21:00")
        with self.assertRaises(ValueError):
            phase(now, "24:00", "07:00")

    def test_switch(self):
        main = api["main"]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            theme = path / "theme.name"
            theme.write_text("tokyo-night")
            settings = path / "settings.json"
            def apply(cmd, **kwargs):
                self.assertEqual(cmd[:3], ["omarchy", "theme", "set"])
                theme.write_text(cmd[-1])
            with patch.dict(main.__globals__, state=path, current=path, prefs=settings,
                            shader=lambda: "", prepare=lambda: None,
                            phase=lambda *args: ("evening", True)), patch("subprocess.run", apply):
                main(["schedule"])
                self.assertEqual(theme.read_text(), "ember-night")
                main(["toggle"])
                main(["tick"])
                self.assertEqual(theme.read_text(), "tokyo-night")
                main(["on"])
                with patch.dict(main.__globals__, phase=lambda *args: ("morning", False)):
                    main(["tick"])
                    self.assertEqual(theme.read_text(), "tokyo-night")
                main(["schedule", "off"])
                self.assertFalse(json.loads(settings.read_text())["auto"])
                with patch.dict(main.__globals__, shader=lambda: "other.frag"):
                    with self.assertRaises(ValueError):
                        main(["on"])
                self.assertEqual(theme.read_text(), "tokyo-night")
