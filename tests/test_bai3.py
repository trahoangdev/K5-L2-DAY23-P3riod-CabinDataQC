"""Kiểm quy tắc của Long bằng ca biên và đáp án lô luyện, không dùng đáp án CAB-B01."""
import copy
import sys
import unittest
from collections import defaultdict
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import kiem_cabin as qc
import cham_report as grade
from cabin_chuan import SKELETON


def sample(frames=(0,), groups=("F1",)):
    centers = {"longmaytrai": (25, 20), "longmayphai": (75, 20),
               "songmui": (50, 50), "mattrai": (25, 35), "matphai": (75, 35),
               "moingoai": (50, 75), "moitrong": (50, 75)}
    lot = {"frames": {"clip": []}, "diem": defaultdict(list)}
    for frame in frames:
        lot["frames"]["clip"].append(dict(frame=str(frame), face_x1="0", face_y1="0",
                                         face_x2="100", face_y2="100"))
        for group in groups:
            for name, ids in SKELETON.items():
                x, y = centers[name]
                for pid in ids:
                    lot["diem"][("clip", frame)].append(dict(
                        group=group, skeleton=name, point_id=str(pid), x=str(x), y=str(y),
                        occluded="0", outside="0"))
    return lot


def check(lot, *functions):
    with patch.object(qc, "FLAGS", []):
        for function in functions or (qc.todo5_bai3_cau_truc, qc.tuychon_bai3_vi_tri):
            function(lot)
        return list(qc.FLAGS)


class StructureTest(unittest.TestCase):
    def test_valid_points_in_two_groups_do_not_duplicate_ids(self):
        self.assertEqual(check(sample(groups=("F1", "F2"))), [])

    def test_duplicate_is_local_to_group_and_adjacent_frames_merge(self):
        lot = sample(frames=(2, 3, 5), groups=("F1", "F2"))
        for frame in (2, 3, 5):
            lot["diem"][("clip", frame)].append(copy.copy(lot["diem"][("clip", frame)][0]))
        flags = check(lot, qc.todo5_bai3_cau_truc)
        self.assertEqual([(f["quy_tac"], f["vi_tri"]) for f in flags],
                         [("trung_point_id", "2-3"), ("trung_point_id", "5-5")])

    def test_missing_skeleton_and_entire_frame(self):
        lot = sample(frames=(0, 1))
        lot["diem"][("clip", 0)] = [r for r in lot["diem"][("clip", 0)]
                                     if r["skeleton"] != "moitrong"]
        del lot["diem"][("clip", 1)]
        flags = check(lot, qc.todo5_bai3_cau_truc)
        self.assertEqual(len(flags), 2)
        self.assertEqual({f["quy_tac"] for f in flags}, {"thieu_skeleton"})

    def test_outside_mouth_is_present_and_valid_even_with_blank_coordinates(self):
        lot = sample()
        for row in lot["diem"][("clip", 0)]:
            if row["skeleton"].startswith("moi"):
                row.update(outside="1", x="", y="")
        self.assertEqual(check(lot), [])

    def test_occluded_and_outside_is_a_structural_error(self):
        lot = sample()
        lot["diem"][("clip", 0)][33].update(occluded="1", outside="1", x="", y="")
        self.assertEqual([f["quy_tac"] for f in check(lot)], ["occ_va_out"])

    def test_lr_is_by_image_and_combines_eyes_and_eyebrows(self):
        lot = sample()
        for row in lot["diem"][("clip", 0)]:
            if row["skeleton"].endswith("trai"):
                row["x"] = "75"
            elif row["skeleton"].endswith("phai"):
                row["x"] = "25"
        flags = check(lot)
        self.assertEqual([f["quy_tac"] for f in flags], ["dao_trai_phai"])
        self.assertIn("mattrai", flags[0]["chi_tiet"])
        self.assertIn("longmaytrai", flags[0]["chi_tiet"])


