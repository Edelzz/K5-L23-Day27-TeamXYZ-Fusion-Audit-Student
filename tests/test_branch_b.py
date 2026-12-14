import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from fusion_checks_l2 import RULES, class_height, no_support, point_drop
from camera_medians import camera_row


class BranchB(unittest.TestCase):
    def setUp(self):
        self.ctx = {"seq": "sequence_01", "th": yaml.safe_load(
            (ROOT / "ket-qua/thresholds.yaml").read_text(encoding="utf-8"))}

    def test_enabled(self):
        enabled = self.ctx["th"]["rules_on"]
        self.assertEqual(len(set(enabled)), 8)
        self.assertTrue({"class_height", "point_drop"} <= set(enabled) <= RULES.keys())

    def test_drop_at_boundary_and_no_support(self):
        self.ctx["support_counts"] = {1: dict(enumerate([100, 1000, 100, 50, 0, 0, 0]))}
        flags = point_drop(self.ctx)
        self.assertEqual([f["frame_from"] for f in flags], [3, 4, 5])
        self.assertEqual(no_support(self.ctx)[0]["frame_from"], 4)

    def test_gap_and_weak_baseline(self):
        self.ctx["support_counts"] = {1: {0: 50, 1: 50, 2: 50, 4: 0},
                                      2: {0: 9, 1: 9, 2: 9, 3: 0},
                                      3: {0: 100, 1: 100, 2: 100, 3: 51}}
        self.assertEqual(point_drop(self.ctx), [])

    def test_height_ranges(self):
        self.ctx["tracks"] = {7: [{"frame": i, "h": h, "cls": "Car"}
                                  for i, h in enumerate([1.35, 1.34, 1.33, 1.75, 1.8])],
                              8: [{"frame": 0, "h": 2.8, "cls": "Bus"}]}
        self.assertEqual([(r["track_id"], r["frame_from"], r["frame_to"])
                          for r in class_height(self.ctx)], [(7, 1, 2), (7, 4, 4)])

    def test_camera_filter_and_missing_group(self):
        self.ctx["residuals"] = [dict(cam=cam, frame=i, moving=False, px=v)
                                 for cam, i, v in [("a", 0, 1), ("a", 1, 5),
                                                   ("b", 0, 100), ("a", 2, 99)]]
        self.assertEqual(camera_row(self.ctx, "a", 0, 1),
                         "| 01 | a | 0–1 | 2 | 3.00 | 0 | — |")


if __name__ == "__main__":
    unittest.main()
