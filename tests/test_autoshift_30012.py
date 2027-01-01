#!/usr/bin/env python3
"""300.12 自动换挡：drivemodes30012 组也要触发 summon 预检与 DataValue 开关。"""
import os, sys, unittest
from unittest import mock
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "mac"))
import car_patch

class TestAutoshift30012(unittest.TestCase):
    def test_guard_triggers_for_30012(self):
        with mock.patch.object(car_patch, "status", return_value={"ok": True, "groups": {"summon": {"state": "off", "mounted": False}}}):
            out = car_patch.apply_lib("drivemodes30012")
        self.assertFalse(out["ok"])
        self.assertIn("自动换挡未启用", out["msg"])

    def test_win_copy_in_sync(self):
        mac = open(os.path.join(ROOT, "mac/car_patch.py")).read()
        win = open(os.path.join(ROOT, "win/scripts/car_patch.py")).read()
        self.assertEqual(mac, win)
        self.assertNotIn('gid == "drivemodes"', mac)

if __name__ == "__main__":
    unittest.main()
