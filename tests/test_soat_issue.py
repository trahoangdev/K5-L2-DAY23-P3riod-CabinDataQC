import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from soat_issue import COT_ISSUE, soat


class IssueListTest(unittest.TestCase):
    def setUp(self):
        self.issue = dict.fromkeys(COT_ISSUE, "đã điền")
        self.issue.update(ma_issue="LONG-001", phan="oms", doi_tuong="1", vi_tri="ann=1;2",
                          quy_tac_script="trung_ghe", quyet_dinh="loi_that",
                          anh_cat_hoac_toa_do="bbox=(0,0,100,100)", ghi_chu="")
        self.report = [dict(phan="oms", doi_tuong="1", vi_tri="ann=2;1", quy_tac="trung_ghe", muc="cao")]

    def test_accepts_valid_review_and_annotation_order(self):
        self.assertEqual(soat([self.issue], self.report, ".", toi_thieu=1), [])

    def test_rejects_pending_review_and_missing_high_oms(self):
        issue = {**self.issue, "quyet_dinh": "cho_kiem_tay"}
        errors = soat([issue], self.report, ".", toi_thieu=1)
        self.assertTrue(any("chưa có quyết định" in e for e in errors))
        self.assertTrue(any("Thiếu OMS cao" in e for e in errors))
        self.assertTrue(any("0/1" in e for e in errors))

    def test_rejects_partial_annotation_coverage(self):
        errors = soat([{**self.issue, "vi_tri": "ann=1"}], self.report, ".", toi_thieu=1)
        self.assertTrue(any("không khớp cờ" in e for e in errors))
        self.assertTrue(any("Thiếu OMS cao" in e for e in errors))

    def test_rejects_duplicate_ids_and_flags(self):
        errors = soat([self.issue, self.issue], self.report, ".", toi_thieu=1)
        self.assertTrue(any("trùng mã issue" in e for e in errors))
        self.assertTrue(any("trùng cờ" in e for e in errors))
        reordered = {**self.issue, "ma_issue": "LONG-002", "vi_tri": "ann=2;1"}
        self.assertTrue(any("trùng cờ" in e for e in soat(
            [self.issue, reordered], self.report, ".", toi_thieu=1)))

    def test_checks_image_path_and_blocks_evidence_outside_repo(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "repo"
            root.mkdir()
            (root / "image.png").write_bytes(b"evidence")
            (root.parent / "outside.png").write_bytes(b"not repo evidence")
            for image, valid in (("image.png", True), ("missing.png", False), ("../outside.png", False)):
                with self.subTest(image=image):
                    errors = soat([{**self.issue, "anh_cat_hoac_toa_do": image}], self.report, root, toi_thieu=1)
                    self.assertEqual(bool(errors), not valid)

    def test_accepts_representative_dms_frame_inside_report_range(self):
        issue = {**self.issue, "phan": "dms", "doi_tuong": "clip", "vi_tri": "45",
                 "quy_tac_script": "dao_trai_phai"}
        report = [dict(phan="dms", doi_tuong="clip", vi_tri="30-60", quy_tac="dao_trai_phai", muc="cao")]
        self.assertEqual(soat([issue], report, ".", toi_thieu=1), [])
        self.assertTrue(soat([{**issue, "vi_tri": "100"}], report, ".", toi_thieu=1))
        another_frame = {**issue, "ma_issue": "LONG-002", "vi_tri": "50"}
        self.assertTrue(any("trùng cờ" in e for e in soat([issue, another_frame], report, ".", toi_thieu=1)))

    def test_accepts_empty_position_for_clip_level_dms_warning(self):
        issue = {**self.issue, "phan": "dms", "doi_tuong": "clip", "vi_tri": "",
                 "quy_tac_script": "lech_kich_ban"}
        report = [dict(phan="dms", doi_tuong="clip", vi_tri="", quy_tac="lech_kich_ban", muc="tb")]
        self.assertEqual(soat([issue], report, ".", toi_thieu=1), [])
        duplicate = {**issue, "ma_issue": "LONG-002"}
        self.assertTrue(any("trùng cờ" in error for error in soat(
            [issue, duplicate], report, ".", toi_thieu=1)))

    def test_empty_position_does_not_bypass_location_requirements(self):
        for domain in ("oms", "hoso"):
            with self.subTest(domain=domain):
                issue = {**self.issue, "phan": domain, "vi_tri": ""}
                report = [dict(phan=domain, doi_tuong="1", vi_tri="", quy_tac="trung_ghe", muc="tb")]
                self.assertTrue(any("trống vi_tri" in error for error in soat(
                    [issue], report, ".", toi_thieu=1)))
        for position, target in (("", "30-60"), ("45", "")):
            with self.subTest(position=position, target=target):
                issue = {**self.issue, "phan": "dms", "doi_tuong": "clip", "vi_tri": position,
                         "quy_tac_script": "ear_vs_nhan"}
                report = [dict(phan="dms", doi_tuong="clip", vi_tri=target, quy_tac="ear_vs_nhan", muc="cao")]
                self.assertTrue(any("không khớp cờ" in error for error in soat(
                    [issue], report, ".", toi_thieu=1)))


if __name__ == "__main__":
    unittest.main()
