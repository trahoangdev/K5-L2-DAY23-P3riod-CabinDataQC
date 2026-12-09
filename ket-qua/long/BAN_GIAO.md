# Bàn giao phần Đỗ Tuấn Long · Day 23

MSSV **2A202604066** · P3riod · K5-L2 · ngày 09/12/2026 (GMT+7).
Nguồn phân công: [Phan_Cong_Chi_Tiet](https://docs.google.com/spreadsheets/d/175pjR4_pfA2YVZNmNlSF5VXEn4z_tfIvVTldtj7v1bA/edit?gid=706319692#gid=706319692).
Nhánh làm việc: `codex/long-dms-bai3`. Bàn giao bằng hai commit: code/kiểm thử và bằng chứng/bản nháp. Chưa push, chưa cập nhật bảng phân công hoặc nộp LMS.

## Trạng thái theo task

| Task | Kết quả | Phần còn lại |
| --- | --- | --- |
| T01 · cả nhóm | Đã tạo `.venv`, cài requirements và OpenCV, baseline 30 cờ, xuất 3 PNG demo, chạy bộ test | Không đại diện cho setup máy của ba thành viên khác |
| T10 · TODO-5 | Hoàn thành cấu trúc Bài 3, gộp frame, kiểm theo group | Dương Quốc Anh kiểm chéo |
| T16 · vị trí Bài 3 | Hoàn thành ngoài hộp, nhảy điểm, thứ tự dọc mức thấp | Dương Quốc Anh kiểm chéo, mở ca tư thế ngửa |
| T21 · xác nhận Bài 3 | Xuất đủ 7 cờ, 7 frame đầy đủ + 7 crop + CSV tọa độ | Người kiểm cần mở ảnh và chốt quyết định; phụ thuộc bản cuối T18 |
| T22 · mẫu ngoài cờ | Chọn 5 ảnh OMS + 2 clip DMS không bị cờ ở bản hiện tại; xuất bằng chứng; phát hiện 1 mâu thuẫn bảng | Chọn lại mẫu sau T18, mở toàn clip/ảnh và ghi số lỗi; chưa có tỷ lệ lỗi lọt |
| T23 · hợp nhất issue | Khởi tạo 7 dòng đúng 11 cột, không có dòng ví dụ; có công cụ soát | Chờ đóng góp T19/T20 và DMS sự kiện/EAR; chưa đủ 20 dòng, chưa phủ OMS cao, chưa xác nhận bằng mắt |
| T26 · cá nhân | Có báo cáo cá nhân và mẫu Ô 5 trong `local/` | Long tự xác nhận nội dung, tự chấm và nộp LMS |

T03/T04/T05/T09/T15/T24 cần Long kiểm chéo: code sự kiện, EAR, MAR/kịch bản vẫn là `pass`, chưa có prompt AI hoặc issue của Dương Quốc Anh. Chưa có sản phẩm để nghiệm thu. Không triển khai thay các TODO của người khác trong nhánh này.

## Code và kết quả kiểm thử

- `src/qc_bai3.py`: quy tắc độc lập; `src/kiem_cabin.py` chỉ thêm import và gọi vào đúng hai hàm Long phụ trách để giảm xung đột khi merge.
- Point ID trùng được kiểm trong từng group; thiếu toàn bộ skeleton khác với các dòng vẫn tồn tại nhưng Outside. Điểm vừa Occluded vừa Outside luôn có cờ.
- Tâm mắt/lông mày trái phải nằm bên trái ảnh. Hai cặp đảo cùng đoạn chỉ tạo một cờ.
- Điểm có tọa độ, `outside=0`, kể cả Occluded, vẫn được kiểm so hộp mặt. Outside hoặc tọa độ trống không được dùng để kết luận vị trí.
- Nhảy điểm: khoảng dịch tâm các Point ID Visible chung của cùng skeleton/group giữa hai frame kề nhau lớn hơn 10% chiều rộng mặt ở frame sau. Không nối qua đoạn thiếu frame/group. Không dùng skeleton đang đảo trái/phải hoặc ngoài hộp làm mốc chuyển động.
- Thứ tự dọc chỉ là ứng viên mức thấp, không tự sửa nhãn; còn hạn chế khi mặt quay/ngửa, điểm bị che, hộp mặt sai hoặc chuyển động nhanh hợp lệ.
- 28 test pass: 8 test gốc + 14 test Bài 3 + 6 test soát issue. Kiểm các biên 10%/lớn hơn 10%, hộp mặt, nhiều group, Outside khẩu trang, Occ+Out, thay đổi độ che, gián đoạn frame và khớp đáp án luyện.

| Phạm vi | Cờ | Precision bắt buộc | Recall bắt buộc | Vị trí Bài 3 |
| --- | ---: | ---: | ---: | --- |
| Baseline CAB-L01 | 30 | 26,7% | 30,8% (8/26) | Chưa có |
| Toàn script hiện tại CAB-L01 | 35 | 33,3% | 42,3% (11/26) | 2 lỗi trúng / 0 cờ nhầm |
| Chỉ phần Long CAB-L01 | 5 | 100% (3/3) | 100% (3/3) | 100% precision và recall (2/2) |

Số liệu chỉ phần Long giới hạn ở CAB-L01-002/004/007/008/011, không phải mức đạt cả nhóm. Không cờ nhầm CAB-L01-005 (kính) và CAB-L01-012 (khẩu trang). Toàn script chưa đạt ngưỡng nhóm vì TODO-1/2/3/4/6/7 và các nhóm nâng cao khác chưa được làm; checker phiếu cơ bản vẫn cờ nhầm synthetic, checker danh tính cơ bản vẫn cờ bẫy “GPS tắt”. Xem ba log `cham_*_CAB-L01.txt` để đối chiếu số liệu chưa làm tròn.

## Cờ Bài 3 trên CAB-B01

`report_Long_CAB-B01.csv` có 7 cờ: 4 cao, 2 trung bình, 1 thấp. Toàn bản script hiện tại có 71 cờ; đây là snapshot trước tích hợp, chưa phải report cuối T18.

| Mã | Clip / đoạn | Quy tắc | Frame ảnh đại diện | Đối chiếu dữ liệu |
| --- | --- | --- | ---: | --- |
| LONG-001 | cab_1002 / 30–60 | dao_trai_phai | 45 | Cả mắt và lông mày đảo thứ tự x theo ảnh |
| LONG-002 | cab_1005 / 200–209 | trung_point_id | 204 | ID 20 có hai dòng trong F1, thiếu ID 21 |
| LONG-003 | cab_1006 / 220–230 | occ_va_out | 225 | ID 27 có occluded=1 và outside=1 |
| LONG-004 | cab_1006 / 20–80 | thieu_skeleton | 50 | Không có dòng longmayphai trong F1 |
| LONG-005 | cab_1001 / 180–181 | nhay_diem | 180 | moingoai dịch vượt ngưỡng rồi trở lại; mở cả 179/180/181 trước khi chọn frame cần sửa |
| LONG-006 | cab_1006 / 122–188 | thu_tu_doc | 155 | Cả 67 frame có head=up: có thể là tư thế ngửa hợp lệ; chưa kết luận lỗi |
| LONG-007 | cab_1007 / 90 | diem_ngoai_hop | 90 | ID 11=(851.9,447.5) vượt hộp mặt; kiểm xem sai điểm hay sai hộp |

Tọa độ đại diện ở `toa_do_doi_chieu.csv`; ảnh/crop ở `../issue/LONG-*_frame.png` và `LONG-*_crop.png`. Các dòng `cho_kiem_tay` không được tính là đã xác nhận. Không tự đổi cờ thành lỗi thật. Ảnh được xuất bằng `xem.py`, chưa có người xác nhận bằng mắt trong phiên này.

Theo yêu cầu không đưa ảnh mặt/video vào AI ở bảng phân công và `mau/prompt_ai.md`, chỉ schema, code và tọa độ được phân tích; ảnh/video chỉ được giải mã và xuất local cho người kiểm. Chưa có bằng chứng để ghi “đã mở ảnh/video” vào Ô 4.

## Mẫu ngoài cờ và việc bàn giao

- Danh sách mẫu dựa trên **toàn bộ report hiện tại**, không chỉ riêng cờ Bài 3: OMS 1/13/22/31/40; DMS cab_1003/cab_1008. Chọn đều trên danh sách không cờ được sắp tăng dần, không dùng đáp án CAB-B01. Đây là mẫu có hệ thống, không đại diện ngẫu nhiên cho toàn lô.
- `mau_ngoai_co.csv` giữ trống số lỗi để người kiểm điền. Có ảnh OMS đã vẽ nhãn, bốn frame mỗi clip và đồ thị EAR/MAR. Bốn frame chỉ để định hướng, cần xem toàn clip khi xác nhận sự kiện. Bổ sung ảnh `cab_1003` frame 250 để mở đoạn bị thiếu sự kiện.
- Đối chiếu `frames.csv` và `events.csv` phát hiện `cab_1003` frame 230–277: **48 frame eye=closed, không có sự kiện eyes_closed phủ đoạn này**; sự kiện cùng loại duy nhất là 60–104. Đây là lỗi bỏ lọt của script hiện tại do TODO-3 còn trống; đã ghi riêng `phat_hien_ngoai_co.csv`, không giả vờ là cờ script và không trộn vào issue list.
- Bàn giao phát hiện này cho Dương Quốc Anh (TODO-3), kết quả lấy mẫu cho Hoàng Quốc Chung (Ô 4). Chưa tính tỷ lệ lỗi lọt hoặc precision kiểm tay vì chưa xem đủ ảnh/clip và chưa có bản cuối T18.
- Sau T18, đối chiếu lại toàn bộ mẫu và cờ. Chờ Chung gửi đủ OMS cao và Trà gửi hồ sơ, thêm cờ DMS sự kiện/EAR từ Anh; giữ mã issue duy nhất, chốt `loi_that`/`hop_le`, chạy công cụ soát. Không thêm dòng lặp để đủ 20.

## Tái tạo và soát

Chạy từ gốc repo bằng PowerShell:

```powershell
.\.venv\Scripts\python.exe -X utf8 -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -X utf8 src/ban_giao_long.py
.\.venv\Scripts\python.exe -X utf8 src/soat_issue.py --report ket-qua/long/report_hien_tai_CAB-B01.csv
```

Lệnh bàn giao tái tạo hai report hiện tại, report baseline/lọc riêng Long, log chấm, ảnh và CSV tọa độ. Không ghi đè issue list hoặc bảng kết quả lấy mẫu đã có. `snapshot.sha256` ghi hash code và report của lần xuất. Nếu đổi code hoặc tích hợp, chạy lại và kiểm tay lại các dòng liên quan.

Lệnh soát hiện phải trả mã 1: còn 7 dòng chờ kiểm, thiếu 20 dòng đã xác nhận và chưa có 3 cờ OMS cao trong snapshot. Khi có report cuối, dùng mặc định `--report ket-qua/report_CAB-B01.csv`. Công cụ chỉ kiểm cấu trúc/đường dẫn/độ phủ, không thay người xem ảnh.

Chưa sửa dữ liệu trong `lo/` hoặc `luyen/`; chưa điền thay Ô 4, chưa nộp LMS và chưa cập nhật Google Sheets.
