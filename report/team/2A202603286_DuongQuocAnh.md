# Báo cáo cá nhân · Day 23

- MSSV: 2A202603286
- Họ và tên: Dương Quốc Anh
- Nhóm/lớp: P3riod — K5-L2
- Phần kiểm chéo code/prompt: Đỗ Tuấn Long, bàn giao tại ed631ef.

## Phần việc và bằng chứng

Hoàn thiện TODO-3 đối chiếu hai chiều events ↔ nhãn frame, nhãn ngoài GIA_TRI và sự kiện cùng loại chồng lấn. Dùng `doan_lien_tiep` theo số frame thực tế, không nối qua frame thiếu. TODO-4 tính baseline EAR trung vị riêng từng clip/từng mắt, gắn cờ open nhưng EAR <45% baseline trong ít nhất năm frame. Gộp đoạn giao nhau và giữ bằng chứng riêng từng mắt theo review Long.

Hoàn thiện MAR >=0.60 trong ít nhất mười frame mouth!=yawn và số sự kiện theo kich_ban.csv. Ngưỡng MAR là thực nghiệm, không bảo đảm mọi người/tư thế. Quy tắc cấp clip để vị trí trống. Code ở `src/kiem_cabin.py`; [prompt AI](../../ket-qua/prompt_ai.md) đủ bốn phần và kết quả năm ca sai/năm ca đúng.

Xác nhận sáu cờ DMS **I-030…I-035** trong [issue list](../../ket-qua/issue_list.csv), gồm lóa kính cab_1003, mắt nhắm cab_1004, ngáp lệch cab_1001, thiếu event cab_1003, event chồng cab_1007 và MAR cab_1008. Mã chung này thay mã nguồn I-001…006 trước khi gộp. Có ảnh tại từng dòng và đồ thị [cab_1003](../../ket-qua/issue/xem_cab_1003_ear.png), [cab_1004](../../ket-qua/issue/xem_cab_1004_ear.png), [cab_1008](../../ket-qua/issue/xem_cab_1008_ear.png).

Trên CAB-L01: bắt các lỗi sự kiện/EAR đúng và không cờ nhầm kính. Toàn script đạt precision/recall bắt buộc 100%/100% (26/26); CAB-B01 71 cờ. Theo phản hồi Quốc Anh do Trà cung cấp, Quốc Anh đã tự mở đủ bảy crop Bài 3, đối chiếu CSV và xác nhận sáu lỗi thật/một hợp lệ; I-056 chỉ sửa frame 180, I-057 ngửa đầu giữ nguyên. Đã mở năm OMS và hai contact sheet DMS, không thấy lỗi bổ sung trong phạm vi mẫu. Cách thay thế T22 đã được Coach chấp thuận theo xác nhận Trà.

## Điều rút ra

**I-030** là cờ đúng nhưng sửa khác chỗ: eye=open đúng, lóa kính làm sập landmark mắt trái. Giữ nhãn eye và sửa điểm; không đổi mù eye thành closed. MAR không tính được khi môi Outside/thiếu điểm và có thể lọt hành vi ngoài ngưỡng, nên cần mẫu đối chứng và kiểm tay. Không suy ra chất lượng toàn lô từ mẫu có chủ đích. [Ô 5 của Anh](../../local/tu_cham_2A202603286.csv) đã được tích hợp lên fork theo hướng dẫn mới của Coach do Trà cung cấp; chủ báo cáo tự rà nội dung và tự nộp URL fork public trên LMS.
