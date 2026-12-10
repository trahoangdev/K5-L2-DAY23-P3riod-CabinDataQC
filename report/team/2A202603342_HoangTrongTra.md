# Báo cáo cá nhân · Day 23

- MSSV: 2A202603342
- Họ và tên: Hoàng Trọng Trà
- Nhóm/lớp: P3riod — K5-L2
- Ngày: 2026-12-09 (GMT+7)
- Người kiểm chéo: Hoàng Quốc Chung — xác nhận đạt phần hồ sơ trên cd2422d, theo phản hồi do Trà cung cấp.

## Phần việc và bằng chứng

Hoàn thiện TODO-1/TODO-2 và danh tính nâng cao trong `src/hoso_qc.py`, tích hợp qua các hàm công khai của `src/kiem_cabin.py`. Phiếu chỉ bắt buộc với source=real: kiểm đúng người, tồn tại, đủ sáu tick, người tham gia tự tick và chưa rút. Bỏ lời gọi checker phiếu ngây thơ. Synthetic thiếu phiếu và ghi chú GPS tắt không bị cờ nhầm.

Kiểm synthetic ở test, rò rỉ người train/test và 15 ô phủ; mục tiêu đọc từ muc_tieu.json từng lô, không dùng một hằng số chung. Bổ sung họ tên thường, tọa độ không chữ GPS và biển số; kiểm miền tọa độ và cột chứa dữ kiện.

Đối chiếu **I-001…I-029** trong [issue list](../../ket-qua/issue_list.csv), ghi bảng/khóa/cột làm bằng chứng. I-020…022 dùng source trong manifest và split trong chia_tap. Chung đã kiểm chéo 29 dòng và logic theo phản hồi chuyển qua Trà. Trên CAB-L01, riêng hồ sơ bắt đủ 11/11 lỗi bắt buộc, precision/recall 100%/100%.

Tích hợp DMS/OMS của các bạn và review Long về bằng chứng EAR từng mắt. Xuất [report CAB-B01](../../ket-qua/report_CAB-B01.csv) **71 cờ**; hợp nhất **58 issue, 55 lỗi thật/3 hợp lệ**, đủ 10/10 OMS cao. CAB-L01 toàn script đạt precision/recall bắt buộc 100%/100% (26/26). Soát TEAM, đủ bốn báo cáo và [Ô 4](group_report.md); giữ nguyên đầu vào. Không công bố điểm CAB-B01 khi không có đáp án.

## Điều rút ra

Chỉ tìm chữ GPS gây cờ nhầm với GPS tắt và bỏ lọt tọa độ không có chữ GPS. Cần kiểm cấu trúc, miền giá trị và bảng gốc. Một phiếu bị rút có thể liên quan nhiều clip: phải đề xuất xử lý toàn bộ clip ảnh hưởng nhưng không diễn giải mỗi cờ thành một nguyên nhân độc lập.

Lượt đối chiếu sơ đồ bổ sung có AI hỗ trợ được giữ minh bạch trong Ô 4/issue; Quốc Anh đã tự mở kiểm chéo sau đó. Trà xác nhận Coach đã chấp thuận hai đoạn DMS làm mẫu thay thế T22; không coi hai đoạn là hai clip không cờ. [Ô 5 của Trà](../../local/tu_cham_2A202603342.csv) đã được đưa lên fork theo hướng dẫn mới của Coach do Trà cung cấp; chủ tài khoản tự nộp URL fork public trên LMS.
