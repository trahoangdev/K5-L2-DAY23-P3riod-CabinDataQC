"""Tái tạo report riêng và bằng chứng Bài 3 của Long từ dữ liệu gốc.

Chạy từ gốc repo: python src/ban_giao_long.py
Ảnh chỉ xuất ra đĩa để người kiểm mở; không gửi ảnh/video cho AI.
Không ghi đè issue_list.csv hoặc bảng kết quả kiểm tay đã có.
"""
import csv
import hashlib
import io
import os
import subprocess
import sys
from contextlib import redirect_stdout
from pathlib import Path

import cham_report as grade
import kiem_cabin as qc
import xem

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "ket-qua/long"
IMAGES = ROOT / "ket-qua/issue"
COLUMNS = ["phan", "doi_tuong", "vi_tri", "quy_tac", "muc", "bai", "chi_tiet"]


def csv_write(path, columns, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def run(lot, functions):
    qc.FLAGS.clear()
    for function in functions:
        function(lot)
    return list(qc.FLAGS)


def main():
    from soat_issue import COT_ISSUE

    OUT.mkdir(parents=True, exist_ok=True)
    IMAGES.mkdir(parents=True, exist_ok=True)
    for name, directory in (("CAB-L01", "luyen"), ("CAB-B01", "lo")):
        subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "src/kiem_cabin.py"),
                        str(ROOT / directory / name), "--out",
                        str(OUT / f"report_hien_tai_{name}.csv")], cwd=ROOT, check=True)
    own = (qc.todo5_bai3_cau_truc, qc.tuychon_bai3_vi_tri)
    training = qc.nap_lo(str(ROOT / "luyen/CAB-L01"))
    # Hàm hồ sơ cơ bản đã được nhánh Trà thay đổi. Baseline phải là
    # snapshot phát hành đã lưu, không chạy lại các hàm hiện tại và gọi là baseline.
    baseline = grade.doc_bang(OUT / "report_baseline_CAB-L01.csv", grade.COT_DOI_CHIEU)
    long_training = run(training, own)
    csv_write(OUT / "report_Long_CAB-L01.csv", COLUMNS, long_training)
    truth = grade.doc_bang(ROOT / "luyen/dap_an_CAB-L01.csv", grade.COT_DAP_AN)
    for name, flags in (("baseline", baseline), ("hien_tai", grade.doc_bang(
            OUT / "report_hien_tai_CAB-L01.csv", grade.COT_REPORT))):
        log = io.StringIO()
        with redirect_stdout(log):
            grade.in_ket_qua(flags, truth)
        (OUT / f"cham_{name}_CAB-L01.txt").write_text(log.getvalue(), encoding="utf-8")
    expected = {"CAB-L01-002", "CAB-L01-004", "CAB-L01-007", "CAB-L01-008", "CAB-L01-011"}
    log = io.StringIO()
    with redirect_stdout(log):
        print("CHỈ phạm vi Long: 3 lỗi bắt buộc + 2 lỗi vị trí; không phải điểm cả nhóm.")
        result = grade.cham(long_training, [row for row in truth if row["ma"] in expected
                                           or row["ma"] in {"CAB-L01-005", "CAB-L01-012"}])
        _, _, caught, totals, hits, false_positives, _, _, duplicates = result
        print(f"Cờ: {len(long_training)}; trúng riêng biệt: {len(caught)}; trùng: {duplicates}; "
              f"cờ nhầm: {sum(false_positives.values())}")
        for scope in (grade.BAT_BUOC, grade.DIEM_CONG):
            precision = grade.ti_le(hits[scope], hits[scope] + false_positives[scope])
            recall = grade.ti_le(hits[scope], totals[scope])
            print(f"{scope}: precision {precision:.1%}, recall {recall:.1%} ({hits[scope]}/{totals[scope]})")
        print("Đáp án phạm vi Long:", ", ".join(sorted(expected)))
    (OUT / "cham_Long_CAB-L01.txt").write_text(log.getvalue(), encoding="utf-8")

    lot = qc.nap_lo(str(ROOT / "lo/CAB-B01"))
    own_flags = run(lot, own)
    csv_write(OUT / "report_Long_CAB-B01.csv", COLUMNS, own_flags)
    issues, proof = [], []
    previous_cwd = Path.cwd()
    try:
        os.chdir(IMAGES)
        for index, flag in enumerate(own_flags, 1):
            code = f"LONG-{index:03}"
            clip, position = flag["doi_tuong"], flag["vi_tri"]
            start, end = grade.khoang(position)
            frame = start if flag["quy_tac"] == "nhay_diem" else (start + end) // 2
            xem.xem_dms(str(ROOT / "lo/CAB-B01"), clip, frame)
            rendered = IMAGES / f"xem_{clip}_f{frame}.png"
            full = IMAGES / f"{code}_frame.png"
            rendered.replace(full)
            row = next(row for row in lot["frames"][clip] if int(row["frame"]) == frame)
            from PIL import Image
            with Image.open(full) as image:
                x1, y1, x2, y2 = (float(row[key]) for key in
                                  ("face_x1", "face_y1", "face_x2", "face_y2"))
                coords = [(float(p["x"]), float(p["y"]))
                          for p in lot["diem"][(clip, frame)] if p["x"] and p["y"]]
                box = (max(0, int(min([x1] + [x for x, y in coords])) - 30),
                       max(0, int(min([y1] + [y for x, y in coords])) - 30),
                       min(image.width, int(max([x2] + [x for x, y in coords])) + 60),
                       min(image.height, int(max([y2] + [y for x, y in coords])) + 30))
                image.crop(box).save(IMAGES / f"{code}_crop.png")
            sample_frames = sorted({start, frame, end} | (
                {max(0, start - 1), end + 1} if flag["quy_tac"] == "nhay_diem" else set()))
            for sample_frame in sample_frames:
                for point in lot["diem"].get((clip, sample_frame), []):
                    proof.append({"ma_issue": code, "vi_tri_report": position, **point})
            issues.append(dict(zip(COT_ISSUE, [
                code, "dms", clip, position, f"ket-qua/issue/{code}_crop.png",
                "Bài 3 · Day21-DMS · " + flag["quy_tac"], "cho_kiem_tay",
                "Mở ảnh đầy đủ và crop, đối chiếu CSV; chốt lỗi điểm/hộp hay tư thế hợp lệ",
                "Đỗ Tuấn Long (kiểm chéo: Dương Quốc Anh)", flag["quy_tac"],
                f"Đã đối chiếu tọa độ; CHƯA xác nhận bằng mắt. Frame đại diện={frame}. " + flag["chi_tiet"]])))
        # Chọn đều trên danh sách mục chưa bị bất kỳ cờ nào ở report hiện tại.
        report = grade.doc_bang(OUT / "report_hien_tai_CAB-B01.csv", grade.COT_REPORT)
        unflagged_oms = sorted(set(lot["anh"]) - {int(r["doi_tuong"]) for r in report if r["phan"] == "oms"})
        unflagged_dms = sorted(set(lot["frames"]) - {r["doi_tuong"] for r in report if r["phan"] == "dms"})
        samples = []
        for index in sorted({round(i * (len(unflagged_oms) - 1) / 4) for i in range(5)}) if unflagged_oms else []:
            image_id = unflagged_oms[index]
            xem.xem_oms(str(ROOT / "lo/CAB-B01"), image_id)
            samples.append(dict(phan="oms", doi_tuong=str(image_id), vi_tri="toàn ảnh",
                                bang_chung=f"ket-qua/issue/xem_oms_{image_id}.png"))
        for clip in unflagged_dms[::max(1, len(unflagged_dms) - 1)][:2]:
            for frame in (0, 90, 180, 270):
                xem.xem_dms(str(ROOT / "lo/CAB-B01"), clip, frame)
            xem.xem_ear(str(ROOT / "lo/CAB-B01"), clip)
            samples.append(dict(phan="dms", doi_tuong=clip, vi_tri="toàn clip 0-359",
                                bang_chung=f"ket-qua/issue/xem_{clip}_ear.png"))
        for sample in samples:
            sample.update(trang_thai="cho_kiem_tay", so_loi_phat_hien="",
                          ghi_chu="Mẫu chưa bị cờ ở report hiện tại; chọn lại sau T18; chưa ước lượng lỗi lọt")
        sample_file = OUT / "mau_ngoai_co.csv"
        if not sample_file.exists():
            csv_write(sample_file, list(samples[0]), samples) if samples else None
    finally:
        os.chdir(previous_cwd)
    candidate = OUT / "issue_bai3_cho_kiem.csv"
    # Bảng này có thể đã được kiểm và chốt sau lần xuất đầu tiên.
    # Không đưa các quyết định đã xác nhận trở lại cho_kiem_tay khi tái tạo ảnh.
    if not candidate.exists():
        csv_write(candidate, COT_ISSUE, issues)
    aggregate = ROOT / "ket-qua/issue_list.csv"
    if not aggregate.exists():
        csv_write(aggregate, COT_ISSUE, issues)
    csv_write(OUT / "toa_do_doi_chieu.csv", list(proof[0]), proof)
    sources = [ROOT / "src/kiem_cabin.py", ROOT / "src/qc_bai3.py", OUT / "report_hien_tai_CAB-B01.csv"]
    (OUT / "snapshot.sha256").write_text("".join(
        f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(ROOT).as_posix()}\n"
        for path in sources), encoding="utf-8")
    demo = OUT / "demo"
    demo.mkdir(exist_ok=True)
    try:
        os.chdir(demo)
        xem.xem_ear(str(ROOT / "luyen/CAB-L01"), "cab_9002")
        xem.xem_dms(str(ROOT / "luyen/CAB-L01"), "cab_9002", 85)
        xem.xem_oms(str(ROOT / "luyen/CAB-L01"), 9)
    finally:
        os.chdir(previous_cwd)
    print(f"Bàn giao {len(own_flags)} cờ Bài 3; chưa thay thế quyết định kiểm tay.")


if __name__ == "__main__":
    main()
