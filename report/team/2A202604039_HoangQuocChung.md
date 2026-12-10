# Báo cáo cá nhân · Day 23

- MSSV: 2A202604039
- Họ và tên: Hoàng Quốc Chung
- Nhóm/lớp: P3riod — K5-L2
- Người kiểm chéo OMS: Hoàng Trọng Trà.

## Phần việc và bằng chứng

Hoàn thiện TODO-6 trong `src/kiem_cabin.py`: thiếu diagonal khi fastened, cổ tay 10/11 Visible nằm trong mặt nạ, hai mask giao >30% diện tích mask nhỏ hơn. Rasterize toàn bộ polygon bằng Pillow/numpy, xử lý mask tách quanh tay và tránh nhầm với lỗi ghế/vai bị che.

Hoàn thiện TODO-7: thiếu pose, Occ+Out, dưới sáu điểm Visible có mốc đầu mà thiếu UNCERTAIN_SCOPE; chỉ kiểm vai/hông trái/phải theo ảnh, không kiểm cổ tay khoanh chéo. Bổ sung seat theo hông dùng so_do_ghe.json, belt thiếu căn cứ, ghế trẻ lệch/không có trẻ. Trên CAB-L01, OMS bắt buộc đạt 7/7 lỗi, nâng cao 3/3; không cờ nhầm khoanh tay và ca che chân nhưng thấy dây.

Mở 18 ảnh OMS có cờ trên CAB-B01, xác nhận **10/10 OMS cao**. Mười cờ nâng cao gồm sáu cờ lỗi thật ứng với năm nguyên nhân và bốn ghế trẻ em trống hợp lệ; ảnh 15 có hai cờ cùng liên quan gán sai ghế. Bàn giao 16 crop và kết luận vào [issue list](../../ket-qua/issue_list.csv): **I-036…I-051**, trong đó **I-036…I-045** bao phủ toàn bộ OMS cao, I-050/I-051 là đối chứng hợp lệ.

Đồng chủ trì/rà [Ô 4](group_report.md). Theo phản hồi Chung do Trà cung cấp, Chung đã tái tạo độc lập bản cd2422d, kiểm chéo TODO-1/2/danh tính và 29 issue hồ sơ của Trà, đối chiếu bảng gốc và nhất trí Hold. Bản tích hợp hiện có 71 cờ/58 issue; code review Long chỉ thay mô tả EAR từng mắt. Báo cáo nhóm ghi rõ rủi ro, cách chọn mẫu và mã issue làm căn cứ Hold.

## Điều rút ra

`ghe_tre_khong_tre` có năm cờ: bốn ghế trống hợp lệ ở ảnh 10/18/37/39 và một lỗi sót trẻ thật ở ảnh 36, **I-048**. Script chỉ đọc JSON/CSV, không nhìn pixel nên giữ mức thap, xem ảnh rồi mới quyết định. Không xóa cờ chỉ vì thường báo nhầm; I-048 cần bổ sung person child/can_review/pose.

[Ô 5 của Chung](../../local/tu_cham_2A202604039.csv) đã được nhận từ nhánh thành viên và tích hợp lên fork theo hướng dẫn mới của Coach do Trà cung cấp. Chủ báo cáo tự rà nội dung và tự nộp URL fork public trên LMS; chưa ghi nhận xác nhận đã nộp LMS.
