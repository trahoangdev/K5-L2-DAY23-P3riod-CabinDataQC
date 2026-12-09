# Báo cáo cá nhân · Day 23

- MSSV: 2A202604066
- Họ và tên: Đỗ Tuấn Long
- Tên nhóm: P3riod · K5-L2
- Ngày cập nhật: 09/12/2026
- Nền code/kiểm thử của Long: `ed631ef`; bản ghi nhận kiểm chéo của nhóm: `e954719` trên `feat/tra-hoso`

## Phần việc và bằng chứng

Phần code được triển khai theo T10/T16: TODO-5 (cấu trúc Facial Landmark 50) và nhóm vị trí Bài 3. Quy tắc nằm ở `src/qc_bai3.py`, tích hợp qua hai hàm trong `src/kiem_cabin.py`; đã tích hợp phần hồ sơ, DMS và OMS của các thành viên trên nhánh Long.

Kiểm tra Point ID trùng theo group, thiếu toàn bộ skeleton, Occluded+Outside, trái/phải theo ảnh, điểm ngoài hộp, nhảy tâm skeleton lớn hơn 10% rộng mặt và thứ tự dọc mức thấp. Bỏ Outside/tọa độ trống khi tính vị trí; không nối chuyển động qua frame/group bị gián đoạn; tránh báo thêm nhảy điểm khi skeleton đang đảo trái/phải hoặc có điểm ngoài hộp.

Bộ test trên nhánh Long tại `ed631ef` có 57 ca pass, gồm 5 test kiểm chéo bổ sung. Phản hồi Quốc Anh ghi 52/52 test trên bản được kiểm chéo trước đó. Riêng phần Long trên CAB-L01 có 5 cờ khớp 5 lỗi trong phạm vi phân công (3 cấu trúc, 2 vị trí), không cờ nhầm ca kính/khẩu trang. Bản tích hợp đạt precision/recall bắt buộc 100% (26/26), 40/40 điểm script thử. Grader bắt đủ 5/5 lỗi thuộc phần điểm cộng. Bằng chứng: `ket-qua/long/cham_Long_CAB-L01.txt`, `ket-qua/long/review/tests.txt`, `ket-qua/long/review/grader_CAB-L01.txt` và `tests/test_bai3.py`.

Đã triển khai phần gộp và chuẩn hóa issue bằng `src/gop_issue.py`, kiểm cấu trúc/độ phủ/đường dẫn bằng `src/soat_issue.py`. Theo bản bàn giao nhóm `e954719`, issue list có 58 dòng: 55 `loi_that`, 3 `hop_le`, gồm 29 hồ sơ, 13 DMS và 16 OMS; validator đạt 58/58, đủ 10/10 OMS cao, đối chiếu report 71 cờ. Bảy cờ Bài 3 được cấp mã I-052–I-058, lưu kết quả tại `ket-qua/long/issue_bai3_da_kiem.csv` trong bản bàn giao này.

Đã mở lại đủ 7 crop và đối chiếu CSV, xác nhận logic T10/T16 đúng quy ước và kết luận T21: 6 lỗi thật, 1 hợp lệ. I-057 (cab_1006:122–188, ngửa đầu) là `hop_le`, giữ nguyên nhãn/điểm. Riêng I-056 (cab_1001:180–181), đối chiếu cả frame 179/180/181 thống nhất chỉ sửa điểm ở frame 180.

Đã review phần sự kiện/EAR/MAR và `ket-qua/prompt_ai.md`, xác nhận ba test đứt frame của Anh đạt. Lần review bổ sung sửa phần mô tả cờ EAR gộp hai mắt: giữ đúng baseline, ngưỡng, EAR trung bình và đoạn frame của từng mắt, không thay điều kiện phát hiện. Test tái hiện lỗi đã thất bại trước khi sửa và đạt sau khi sửa; bổ sung kiểm các biên 50%, 16 frame, 45% EAR và 10 frame MAR trong `tests/test_review_dms.py`.

## Điều rút ra

Một cờ có thể đúng về hình học nhưng chưa phải lỗi cần sửa: I-057 vi phạm thứ tự dọc trong khi head=up ở cả đoạn. Đã kiểm ảnh/CSV và xác nhận tư thế ngửa hợp lệ; giữ nguyên nhãn/điểm, ghi nhận giới hạn của quy tắc `thu_tu_doc` mức thấp.

Với I-056, tâm môi ngoài ở frame 179 là (633.82,436.03), frame 180 là (676.73,422.51), frame 181 trở về (633.59,435.53). Điểm nhảy khoảng 18% rộng mặt rồi hồi lại; đoạn cờ 180–181 bao gồm cả lượt nhảy và lượt trở về. Quyết định thống nhất là chỉ sửa frame 180, tránh sửa hàng loạt cả đoạn theo cờ.

Outside hợp lệ do khẩu trang khác với thiếu dòng của cả skeleton. Cũng cần phân biệt chuyển động tâm do đổi tập điểm Visible với dịch thật: chỉ so các Point ID Visible chung của hai frame kề nhau.