"""Ca biên kiểm chéo DMS của Long; chỉ dùng nhãn/tọa độ giả định."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import kiem_cabin as qc


def frame_rows(count):
    return [dict(frame=str(i), eye="open", mouth="closed", head="front", gaze="road")
            for i in range(count)]


def eye_points(left, right):
    points = []
    for start, x, ratio in ((14, 100, left), (22, 160, right)):
        h = 20 * ratio
        for pid, dx, dy in ((start, 0, 0), (start+4, 20, 0),
                            (start+1, 6, -h/2), (start+7, 6, h/2),
                            (start+3, 14, -h/2), (start+5, 14, h/2)):
            points.append(dict(point_id=str(pid), x=str(x+dx), y=str(100+dy),
                               occluded="0", outside="0"))
    return points


class DmsReviewTest(unittest.TestCase):
    def test_event_half_coverage_is_inclusive_for_yawn_and_phone(self):
        for event, column, label in (("yawn", "mouth", "yawn"), ("phone", "gaze", "phone")):
            for count in (14, 15):
                with self.subTest(event=event, matching=count):
                    rows = frame_rows(30)
                    for row in rows[:count]:
                        row[column] = label
                    lot = dict(frames={"c": rows}, events={"c": [
                        dict(row="1", event=event, start="0", end="29")]})
                    with patch.object(qc, "FLAGS", []):
                        qc.todo3_dms_su_kien_vs_frame(lot)
                        self.assertEqual(bool(qc.FLAGS), count == 14)
                        if qc.FLAGS:
                            self.assertEqual(qc.FLAGS[0]["quy_tac"], "su_kien_vs_frame")

    def test_closed_run_requires_sixteen_frames(self):
        for count in (15, 16):
            with self.subTest(count=count), patch.object(qc, "FLAGS", []):
                rows = frame_rows(count)
                for row in rows:
                    row["eye"] = "closed"
                qc.todo3_dms_su_kien_vs_frame(dict(frames={"c": rows}, events={}))
                self.assertEqual([(r["quy_tac"], r["vi_tri"]) for r in qc.FLAGS],
                                 [] if count == 15 else [("frame_thieu_su_kien", "0-15")])

    def test_ear_exact_threshold_and_missing_baseline_are_valid(self):
        rows = frame_rows(30)
        # 0.09 / 0.20 = đúng 45%, không phải thấp hơn 45%.
        points = {("c", i): eye_points(.09 if 10 <= i <= 15 else .20, .20) for i in range(30)}
        with patch.object(qc, "FLAGS", []):
            qc.todo4_dms_ear(dict(frames={"c": rows}, diem=points))
            self.assertEqual(qc.FLAGS, [])
        for group in points.values():
            for point in group:
                point["outside"] = "1"
        with patch.object(qc, "FLAGS", []):
            qc.todo4_dms_ear(dict(frames={"c": rows}, diem=points))
            self.assertEqual(qc.FLAGS, [])

    def test_merged_ear_evidence_retains_each_eye_baseline_and_interval(self):
        rows = frame_rows(50)
        points = {("c", i): eye_points(.05 if 10 <= i <= 15 else .30,
                                        .04 if 13 <= i <= 19 else .20) for i in range(50)}
        with patch.object(qc, "FLAGS", []):
            qc.todo4_dms_ear(dict(frames={"c": rows}, diem=points))
            self.assertEqual(len(qc.FLAGS), 1)
            self.assertEqual(qc.FLAGS[0]["vi_tri"], "10-19")
            detail = qc.FLAGS[0]["chi_tiet"]
            self.assertIn("mattrai+matphai", detail)
            self.assertIn("mattrai (10-15): EAR TB 0.050, mức mở 0.300, ngưỡng 0.135", detail)
            self.assertIn("matphai (13-19): EAR TB 0.040, mức mở 0.200, ngưỡng 0.090", detail)

    def test_mar_requires_ten_frames_and_includes_threshold(self):
        for count, ratio, expected in ((9, .60, False), (10, .60, True), (10, .599, False)):
            with self.subTest(count=count, ratio=ratio), patch.object(qc, "FLAGS", []):
                points = {("c", i): [dict(point_id=str(pid), x=str(x), y=str(y),
                                          occluded="0", outside="0")
                                     for pid, x, y in ((42, 0, 0), (46, 10, 0),
                                                       (44, 5, 0), (48, 5, 10*ratio))]
                          for i in range(count)}
                qc.tuychon_dms_mar_kich_ban(dict(frames={"c": frame_rows(count)}, diem=points,
                                                manifest=[], kich_ban={}, events={}))
                self.assertEqual(bool(qc.FLAGS), expected)


if __name__ == "__main__":
    unittest.main()