class PositionTest(unittest.TestCase):
    def test_occluded_coordinates_outside_box_are_checked_but_outside_flag_is_skipped(self):
        lot = sample()
        lot["diem"][("clip", 0)][12].update(x="101", occluded="1")
        self.assertEqual([f["quy_tac"] for f in check(lot)], ["diem_ngoai_hop"])
        lot["diem"][("clip", 0)][12].update(outside="1", occluded="0")
        self.assertEqual(check(lot), [])

    def test_box_boundary_and_exact_ten_percent_are_inclusive(self):
        lot = sample(frames=(0, 1))
        for row in lot["diem"][("clip", 1)]:
            if row["skeleton"] == "moingoai":
                row["x"] = str(float(row["x"]) + 10)
        lot["diem"][("clip", 0)][12]["x"] = "0"
        lot["diem"][("clip", 1)][12]["x"] = "0"
        self.assertEqual(check(lot), [])

    def test_jump_above_threshold_and_return_merge(self):
        lot = sample(frames=(0, 1, 2))
        for row in lot["diem"][("clip", 1)]:
            if row["skeleton"] == "moingoai":
                row["x"] = "61"
        flags = check(lot)
        self.assertEqual([(f["quy_tac"], f["vi_tri"]) for f in flags], [("nhay_diem", "1-2")])

    def test_does_not_compare_across_frame_gaps_or_groups(self):
        lot = sample(frames=(0, 2))
        for row in lot["diem"][("clip", 2)]:
            if row["skeleton"] == "moingoai":
                row["x"] = "70"
        self.assertEqual(check(lot), [])
        lot["frames"]["clip"][1]["frame"] = "1"
        lot["diem"][("clip", 1)] = lot["diem"].pop(("clip", 2))
        for row in lot["diem"][("clip", 1)]:
            row["group"] = "F2"
        self.assertEqual(check(lot), [])

    def test_outside_error_does_not_also_create_temporal_flags(self):
        lot = sample(frames=(0, 1, 2))
        lot["diem"][("clip", 1)][12]["x"] = "300"
        self.assertEqual([f["quy_tac"] for f in check(lot)], ["diem_ngoai_hop"])

    def test_visibility_changes_do_not_move_centroid_of_corresponding_points(self):
        lot = sample(frames=(0, 1))
        for frame in (0, 1):
            lot["diem"][("clip", frame)][30]["x"] = "0"
        lot["diem"][("clip", 1)][30]["occluded"] = "1"
        self.assertEqual(check(lot), [])

    def test_vertical_order_is_low_severity(self):
        lot = sample()
        for row in lot["diem"][("clip", 0)]:
            if row["skeleton"] in ("mattrai", "matphai"):
                row["y"] = "60"
        flags = check(lot)
        self.assertEqual([(f["quy_tac"], f["muc"]) for f in flags], [("thu_tu_doc", "thap")])


class TrainingLotTest(unittest.TestCase):
    def test_all_five_long_training_errors_and_no_mask_or_glasses_traps(self):
        lot = qc.nap_lo(str(ROOT / "luyen/CAB-L01"))
        flags = check(lot)
        truth = grade.doc_bang(ROOT / "luyen/dap_an_CAB-L01.csv", grade.COT_DAP_AN)
        expected = {"CAB-L01-002", "CAB-L01-004", "CAB-L01-007", "CAB-L01-008", "CAB-L01-011"}
        self.assertEqual(len(flags), 5)
        self.assertTrue(all(any(grade.khop(flag, row) for row in truth if row["ma"] in expected)
                            for flag in flags))
        self.assertTrue(all(any(grade.khop(flag, row) for flag in flags)
                            for row in truth if row["ma"] in expected))
        self.assertFalse(any(grade.khop(flag, row) for flag in flags
                             for row in truth if row["ma"] in {"CAB-L01-005", "CAB-L01-012"}))


if __name__ == "__main__":
    unittest.main()
