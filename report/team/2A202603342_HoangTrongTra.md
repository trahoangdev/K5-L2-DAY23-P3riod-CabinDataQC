# Báo cáo cá nhân · Day 23

- MSSV: 2A202603342
- Họ và tên: Hoàng Trọng Trà
- Tên nhóm: P3riod — K5-L2
- Ngày: 2026-12-09 (GMT+7)
- Nhánh thực hiện: `feat/tra-hoso`
- Người kiểm chéo: Hoàng Quốc Chung — đã kiểm chéo phần hồ sơ và tái tạo bản tích hợp cd2422d, theo phản hồi Chung do Trà cung cấp

## Cập nhật nhận review Long

Đã nhận ed631ef và bản sửa ddf5b2e: Long review sự kiện/EAR/MAR và prompt AI của Anh, sửa bằng chứng cờ EAR theo từng mắt, thêm năm test biên. Bản tích hợp chạy lại 57/57 test đạt, CAB-L01 bắt buộc 100%/100%, CAB-B01 vẫn 71 cờ; giữ đủ 58 issue và các xác nhận Chung/Anh. Chỉ mô tả EAR thay đổi; không đổi đầu vào. Trà xác nhận Coach đã chấp thuận cách thay thế hai đoạn ở T22; giới hạn phạm vi mẫu vẫn giữ. Còn chốt bản trên main và từng người nộp LMS.

## Cập nhật sau tích hợp — 2026-12-09

Chung xác nhận đạt TODO-1/2, danh tính nâng cao, TEAM và cả 29 issue hồ sơ I-001…029 sau đối chiếu trực tiếp bảng gốc; đã tái tạo độc lập 52 test, report 71 cờ khớp (0, 0), validator 58 issue đạt. Chung cũng rà Ô 4 và nhất trí Hold. Ghi nhận này không thay review các phần còn lại hoặc xác nhận đã nộp LMS.

Đã nhận bản tích hợp của Long ở ae5c10b gồm cả Anh/Chung/Trà; chạy lại 52 test đạt, CAB-L01 bắt buộc precision/recall 100%/100% (26/26), CAB-B01 71 cờ. Gộp 58 issue có quyết định, đủ 10/10 OMS cao. Bổ sung đối chiếu 7 cờ Bài 3, 5 OMS ngoài cờ và hai đoạn DMS 60 frame bằng AI trên sơ đồ mô phỏng theo yêu cầu Trà; ghi rõ phương pháp, không xác nhận thay người kiểm chéo. Sáu cờ Bài 3 là lỗi thật, một cờ tư thế ngửa hợp lệ. Không có clip DMS hoàn toàn ngoài cờ; sau đó Coach đã chấp thuận cách thay thế hai đoạn theo xác nhận Trà, không coi hai đoạn là hai clip.

Tổng hợp Ô 4 và đề xuất Hold theo lỗi phiếu/chia tập/phủ/nhãn; bằng chứng và log cuối ở `ket-qua/tra/QC_FINAL.md` và `ket-qua/tra/final/`. Giữ nguyên đầu vào; chưa sửa dữ liệu vận hành, chưa thay nhóm review hoặc nộp LMS. Các số liệu và trạng thái trước tích hợp bên dưới được giữ làm lịch sử phần việc.

## Phần việc và bằng chứng (trước tích hợp)

Hoàn thiện TODO-1, TODO-2 và danh tính nâng cao, tách logic vào `src/hoso_qc.py`
và nối vào các hàm hiện có của `src/kiem_cabin.py`. Bỏ lời gọi checker thiếu phiếu
cơ bản để synthetic không bị báo thiếu phiếu; yêu cầu tọa độ hợp lệ thay vì chỉ
tìm chữ GPS. Giữ nguyên toàn bộ đầu vào của hai lô.

Soát `TEAM.md`, sửa tên Đỗ Tuấn Long theo bảng phân công, chuẩn bị giao diện và
quy ước nhánh để tích hợp các phần DMS/OMS. Kết quả setup và ba PNG viewer
trên máy hiện tại ở `ket-qua/tra/`; chưa xác nhận môi trường các máy khác.

Kết quả phần hồ sơ CAB-L01: bắt đủ 11/11 lỗi bắt buộc, precision 100%, recall 100%.
Toàn script hiện có precision 100%, recall 61,5% (16/26), 25/40 điểm script thử;
10 lỗi bắt buộc còn lọt thuộc DMS/OMS chưa triển khai. Đây chưa phải kết quả
nghiệm thu nhóm ở T13. Bằng chứng: `ket-qua/tra/grader_CAB-L01.txt` và 15 test đạt
trong `ket-qua/tra/tests.txt`.

Xuất `ket-qua/report_CAB-B01.csv` theo phiên bản code hiện tại (34 cờ, trong đó
29 cờ hồ sơ). Đối chiếu đủ 29 cờ với bảng CSV, khóa và cột gốc; ghi kết quả
`TRA-HS-001`…`TRA-HS-029` trong `ket-qua/issue_list.csv` và dữ kiện trong
`ket-qua/tra/doi_chieu_hoso.md`. Chờ Hoàng Quốc Chung kiểm chéo, Đỗ Tuấn Long
hợp nhất với DMS/OMS. Không khẳng định điểm CAB-B01 khi không có đáp án.

## Điều rút ra

Chữ `GPS tắt khi thu` là hợp lệ theo quy tắc danh tính nếu không có tọa độ;
ngược lại ghi chú không có chữ GPS nhưng có cặp tọa độ vẫn cần ẩn vị trí.
Chỉ tìm từ khóa tạo cả cờ nhầm lẫn lỗi bỏ lọt. Vì vậy phải kiểm cấu trúc dữ liệu,
miền giá trị và ngữ cảnh bảng gốc trước khi kết luận.

Một phiếu bị rút hoặc thiếu tick có thể liên quan nhiều clip: cần ghi hành động
cho tất cả clip bị ảnh hưởng, nhưng không diễn giải mỗi cờ thành một nguyên nhân
riêng biệt. Với dữ liệu lab, chỉ đề xuất xử lý trên bản vận hành và giữ nguyên
đầu vào để Coach tái tạo kết quả.

## Việc còn lại trước nộp

Code TODO-1…7, phần nâng cao, report, issue list và hồ sơ AI đã được tích hợp. Chung đã kiểm chéo hồ sơ; Quốc Anh đã kiểm chéo Bài 3 và mẫu; Long đã bàn giao review code/prompt của Anh. Cách thay thế T22 đã được Coach chấp thuận theo xác nhận Trà. Còn nhóm chốt hồ sơ, merge bản cuối vào main, cập nhật trạng thái phân công theo bằng chứng và xác nhận nộp LMS của từng thành viên.
Ô 5 tại `local/tu_cham_2A202603342.csv` là dự thảo để chủ tài khoản tự kiểm và
nộp riêng; chưa tự đánh giá các buổi trước khi thiếu bằng chứng cá nhân.
