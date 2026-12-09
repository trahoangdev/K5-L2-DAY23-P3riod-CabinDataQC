> Cập nhật tích hợp 2026-12-09: dùng [Ô 4](../../report/team/group_report.md) và [QC cuối](QC_FINAL.md) cho trạng thái hiện tại: 52 test, 71 cờ, 58 issue (55 lỗi thật/3 hợp lệ), quyết định Hold. Phần bên dưới là snapshot riêng phần Trà trước khi nhận code DMS/OMS; các số 15 test/34 cờ/29 issue và trạng thái chờ tích hợp không còn là số cuối. Mã TRA-HS được truy vết sang I-001…029 trong bảng đổi mã; Chung đã kiểm chéo phần hồ sơ và tái tạo độc lập bản cd2422d, theo phản hồi do Trà cung cấp.

# Bàn giao phần Trà — Day 23 CabinDataQC

Ngày thực hiện: 2026-12-09 (GMT+7). Nhánh: `feat/tra-hoso`.
Người phụ trách: Hoàng Trọng Trà — 2A202603342. Người kiểm chéo: Hoàng Quốc Chung.

## Phạm vi đã thực hiện

- Giữ thông tin nhóm đã có trong `TEAM.md`, sửa tên Đỗ Tuấn Long theo bảng phân công.
- TODO-1: kiểm phiếu cho `source=real`, mã tồn tại, đúng người, đủ sáu tick,
  tự tick, chưa rút; bỏ checker thiếu phiếu cơ bản khỏi `main()`.
- TODO-2: synthetic trong test, rò rỉ người train/test, đủ 15 ô ma trận;
  đọc mục tiêu từ từng lô (CAB-L01: 5; CAB-B01: 10).
- Danh tính: tên viết hoa có dấu gạch dưới, tên thường có họ phổ biến,
  cặp tọa độ có/không có chữ GPS và biển số. Không cờ chữ `GPS tắt` riêng lẻ.
- Logic hồ sơ nằm trong `src/hoso_qc.py`; các hàm công khai của checker giữ nguyên chữ ký.
- Tạo môi trường `.venv`, cài dependency; chạy baseline, test và ba lệnh xem trên máy hiện tại.
- Xuất report từ đúng code hiện tại và đối chiếu toàn bộ 29 cờ hồ sơ CAB-B01.
- Viết báo cáo cá nhân; chuẩn bị Ô 5 local, chỉ điền dự thảo phần Day 23 có bằng chứng.

## Kết quả kiểm thử

| Phạm vi CAB-L01 | Precision bắt buộc | Recall bắt buộc | Ghi chú |
| --- | ---: | ---: | --- |
| Baseline phát hành | 26,7% | 30,8% (8/26) | 30 cờ; 22 cờ nhầm |
| Toàn script sau phần Trà | 100% | 61,5% (16/26) | 24 cờ; 8 cờ trùng nguyên nhân phiếu; 0 cờ nhầm; 25/40 điểm script thử |
| Chỉ hồ sơ sau phần Trà | 100% | 100% (11/11) | Tính riêng trên các dòng `phan=hoso` của đáp án luyện |

15/15 test đạt, gồm 8 test gốc và 7 test hồ sơ. Bộ danh tính có 5 ca sai
và 5 ca đúng; các test khác kiểm riêng từng tick, sai người, rút phiếu,
synthetic, giới hạn tọa độ và mục tiêu ma trận thay đổi theo lô.

`report_CAB-B01.csv` hiện có 34 cờ: hồ sơ 29 (26 cao, 3 trung bình), DMS 2 cao,
OMS 3 cao. Chưa có đáp án CAB-B01 để tự công bố precision/recall lô chấm.

## Bằng chứng và cách dùng

| Tệp | Nội dung |
| --- | --- |
| `baseline_checker.txt`, `baseline_grader.txt`, `baseline_tests.txt` | Kết quả trước khi sửa, tại nền git `5a1bdee` |
| `report_CAB-L01_baseline.csv`, `report_CAB-L01.csv` | Report luyện trước/sau |
| `checker_CAB-L01.txt`, `grader_CAB-L01.txt`, `checker_CAB-B01.txt` | Log CLI sau khi sửa |
| `tests.txt`, `environment.txt` | Kết quả test và phiên bản môi trường |
| `viewer_*.txt`, `xem_*.png` | Ba lệnh viewer đã xuất PNG thành công; không dùng làm bằng chứng issue CAB-B01 |
| `doi_chieu_hoso.md` | Bảng gốc, số dòng, khóa và dữ kiện đối chiếu cho đủ 29 cờ |
| `ma_tran_CAB-B01.csv` | Đếm lại đủ 15 ô từ manifest + người tham gia, chỉ nguồn real |
| `quy_tac_ai_hoso.md` | Prompt và ca thử để Anh tham khảo khi tổng hợp hồ sơ AI |

`ket-qua/issue_list.csv` chứa 29 dòng hồ sơ `TRA-HS-001`…`TRA-HS-029`, đủ 11 cột.
Đã đối chiếu metadata, có đề xuất xử lý, ghi rõ đang chờ Chung kiểm chéo.
Nhiều clip dùng cùng phiếu nên số dòng issue không phải số nguyên nhân riêng biệt.
Long cần giữ các mã này khi hợp nhất; không thay bằng hai dòng ví dụ trong mẫu.

