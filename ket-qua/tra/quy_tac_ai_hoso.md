# Quy tắc AI phần hồ sơ — tài liệu bàn giao cho Anh

Đây là thành phần để tham khảo khi tổng hợp `ket-qua/prompt_ai.md` theo T24;
không thay thế hồ sơ AI chung do Dương Quốc Anh phụ trách.

## Prompt đã áp dụng

1. **Dữ liệu vào:** manifest CSV có `file`, `person_id`, `source` (`real`/`synth`),
   `consent_id`, `light`, `ghi_chu`; phiếu có sáu tick, `person_id`, `nguoi_tick`,
   `trang_thai`; các bảng chia tập, người tham gia và mục tiêu JSON theo schema repo.
   Chỉ dùng schema, code và dòng giả danh hóa; không đưa ảnh mặt/video.
2. **Quy tắc từ repo:** TODO-1, TODO-2 và danh tính nâng cao trong `src/kiem_cabin.py`,
   năm điều dễ sai của README và mã report trong `docs/ma-quy-tac.md`.
   Synthetic không cần phiếu. Phiếu real phải đúng người, đủ sáu tick,
   người tham gia tự tick và chưa rút. Test không có synthetic; một người không
   thuộc cả train/test; phủ đếm clip real với mục tiêu đọc từ từng lô.
   Danh tính gồm mẫu tên, tọa độ và biển số; chữ GPS không kèm tọa độ không phải lỗi.
3. **Kết quả ra:** gọi callback có chữ ký `flag` để xuất đúng bảy cột report;
   vị trí hồ sơ là cột cụ thể hoặc `phu_kien|light`, đối tượng theo bảng mã QC.
4. **Ràng buộc:** chỉ thư viện chuẩn cho logic hồ sơ; không đọc đáp án trong checker,
   không sửa đầu vào; tách logic sang `src/hoso_qc.py`, giữ giao diện tích hợp hiện có;
   chạy ca sai và đối chứng trước khi bàn giao.

## Năm ca sai cố ý — kiểm danh tính

| Cột | Nội dung thử | Cờ mong đợi |
| --- | --- | --- |
| file | `Nguyen_Van_An_ngap.mp4` | `danh_tinh_ten` |
| file | `tran.thi.binh_dms03.mp4` | `danh_tinh_ten_nang_cao` |
| ghi_chu | `GPS 10.7769,106.7009` | `danh_tinh_gps` |
| ghi_chu | `bãi thử 21.0131, 105.7768` | `danh_tinh_gps_nang_cao` |
| ghi_chu | `xe 30A-512.34, cửa trái` | `danh_tinh_bien_so` |

## Năm ca đúng đối chứng

| Cột | Nội dung thử | Cờ mong đợi |
| --- | --- | ---: |
| ghi_chu | `GPS tắt khi thu` | 0 |
| file | `P001_dms03.mp4` | 0 |
| ghi_chu | `GPS 91.0000,105.0000` — vĩ độ ngoài miền | 0 |
| ghi_chu | `GPS 21.0000,181.0000` — kinh độ ngoài miền | 0 |
| ghi_chu | `phiên bản v2; 30A-512.3; GPS chưa có tọa độ` — không khớp mẫu đã hỗ trợ | 0 |

## Kết quả thực chạy và điều chỉnh

`test_identity_five_bad_and_five_good_cases` trong `tests/test_hoso.py` đã đạt:
5/5 ca sai ra đúng một cờ theo mã và cột, 5/5 ca đối chứng ra 0 cờ.
Đối chứng chỉ kiểm hình thức dữ liệu; tọa độ ngoài miền có thể là lỗi metadata
khác nhưng không đủ căn cứ để gắn cờ lộ vị trí theo quy tắc này.

So với starter: thay việc tìm chữ GPS đơn thuần bằng cặp tọa độ trong miền,
tách chính xác cột file/ghi_chu, bỏ checker phiếu ngây thơ khỏi main,
không lặp cờ cơ bản/nâng cao cho cùng hiện tượng trong cùng cột,
và đọc mục tiêu ma trận động thay vì dùng số 5 cho cả hai lô.
Giới hạn mẫu tên, tọa độ, biển số được ghi ở `ket-qua/tra/README.md`.
