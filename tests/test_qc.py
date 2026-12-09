"""Tests for the Day 23 grading and viewer regressions."""

import csv
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import cham_report as grade
import kiem_cabin as qc
import xem


class GradingTest(unittest.TestCase):
    def setUp(self):
        self.truth = [
            {"ma": "a", "phan": "dms", "doi_tuong": "test", "vi_tri": "12-16",
             "loai": "nhan_mat_sai", "la_loi": "1", "mo_ta": "test"},
            {"ma": "b", "phan": "dms", "doi_tuong": "test", "vi_tri": "13-18",
             "loai": "trung_point_id", "la_loi": "1", "mo_ta": "test"},
        ]

    def flag(self, rule, position="14"):
        return {"phan": "dms", "doi_tuong": "test", "vi_tri": position, "quy_tac": rule}

    def test_overlapping_location_does_not_match_other_type(self):
        result = grade.cham([self.flag("unknown")], self.truth)
        self.assertFalse(result[2])
        self.assertEqual(result[5][grade.BAT_BUOC], 1)
        result = grade.cham([self.flag("ear_vs_nhan")], self.truth)
        self.assertEqual(result[4][grade.BAT_BUOC], 1)

    def test_duplicate_and_clip_warning_do_not_increase_recall(self):
        result = grade.cham([self.flag("ear_vs_nhan"), self.flag("ear_vs_nhan"), self.flag("ear_vs_nhan", "")],
                            self.truth)
        self.assertEqual(result[4][grade.BAT_BUOC], 1)
        self.assertEqual(result[5][grade.BAT_BUOC], 1)
        self.assertEqual(result[-1], 1)

    def test_optional_false_positive_does_not_lower_required_precision(self):
        result = grade.cham([self.flag("ear_vs_nhan"), {"phan": "oms", "doi_tuong": "99", "vi_tri": "ann=99", "quy_tac": "ghe_tre_khong_tre"},
                             self.flag("mar_vs_nhan", "99")], self.truth)
        self.assertEqual(result[5][grade.BAT_BUOC], 0)
        self.assertEqual(result[5][grade.DIEM_CONG], 2)

    def test_csv_bom_and_invalid_position(self):
        with tempfile.TemporaryDirectory() as directory:
            file = Path(directory) / "report.csv"
            with file.open("w", encoding="utf-8-sig", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=sorted(grade.COT_REPORT))
                writer.writeheader()
                writer.writerow(self.flag("ear_vs_nhan"))
            self.assertEqual(grade.doc_bang(file, grade.COT_REPORT), [self.flag("ear_vs_nhan")])
            file.write_text("phan,doi_tuong,vi_tri,quy_tac\ndms,test,bad,ear_vs_nhan\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "khoảng a-b"):
                grade.doc_bang(file, grade.COT_REPORT)

    def test_report_comparison_ignores_order_and_preserves_counts_and_evidence(self):
        a = {**self.flag("ear_vs_nhan"), "muc": "cao", "bai": "Day 23", "chi_tiet": "a"}
        b = {**a, "vi_tri": "16"}
        self.assertEqual(grade.doi_chieu_report([a, b], [b, a]), (0, 0))
        self.assertEqual(grade.doi_chieu_report([a, b], [a, a]), (1, 1))
        self.assertEqual(grade.doi_chieu_report([a], [{**a, "muc": "tb"}]), (1, 1))

    def test_thresholds_are_closed_at_lower_bound(self):
        for recall, precision, points in ((.85, .75, 40), (.7, .6, 28), (.5, .4, 15), (.499, .399, 0)):
            self.assertEqual(grade.diem_script(recall, precision), points)


class StudentToolsTest(unittest.TestCase):
    def test_missing_age_can_be_reported_alongside_duplicate_seat(self):
        with patch.object(qc, "FLAGS", []):
            qc.oms_bai1_co_ban({"ten_lop": {1: "person"}, "anh": {1: [
                {"id": 1, "category_id": 1, "attributes": {"seat": "S1", "belt": "fastened"}},
                {"id": 2, "category_id": 1, "attributes": {"seat": "S1", "age": "adult", "belt": "fastened"}},
            ]}})
            self.assertEqual({flag["quy_tac"] for flag in qc.FLAGS}, {"thieu_thuoc_tinh", "trung_ghe"})

    def test_ffmpeg_no_output_is_an_error(self):
        with patch.dict(sys.modules, {"cv2": None}), patch.object(
            xem.subprocess, "run", return_value=SimpleNamespace(returncode=0, stdout=b"", stderr=b"")
        ):
            with self.assertRaisesRegex(ValueError, "Không đọc được frame 9999"):
                xem.doc_frame("test.mp4", 9999)


class DmsEventsAndMetricsTest(unittest.TestCase):
    def _make_eye_points(self, ear_ratio):
        # mattrai: khoe (14, 18) width=20, cap (15,21) & (17,19) height=20*ear_ratio
        # matphai: khoe (22, 26) width=20, cap (23,29) & (25,27) height=20*ear_ratio
        h = 20.0 * ear_ratio
        pts = [
            (14, 100, 100), (18, 120, 100),
            (15, 106, 100 - h / 2), (21, 106, 100 + h / 2),
            (17, 114, 100 - h / 2), (19, 114, 100 + h / 2),
            (22, 160, 100), (26, 180, 100),
            (23, 166, 100 - h / 2), (29, 166, 100 + h / 2),
            (25, 174, 100 - h / 2), (27, 174, 100 + h / 2),
        ]
        return [{"point_id": str(pid), "x": str(x), "y": str(y), "occluded": "0", "outside": "0"} for pid, x, y in pts]

    def _make_mouth_points(self, mar_ratio):
        # moitrong: khoe (42, 46) width=20, giua (44, 48) height=20*mar_ratio
        h = 20.0 * mar_ratio
        pts = [(42, 130, 150), (46, 150, 150), (44, 140, 150 - h / 2), (48, 140, 150 + h / 2)]
        return [{"point_id": str(pid), "x": str(x), "y": str(y), "occluded": "0", "outside": "0"} for pid, x, y in pts]

    def test_todo3_gia_tri_khong_hop_le_and_chong_lan(self):
        rows = [
            {"clip": "c1", "frame": str(f), "eye": "open", "mouth": "closed", "head": "front", "gaze": "road"}
            for f in range(80)
        ]
        rows[5]["eye"] = "blink"       # invalid eye
        rows[6]["eye"] = ""            # empty eye
        rows[20]["gaze"] = "dashboard" # invalid gaze
        for f in range(10, 50):
            rows[f]["mouth"] = "yawn"
        L = {
            "frames": {"c1": rows},
            "events": {"c1": [
                {"row": "2", "clip": "c1", "event": "yawn", "start": "10", "end": "45"},
                {"row": "3", "clip": "c1", "event": "yawn", "start": "30", "end": "65"},
            ]},
        }
        with patch.object(qc, "FLAGS", []):
            qc.todo3_dms_su_kien_vs_frame(L)
            by_rule = [(f["quy_tac"], f["vi_tri"]) for f in qc.FLAGS]
            self.assertIn(("gia_tri_khong_hop_le", "5-6"), by_rule)
            self.assertIn(("gia_tri_khong_hop_le", "20-20"), by_rule)
            self.assertIn(("chong_lan", "30-45"), by_rule)

    def test_todo4_ear_per_clip_baseline_ignores_glasses_and_catches_closed(self):
        # Glasses wearer: open EAR=0.20 (would fail hardcoded 0.21), true closed segment EAR=0.05 on 10..15
        rows = [
            {"clip": "c_glass", "frame": str(f), "eye": "open", "mouth": "closed", "head": "front", "gaze": "road"}
            for f in range(30)
        ]
        diem = {}
        for f in range(30):
            ratio = 0.05 if 10 <= f <= 15 else 0.20
            diem[("c_glass", f)] = self._make_eye_points(ratio)
        with patch.object(qc, "FLAGS", []):
            qc.todo4_dms_ear({"frames": {"c_glass": rows}, "diem": diem})
            self.assertEqual(len(qc.FLAGS), 1)
            self.assertEqual(qc.FLAGS[0]["quy_tac"], "ear_vs_nhan")
            self.assertEqual(qc.FLAGS[0]["vi_tri"], "10-15")

    def test_tuychon_mar_and_lech_kich_ban(self):
        rows = [
            {"clip": "c_mar", "frame": str(f), "eye": "open", "mouth": "talk", "head": "front", "gaze": "road"}
            for f in range(40)
        ]
        diem = {}
        for f in range(40):
            # 0..14 talking (MAR 0.25 -> should NOT flag), 20..32 missed yawn (MAR 0.90 -> SHOULD flag)
            ratio = 0.90 if 20 <= f <= 32 else 0.25
            diem[("c_mar", f)] = self._make_mouth_points(ratio)
        L = {
            "frames": {"c_mar": rows},
            "diem": diem,
            "events": {"c_mar": []},
            "manifest": [{"file": "c_mar.mp4", "scenario": "DMS-01"}],
            "kich_ban": {"DMS-01": {"scenario": "DMS-01", "su_kien_ky_vong": "yawn=2"}},
        }
        with patch.object(qc, "FLAGS", []):
            qc.tuychon_dms_mar_kich_ban(L)
            rules = {(f["quy_tac"], f["vi_tri"]) for f in qc.FLAGS}
            self.assertIn(("mar_vs_nhan", "20-32"), rules)
            self.assertIn(("lech_kich_ban", ""), rules)

    def _make_dual_eye_points(self, ear_l, ear_r, outside=False):
        out_flag = "1" if outside else "0"
        hl, hr = 20.0 * ear_l, 20.0 * ear_r
        pts = [
            (14, 100, 100), (18, 120, 100),
            (15, 106, 100 - hl / 2), (21, 106, 100 + hl / 2),
            (17, 114, 100 - hl / 2), (19, 114, 100 + hl / 2),
            (22, 160, 100), (26, 180, 100),
            (23, 166, 100 - hr / 2), (29, 166, 100 + hr / 2),
            (25, 174, 100 - hr / 2), (27, 174, 100 + hr / 2),
        ]
        return [{"point_id": str(pid), "x": str(x), "y": str(y), "occluded": "0", "outside": out_flag} for pid, x, y in pts]

    def test_prompt_ai_5_error_and_5_valid_ear_cases(self):
        def run_ear(rows, diem):
            with patch.object(qc, "FLAGS", []):
                qc.todo4_dms_ear({"frames": {"c": rows}, "diem": diem})
                return list(qc.FLAGS)

        def mk_rows(n=30, start=0, eye_fn=lambda f: "open"):
            return [{"clip": "c", "frame": str(f), "eye": eye_fn(f), "mouth": "closed", "head": "front", "gaze": "road"}
                    for f in range(start, start + n)]

        # 5 error cases (S1-S5) -> all must flag
        # S1: both eyes drop on 10..15
        f1 = run_ear(mk_rows(), {("c", f): self._make_dual_eye_points(0.05 if 10 <= f <= 15 else 0.30, 0.05 if 10 <= f <= 15 else 0.30) for f in range(30)})
        self.assertEqual([x["vi_tri"] for x in f1], ["10-15"])
        # S2: glasses wearer left eye glare 20..26
        f2 = run_ear(mk_rows(), {("c", f): self._make_dual_eye_points(0.04 if 20 <= f <= 26 else 0.20, 0.20) for f in range(30)})
        self.assertEqual([x["vi_tri"] for x in f2], ["20-26"])
        # S3: right eye only exactly 5 frames 5..9
        f3 = run_ear(mk_rows(), {("c", f): self._make_dual_eye_points(0.28, 0.06 if 5 <= f <= 9 else 0.28) for f in range(30)})
        self.assertEqual([x["vi_tri"] for x in f3], ["5-9"])
        # S4: two separate error segments 4..9 and 20..25
        f4 = run_ear(mk_rows(), {("c", f): self._make_dual_eye_points(0.05 if (4 <= f <= 9 or 20 <= f <= 25) else 0.28, 0.28) for f in range(30)})
        self.assertEqual([x["vi_tri"] for x in f4], ["4-9", "20-25"])
        # S5: non-zero frame numbering 100..129, drop on 112..118
        f5 = run_ear(mk_rows(30, start=100), {("c", f): self._make_dual_eye_points(0.04 if 112 <= f <= 118 else 0.28, 0.04 if 112 <= f <= 118 else 0.28) for f in range(100, 130)})
        self.assertEqual([x["vi_tri"] for x in f5], ["112-118"])

        # 5 valid cases (D1-D5) -> 0 flags each
        # D1: glasses wearer steady EAR 0.19-0.21
        self.assertEqual(run_ear(mk_rows(), {("c", f): self._make_dual_eye_points(0.19 + (f % 3) * 0.01, 0.20) for f in range(30)}), [])
        # D2: short blink 4 frames (10..13)
        self.assertEqual(run_ear(mk_rows(), {("c", f): self._make_dual_eye_points(0.05 if 10 <= f <= 13 else 0.28, 0.05 if 10 <= f <= 13 else 0.28) for f in range(30)}), [])
        # D3: properly labeled eye=closed on 10..25
        self.assertEqual(run_ear(mk_rows(eye_fn=lambda f: "closed" if 10 <= f <= 25 else "open"), {("c", f): self._make_dual_eye_points(0.04 if 10 <= f <= 25 else 0.28, 0.04 if 10 <= f <= 25 else 0.28) for f in range(30)}), [])
        # D4: outside=1 on 10..20
        self.assertEqual(run_ear(mk_rows(), {("c", f): self._make_dual_eye_points(0.28, 0.28, outside=(10 <= f <= 20)) for f in range(30)}), [])
        # D5: staggered short drops (left 10..12 = 3f, right 13..15 = 3f)
        self.assertEqual(run_ear(mk_rows(), {("c", f): self._make_dual_eye_points(0.04 if 10 <= f <= 12 else 0.28, 0.04 if 13 <= f <= 15 else 0.28) for f in range(30)}), [])

    def test_missing_frame_gap_splits_todo3_events(self):
        # 8 frame eye=closed ở 0..7 và 8 frame ở 100..107 -> không được nối thành 16 frame (0-107)
        frames_no_flag = list(range(0, 8)) + list(range(100, 108))
        rows = [
            {"clip": "c_gap", "frame": str(f), "eye": "closed", "mouth": "closed", "head": "front", "gaze": "road"}
            for f in frames_no_flag
        ]
        with patch.object(qc, "FLAGS", []):
            qc.todo3_dms_su_kien_vs_frame({"frames": {"c_gap": rows}, "events": {}})
            self.assertEqual(qc.FLAGS, [])

        # Nếu đoạn sau đủ 16 frame liên tục (100..115) thì chỉ cờ đúng 100-115
        frames_one_flag = list(range(0, 8)) + list(range(100, 116))
        rows2 = [
            {"clip": "c_gap", "frame": str(f), "eye": "closed", "mouth": "closed", "head": "front", "gaze": "road"}
            for f in frames_one_flag
        ]
        with patch.object(qc, "FLAGS", []):
            qc.todo3_dms_su_kien_vs_frame({"frames": {"c_gap": rows2}, "events": {}})
            self.assertEqual([(x["quy_tac"], x["vi_tri"]) for x in qc.FLAGS], [("frame_thieu_su_kien", "100-115")])

    def test_missing_frame_gap_splits_todo4_ear(self):
        # 3 frame EAR thấp ở 0..2 và 3 frame ở 50..52 (liền kề trong rows nhưng cách nhau số frame) -> không được nối thành 6 frame
        fids = list(range(0, 3)) + list(range(50, 53)) + list(range(60, 80))
        rows_gap = [
            {"clip": "c_ear_gap", "frame": str(f), "eye": "open", "mouth": "closed", "head": "front", "gaze": "road"}
            for f in fids
        ]
        diem = {("c_ear_gap", f): self._make_eye_points(0.05 if (f <= 2 or 50 <= f <= 52) else 0.28) for f in fids}
        with patch.object(qc, "FLAGS", []):
            qc.todo4_dms_ear({"frames": {"c_ear_gap": rows_gap}, "diem": diem})
            self.assertEqual(qc.FLAGS, [])

        # Đoạn sau đủ 5 frame liên tục (50..54) -> chỉ cờ đúng 50-54
        fids2 = list(range(0, 3)) + list(range(50, 55)) + list(range(60, 80))
        rows_gap2 = [
            {"clip": "c_ear_gap", "frame": str(f), "eye": "open", "mouth": "closed", "head": "front", "gaze": "road"}
            for f in fids2
        ]
        diem2 = {("c_ear_gap", f): self._make_eye_points(0.05 if (f <= 2 or 50 <= f <= 54) else 0.28) for f in fids2}
        with patch.object(qc, "FLAGS", []):
            qc.todo4_dms_ear({"frames": {"c_ear_gap": rows_gap2}, "diem": diem2})
            self.assertEqual([(x["quy_tac"], x["vi_tri"]) for x in qc.FLAGS], [("ear_vs_nhan", "50-54")])

    def test_missing_frame_gap_splits_mar(self):
        # 5 frame MAR cao ở 0..4 và 5 frame ở 80..84 -> không được nối thành 10 frame (0-84)
        fids = list(range(0, 5)) + list(range(80, 85))
        rows = [
            {"clip": "c_mar_gap", "frame": str(f), "eye": "open", "mouth": "talk", "head": "front", "gaze": "road"}
            for f in fids
        ]
        diem = {("c_mar_gap", f): self._make_mouth_points(0.90) for f in fids}
        L = {"frames": {"c_mar_gap": rows}, "diem": diem, "events": {}, "manifest": [], "kich_ban": {}}
        with patch.object(qc, "FLAGS", []):
            qc.tuychon_dms_mar_kich_ban(L)
            self.assertEqual(qc.FLAGS, [])

        # Đoạn sau đủ 10 frame liên tục (80..89) -> chỉ cờ đúng 80-89
        fids2 = list(range(0, 5)) + list(range(80, 90))
        rows2 = [
            {"clip": "c_mar_gap", "frame": str(f), "eye": "open", "mouth": "talk", "head": "front", "gaze": "road"}
            for f in fids2
        ]
        diem2 = {("c_mar_gap", f): self._make_mouth_points(0.90) for f in fids2}
        L2 = {"frames": {"c_mar_gap": rows2}, "diem": diem2, "events": {}, "manifest": [], "kich_ban": {}}
        with patch.object(qc, "FLAGS", []):
            qc.tuychon_dms_mar_kich_ban(L2)
            self.assertEqual([(x["quy_tac"], x["vi_tri"]) for x in qc.FLAGS], [("mar_vs_nhan", "80-89")])


if __name__ == "__main__":
    unittest.main()
