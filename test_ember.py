"""Run with python3 -m unittest. No actual desktop changes."""
import datetime as dt
import json
from pathlib import Path
import runpy
import tempfile
import unittest
from unittest.mock import patch

root = Path(__file__).resolve().parent
api = runpy.run_path(str(root / "ember"))
phase = api["phase"]


class EmberTests(unittest.TestCase):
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
            settings = path / "filter.json"
            screen = [""]
            def apply(cmd, **kwargs):
                self.assertEqual(cmd[:2], ["hyprctl", "eval"])
                screen[0] = "" if "= ''" in cmd[2] else str(api["effect"])
            with patch.dict(main.__globals__, state=path, prefs=settings,
                            shader=lambda: screen[0],
                            phase=lambda *args: ("evening", True)), patch("subprocess.run", apply):
                main(["schedule"])
                self.assertEqual(screen[0], str(api["effect"]))
                main(["toggle"])
                main(["tick"])
                self.assertEqual(screen[0], "")
                main(["on"])
                screen[0] = "[[EMPTY]]"
                main(["tick"])
                self.assertEqual(screen[0], str(api["effect"]))
                with patch.dict(main.__globals__, phase=lambda *args: ("morning", False)):
                    main(["tick"])
                    self.assertEqual(screen[0], "")
                main(["schedule", "off"])
                self.assertFalse(json.loads(settings.read_text())["auto"])
                screen[0] = "other.frag"
                with self.assertRaises(ValueError):
                    main(["on"])
                with patch.dict(main.__globals__, phase=lambda *args: ("noon", False)):
                    main(["schedule"])
                main(["tick"])
                self.assertFalse(json.loads(settings.read_text())["active"])
                main(["off"])
                self.assertEqual(screen[0], "other.frag")
