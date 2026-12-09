import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from gop_issue import ghi_csv, hop_nhat
from soat_issue import COT_ISSUE


class MergeIssuesTest(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.source = self.root / "chung.csv"
        self.row = dict(zip(COT_ISSUE, ["I-OMS-01", "oms", "1", "ann=1", "bbox=(0,0,10,10)",
                        "Bài 1", "hop_le", "giữ nguyên, không sửa\nđợi kiểm chéo", "Chung",
                        "ghe_tre_khong_tre", "đối chứng ghế trống"]))
        self.report = [dict(phan="oms", doi_tuong="1", vi_tri="ann=1",
                            quy_tac="ghe_tre_khong_tre", muc="thap")]
        ghi_csv(self.source, COT_ISSUE, [self.row])

    def test_preserves_every_field_except_id_and_keeps_source_unchanged(self):
        original = self.source.read_bytes()
        rows, mapping = hop_nhat([("chung", self.source)], self.report, self.root, toi_thieu=1)
        self.assertEqual(rows, [{**self.row, "ma_issue": "I-001"}])
        self.assertEqual(mapping[0]["ma_goc"], "I-OMS-01")
        self.assertEqual(self.source.read_bytes(), original)

    def test_keeps_ids_when_source_order_changes_and_new_rows_arrive(self):
        _, mapping = hop_nhat([("chung", self.source)], self.report, self.root, toi_thieu=1)
        other = self.root / "anh.csv"
        ghi_csv(other, COT_ISSUE, [{**self.row, "ma_issue": "ANH-1", "doi_tuong": "2"}])
        report = self.report + [{**self.report[0], "doi_tuong": "2"}]
        rows, _ = hop_nhat([("anh", other), ("chung", self.source)], report, self.root, mapping, 1)
        self.assertEqual([row["ma_issue"] for row in rows], ["I-002", "I-001"])

    def test_rejects_duplicate_flags_across_two_contributors(self):
        with self.assertRaisesRegex(ValueError, "trùng cờ"):
            hop_nhat([("chung", self.source), ("other", self.source)], self.report, self.root, toi_thieu=1)

    def test_rejects_pending_decisions_or_stale_report(self):
        ghi_csv(self.source, COT_ISSUE, [{**self.row, "quyet_dinh": "cho_kiem_tay"}])
        with self.assertRaisesRegex(ValueError, "chưa có quyết định"):
            hop_nhat([("chung", self.source)], self.report, self.root, toi_thieu=1)
        with self.assertRaisesRegex(ValueError, "không khớp report"):
            hop_nhat([("chung", self.source)], [], self.root, toi_thieu=1)


if __name__ == "__main__":
    unittest.main()
