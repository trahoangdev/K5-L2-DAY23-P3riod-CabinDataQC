# Báo cáo cá nhân · Day 23

- MSSV: 2A202604066
- Họ và tên: Đỗ Tuấn Long
- Tên nhóm: P3riod · K5-L2
- Ngày lập bản nháp: 09/12/2026

## Phần việc và bằng chứng

Phần code được triển khai theo T10/T16: TODO-5 (cấu trúc Facial Landmark 50) và nhóm vị trí Bài 3. Quy tắc nằm ở `src/qc_bai3.py`, tích hợp qua hai hàm trong `src/kiem_cabin.py`; giữ các TODO của thành viên khác để nhóm tiếp tục tích hợp.

Kiểm tra Point ID trùng theo group, thiếu toàn bộ skeleton, Occluded+Outside, trái/phải theo ảnh, điểm ngoài hộp, nhảy tâm skeleton lớn hơn 10% rộng mặt và thứ tự dọc mức thấp. Bỏ Outside/tọa độ trống khi tính vị trí; không nối chuyển động qua frame/group bị gián đoạn; tránh báo thêm nhảy điểm khi skeleton đang đảo trái/phải hoặc có điểm ngoài hộp.

Bộ test hiện có 28 ca pass. Riêng phần Long trên CAB-L01 có 5 cờ khớp 5 lỗi trong phạm vi phân công (3 cấu trúc, 2 vị trí), không cờ nhầm ca kính/khẩu trang. Toàn script hiện vẫn chỉ đạt precision bắt buộc 33,3%, recall 42,3%; đây chưa phải kết quả nghiệm thu cả nhóm. Bằng chứng: `ket-qua/long/cham_Long_CAB-L01.txt`, `cham_hien_tai_CAB-L01.txt` và `tests/test_bai3.py`.

Đã tạo report riêng CAB-B01 với 7 cờ, ảnh/crop và tọa độ, khởi tạo `ket-qua/issue_list.csv` đúng 11 cột. Các dòng đang `cho_kiem_tay`, chưa tính vào số cờ đã xác nhận. Có `src/soat_issue.py` để soát đủ 20 dòng, toàn bộ OMS cao, quyết định, vị trí và đường dẫn ảnh sau khi nhận đóng góp của nhóm.

T22 đã có mẫu không bị cờ ở snapshot hiện tại: 5 ảnh OMS và 2 clip DMS. Đối chiếu bảng phát hiện cab_1003:230–277 có 48 frame mắt nhắm nhưng thiếu sự kiện eyes_closed. Đã ghi riêng để bàn giao TODO-3; chưa tính tỷ lệ lỗi lọt từ dữ liệu này.

## Điều rút ra

Một cờ có thể đúng về hình học nhưng cần sửa ở chỗ khác: điểm ngoài hộp mặt chưa cho biết sai điểm hay sai hộp. LONG-006 (cab_1006:122–188) vi phạm thứ tự dọc trong khi head=up ở cả đoạn, nên cần người mở ảnh xác nhận tư thế ngửa trước khi quyết định sửa.

Outside hợp lệ do khẩu trang khác với thiếu dòng của cả skeleton. Cũng cần phân biệt chuyển động tâm do đổi tập điểm Visible với dịch thật: chỉ so các Point ID Visible chung của hai frame kề nhau.
