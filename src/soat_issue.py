"""Soát issue list trước/sau khi Long hợp nhất đóng góp của nhóm.

Không tự điền quyết định kiểm tay. Thất bại nếu còn chờ kiểm, thiếu 20 dòng,
thiếu cờ OMS cao hoặc bằng chứng ảnh trỏ tới tệp không tồn tại.
"""
import argparse
import csv
import re
from pathlib import Path

from cham_report import ANN, KHOANG, khoang, ma_nhan

COT_ISSUE = ["ma_issue", "phan", "doi_tuong", "vi_tri", "anh_cat_hoac_toa_do",
             "bai_phien_ban_dieu_khoan", "quyet_dinh", "viec_can_lam", "nguoi_xu_ly",
             "quy_tac_script", "ghi_chu"]


def doc_issue(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != COT_ISSUE:
            raise ValueError("Issue list phải có đúng 11 cột theo thứ tự mau/issue_list.csv")
        rows = list(reader)
    if any(None in row or any(value is None for value in row.values()) for row in rows):
        raise ValueError("Có dòng issue sai số cột")
    return [{key: value.strip() for key, value in row.items()} for row in rows]


def _khop(issue, flag):
    if (issue["phan"], issue["doi_tuong"], issue["quy_tac_script"]) != (
            flag["phan"], flag["doi_tuong"], flag["quy_tac"]):
        return False
    position, target = issue["vi_tri"], flag["vi_tri"]
    if issue["phan"] == "oms":
        return bool(ANN.fullmatch(position) and ANN.fullmatch(target)
                    and ma_nhan(position) == ma_nhan(target))
    if issue["phan"] == "dms" and position and target:
        if not KHOANG.fullmatch(position) or not KHOANG.fullmatch(target):
            return False
        start, end = khoang(position)
        first, last = khoang(target)
        return first <= start <= end <= last
    return position == target


def _khoa_co(flag):
    position = flag["vi_tri"]
    if flag["phan"] == "oms" and ANN.fullmatch(position):
        position = tuple(sorted(ma_nhan(position)))
    elif flag["phan"] == "dms" and KHOANG.fullmatch(position):
        position = khoang(position)
    return flag["phan"], flag["doi_tuong"], flag["quy_tac"], position


def soat(issues, report, root, toi_thieu=20):
    errors, ids, seen, reviewed = [], set(), set(), []
    root = Path(root).resolve()
    for index, issue in enumerate(issues, 2):
        label = f"dòng {index} ({issue['ma_issue']})"
        # Cờ DMS cấp clip được để trống vị trí. _khop vẫn bắt buộc nó
        # khớp cờ cấp clip trong report, không ghép với cờ có đoạn frame.
        missing = [key for key in COT_ISSUE[:-1] if not issue[key]
                   and not (key == "vi_tri" and issue["phan"] == "dms")]
        if missing:
            errors.append(f"{label}: trống {', '.join(missing)}")
        if issue["ma_issue"] in ids:
            errors.append(f"{label}: trùng mã issue")
        ids.add(issue["ma_issue"])
        matches = [flag for flag in report if _khop(issue, flag)]
        keys = {_khoa_co(flag) for flag in matches}
        if keys & seen:
            errors.append(f"{label}: trùng cờ đã có trong issue list")
        seen.update(keys)
        if issue["quyet_dinh"] not in {"loi_that", "hop_le"}:
            errors.append(f"{label}: chưa có quyết định loi_that/hop_le")
        else:
            reviewed.append(issue)
        if not matches:
            errors.append(f"{label}: không khớp cờ trong report")
        if "ví dụ" in issue["ghi_chu"].lower():
            errors.append(f"{label}: còn dòng ví dụ")
        evidence = issue["anh_cat_hoac_toa_do"]
        if re.search(r"\.(png|jpe?g)$", evidence, re.I):
            path = (root / evidence).resolve()
            if not path.is_relative_to(root) or not path.is_file():
                errors.append(f"{label}: ảnh không tồn tại trong repo: {evidence}")
    if len(reviewed) < toi_thieu:
        errors.append(f"Mới có {len(reviewed)}/{toi_thieu} dòng đã xác nhận")
    high = [flag for flag in report if flag["phan"] == "oms" and flag["muc"] == "cao"]
    for flag in high:
        if not any(_khop(issue, flag) for issue in reviewed):
            errors.append(f"Thiếu OMS cao đã xác nhận: {flag['doi_tuong']} {flag['vi_tri']} {flag['quy_tac']}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--issues", default="ket-qua/issue_list.csv")
    parser.add_argument("--report", default="ket-qua/report_CAB-B01.csv")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    args = parser.parse_args()
    try:
        issues = doc_issue(args.issues)
        with Path(args.report).open(encoding="utf-8-sig", newline="") as stream:
            report = list(csv.DictReader(stream))
        errors = soat(issues, report, args.root)
    except (OSError, ValueError, csv.Error, KeyError) as error:
        parser.exit(2, f"Không soát được: {error}\n")
    for error in errors:
        print(error)
    if errors:
        parser.exit(1, "Issue list CHƯA đủ điều kiện nộp.\n")
    print(f"Đạt: {len(issues)} dòng, đủ OMS cao, không thiếu đường dẫn ảnh.")


if __name__ == "__main__":
    main()
