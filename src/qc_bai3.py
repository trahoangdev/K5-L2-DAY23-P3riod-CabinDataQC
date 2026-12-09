"""Kiểm Facial Landmark 50; không đọc ảnh, không thay đổi dữ liệu đầu vào.

Các hàm nhận callback để tích hợp với flag/gop_frame của kiem_cabin.py.
Point ID và skeleton được kiểm trong từng group, trái/phải theo ảnh.
"""
import math
import statistics
from collections import Counter, defaultdict

from cabin_chuan import SKELETON


def _nhom_diem(rows):
    groups = defaultdict(list)
    for row in rows:
        groups[row["group"]].append(row)
    return groups


def _toa_do(rows, visible=False):
    """Không dùng Outside, tọa độ rỗng/không hữu hạn hoặc Point ID trùng."""
    counts = Counter(int(row["point_id"]) for row in rows)
    points = {}
    for row in rows:
        pid = int(row["point_id"])
        if (counts[pid] != 1 or row["outside"] == "1"
                or (visible and row["occluded"] == "1")
                or row["x"] == "" or row["y"] == ""):
            continue
        xy = float(row["x"]), float(row["y"])
        if all(math.isfinite(v) for v in xy):
            points[pid] = xy
    return points


def _tam(points, ids):
    values = [points[pid] for pid in ids if pid in points]
    if not values:
        return None
    return tuple(statistics.mean(axis) for axis in zip(*values))


def _dao_lr(points):
    pairs = []
    for left, right in (("mattrai", "matphai"), ("longmaytrai", "longmayphai")):
        a, b = _tam(points, SKELETON[left]), _tam(points, SKELETON[right])
        if a is not None and b is not None and a[0] >= b[0]:
            pairs.append((left, right))
    return pairs


def _xuat(issues, flag, gop_frame):
    # Tách từng hiện tượng/đối tượng để hai lỗi khác nhau không bị nhập làm một.
    for (clip, rule, level, detail), frames in sorted(issues.items()):
        for start, end in gop_frame(frames):
            flag("dms", clip, f"{start}-{end}", rule, level, "Bài 3", detail)


def kiem_cau_truc(L, flag, gop_frame):
    """TODO-5: trùng ID, thiếu skeleton, Occ+Out, đảo mắt/lông mày."""
    issues = defaultdict(list)
    # Bao gồm frame không có bất kỳ dòng landmark nào.
    keys = set(L["diem"]) | {
        (clip, int(row["frame"])) for clip, rows in L["frames"].items() for row in rows
    }
    for clip, frame in sorted(keys):
        groups = _nhom_diem(L["diem"].get((clip, frame), []))
        if not groups:
            issues[(clip, "thieu_skeleton", "cao", "Không có group landmark 50 điểm")].append(frame)
        for group, rows in sorted(groups.items()):
            counts = Counter(int(row["point_id"]) for row in rows)
            duplicates = sorted(pid for pid, count in counts.items() if count > 1)
            if duplicates:
                issues[(clip, "trung_point_id", "cao",
                        f"group={group}: Point ID lặp {duplicates}")].append(frame)
            present = {row["skeleton"] for row in rows}
            for name in SKELETON:
                if name not in present:
                    issues[(clip, "thieu_skeleton", "cao",
                            f"group={group}: thiếu toàn bộ skeleton {name}")].append(frame)
            invalid = sorted({int(row["point_id"]) for row in rows
                              if row["occluded"] == "1" and row["outside"] == "1"})
            if invalid:
                issues[(clip, "occ_va_out", "cao",
                        f"group={group}: Point ID {invalid} vừa Occluded vừa Outside")].append(frame)
            points = _toa_do(rows)
            swapped = _dao_lr(points)
            if swapped:
                detail = "; ".join(f"x({left}) >= x({right})" for left, right in swapped)
                issues[(clip, "dao_trai_phai", "cao",
                        f"group={group}: {detail}; trái/phải theo ẢNH")].append(frame)
    _xuat(issues, flag, gop_frame)


def kiem_vi_tri(L, flag, gop_frame):
    """Điểm ngoài hộp, chuyển động skeleton >10% rộng mặt, thứ tự dọc.

    So chuyển động bằng tâm các Point ID Visible chung ở hai frame LIỀN NHAU,
    cùng clip/group/skeleton; không nối qua đoạn thiếu điểm. Thứ tự dọc chỉ
    là ứng viên mức thấp vì tư thế ngửa/quay đầu có thể hợp lệ.
    """
    issues = defaultdict(list)
    for clip, rows in sorted(L["frames"].items()):
        previous = {}
        for row in sorted(rows, key=lambda r: int(r["frame"])):
            frame = int(row["frame"])
            box = tuple(float(row[key]) for key in ("face_x1", "face_y1", "face_x2", "face_y2"))
            x1, y1, x2, y2 = box
            width = x2 - x1
            current = {}
            for group, landmarks in sorted(_nhom_diem(L["diem"].get((clip, frame), [])).items()):
                points = _toa_do(landmarks, visible=True)
                outside = sorted(pid for pid, (x, y) in _toa_do(landmarks).items()
                                 if x < x1 or x > x2 or y < y1 or y > y2)
                if outside:
                    issues[(clip, "diem_ngoai_hop", "tb",
                            f"group={group}: Point ID {outside} có tọa độ, không Outside, nằm ngoài hộp mặt")].append(frame)
                invalid_lr = {name for pair in _dao_lr(points) for name in pair}
                for name, ids in SKELETON.items():
                    subset = {pid: points[pid] for pid in ids if pid in points}
                    key = group, name
                    # ID bị đảo hoặc điểm ngoài hộp đã có cờ riêng; không dùng
                    # các skeleton này làm mốc chuyển động ở cả hai đầu đoạn.
                    if name in invalid_lr or set(ids) & set(outside):
                        continue
                    current[key] = frame, subset
                    if key not in previous or width <= 0:
                        continue
                    old_frame, old = previous[key]
                    common = sorted(set(subset) & set(old))
                    if old_frame != frame - 1 or not common:
                        continue
                    before, after = _tam(old, common), _tam(subset, common)
                    if math.dist(before, after) > .1 * width:
                        issues[(clip, "nhay_diem", "tb",
                                f"group={group}: skeleton {name} dịch >10% rộng mặt so với frame trước")].append(frame)
                # Cần đủ cả hai mắt, mũi, môi; không suy diễn từ skeleton bị che.
                centers = [_tam(points, SKELETON[name])
                           for name in ("mattrai", "matphai", "songmui", "moingoai")]
                if all(center is not None for center in centers):
                    left, right, nose, mouth = centers
                    eye_y = (left[1] + right[1]) / 2
                    if not eye_y < nose[1] < mouth[1]:
                        issues[(clip, "thu_tu_doc", "thap",
                                f"group={group}: không thỏa mắt < mũi < môi theo y; tư thế ngửa có thể hợp lệ")].append(frame)
            previous = current
    _xuat(issues, flag, gop_frame)
