# Nội dung để Long gửi Chung

Chung ơi, mình đã gộp 16 dòng OMS vào `ket-qua/issue_list.csv`, đổi `I-OMS-01..16` thành **I-036..I-051**. Giữ nguyên quyết định và ảnh crop của bạn; chỉ chuẩn hóa cách quote dấu phẩy của 6 dòng CSV. Bản CSV gốc và bảng đổi mã đều có trong repo.

- **I-036..I-045:** đủ 10/10 cờ OMS cao, đều `loi_that`.
- **I-046..I-049:** 4 cờ OMS nâng cao lỗi thật. Ảnh 36 `ann=237` bị thiếu trẻ là **I-048**.
- **I-050:** đối chứng ghế trẻ em trống ảnh 37 `ann=242`, `hop_le`.
- **I-051:** đối chứng ghế trẻ em trống ảnh 10 `ann=63`, `hop_le`.
- Hồ sơ của Trà: **I-001..I-029** (đã đối chiếu bảng, vẫn chờ bạn kiểm chéo).
- DMS của Anh: **I-030..I-035** (đã có kết luận kiểm tay trong CSV của Anh).

Issue list hiện có **51 dòng: 49 loi_that, 2 hop_le**. Cả 51 dòng đều khớp report, không trùng cờ và không thiếu đường dẫn ảnh. Có 22 dòng DMS/OMS được người phụ trách bàn giao là đã mở ảnh, gồm 20 lỗi thật và 2 hợp lệ; 29 dòng còn lại là đối chiếu hồ sơ. Không ghi 51 dòng là 51 lần mở ảnh hay 49 nguyên nhân độc lập, vì nhiều clip có thể dùng chung phiếu.

Report tích hợp hiện có **71 cờ: hoso 29, dms 22, oms 20**. Số cờ cao tương ứng **26, 15, 10**. Máy quét 354 dòng manifest, 8 clip / 2.880 frame / 11 sự kiện DMS, 40 ảnh / 264 annotation OMS. CAB-L01 đạt 100% precision/recall bắt buộc (26/26), bộ test 47/47 đạt. Phần điểm cộng của grader có precision 50%, recall 100%; đây có các ứng viên cần kiểm tay và không dùng làm precision thực tế CAB-B01.

**T22 chưa chốt:** sau tích hợp, cả **8/8 clip DMS đều có cờ**, không có clip DMS đáp ứng điều kiện “ngoài cờ”. Hai clip cũ cab_1003/cab_1008 không còn là mẫu ngoài cờ. Phát hiện thiếu eyes_closed ở cab_1003:230–277 đã được TODO-3 bắt và nằm ở **I-033**, không tính tiếp là lỗi lọt ngoài cờ.

Mình đã chọn lại 5 ảnh OMS không có cờ: **1, 7, 16, 29, 40**; ảnh và bảng ở `ket-qua/long/t23/mau_ngoai_co_CAB-B01.csv`. Các mẫu này vẫn chờ người mở ảnh ghi kết quả, nên **chưa có số lỗi lọt và chưa có tỷ lệ lỗi lọt** để điền Ô 4. Không điền 0 lỗi hoặc 0%.

Có hai đoạn thay thế được đề xuất là cab_1001:0–59 và cab_1002:270–329. Đây là **đoạn frame không cờ trong clip có cờ**, không đạt DoD gốc “clip không cờ”; chỉ dùng nếu nhóm thống nhất điều chỉnh cách lấy mẫu, rồi kiểm tay toàn đoạn.

Bảy cờ Bài 3 của Long vẫn ở `ket-qua/long/issue_bai3_cho_kiem.csv`, chưa đưa vào danh sách đã xác nhận. T23 đã đạt các kiểm tra gộp/định dạng/độ phủ; chưa xem hồ sơ là đóng băng cuối trước khi Trà và nhóm chốt T18, T21/T22 và quyết định lô.

Chi tiết máy đọc được và hash nguồn: `ket-qua/long/t23/kiem_tra_ban_giao.json`. Nội dung này mới được soạn để Long chuyển tiếp, chưa gửi bằng công cụ nhắn tin.
