"""Gộp CSV đã xác nhận, cấp mã I-xxx và giữ bảng truy vết mã gốc.

Chỉ đổi ma_issue; không tự sửa kết luận, bằng chứng hoặc dữ liệu đầu vào.
Toàn bộ dữ liệu phải qua soat_issue trước khi ghi kết quả.
"""
import argparse
import csv
from pathlib import Path

from soat_issue import COT_ISSUE, _khop, _khoa_co, doc_issue, soat

COT_MAP = ["nguon", "ma_goc", "ma_issue", "phan", "doi_tuong", "vi_tri",
           "quy_tac_script", "quyet_dinh"]


def hop_nhat(sources, report, root, previous_map=(), toi_thieu=20):
    old = {(row["nguon"], row["ma_goc"]): row["ma_issue"] for row in previous_map}
    next_id = max((int(value.removeprefix("I-")) for value in old.values()), default=0) + 1
    merged, mapping, seen_sources, seen_flags = [], [], set(), set()
    for name, path in sources:
        for row in doc_issue(path):
            identity = name, row["ma_issue"]
            if identity in seen_sources:
                raise ValueError(f"Trùng mã gốc trong nguồn: {identity}")
            seen_sources.add(identity)
            matches = {_khoa_co(flag) for flag in report if _khop(row, flag)}
            if not matches:
                raise ValueError(f"{identity}: không khớp report hiện tại")
            if matches & seen_flags:
                raise ValueError(f"{identity}: trùng cờ đã nhập từ nguồn khác")
            seen_flags.update(matches)
            code = old.get(identity)
            if code is None:
                code = f"I-{next_id:03}"
                next_id += 1
            merged.append({**row, "ma_issue": code})
            mapping.append(dict(nguon=name, ma_goc=row["ma_issue"], ma_issue=code,
                                **{key: row[key] for key in COT_MAP[3:]}))
    errors = soat(merged, report, root, toi_thieu=toi_thieu)
    if errors:
        raise ValueError("\n".join(errors))
    return merged, mapping


def ghi_csv(path, columns, rows):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", action="append", required=True, help="tên_nguồn=đường/dẫn.csv")
    parser.add_argument("--report", default="ket-qua/report_CAB-B01.csv")
    parser.add_argument("--out", default="ket-qua/issue_list.csv")
    parser.add_argument("--mapping", default="ket-qua/long/t23/doi_ma_issue.csv")
    args = parser.parse_args()
    try:
        sources = [item.split("=", 1) for item in args.source]
        if any(len(item) != 2 or not all(item) for item in sources):
            raise ValueError("--source cần dạng tên_nguồn=đường/dẫn.csv")
        destinations = {Path(args.out).resolve(), Path(args.mapping).resolve()}
        if len(destinations) != 2 or destinations & {Path(path).resolve() for _, path in sources}:
            raise ValueError("Tệp kết quả, bảng đổi mã và nguồn phải khác nhau")
        with Path(args.report).open(encoding="utf-8-sig", newline="") as stream:
            report = list(csv.DictReader(stream))
        previous_map = []
        if Path(args.mapping).exists():
            with Path(args.mapping).open(encoding="utf-8-sig", newline="") as stream:
                previous_map = list(csv.DictReader(stream))
        rows, mapping = hop_nhat(sources, report, Path(__file__).resolve().parents[1], previous_map)
        ghi_csv(args.out, COT_ISSUE, rows)
        ghi_csv(args.mapping, COT_MAP, mapping)
    except (OSError, csv.Error, KeyError, ValueError) as error:
        parser.exit(1, f"Chưa ghi kết quả: {error}\n")
    print(f"Đã gộp {len(rows)} dòng đã có quyết định; đủ OMS cao, có bảng truy vết mã gốc.")


if __name__ == "__main__":
    main()
