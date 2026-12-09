> Ghi chú tích hợp của Trà: giữ nguyên báo cáo Long bàn giao tại ed631ef; số 51 issue và trạng thái chờ Anh dưới đây phản ánh thời điểm trên nhánh Long. Sau khi tích hợp phản hồi Quốc Anh, bản chung có 58 issue, bảy cờ Bài 3 và năm OMS/hai đoạn DMS đã được kiểm chéo; giới hạn T22 vẫn giữ. Xem [Ô 4](group_report.md) và [bàn giao Long](../../ket-qua/long/BAN_GIAO.md). Chủ báo cáo tự xác nhận nội dung và Ô 5 trước nộp.

# Báo cáo cá nhân · Day 23

- MSSV: 2A202604066
- Họ và tên: Đỗ Tuấn Long
- Tên nhóm: P3riod · K5-L2
- Ngày lập bản nháp: 09/12/2026

## Phần việc và bằng chứng

Phần code được triển khai theo T10/T16: TODO-5 (cấu trúc Facial Landmark 50) và nhóm vị trí Bài 3. Quy tắc nằm ở `src/qc_bai3.py`, tích hợp qua hai hàm trong `src/kiem_cabin.py`; đã tích hợp phần hồ sơ, DMS và OMS của các thành viên trên nhánh Long.

Kiểm tra Point ID trùng theo group, thiếu toàn bộ skeleton, Occluded+Outside, trái/phải theo ảnh, điểm ngoài hộp, nhảy tâm skeleton lớn hơn 10% rộng mặt và thứ tự dọc mức thấp. Bỏ Outside/tọa độ trống khi tính vị trí; không nối chuyển động qua frame/group bị gián đoạn; tránh báo thêm nhảy điểm khi skeleton đang đảo trái/phải hoặc có điểm ngoài hộp.

Bộ test hiện có 57 ca pass. Riêng phần Long trên CAB-L01 có 5 cờ khớp 5 lỗi trong phạm vi phân công (3 cấu trúc, 2 vị trí), không cờ nhầm ca kính/khẩu trang. Bản tích hợp đạt precision/recall bắt buộc 100% (26/26), 40/40 điểm script thử; không suy ra điểm CAB-B01 từ đáp án luyện. Bằng chứng: `ket-qua/long/cham_Long_CAB-L01.txt`, `ket-qua/long/review/tests.txt`, `ket-qua/long/review/grader_CAB-L01.txt` và `tests/test_bai3.py`.

Đã tạo report riêng CAB-B01 với 7 cờ Bài 3, ảnh/crop và tọa độ; bảy dòng này vẫn ở `ket-qua/long/issue_bai3_cho_kiem.csv`, chờ kiểm tay cùng Anh. Issue list chung có 51 dòng từ Trà/Anh/Chung, 49 `loi_that` và 2 `hop_le`, đủ 10/10 OMS cao, khớp report 71 cờ và đúng đường dẫn ảnh. Có `src/soat_issue.py` và `src/gop_issue.py` để kiểm cấu trúc, độ phủ và truy vết mã gốc.

T22 có 5 mẫu OMS không cờ (1/7/16/29/40), còn chờ kiểm tay. Sau tích hợp, 8/8 clip DMS đều có cờ; hai đoạn đã xem không tương đương hai clip hoàn toàn ngoài cờ, cần hỏi Coach cách nghiệm thu và chưa đánh dấu T22 đạt. Phát hiện cab_1003:230–277 đã được TODO-3 bắt, có mã I-033, không còn là lỗi lọt của bản hiện tại. Chưa có tỷ lệ lỗi lọt được nghiệm thu.

Đã review phần sự kiện/EAR/MAR và `ket-qua/prompt_ai.md`, xác nhận ba test đứt frame của Anh đạt. Lần review bổ sung sửa phần mô tả cờ EAR gộp hai mắt: giữ đúng baseline, ngưỡng, EAR trung bình và đoạn frame của từng mắt, không thay điều kiện phát hiện. Test tái hiện lỗi đã thất bại trước khi sửa và đạt sau khi sửa; bổ sung kiểm các biên 50%, 16 frame, 45% EAR và 10 frame MAR trong `tests/test_review_dms.py`.

## Điều rút ra

Một cờ có thể đúng về hình học nhưng cần sửa ở chỗ khác: điểm ngoài hộp mặt chưa cho biết sai điểm hay sai hộp. LONG-006 (cab_1006:122–188) vi phạm thứ tự dọc trong khi head=up ở cả đoạn, nên cần người mở ảnh xác nhận tư thế ngửa trước khi quyết định sửa.

Outside hợp lệ do khẩu trang khác với thiếu dòng của cả skeleton. Cũng cần phân biệt chuyển động tâm do đổi tập điểm Visible với dịch thật: chỉ so các Point ID Visible chung của hai frame kề nhau.

## Việc cần hoàn tất trước khi nộp

Long cần tự xác nhận báo cáo này và cùng Dương Quốc Anh chốt quyết định cho 7 cờ Bài 3 và 5 mẫu OMS. T23 đã soát đạt về cấu trúc/độ phủ, nhưng chưa xem là đóng băng hồ sơ trước khi chốt T21/T22 và Ô 4 cùng nhóm. Giữ T22 chưa đạt đến khi có hướng dẫn nghiệm thu của Coach; không tự coi hai đoạn đã xem là hai clip ngoài cờ. Phần review code và prompt của Anh đã thực hiện, các kết luận kiểm tay vẫn cần người xem xác nhận.

Ô 5 ở `local/tu_cham_2A202604066.csv` còn để trống điểm tự chấm vì phải do cá nhân đánh giá, đặc biệt các buổi trước chưa có minh chứng trong repo. Tệp này bị Git bỏ qua; Long tự điền và nộp riêng lên LMS. Chưa thực hiện nộp LMS.

Chi tiết trạng thái, lệnh tái tạo và giới hạn: `ket-qua/long/BAN_GIAO.md`.
