# Bàn giao phần Đỗ Tuấn Long · Day 23

MSSV 2A202604066 · P3riod · K5-L2. Cập nhật tổng hợp bởi Trà/Codex ngày 2026-12-09 (GMT+7), trên nền tích hợp ae5c10b, nhận thêm nhánh Long ed631ef và các xác nhận trên nhánh Trà e954719. Không thay xác nhận cá nhân Long/Anh/Chung.

## Trạng thái hiện tại

- 57/57 test đạt (52 ca cũ + 5 ca kiểm chéo mới của Long). CAB-L01: bắt buộc precision/recall 100%/100% (26/26), 40/40 điểm thử; phần cộng precision 50%, recall 100% (5/5).
- CAB-B01: 71 cờ (hồ sơ 29, DMS 22, OMS 20), mức cao tương ứng 26/15/10.
- Issue list: **58 dòng, 55 loi_that + 3 hop_le**, đủ 10/10 OMS cao, có ảnh/tọa độ và mã nguồn. Trạng thái 51 dòng trong log cũ của `t23/` là snapshot trước kiểm bổ sung.
- Bảy cờ Bài 3 được AI đối chiếu ban đầu; sau đó Quốc Anh tự mở đủ bảy crop và đối chiếu CSV, kiểm chéo đạt 6 lỗi thật/1 hợp lệ theo phản hồi do Trà cung cấp. I-056 chỉ sửa frame 180, I-057 ngửa đầu hợp lệ. Quốc Anh cũng xác nhận logic T10/T16 đạt. Bản chuẩn ở `issue_bai3_da_kiem.csv`; tên cũ `issue_bai3_cho_kiem.csv` giữ tương thích và chứa cùng quyết định. Phản hồi Anh được giữ riêng với kết quả review code/prompt của Long ở mục tiếp theo.
- Ô 4 đã được tổng hợp, quyết định **Hold**; xem [báo cáo nhóm](../../report/team/group_report.md) và [QC cuối](../tra/QC_FINAL.md).

## Review DMS của Anh do Long bàn giao

Đã nhận `ddf5b2e` và `ed631ef` trên nhánh Long: review sự kiện/EAR/MAR, bộ EAR 5 sai/5 đúng và bổ sung năm test biên. Long sửa mô tả cờ EAR gộp hai mắt để giữ riêng khoảng frame, EAR trung bình, baseline và ngưỡng từng mắt; không đổi điều kiện phát hiện. CAB-B01 vẫn 71 cờ, chỉ `chi_tiet` của hai cờ EAR thay đổi; CAB-L01 chỉ đổi một mô tả EAR. Trà đã chạy lại 57 test, checker hai lô và validator trên bản tích hợp.

`review/REVIEW.md`, `review/audit.json` và log `review/` là snapshot nhánh Long **trước** khi nhận xác nhận Chung/Anh trên nhánh Trà, vì vậy còn số 51 issue/chờ kiểm. Bản hiện tại dùng 58 issue đã xác nhận, đủ các ảnh và ghi chú kiểm chéo; không đưa chúng trở lại trạng thái chờ kiểm. Kết quả và log cuối dùng `../tra/final/`.

## Truy vết và lưu ý sửa

| Nguồn | Mã chung | Dòng |
| --- | --- | ---: |
| Hồ sơ Trà | I-001…029 | 29 |
| DMS Anh | I-030…035 | 6 |
| OMS Chung | I-036…051 | 16 |
| Long Bài 3 — kiểm bổ sung có AI | I-052…058 | 7 |

`t23/doi_ma_issue.csv` giữ mã gốc. I-056 nhảy điểm cần sửa frame **180**, frame 181 trở lại bình thường. I-057 ngửa đầu hợp lệ, giữ nguyên. Chi tiết từng ca ở `../tra/xac_nhan_bai3.json`. I-036…045 bao phủ OMS cao; I-050/I-051 là đối chứng hợp lệ do Chung bàn giao. Bản OMS nhận gốc vẫn ở `../chung/issue_oms_chung_original.csv`, không sửa file nhận gốc.

## T22 và giới hạn

Quốc Anh đã tự mở lại cả năm ảnh OMS và hai contact sheet DMS dưới đây, xác nhận khớp và không thấy lỗi bổ sung trong phạm vi mẫu, đồng ý giữ giới hạn T22 và Hold (theo phản hồi do Trà cung cấp). Sau đó Trà xác nhận Coach đã chấp thuận cách thay thế bằng hai đoạn DMS này; ghi nhận T22 theo cách thay thế đã chấp thuận, không gọi chúng là hai clip ngoài cờ.

Năm ảnh OMS 1/7/16/29/40 đã được AI kiểm trực quan sơ đồ và CSV, chưa thấy lỗi bổ sung trong phạm vi kiểm. Kết quả và bằng chứng ở `t23/mau_ngoai_co_CAB-B01.csv`; không suy ra tỷ lệ lỗi lọt toàn lô bằng 0%.

Cả 8 clip DMS đều có cờ. Hai đoạn cab_1001:0–59 và cab_1002:270–329 đã được đối chiếu đủ 120 frame bằng contact sheet với nhãn eye/mouth/sự kiện; chưa thấy lỗi bổ sung trong phạm vi đó. Đây không phải hai clip không cờ và **không đạt điều kiện gốc về clip hoàn toàn ngoài cờ, nhưng Coach đã chấp thuận cách thay thế theo xác nhận Trà**. Xem `../tra/mau_doan_dms_da_kiem.csv`, `../tra/kiem_ngoai_co_dms_toa_do.csv` và ghi chú giới hạn trong Ô 4. Mẫu cũ `mau_ngoai_co.csv` chỉ là lịch sử.

## Tái tạo

Sau khi cài dependency theo README, dùng Python của môi trường dự án. Lệnh gộp phải có **cả bốn nguồn**, nếu chỉ dùng ba nguồn cũ sẽ bỏ mất bảy kết luận mới:

```powershell
python -X utf8 -m unittest discover -s tests -v
python -X utf8 src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv
python -X utf8 src/gop_issue.py --source tra=ket-qua/tra/issue_hoso_tra.csv --source anh=ket-qua/anh/issue_dms_anh.csv --source chung=ket-qua/chung/issue_oms_chung.csv --source long_bai3=ket-qua/long/issue_bai3_da_kiem.csv
python -X utf8 src/soat_issue.py
```

Script gộp chỉ đổi mã, không sửa kết luận. `ban_giao_long.py` tái tạo ảnh/report nhưng không ghi đè bảng đã có quyết định về chờ kiểm. Validator chấp nhận vị trí trống riêng với DMS cấp clip và vẫn buộc khớp report cấp clip; OMS/hồ sơ phải có vị trí. Log cuối ở `../tra/final/`; log `t23/` giữ lịch sử tích hợp trước kiểm bổ sung.

Giữ nguyên dữ liệu `lo/`, `luyen/`. T13 đạt chỉ số kỹ thuật lô luyện; T10/T16/T21 và bảng 58 issue T23 đã được Quốc Anh kiểm chéo theo phản hồi; mẫu T22 đã kiểm chéo và cách thay thế hai đoạn đã được Coach chấp thuận theo xác nhận Trà, vẫn giữ giới hạn phạm vi mẫu. Đã nhận phần Long review DMS sự kiện/EAR/MAR và prompt AI của Anh, kèm bản sửa/test và log trên ed631ef. T18/T25/T27 cần nhóm chốt hồ sơ cuối; Ô 5 và LMS do từng chủ tài khoản tự xác nhận/nộp. Chưa tự gửi tin hoặc cập nhật Google Sheets.
