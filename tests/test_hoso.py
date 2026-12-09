"""Kiểm chứng guideline hồ sơ, ca sai/đúng và hồi quy trên lô luyện."""
import copy
import sys
import unittest
from collections import Counter
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import cham_report as grade
import kiem_cabin as qc
from hoso_qc import MUC_DONG_Y


class HoSoTest(unittest.TestCase):
    def setUp(self):
        self.row = dict(file="cab_demo.mp4", person_id="P001", source="real",
                        consent_id="C001", light="ngay", ghi_chu="")
        self.consent = dict(consent_id="C001", person_id="P001", nguoi_tick="nguoi_tham_gia",
                            trang_thai="hieu_luc", **dict.fromkeys(MUC_DONG_Y, "1"))
        self.lot = dict(manifest=[self.row], phieu={"C001": self.consent},
                        nguoi={"P001": {"phu_kien": "kinh"}},
                        chia_tap={"cab_demo.mp4": "train"},
                        muc_tieu={"hang": ["kinh"], "cot": ["ngay"], "muc_tieu_moi_o": 1})

    def flags(self, lot, *checks):
        with patch.object(qc, "FLAGS", []):
            for check in checks:
                check(lot)
            return list(qc.FLAGS)

    def test_consent_rejects_each_failure_with_correct_rule(self):
        cases = [("missing", "thieu_phieu"), ("unknown", "phieu_khong_ton_tai"),
                 ("wrong_person", "phieu_sai_nguoi"), ("withdrawn", "phieu_khong_hop_le"),
                 ("employee", "phieu_khong_hop_le")]
        cases += [(column, "phieu_khong_hop_le") for column in MUC_DONG_Y]
        for case, expected in cases:
            with self.subTest(case=case):
                lot = copy.deepcopy(self.lot)
                if case in {"missing", "unknown"}:
                    lot["manifest"][0]["consent_id"] = "" if case == "missing" else "C999"
                else:
                    key, value = {"wrong_person": ("person_id", "P999"),
                                  "withdrawn": ("trang_thai", "da_rut"),
                                  "employee": ("nguoi_tick", "nhan_vien")}.get(case, (case, "0"))
                    lot["phieu"]["C001"][key] = value
                flags = self.flags(lot, qc.todo1_hoso_phieu)
                self.assertEqual([(f["quy_tac"], f["doi_tuong"], f["vi_tri"]) for f in flags],
                                 [(expected, self.row["file"], "consent_id")])

    def test_consent_accepts_real_and_synthetic_controls(self):
        for source, cid, note in [("real", "C001", ""), ("real", "C001", "GPS tắt"),
                                  ("synth", "", ""), ("synth", "C999", ""),
                                  ("synth", "C001", "mô phỏng")]:
            with self.subTest(source=source, cid=cid, note=note):
                lot = copy.deepcopy(self.lot)
                lot["manifest"][0].update(source=source, consent_id=cid, ghi_chu=note)
                self.assertEqual(self.flags(lot, qc.todo1_hoso_phieu), [])

    def test_identity_five_bad_and_five_good_cases(self):
        bad = [("file", "Nguyen_Van_An_ngap.mp4", "danh_tinh_ten"),
               ("file", "tran.thi.binh_dms03.mp4", "danh_tinh_ten_nang_cao"),
               ("ghi_chu", "GPS 10.7769,106.7009", "danh_tinh_gps"),
               ("ghi_chu", "bãi thử 21.0131, 105.7768", "danh_tinh_gps_nang_cao"),
               ("ghi_chu", "xe 30A-512.34, cửa trái", "danh_tinh_bien_so")]
        good = [("ghi_chu", "GPS tắt khi thu"), ("file", "P001_dms03.mp4"),
                ("ghi_chu", "GPS 91.0000,105.0000"),
                ("ghi_chu", "GPS 21.0000,181.0000"),
                ("ghi_chu", "phiên bản v2; 30A-512.3; GPS chưa có tọa độ")]
        checks = (qc.hoso_danh_tinh_co_ban, qc.tuychon_danh_tinh_nang_cao)
        for column, text, expected in bad:
            with self.subTest(text=text):
                lot = copy.deepcopy(self.lot)
                lot["manifest"][0][column] = text
                flags = self.flags(lot, *checks)
                self.assertEqual([(f["quy_tac"], f["vi_tri"]) for f in flags], [(expected, column)])
        for column, text in good:
            with self.subTest(text=text):
                lot = copy.deepcopy(self.lot)
                lot["manifest"][0][column] = text
                self.assertEqual(self.flags(lot, *checks), [])

    def test_identity_supports_accents_multiple_columns_and_coordinate_limits(self):
        lot = copy.deepcopy(self.lot)
        lot["manifest"][0].update(file="Nguyễn_Văn_An.mp4", ghi_chu="GPS -90.000,180.000")
        flags = self.flags(lot, qc.hoso_danh_tinh_co_ban, qc.tuychon_danh_tinh_nang_cao)
        self.assertEqual({(f["quy_tac"], f["vi_tri"]) for f in flags},
                         {("danh_tinh_ten", "file"), ("danh_tinh_gps", "ghi_chu")})

    def test_split_detects_leakage_and_synthetic_test_but_excludes_synth_coverage(self):
        lot = copy.deepcopy(self.lot)
        lot["manifest"] += [dict(self.row, file="cab_second.mp4"),
                            dict(self.row, file="syn_demo.png", source="synth", person_id="SYN-01")]
        lot["chia_tap"].update({"cab_second.mp4": "test", "syn_demo.png": "test"})
        lot["muc_tieu"].update(muc_tieu_moi_o=3, cot=["ngay", "ham"])
        flags = self.flags(lot, qc.todo2_hoso_chia_tap_ma_tran)
        self.assertEqual(Counter(f["quy_tac"] for f in flags),
                         {"synth_trong_test": 1, "ro_ri_nguoi": 1, "o_thieu": 2})
        leak = next(f for f in flags if f["quy_tac"] == "ro_ri_nguoi")
        self.assertEqual((leak["doi_tuong"], leak["vi_tri"]), ("P001", "split"))
        cells = {f["vi_tri"]: f["chi_tiet"] for f in flags if f["quy_tac"] == "o_thieu"}
        self.assertIn("2 clip real", cells["kinh|ngay"])
        self.assertIn("0 clip real", cells["kinh|ham"])

    def test_split_uses_target_from_lot_and_accepts_same_person_in_single_split(self):
        self.assertEqual(self.flags(self.lot, qc.todo2_hoso_chia_tap_ma_tran), [])
        lot = copy.deepcopy(self.lot)
        lot["muc_tieu"]["muc_tieu_moi_o"] = 10
        flags = self.flags(lot, qc.todo2_hoso_chia_tap_ma_tran)
        self.assertEqual(len(flags), 1)
        self.assertIn("cần thu thêm 9", flags[0]["chi_tiet"])

    def test_practice_hoso_has_full_required_recall_without_false_positives(self):
        root = Path(__file__).resolve().parents[1]
        lot = qc.nap_lo(root / "luyen/CAB-L01")
        flags = self.flags(lot, qc.hoso_danh_tinh_co_ban, qc.todo1_hoso_phieu,
                           qc.todo2_hoso_chia_tap_ma_tran, qc.tuychon_danh_tinh_nang_cao)
        truth = [r for r in grade.doc_bang(root / "luyen/dap_an_CAB-L01.csv", grade.COT_DAP_AN)
                 if r["phan"] == "hoso"]
        result = grade.cham(flags, truth)
        self.assertEqual(result[4][grade.BAT_BUOC], result[3][grade.BAT_BUOC])
        self.assertEqual(sum(result[5].values()), 0)


if __name__ == "__main__":
    unittest.main()
