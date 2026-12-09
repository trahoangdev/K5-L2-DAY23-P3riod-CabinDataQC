"""kiem_cabin.py — script QC lô cabin, Day 23 · GĐ2 (bản học viên).

Chạy:   python src/kiem_cabin.py lo/CAB-B01 --out report.csv
Chấm thử trên lô luyện:  python src/kiem_cabin.py luyen/CAB-L01 --out r.csv
                         python src/cham_report.py r.csv luyen/dap_an_CAB-L01.csv

Mỗi dòng report là MỘT CÂU HỎI cho người kiểm, chưa phải kết luận (Day 21).
Cột report: phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet
  phan      : hoso | dms | oms
  doi_tuong : hoso -> tên file / consent_id / person_id / "ma_tran"
              dms  -> mã clip        oms -> image_id
  vi_tri    : dms  -> "start-end" (frame, tính cả hai đầu), để trống nếu cấp clip
              oms  -> "ann=<id>[;<id>...]"
              hoso -> tên cột liên quan: file | ghi_chu | consent_id | split; ô ma trận: "<phu_kien>|<light>"
  muc       : cao | tb | thap

Đã có sẵn (lấy từ script trong video Day 21, 22, 23):
  hoso_danh_tinh_co_ban, hoso_thieu_phieu_co_ban, dms_bang_su_kien, oms_bai1_co_ban
Phần TODO-1 … TODO-7 là phần bắt buộc của Lab. Phần TUỲ CHỌN (+) có điểm cộng.
Được nhờ trợ lý AI viết code, nhưng: quy tắc lấy từ guideline, không để AI đoán;
chạy thử trên dòng sai cố ý và dòng đúng trước khi tin; không dán ảnh mặt vào AI.
"""
import argparse, csv, json, math, os, re, statistics
from collections import Counter, defaultdict
from qc_bai3 import kiem_cau_truc, kiem_vi_tri
from hoso_qc import danh_tinh, phieu_dong_y, chia_tap_ma_tran

from cabin_chuan import (GIA_TRI, SU_KIEN, SO_FRAME_TOI_THIEU, SKELETON, EAR_DIEM, GHE,
                         THUOC_TINH_PERSON, CAP_POSE, MOC_DAU, NGUONG_POSE_VISIBLE,
                         doc_csv, ear_mat, mar, runs, doc_coco)

FLAGS = []
def flag(phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet):
    FLAGS.append(dict(phan=phan, doi_tuong=str(doi_tuong), vi_tri=vi_tri, quy_tac=quy_tac,
                      muc=muc, bai=bai, chi_tiet=chi_tiet))

def gop_frame(frames, gap=1):
    """[3,4,5,9,10] -> [[3,5],[9,10]]: gộp frame liền nhau để báo theo đoạn."""
    out = []
    for f in sorted(set(frames)):
        if out and f - out[-1][1] <= gap: out[-1][1] = f
        else: out.append([f, f])
    return out

def doan_lien_tiep(rows, conds):
    """Tách đoạn liên tục có cond=True và số frame tăng đúng 1 -> list (i0, i1) theo chỉ số rows."""
    out, start, prev_f = [], None, None
    for i, (r, ok) in enumerate(zip(rows, conds)):
        f = int(r["frame"])
        if ok:
            if start is None:
                start = i
            elif f != prev_f + 1:
                out.append((start, i - 1))
                start = i
            prev_f = f
        else:
            if start is not None:
                out.append((start, i - 1))
                start = None
            prev_f = None
    if start is not None:
        out.append((start, len(rows) - 1))
    return out

