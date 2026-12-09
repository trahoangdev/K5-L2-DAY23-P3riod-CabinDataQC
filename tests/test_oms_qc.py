"""Unit tests for OMS QC rules (TODO-6, TODO-7, and OMS bonus rules)."""

import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import kiem_cabin as qc


def make_pose(overrides=None, scope=""):
    pts = {
        1: (300, 150), 2: (310, 145), 3: (290, 145), 4: (320, 150), 5: (280, 150),
        6: (350, 200), 7: (250, 200), 8: (360, 250), 9: (240, 250),
        10: (340, 280), 11: (260, 280), 12: (330, 310), 13: (270, 310),
        14: (330, 360), 15: (270, 360),
    }
    pose = {}
    for p in range(1, 18):
        if p in pts:
            x, y = pts[p]
            pose[p] = {"point": str(p), "x": str(x), "y": str(y), "occluded": "0", "outside": "0", "scope": scope}
        else:
            pose[p] = {"point": str(p), "x": "", "y": "", "occluded": "0", "outside": "1", "scope": scope}
    if overrides:
        for p, vals in overrides.items():
            pose[p].update(vals)
    return pose


class OMSRulesTest(unittest.TestCase):
    def setUp(self):
        self.vung_ghe = {
            "S1": [770, 430, 1190, 800],
            "S2": [90, 430, 510, 800],
            "S3": [830, 120, 1100, 400],
            "S4": [530, 120, 750, 400],
            "S5": [180, 120, 450, 400],
        }
        self.ten_lop = {1: "person", 2: "child_seat", 3: "item", 4: "seatbelt"}

    def base_lot(self, anns, poses):
        return {
            "coco": {"images": [{"id": 1, "width": 1280, "height": 800}]},
            "ten_lop": self.ten_lop,
            "anh": {1: anns},
            "pose": poses,
            "vung_ghe": self.vung_ghe,
        }

    def test_todo6_missing_diagonal_hand_cover_and_overlap(self):
        anns = [
            {"id": 10, "category_id": 1, "bbox": [200, 130, 200, 200], "attributes": {"seat": "S5", "age": "adult", "belt": "fastened"}},
            {"id": 11, "category_id": 4, "bbox": [260, 200, 100, 100], "segmentation": [[260, 200, 360, 200, 360, 300, 260, 300]], "attributes": {"part": "diagonal", "seat": "S5"}},
            {"id": 12, "category_id": 4, "bbox": [260, 200, 100, 100], "segmentation": [[260, 200, 360, 200, 360, 300, 260, 300]], "attributes": {"part": "diagonal", "seat": "S5"}},
            {"id": 20, "category_id": 1, "bbox": [850, 400, 250, 380], "attributes": {"seat": "S1", "age": "adult", "belt": "fastened"}},
        ]
        poses = {10: make_pose(), 20: make_pose({6: {"x": "1050", "y": "510"}, 7: {"x": "890", "y": "510"}})}
        with patch.object(qc, "FLAGS", []):
            qc.todo6_bai2_mat_na(self.base_lot(anns, poses))
            rules = {f["quy_tac"] for f in qc.FLAGS}
            self.assertEqual(rules, {"thieu_mat_na", "mat_na_phu_tay", "mat_na_trung"})

    def test_todo6_split_polygon_around_wrist_is_valid(self):
        # Wrist 10 is at (340, 280); belt polygon is split above y=260 and below y=295 -> 0 flags.
        anns = [
            {"id": 10, "category_id": 1, "bbox": [200, 130, 200, 200], "attributes": {"seat": "S5", "age": "adult", "belt": "fastened"}},
            {"id": 11, "category_id": 4, "bbox": [260, 200, 100, 110],
             "segmentation": [[260, 200, 360, 200, 360, 260, 260, 260], [260, 295, 360, 295, 360, 310, 260, 310]],
             "attributes": {"part": "diagonal", "seat": "S5"}},
        ]
        with patch.object(qc, "FLAGS", []):
            qc.todo6_bai2_mat_na(self.base_lot(anns, {10: make_pose()}))
            self.assertEqual(qc.FLAGS, [])

    def test_todo7_pose_checks_and_crossed_wrists_valid(self):
        # ann=1 missing pose; ann=2 occ&out + swapped shoulders; ann=3 <6 visible without scope;
        # ann=4 <6 visible WITH UNCERTAIN_SCOPE (valid); ann=5 crossed wrists (valid).
        anns = [{"id": i, "category_id": 1, "bbox": [200, 130, 200, 200], "attributes": {"seat": "S5", "age": "adult", "belt": "unknown"}} for i in range(1, 6)]
        low_vis_overrides = {p: {"occluded": "1"} for p in range(6, 16)}
        poses = {
            2: make_pose({6: {"x": "250"}, 7: {"x": "350"}, 14: {"occluded": "1", "outside": "1"}}),
            3: make_pose(low_vis_overrides, scope=""),
            4: make_pose(low_vis_overrides, scope="UNCERTAIN_SCOPE"),
            5: make_pose({10: {"x": "240"}, 11: {"x": "360"}}),
        }
        with patch.object(qc, "FLAGS", []):
            qc.todo7_bai4_pose(self.base_lot(anns, poses))
            got = {(f["vi_tri"], f["quy_tac"]) for f in qc.FLAGS}
            self.assertEqual(got, {
                ("ann=1", "thieu_pose"),
                ("ann=2", "pose_occ_out"),
                ("ann=2", "pose_dao_lr"),
                ("ann=3", "pose_thieu_scope"),
            })

    def test_oms_bonus_rules_and_valid_controls(self):
        anns = [
            # ann=1: hips in S5 (x=300, y=310) but labeled S4 -> seat_theo_hong
            {"id": 1, "category_id": 1, "bbox": [200, 130, 250, 200], "attributes": {"seat": "S4", "age": "adult", "belt": "fastened"}},
            # ann=2: shoulders occluded + belt=fastened -> belt_khong_can_cu
            {"id": 2, "category_id": 1, "bbox": [550, 130, 160, 200], "attributes": {"seat": "S4", "age": "adult", "belt": "fastened"}},
            # ann=3: legs occluded, shoulders visible + belt=fastened -> VALID (0 flags)
            {"id": 3, "category_id": 1, "bbox": [850, 130, 160, 200], "attributes": {"seat": "S3", "age": "adult", "belt": "fastened"}},
            # ann=4 child_seat S3 + ann=5 child inside it with seat=S4 -> ghe_tre_lech (no ghe_tre_khong_tre)
            {"id": 4, "category_id": 2, "bbox": [880, 170, 100, 150], "attributes": {"seat": "S3"}},
            {"id": 5, "category_id": 1, "bbox": [890, 190, 80, 110], "attributes": {"seat": "S4", "age": "child", "belt": "unknown"}},
            # ann=6 empty child_seat S2 -> ghe_tre_khong_tre (muc=thap)
            {"id": 6, "category_id": 2, "bbox": [150, 460, 120, 180], "attributes": {"seat": "S2"}},
        ]
        poses = {
            1: make_pose(),
            2: make_pose({6: {"x": "680", "occluded": "1"}, 7: {"x": "590", "occluded": "1"}, 12: {"x": "670"}, 13: {"x": "600"}}),
            3: make_pose({6: {"x": "980"}, 7: {"x": "890"}, 12: {"x": "970"}, 13: {"x": "900"}, 14: {"occluded": "1"}, 15: {"occluded": "1"}}),
        }
        with patch.object(qc, "FLAGS", []):
            qc.tuychon_oms_nang_cao(self.base_lot(anns, poses))
            got = {(f["vi_tri"], f["quy_tac"], f["muc"]) for f in qc.FLAGS}
            self.assertEqual(got, {
                ("ann=1", "seat_theo_hong", "tb"),
                ("ann=2", "belt_khong_can_cu", "tb"),
                ("ann=5;4", "ghe_tre_lech", "tb"),
                ("ann=6", "ghe_tre_khong_tre", "thap"),
            })


if __name__ == "__main__":
    unittest.main()