Ba ô thiếu của CAB-B01: `khau_trang|dem_ir` có 7/10 (thiếu 3),
`khau_trang|nang_gat` có 0/10 (thiếu 10), `khau_trang|ham` có 8/10 (thiếu 2).
Ma trận đếm clip nguồn real theo yêu cầu; không tự loại clip phiếu lỗi khỏi phép đếm.

## Giao diện tích hợp và quy ước nhánh

| Nhánh | Chủ trì | Phạm vi sửa chính |
| --- | --- | --- |
| `feat/tra-hoso` | Trà | TODO-1/2, danh tính, `hoso_qc.py`, tích hợp và report |
| `feat/anh-dms-events` | Anh | TODO-3/4, MAR/kịch bản, prompt AI |
| `feat/long-dms-bai3` | Long | TODO-5, vị trí Bài 3, issue list |
| `feat/chung-oms` | Chung | TODO-6/7, OMS nâng cao, Ô 4 |

Giữ `flag(phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet)` và các hàm
`todo*` trong `src/kiem_cabin.py`. Nếu tách logic, đặt mô-đun trong `src/`
và gọi từ hàm được phân công. Không chỉnh `hoso_qc.py` khi làm DMS/OMS.
Không đưa lại `hoso_thieu_phieu_co_ban` vào danh sách checker của `main()`.
Mỗi bạn mở PR trên nhánh riêng, người kiểm chéo review, Trà tích hợp sau đó.

## Trạng thái task và phần chưa thể nghiệm thu

| Task | Trạng thái thực tế |
| --- | --- |
| T01 | Đạt trên máy hiện tại; chưa xác nhận setup 3 máy còn lại |
| T02 | Thông tin TEAM đầy đủ; chờ Chung kiểm chéo |
| T06 | Chuẩn bị quy ước, tách mô-đun và bốn nhánh local; chưa có PR của ba phần còn lại |
| T07, T08, T14 | Code và ca kiểm chứng đạt; chờ Chung review |
| T13 | Chưa đạt nghiệm thu toàn nhóm 95%/95%; còn TODO-3…7 của các bạn |
| T18 | Đã xuất bản hiện tại để bàn giao; chưa đóng băng script cuối của nhóm |
| T20 | Đã đối chiếu đủ 29 cờ hồ sơ, vượt số mẫu dự kiến; chờ Chung kiểm chéo |
| T26 | Có báo cáo cá nhân và dự thảo Ô 5 của Trà; tự chấm các ngày trước và nộp LMS còn chờ chủ tài khoản |
| T27 | Đã kiểm fork public; kiểm tái tạo report và dữ liệu gốc. Chưa nộp bài cuối khi thiếu các phần của nhóm |

Hiện issue list chưa có ba cờ OMS cao và cờ DMS; điều kiện hồ sơ nộp cuối
vẫn chưa đạt dù đã có hơn 20 dòng hồ sơ. Chung và Long bổ sung/xác nhận theo phân công.
Không tự điền Ô 4 hoặc quyết định Release thay phần Chung.
Riêng hồ sơ đã có căn cứ đề xuất Hold: thiếu/sai phiếu, phiếu đã rút và rò rỉ tập;
quyết định cả lô cần nhóm chốt sau khi hoàn thành các phần còn lại.

## Chạy lại trên PowerShell

```powershell
$env:PYTHONUTF8 = '1'
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe src/kiem_cabin.py luyen/CAB-L01 --out ket-qua/tra/report_CAB-L01.csv
.\.venv\Scripts\python.exe src/cham_report.py ket-qua/tra/report_CAB-L01.csv luyen/dap_an_CAB-L01.csv
.\.venv\Scripts\python.exe src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv
```

Sau mỗi lần tích hợp code, xuất lại report, đối chiếu issue và cập nhật số liệu Ô 4.
Giữ nguyên toàn bộ dữ liệu trong `lo/CAB-B01/` và `luyen/CAB-L01/`.

## Giới hạn của quy tắc danh tính

Tên thường dùng danh sách họ phổ biến và ít nhất ba từ; có thể bỏ lọt tên hai từ,
họ ngoài danh sách, tên viết liền hoặc cờ nhầm cụm từ giống họ tên.
Tọa độ nhận cặp số thập phân từ ba chữ số sau dấu chấm, ngăn bằng phẩy/chấm phẩy,
vĩ độ trong ±90 và kinh độ trong ±180; chưa nhận DMS, geohash, đảo kinh/vĩ độ.
Cặp số đo khác có hình thức tương tự vẫn cần xem ngữ cảnh.
Biển số nhận mẫu hai số tỉnh, một/hai chữ cái, dấu gạch/space và dãy số 4–5 chữ số
hoặc dạng `123.45`; chưa bao phủ mọi loại biển xe.
Script không đọc ảnh để phát hiện danh tính in trong ảnh và không tự sửa dữ liệu.
