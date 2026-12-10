# Báo cáo cá nhân · Day 23

- MSSV: 2A202604066
- Họ và tên: Đỗ Tuấn Long
- Nhóm/lớp: P3riod — K5-L2
- Người kiểm chéo Bài 3/mẫu/issue: Dương Quốc Anh, theo phản hồi do Trà cung cấp.

## Phần việc và bằng chứng

Triển khai TODO-5 và vị trí Bài 3 trong `src/qc_bai3.py`, tích hợp vào `src/kiem_cabin.py`. Kiểm Point ID trùng theo group, thiếu toàn bộ skeleton, Occ+Out, trái/phải theo ảnh; điểm ngoài hộp, nhảy tâm skeleton >10% rộng mặt và thứ tự dọc mức thấp. So chuyển động bằng các ID Visible chung ở hai frame kề nhau; không nối qua frame/group thiếu.

Phần Long trên CAB-L01 bắt đủ năm lỗi trong phạm vi (ba cấu trúc, hai vị trí), không cờ nhầm kính/khẩu trang. Toàn script bắt buộc precision/recall 100%/100% (26/26); không suy ra điểm CAB-B01 từ đáp án luyện.

Tổng hợp [issue list](../../ket-qua/issue_list.csv) **58 dòng**, đúng 11 cột, 55 loi_that/3 hop_le, đủ 10/10 OMS cao. Bảy cờ Bài 3 **I-052…I-058** có ảnh và đã được Quốc Anh tự mở crop/đối chiếu CSV, xác nhận sáu lỗi thật/một hợp lệ. **I-056 chỉ sửa frame 180**, dùng 179/181 đối chứng; **I-057 ngửa đầu hợp lệ**, giữ nhãn/điểm. Bằng chứng và cách chọn mẫu ở [Ô 4](group_report.md).

T22 chọn có hệ thống năm OMS không cờ (1/7/16/29/40) và hai đoạn cab_1001:0–59, cab_1002:270–329. Quốc Anh đã mở lại và xác nhận 0 lỗi bổ sung trong phạm vi mẫu. Cả 8 clip đều có cờ; hai đoạn không phải hai clip hoàn toàn ngoài cờ. Coach đã chấp thuận cách thay thế theo xác nhận Trà; không suy ra tỷ lệ lỗi lọt toàn lô bằng 0%.

Review sự kiện/EAR/MAR và [prompt AI](../../ket-qua/prompt_ai.md) của Anh, bàn giao tại ed631ef. Bổ sung ca biên 50%, 16 frame, 45% EAR, 10 frame MAR và sửa mô tả EAR gộp để giữ đoạn/baseline/ngưỡng/EAR trung bình riêng từng mắt, không đổi điều kiện phát hiện.

## Điều rút ra

Điểm ngoài hộp chưa cho biết sai hộp hay sai điểm; phải mở ảnh trước khi sửa. I-057 vi phạm thứ tự dọc nhưng do ngửa đầu hợp lệ; không ép điểm theo mặt nhìn thẳng. Outside do khẩu trang khác với thiếu hẳn dòng skeleton. Cần so cùng ID Visible để tránh nhầm thay đổi tập điểm với chuyển động thật.

Giữ nguyên lo/ và luyen/. [Ô 5 của Long](../../local/tu_cham_2A202604066.csv) đã được nhận từ nhánh thành viên và tích hợp lên fork theo hướng dẫn mới của Coach do Trà cung cấp. Chủ báo cáo tự xác nhận nội dung và tự nộp URL fork public trên LMS.
