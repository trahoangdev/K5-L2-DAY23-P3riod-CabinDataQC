"""Quy tắc hồ sơ của Trà; không đọc đáp án hay sửa dữ liệu đầu vào.

Các checker nhận hàm emit cùng chữ ký với kiem_cabin.flag để giữ một
định dạng report chung khi tích hợp các phần DMS/OMS.
"""
import re
import unicodedata
from collections import Counter, defaultdict


MUC_DONG_Y = ("muc_dich", "du_lieu", "thoi_han", "rut_lai", "lien_he", "don_vi")
TEN_CO_BAN = re.compile(r"(?<![A-Za-z])[A-Z][a-z]+(?:_[A-Z][a-z]+)+(?![A-Za-z])")
HO = ("nguyen|tran|le|pham|hoang|huynh|phan|vu|vo|dang|bui|do|ho|ngo|duong|ly|"
      "dinh|trinh|truong|mai|cao|luu|ta|ton|dao")
TEN_MO_RONG = re.compile(
    rf"(?<![a-z])(?:{HO})(?:[._\s-]+[a-z]{{2,}}){{2,}}(?![a-z])", re.IGNORECASE)
TOA_DO = re.compile(
    r"(?<![\w.])([+-]?\d{1,3}\.\d{3,})\s*[,;]\s*"
    r"([+-]?\d{1,3}\.\d{3,})(?![\w.])")
BIEN_SO = re.compile(r"(?<![A-Z0-9])\d{2}[A-Z]{1,2}[- ](?:\d{3}\.\d{2}|\d{4,5})(?![\w.])",
                     re.IGNORECASE)


def bo_dau(text):
    return "".join(c for c in unicodedata.normalize("NFD", text)
                   if unicodedata.category(c) != "Mn").replace("đ", "d").replace("Đ", "D")


def co_toa_do(text):
    """Cặp vĩ độ/kinh độ thập phân có dấu phẩy/chấm phẩy và miền hợp lệ."""
    return any(abs(float(a)) <= 90 and abs(float(b)) <= 180
               for a, b in TOA_DO.findall(text))


def danh_tinh(L, emit, nang_cao=False):
    for row in L["manifest"]:
        for cot in ("file", "ghi_chu"):
            text = row.get(cot, "")
            ten_co_ban = bool(TEN_CO_BAN.search(bo_dau(text)))
            gps = bool(re.search(r"\bgps\b", text, re.IGNORECASE))
            if not nang_cao:
                checks = ((ten_co_ban, "danh_tinh_ten", "Tên dạng Ho_Ten cần giả danh hóa"),
                          (gps and co_toa_do(text), "danh_tinh_gps", "Có cặp tọa độ GPS hợp lệ"))
            else:
                checks = ((not ten_co_ban and bool(TEN_MO_RONG.search(bo_dau(text))),
                           "danh_tinh_ten_nang_cao", "Mẫu họ tên cần kiểm tra và giả danh hóa"),
                          (not gps and co_toa_do(text), "danh_tinh_gps_nang_cao",
                           "Có cặp tọa độ dù không có chữ GPS"),
                          (bool(BIEN_SO.search(text)), "danh_tinh_bien_so", "Mẫu biển số cần ẩn danh"))
            for matched, rule, detail in checks:
                if matched:
                    emit("hoso", row["file"], cot, rule, "cao", "Ô 2", detail)


def phieu_dong_y(L, emit):
    for row in L["manifest"]:
        if row["source"] != "real":
            continue
        cid = row["consent_id"]
        phieu = L["phieu"].get(cid)
        if not cid:
            rule, detail = "thieu_phieu", "Clip real chưa có consent_id; ghi chú không thay phiếu"
        elif phieu is None:
            rule, detail = "phieu_khong_ton_tai", f"Không tìm thấy phiếu {cid}"
        else:
            if phieu["person_id"] != row["person_id"]:
                emit("hoso", row["file"], "consent_id", "phieu_sai_nguoi", "cao", "Ô 2",
                     f"Phiếu {cid} thuộc {phieu['person_id']}, không phải {row['person_id']}")
            ly_do = [f"thiếu tick {cot}" for cot in MUC_DONG_Y if phieu.get(cot) != "1"]
            if phieu.get("nguoi_tick") != "nguoi_tham_gia":
                ly_do.append("không do người tham gia tự tick")
            if phieu.get("trang_thai") == "da_rut":
                ly_do.append("đã rút đồng ý")
            if not ly_do:
                continue
            rule, detail = "phieu_khong_hop_le", f"Phiếu {cid}: " + "; ".join(ly_do)
        emit("hoso", row["file"], "consent_id", rule, "cao", "Ô 2", detail)


def chia_tap_ma_tran(L, emit):
    splits = defaultdict(set)
    coverage = Counter()
    for row in L["manifest"]:
        split = L["chia_tap"].get(row["file"])
        if row["source"] == "synth" and split == "test":
            emit("hoso", row["file"], "split", "synth_trong_test", "cao", "Ô 3",
                 "Synthetic nằm trong test; tập kiểm chỉ dùng dữ liệu thật")
        if row["source"] != "real":
            continue
        if row["person_id"]:
            splits[row["person_id"]].add(split)
        nguoi = L["nguoi"].get(row["person_id"], {})
        coverage[nguoi.get("phu_kien"), row["light"]] += 1
    for pid, person_splits in sorted(splits.items()):
        if {"train", "test"} <= person_splits:
            emit("hoso", pid, "split", "ro_ri_nguoi", "cao", "Ô 3",
                 "Cùng person_id có clip ở cả train và test; cần chia theo người")
    target = L["muc_tieu"]["muc_tieu_moi_o"]
    for accessory in L["muc_tieu"]["hang"]:
        for light in L["muc_tieu"]["cot"]:
            count = coverage[accessory, light]
            if count < target:
                emit("hoso", "ma_tran", f"{accessory}|{light}", "o_thieu", "tb", "Ô 1",
                     f"{count} clip real < mục tiêu {target}; cần thu thêm {target - count}")
