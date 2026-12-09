# Nguồn OMS của Chung

- `issue_oms_chung_original.csv`: bản nhận từ người dùng, giữ nguyên byte; không đọc trực tiếp bằng DictReader để gộp vì có sáu dòng chưa quote dấu phẩy.
- `issue_oms_chung.csv`: 16 dòng đã chuẩn hóa cú pháp CSV, đúng 11 cột. Nội dung và quyết định giữ nguyên: 14 `loi_that`, 2 `hop_le`.
- Sáu mã cần chuẩn hóa: `I-OMS-04`, `08`, `11`, `12`, `13`, `14`. Dấu phẩy nằm trong việc cần làm hoặc ghi chú bị tách thành cột thừa; ghép lại đúng trường dựa trên cột người xử lý `Hoàng Quốc Chung` và mã quy tắc ngay sau nó, rồi ghi bằng csv.DictWriter.
- Ảnh crop lấy nguyên từ `origin/feat/chung-oms` tại `8c96246`; không sửa ảnh, dữ liệu hoặc kết luận kiểm tay của Chung.
- Bảng đổi mã: `../long/t23/doi_ma_issue.csv`. `I-OMS-01`…`16` tương ứng `I-036`…`051`.

Đối chiếu report tích hợp: đủ 10/10 cờ OMS cao (`I-036`…`045`). Bốn cờ nâng cao lỗi thật là `I-046`…`049`; hai đối chứng hợp lệ là `I-050` (ảnh 37) và `I-051` (ảnh 10). Ảnh 36, ghế trẻ em `ann=237`, là `I-048`.

Nguồn xác nhận bằng mắt là người phụ trách Hoàng Quốc Chung, theo CSV và tin nhắn bàn giao do người dùng cung cấp. Trợ lý chỉ kiểm cấu trúc, vị trí, độ phủ và đường dẫn; không tự nhận đã xem ảnh thay Chung.