# =====================================================================
# Nạp lô — đã viết sẵn, không cần sửa
# =====================================================================
def nap_lo(lo):
    L = {}
    hd, dd, od = (os.path.join(lo, x) for x in ("hoso", "dms", "oms"))
    L["manifest"] = doc_csv(os.path.join(hd, "manifest.csv"))
    L["nguoi"] = {r["person_id"]: r for r in doc_csv(os.path.join(hd, "nguoi_tham_gia.csv"))}
    L["phieu"] = {r["consent_id"]: r for r in doc_csv(os.path.join(hd, "phieu_dong_y.csv"))}
    L["chia_tap"] = {r["file"]: r["split"] for r in doc_csv(os.path.join(hd, "chia_tap.csv"))}
    L["kich_ban"] = {r["scenario"]: r for r in doc_csv(os.path.join(hd, "kich_ban.csv"))}
    with open(os.path.join(hd, "muc_tieu.json"), encoding="utf-8") as f:
        L["muc_tieu"] = json.load(f)
    # DMS
    L["frames"] = defaultdict(list)                    # clip -> list dòng frames.csv (đã sắp theo frame)
    for r in doc_csv(os.path.join(dd, "frames.csv")):
        L["frames"][r["clip"]].append(r)
    for c in L["frames"]:
        L["frames"][c].sort(key=lambda r: int(r["frame"]))
    L["events"] = defaultdict(list)                    # clip -> list dòng events.csv
    for r in doc_csv(os.path.join(dd, "events.csv")):
        L["events"][r["clip"]].append(r)
    L["diem"] = defaultdict(list)                      # (clip, frame) -> list dòng face_points.csv
    with open(os.path.join(dd, "face_points.csv"), newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            L["diem"][(r["clip"], int(r["frame"]))].append(r)
    # OMS
    L["coco"], L["ten_lop"] = doc_coco(os.path.join(od, "instances_default.json"))
    L["anh"] = defaultdict(list)                       # image_id -> list annotation
    for a in L["coco"]["annotations"]:
        L["anh"][a["image_id"]].append(a)
    L["pose"] = defaultdict(dict)                      # person_ann_id -> {point: dòng pose_points.csv}
    for r in doc_csv(os.path.join(od, "pose_points.csv")):
        L["pose"][int(r["person_ann_id"])][int(r["point"])] = r
    with open(os.path.join(od, "so_do_ghe.json"), encoding="utf-8") as f:
        L["vung_ghe"] = json.load(f)["vung"]
    return L

def diem_dung_duoc(L, clip, frame):
    """dict point_id -> (x, y) cho các điểm có toạ độ và không Outside."""
    return {int(p["point_id"]): (float(p["x"]), float(p["y"]))
            for p in L["diem"][(clip, frame)] if p["x"] != "" and p["outside"] == "0"}

# =====================================================================
# ĐÃ CÓ SẴN — bản cơ bản theo video
# =====================================================================
def hoso_danh_tinh_co_ban(L):
    """Tên dạng Ho_Ten hoặc GPS có tọa độ; chữ 'GPS tắt' riêng lẻ là hợp lệ."""
    danh_tinh(L, flag)

def hoso_thieu_phieu_co_ban(L):
    """Video: ai chưa có mã phiếu thì in THIEU PHIEU. (Bản này còn ngây thơ — xem TODO-1.)"""
    for r in L["manifest"]:
        if not r["consent_id"]:
            flag("hoso", r["file"], "consent_id", "thieu_phieu", "cao", "Ô 2", "THIEU PHIEU")

def dms_bang_su_kien(L):
    """Video Day 21 · chặng 5: check_events.py (đã sửa: nhắm mắt <= 15 frame là quá ngắn)."""
    for clip, evs in L["events"].items():
        for e in evs:
            s, t, ten = int(e["start"]), int(e["end"]), e["event"]
            if t < s:
                flag("dms", clip, f"{t}-{s}", "end_nho_hon_start", "cao", "DMS", f"dòng {e['row']}: end < start")
                continue
            if t - s + 1 < SO_FRAME_TOI_THIEU.get(ten, 1):
                flag("dms", clip, f"{s}-{t}", "su_kien_qua_ngan", "cao", "DMS", f"dòng {e['row']}: {ten} {t-s+1} frame")

def oms_bai1_co_ban(L):
    """Video Day 22 (kiem_oms.py) + Day 23 (check_oms.py đã sửa: chỉ đếm person, trừ 1 người lớn + 1 trẻ)."""
    ten = L["ten_lop"]
    for img, anns in L["anh"].items():
        ghe = defaultdict(list)
        for a in anns:
            if ten[a["category_id"]] != "person":
                continue
            at = a.get("attributes", {})
            thieu = [k for k in ("seat", "age", "belt") if not at.get(k)]
            if thieu:
                flag("oms", img, f"ann={a['id']}", "thieu_thuoc_tinh", "cao", "Bài 1", "THIEU " + ",".join(thieu))
            if at.get("age") == "child" and at.get("seat") == "S1":
                flag("oms", img, f"ann={a['id']}", "tre_ghe_lai", "cao", "Bài 1", "TRE O GHE LAI")
            if at.get("seat"):
                ghe[at["seat"]].append(a)
        for s, ps in ghe.items():
            tuoi = [p.get("attributes", {}).get("age") or "chua_gan" for p in ps]
            if len(ps) > 1 and not (len(ps) == 2 and {"adult", "child"} == set(tuoi)):
                flag("oms", img, "ann=" + ";".join(str(p["id"]) for p in ps), "trung_ghe", "cao", "Bài 1", f"ghế {s}: {tuoi}")

# =====================================================================
# TODO — BẮT BUỘC
# =====================================================================
def todo1_hoso_phieu(L):
    """TODO-1 (Ô 2). Thay hoso_thieu_phieu_co_ban bằng kiểm phiếu thật sự:
    - chỉ clip source=real mới cần phiếu (synthetic không có người thật);
    - consent_id phải có trong phieu_dong_y.csv và đúng person_id của clip;
    - phiếu hợp lệ: đủ 6 ô tick (muc_dich, du_lieu, thoi_han, rut_lai, lien_he, don_vi),
      nguoi_tick = nguoi_tham_gia (tự nguyện), trang_thai khác da_rut.
    Gợi ý: báo theo từng file của manifest, doi_tuong = tên file.
    """
    phieu_dong_y(L, flag)

def todo2_hoso_chia_tap_ma_tran(L):
    """TODO-2 (Ô 1, Ô 3).
    a) chia_tap.csv: synthetic không được nằm ở test; một person_id không được có clip ở cả train và test
       (báo doi_tuong = person_id).
    b) Ma trận phủ: đếm clip THẬT theo (phu_kien của người, light). Phụ kiện lấy từ nguoi_tham_gia.csv
       qua person_id. Ô nào < muc_tieu.json["muc_tieu_moi_o"] -> flag("hoso", "ma_tran", "kinh|ham", "o_thieu", ...).
    """
    chia_tap_ma_tran(L, flag)

def todo3_dms_su_kien_vs_frame(L):
    """TODO-3 (DMS). Đối chiếu hai chiều giữa events.csv và nhãn từng frame:
    a) trong một sự kiện eyes_closed không được có frame eye=open; sự kiện yawn/phone phải có
       ít nhất một nửa số frame mouth=yawn / gaze=phone;
    b) đoạn eye=closed liên tục >= 16 frame, mouth=yawn >= 30, gaze=phone >= 30 mà không có
       sự kiện cùng loại phủ ít nhất một nửa -> thiếu sự kiện.
    Hàm runs() trong cabin_chuan trả về các đoạn liên tiếp.
    Sau giờ thực hành, bổ sung nhãn frame ngoài GIA_TRI và hai sự kiện cùng loại chồng nhau.
    Dùng các mã quy tắc trong bảng mã QC để report được chấm đúng loại lỗi.
    """
    # a) Sự kiện -> nhãn frame (su_kien_vs_frame) & sự kiện cùng loại chồng lấn (chong_lan)
    for clip, evs in L["events"].items():
        by_f = {int(r["frame"]): r for r in L["frames"].get(clip, [])}
        theo_loai = defaultdict(list)
        for e in evs:
            s, t, ten = int(e["start"]), int(e["end"]), e["event"]
            if t < s:
                continue
            theo_loai[ten].append((s, t, e["row"]))
            if t - s + 1 < SO_FRAME_TOI_THIEU.get(ten, 1):
                continue
            fs = [by_f[f] for f in range(s, t + 1) if f in by_f]
            if not fs:
                continue
            if ten == "eyes_closed":
                n_open = sum(1 for r in fs if r["eye"] == "open")
                if n_open > 0:
                    flag("dms", clip, f"{s}-{t}", "su_kien_vs_frame", "cao", "DMS",
                         f"dòng {e['row']}: eyes_closed có {n_open}/{len(fs)} frame eye=open")
            elif ten == "yawn":
                n_ok = sum(1 for r in fs if r["mouth"] == "yawn")
                if n_ok * 2 < len(fs):
                    flag("dms", clip, f"{s}-{t}", "su_kien_vs_frame", "cao", "DMS",
                         f"dòng {e['row']}: yawn chỉ có {n_ok}/{len(fs)} frame mouth=yawn")
            elif ten == "phone":
                n_ok = sum(1 for r in fs if r["gaze"] == "phone")
                if n_ok * 2 < len(fs):
                    flag("dms", clip, f"{s}-{t}", "su_kien_vs_frame", "cao", "DMS",
                         f"dòng {e['row']}: phone chỉ có {n_ok}/{len(fs)} frame gaze=phone")
        for ten, ds in theo_loai.items():
            ds.sort(key=lambda x: (x[0], x[1]))
            for i in range(len(ds)):
                s1, t1, r1 = ds[i]
                for j in range(i + 1, len(ds)):
                    s2, t2, r2 = ds[j]
                    if s2 > t1:
                        break
                    flag("dms", clip, f"{max(s1, s2)}-{min(t1, t2)}", "chong_lan", "cao", "DMS",
                         f"{ten}: dòng {r1} ({s1}-{t1}) chồng dòng {r2} ({s2}-{t2})")

    # b) Nhãn frame -> sự kiện (frame_thieu_su_kien) & nhãn ngoài GIA_TRI (gia_tri_khong_hop_le)
    anh_xa = [("eyes_closed", "eye", "closed"), ("yawn", "mouth", "yawn"), ("phone", "gaze", "phone")]
    for clip, rows in L["frames"].items():
        evs = L["events"].get(clip, [])
        for ten, cot, gt in anh_xa:
            min_f = SO_FRAME_TOI_THIEU[ten]
            for i0, i1 in doan_lien_tiep(rows, [r[cot] == gt for r in rows]):
                do_dai = i1 - i0 + 1
                if do_dai < min_f:
                    continue
                f0, f1 = int(rows[i0]["frame"]), int(rows[i1]["frame"])
                duoc_phu = any(
                    max(0, min(f1, max(int(e["start"]), int(e["end"]))) - max(f0, min(int(e["start"]), int(e["end"]))) + 1) * 2 >= do_dai
                    for e in evs if e["event"] == ten
                )
                if not duoc_phu:
                    flag("dms", clip, f"{f0}-{f1}", "frame_thieu_su_kien", "cao", "DMS",
                         f"{cot}={gt} liên tục {do_dai} frame thiếu sự kiện {ten}")
        for cot, hop_le in GIA_TRI.items():
            sai = [int(r["frame"]) for r in rows if r.get(cot) not in hop_le]
            for a, b in gop_frame(sai):
                flag("dms", clip, f"{a}-{b}", "gia_tri_khong_hop_le", "cao", "DMS",
                     f"cột {cot} có giá trị ngoài GIA_TRI")

def todo4_dms_ear(L):
    """TODO-4 (DMS × Bài 3). EAR đối chiếu nhãn eye — NGƯỠNG THEO TỪNG CLIP.
    - EAR mỗi mắt: ear_mat(diem, "mattrai") / ear_mat(diem, "matphai") (6 trên 8 điểm, xem cabin_chuan).
    - Mức "mắt mở" của clip = trung vị EAR ở các frame eye=open của chính clip đó.
    - Cờ đoạn >= 5 frame: eye=open mà EAR < 45% mức mở (mỗi mắt xét riêng).
    Đừng dùng một ngưỡng chung 0,2 cho mọi người: thử rồi xem clip đeo kính trong lô luyện.
    Mỗi cờ là câu hỏi: nhãn sai (mắt nhắm thật) hay điểm Bài 3 sai (lóa kính)? -> mở video.
    """
    for clip, rows in L["frames"].items():
        doan_theo_mat = []
        for mat in ("mattrai", "matphai"):
            ears = []
            for r in rows:
                d = diem_dung_duoc(L, clip, int(r["frame"]))
                ears.append(ear_mat(d, mat))
            ear_mo = [v for r, v in zip(rows, ears) if r["eye"] == "open" and v is not None]
            if not ear_mo:
                continue
            baseline = statistics.median(ear_mo)
            nguong = 0.45 * baseline
            thap = [r["eye"] == "open" and v is not None and v < nguong for r, v in zip(rows, ears)]
            for i0, i1 in doan_lien_tiep(rows, thap):
                if i1 - i0 + 1 >= 5:
                    f0, f1 = int(rows[i0]["frame"]), int(rows[i1]["frame"])
                    ear_tb = statistics.mean(ears[i] for i in range(i0, i1 + 1))
                    doan_theo_mat.append([f0, f1, [mat], baseline, ear_tb])
        # Gộp hai đoạn giao nhau giữa mắt trái và mắt phải để tránh cờ trùng cùng 1 sự cố
        doan_theo_mat.sort(key=lambda x: (x[0], x[1]))
        gop = []
        for f0, f1, mats, base, etb in doan_theo_mat:
            bang_chung = (f"{mats[0]} ({f0}-{f1}): EAR TB {etb:.3f}, "
                          f"mức mở {base:.3f}, ngưỡng {0.45 * base:.3f}")
            if gop and f0 <= gop[-1][1]:
                gop[-1][1] = max(gop[-1][1], f1)
                for m in mats:
                    if m not in gop[-1][2]:
                        gop[-1][2].append(m)
                gop[-1][3].append(bang_chung)
            else:
                gop.append([f0, f1, list(mats), [bang_chung]])
        for f0, f1, mats, bang_chung in gop:
            flag("dms", clip, f"{f0}-{f1}", "ear_vs_nhan", "cao", "DMS × Bài 3",
                 f"{'+'.join(mats)}: eye=open; " + "; ".join(bang_chung))

def todo5_bai3_cau_truc(L):
    """TODO-5 (Bài 3, Facial Landmark 50). Với mỗi (clip, frame):
    - Point ID lặp trong group; skeleton thiếu hẳn (mọi điểm của skeleton không có dòng nào);
    - điểm vừa occluded=1 vừa outside=1;
    - trái/phải THEO ẢNH: trung bình x của mattrai (14–21) phải nhỏ hơn matphai (22–29);
      longmaytrai (0–4) nhỏ hơn longmayphai (5–9).
    Gộp các frame liền nhau bằng gop_frame() để báo theo đoạn.
    """
    kiem_cau_truc(L, flag, gop_frame)

def _ve_mat_na_day(ann, w, h):
    """Vẽ toàn bộ polygon của annotation seatbelt ra mảng nhị phân (h, w)."""
    import numpy as np
    from PIL import Image, ImageDraw

    im = Image.new("L", (w, h), 0)
    dr = ImageDraw.Draw(im)
    for poly in ann.get("segmentation") or []:
        if isinstance(poly, list) and len(poly) >= 6:
            pts = [(poly[i], poly[i + 1]) for i in range(0, len(poly) - 1, 2)]
            dr.polygon(pts, fill=1)
    return np.asarray(im, dtype=bool)

def _diem_visible(r):
    return r is not None and r.get("occluded") == "0" and r.get("outside") == "0" and r.get("x", "") != ""

def _diem_co_toa_do(r):
    return r is not None and r.get("outside") == "0" and r.get("x", "") != ""

def _giao_bbox(b1, b2):
    x1 = max(b1[0], b2[0])
    y1 = max(b1[1], b2[1])
    x2 = min(b1[0] + b1[2], b2[0] + b2[2])
    y2 = min(b1[1] + b1[3], b2[1] + b2[3])
    return max(0.0, x2 - x1) * max(0.0, y2 - y1)

def todo6_bai2_mat_na(L):
    """TODO-6 (Bài 2, mặt nạ dây an toàn; category 'seatbelt', attributes part/seat).
    - person belt=fastened mà ghế đó không có mặt nạ part=diagonal;
    - cổ tay (pose 10, 11) Visible nằm trong mặt nạ dây chéo -> mặt nạ phủ tay (chỉ tô pixel nhìn thấy);
    - hai mặt nạ trùng nhau > 30% diện tích mặt nạ nhỏ hơn.
    Gợi ý: vẽ polygon ra ảnh nhị phân bằng PIL.ImageDraw.polygon rồi so pixel (numpy).
    """
    import numpy as np

    ten = L["ten_lop"]
    kich_thuoc = {im["id"]: (int(im["width"]), int(im["height"])) for im in L["coco"].get("images", [])}
    for img, anns in L["anh"].items():
        w, h = kich_thuoc.get(img, (1280, 800))
        persons = [a for a in anns if ten[a["category_id"]] == "person"]
        belts = [a for a in anns if ten[a["category_id"]] == "seatbelt"]
        diag_belts = [b for b in belts if b.get("attributes", {}).get("part") == "diagonal"]
        diag_seats = {b.get("attributes", {}).get("seat") for b in diag_belts if b.get("attributes", {}).get("seat")}
        person_seats = {p.get("attributes", {}).get("seat") for p in persons if p.get("attributes", {}).get("seat")}

        # 1) person belt=fastened nhưng thiếu mặt nạ dây chéo (diagonal)
        for p in persons:
            at = p.get("attributes", {})
            if at.get("belt") != "fastened":
                continue
            seat = at.get("seat")
            if seat and seat in diag_seats:
                continue
            # Nếu person có mặt nạ diagonal nằm gọn trong bbox (ví dụ person gán nhầm seat) thì không cờ thiếu mặt nạ
            px, py, pw, ph = p.get("bbox", [0, 0, 0, 0])
            co_mask_chong = any(
                (b.get("attributes", {}).get("seat") not in person_seats)
                and _giao_bbox(p["bbox"], b["bbox"]) > 0.5 * (b["bbox"][2] * b["bbox"][3])
                for b in diag_belts if b.get("bbox") and b["bbox"][2] * b["bbox"][3] > 0
            )
            if co_mask_chong:
                continue
            # Nếu pose cho thấy cả hai vai đều không Visible (ngực bị che), lỗi thuộc belt_khong_can_cu
            ps = L["pose"].get(p["id"], {})
            if ps and (6 in ps or 7 in ps) and not _diem_visible(ps.get(6)) and not _diem_visible(ps.get(7)):
                continue
            flag("oms", img, f"ann={p['id']}", "thieu_mat_na", "cao", "Bài 2",
                 f"ghế {seat or '?'} belt=fastened nhưng thiếu mặt nạ diagonal")

        # Rasterize tất cả mặt nạ dây trong ảnh
        belt_masks = [(b, _ve_mat_na_day(b, w, h)) for b in belts]

        # 2) Cổ tay (pose 10, 11) Visible nằm trong mặt nạ dây chéo -> mặt nạ phủ tay
        for b, mask in belt_masks:
            if b.get("attributes", {}).get("part") != "diagonal" or not mask.any():
                continue
            b_seat = b.get("attributes", {}).get("seat")
            for p in persons:
                p_seat = p.get("attributes", {}).get("seat")
                if b_seat and p_seat and b_seat != p_seat:
                    continue
                ps = L["pose"].get(p["id"], {})
                tay_phu = []
                for pt in (10, 11):
                    r = ps.get(pt)
                    if not _diem_visible(r):
                        continue
                    x, y = int(round(float(r["x"]))), int(round(float(r["y"])))
                    if 0 <= y < h and 0 <= x < w and mask[y, x]:
                        tay_phu.append(pt)
                if tay_phu:
                    flag("oms", img, f"ann={b['id']};{p['id']}", "mat_na_phu_tay", "cao", "Bài 2",
                         f"mặt nạ diagonal ghế {b_seat or '?'} phủ cổ tay Visible {tay_phu}")

        # 3) Hai mặt nạ trùng nhau > 30% diện tích mặt nạ nhỏ hơn
        for i in range(len(belt_masks)):
            b1, m1 = belt_masks[i]
            a1 = int(m1.sum())
            if a1 == 0:
                continue
            for j in range(i + 1, len(belt_masks)):
                b2, m2 = belt_masks[j]
                a2 = int(m2.sum())
                if a2 == 0:
                    continue
                inter = int(np.logical_and(m1, m2).sum())
                ty_le = inter / min(a1, a2)
                if ty_le > 0.30:
                    flag("oms", img, f"ann={b1['id']};{b2['id']}", "mat_na_trung", "cao", "Bài 2",
                         f"hai mặt nạ trùng {ty_le:.0%} diện tích mặt nạ nhỏ hơn")

def todo7_bai4_pose(L):
    """TODO-7 (Bài 4, pose 17 điểm, L = trái ảnh = số lẻ).
    - person không có skeleton nào;
    - điểm vừa occluded=1 vừa outside=1;
    - dưới 6 điểm Visible mà scope khác UNCERTAIN_SCOPE (khi còn mốc đầu 1–5);
    - L/R theo ảnh: x(7) < x(6) và x(13) < x(12). KHÔNG kiểm cổ tay: khoanh tay là hợp lệ.
    """
    ten = L["ten_lop"]
    for img, anns in L["anh"].items():
        for a in anns:
            if ten[a["category_id"]] != "person":
                continue
            pid = a["id"]
            ps = L["pose"].get(pid, {})
            if not ps:
                flag("oms", img, f"ann={pid}", "thieu_pose", "cao", "Bài 4",
                     "person không có skeleton pose")
                continue

            # 1) Điểm vừa occluded=1 vừa outside=1
            occ_out = sorted(pt for pt, r in ps.items() if r.get("occluded") == "1" and r.get("outside") == "1")
            if occ_out:
                flag("oms", img, f"ann={pid}", "pose_occ_out", "cao", "Bài 4",
                     f"điểm vừa occluded=1 vừa outside=1: {occ_out}")

            # 2) Dưới 6 điểm Visible mà scope != UNCERTAIN_SCOPE (khi còn mốc đầu 1–5)
            so_vis = sum(1 for r in ps.values() if _diem_visible(r))
            con_moc_dau = any(_diem_co_toa_do(ps.get(pt)) for pt in MOC_DAU)
            scopes = {r.get("scope", "").strip() for r in ps.values() if r.get("scope", "").strip()}
            if so_vis < NGUONG_POSE_VISIBLE and con_moc_dau and "UNCERTAIN_SCOPE" not in scopes:
                flag("oms", img, f"ann={pid}", "pose_thieu_scope", "cao", "Bài 4",
                     f"chỉ {so_vis}/17 điểm Visible (có mốc đầu) nhưng thiếu UNCERTAIN_SCOPE")

            # 3) Đảo trái/phải theo ảnh ở vai (7 < 6) và hông (13 < 12); KHÔNG kiểm cổ tay
            dao = []
            for r_pt, l_pt, ten_cap in ((6, 7, "vai"), (12, 13, "hong")):
                rr, rl = ps.get(r_pt), ps.get(l_pt)
                if _diem_co_toa_do(rr) and _diem_co_toa_do(rl):
                    if float(rl["x"]) >= float(rr["x"]):
                        dao.append(f"{ten_cap}: x({l_pt})={float(rl['x']):.1f}>=x({r_pt})={float(rr['x']):.1f}")
            if dao:
                flag("oms", img, f"ann={pid}", "pose_dao_lr", "cao", "Bài 4",
                     "đảo L/R theo ảnh (" + "; ".join(dao) + ")")

# =====================================================================
# TUỲ CHỌN (+)
# =====================================================================
def tuychon_danh_tinh_nang_cao(L):
    """(+) Bắt cả 'tran.thi.binh_...' (họ phổ biến, chữ thường), toạ độ không có chữ GPS,
    biển số kiểu 30A-512.34. Và đừng cờ 'GPS tắt' — không có toạ độ thì không lộ vị trí."""
    danh_tinh(L, flag, nang_cao=True)

def tuychon_dms_mar_kich_ban(L):
    """(+) MAR (môi trong 42/46, 44/48) cao >= 10 frame mà mouth không phải yawn; số sự kiện
    theo kich_ban.csv (cột su_kien_ky_vong) khác số sự kiện đã gán -> cờ cấp clip (vi_tri trống)."""
    MAR_NGUONG = 0.60
    # 1) mar_vs_nhan: MAR >= 0.60 liên tục >= 10 frame nhưng mouth != yawn
    for clip, rows in L["frames"].items():
        mars = []
        for r in rows:
            d = diem_dung_duoc(L, clip, int(r["frame"]))
            mars.append(mar(d))
        cao = [r["mouth"] != "yawn" and v is not None and v >= MAR_NGUONG for r, v in zip(rows, mars)]
        for i0, i1 in doan_lien_tiep(rows, cao):
            if i1 - i0 + 1 >= 10:
                f0, f1 = int(rows[i0]["frame"]), int(rows[i1]["frame"])
                mar_tb = statistics.mean(mars[i] for i in range(i0, i1 + 1))
                flag("dms", clip, f"{f0}-{f1}", "mar_vs_nhan", "tb", "DMS × Bài 3",
                     f"MAR TB {mar_tb:.3f} >= {MAR_NGUONG} trong {i1-i0+1} frame nhưng mouth != yawn")

    # 2) lech_kich_ban: đối chiếu số sự kiện kỳ vọng trong kich_ban.csv với events.csv (cấp clip, vi_tri trống)
    clip_scen = {os.path.splitext(r["file"])[0]: r["scenario"] for r in L["manifest"]}
    for clip in sorted(L["frames"]):
        scen = clip_scen.get(clip)
        if not scen or scen not in L["kich_ban"]:
            continue
        ky_vong_str = L["kich_ban"][scen].get("su_kien_ky_vong", "").strip()
        ky_vong = Counter()
        if ky_vong_str and ky_vong_str != "-":
            for muc in ky_vong_str.split(";"):
                if "=" in muc:
                    k, v = muc.split("=", 1)
                    ky_vong[k.strip()] = int(v.strip())
        thuc_te = Counter(e["event"] for e in L["events"].get(clip, []) if e["event"] in SU_KIEN)
        lech = [k for k in SU_KIEN if ky_vong.get(k, 0) != thuc_te.get(k, 0)]
        if lech:
            chi_tiet = ", ".join(f"{k}: kỳ vọng {ky_vong.get(k,0)} != thực tế {thuc_te.get(k,0)}" for k in lech)
            flag("dms", clip, "", "lech_kich_ban", "tb", "DMS", f"{scen} ({chi_tiet})")

def tuychon_oms_nang_cao(L):
    """(+) seat theo hông (trung điểm pose 12–13 nằm trong vùng ghế nào, so_do_ghe.json);
    belt=fastened mà hai vai không Visible; person nằm trong box child_seat nhưng khác seat;
    child_seat không có trẻ -> ứng viên 'ghế trống hay thiếu nhãn trẻ' (mức thấp, phải mở ảnh)."""
    ten = L["ten_lop"]
    vung_ghe = L.get("vung_ghe", {})
    for img, anns in L["anh"].items():
        persons = [a for a in anns if ten[a["category_id"]] == "person"]
        child_seats = [a for a in anns if ten[a["category_id"]] == "child_seat"]

        for p in persons:
            at = p.get("attributes", {})
            seat = at.get("seat")
            ps = L["pose"].get(p["id"], {})

            # 1) seat theo trung điểm hông (pose 12–13) so với so_do_ghe.json
            r12, r13 = ps.get(12), ps.get(13)
            if seat and _diem_co_toa_do(r12) and _diem_co_toa_do(r13):
                mx = (float(r12["x"]) + float(r13["x"])) / 2.0
                my = (float(r12["y"]) + float(r13["y"])) / 2.0
                ghe_hong = next(
                    (g for g, (x1, y1, x2, y2) in vung_ghe.items() if x1 <= mx <= x2 and y1 <= my <= y2),
                    None,
                )
                if ghe_hong and ghe_hong != seat:
                    flag("oms", img, f"ann={p['id']}", "seat_theo_hong", "tb", "Bài 1 × Bài 4",
                         f"seat={seat} nhưng trung điểm hông ({mx:.0f},{my:.0f}) nằm ở {ghe_hong}")

            # 2) belt=fastened mà cả hai vai (pose 6, 7) đều không Visible -> thiếu căn cứ
            if at.get("belt") == "fastened" and ps and (6 in ps or 7 in ps):
                if not _diem_visible(ps.get(6)) and not _diem_visible(ps.get(7)):
                    flag("oms", img, f"ann={p['id']}", "belt_khong_can_cu", "tb", "Bài 1",
                         f"ghế {seat or '?'} belt=fastened nhưng cả hai vai (6, 7) đều không Visible")

        # 3) person nằm trong box child_seat nhưng khác seat & 4) child_seat không có trẻ
        for cs in child_seats:
            cs_seat = cs.get("attributes", {}).get("seat")
            cx, cy, cw, ch = cs.get("bbox", [0, 0, 0, 0])
            co_tre = False
            for p in persons:
                p_at = p.get("attributes", {})
                p_seat = p_at.get("seat")
                px, py, pw, ph = p.get("bbox", [0, 0, 0, 0])
                p_area = pw * ph
                nam_trong = False
                if p_area > 0 and cw * ch > 0:
                    pcx, pcy = px + pw / 2.0, py + ph / 2.0
                    in_cs = cx <= pcx <= cx + cw and cy <= pcy <= cy + ch
                    if in_cs and _giao_bbox(p["bbox"], cs["bbox"]) / p_area >= 0.4:
                        nam_trong = True
                if nam_trong and cs_seat and p_seat and p_seat != cs_seat:
                    flag("oms", img, f"ann={p['id']};{cs['id']}", "ghe_tre_lech", "tb", "Bài 1",
                         f"person #{p['id']} ({p_seat}) nằm trong child_seat #{cs['id']} ({cs_seat})")
                if p_at.get("age") == "child" and ((cs_seat and p_seat == cs_seat) or nam_trong):
                    co_tre = True
            if not co_tre:
                flag("oms", img, f"ann={cs['id']}", "ghe_tre_khong_tre", "thap", "Bài 1",
                     f"child_seat ở {cs_seat or '?'} không có person child -> mở ảnh kiểm ghế trống hay thiếu nhãn trẻ")

def tuychon_bai3_vi_tri(L):
    """(+) điểm ngoài hộp mặt; skeleton nhảy > 10% bề rộng mặt giữa hai frame;
    thứ tự dọc mắt < mũi < miệng (mức thấp: mặt ngửa với camera táp-lô là hợp lệ)."""
    kiem_vi_tri(L, flag, gop_frame)

# =====================================================================
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lo"); ap.add_argument("--out", default="report.csv")
    a = ap.parse_args()
    L = nap_lo(a.lo)
    FLAGS.clear()
    for fn in (hoso_danh_tinh_co_ban, dms_bang_su_kien, oms_bai1_co_ban,
               todo1_hoso_phieu, todo2_hoso_chia_tap_ma_tran, todo3_dms_su_kien_vs_frame, todo4_dms_ear,
               todo5_bai3_cau_truc, todo6_bai2_mat_na, todo7_bai4_pose,
               tuychon_danh_tinh_nang_cao, tuychon_dms_mar_kich_ban, tuychon_oms_nang_cao, tuychon_bai3_vi_tri):
        fn(L)
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["phan", "doi_tuong", "vi_tri", "quy_tac", "muc", "bai", "chi_tiet"])
        w.writeheader(); w.writerows(FLAGS)
    c = Counter((x["phan"], x["quy_tac"]) for x in FLAGS)
    print(f"{len(FLAGS)} cờ -> {a.out}")
    for (p, q), n in sorted(c.items()):
        print(f"  {p:5s} {q:22s} {n}")

if __name__ == "__main__":
    main()
