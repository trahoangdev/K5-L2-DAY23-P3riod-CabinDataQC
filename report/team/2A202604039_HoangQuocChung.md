# Báo cáo cá nhân · Day 23

- **MSSV**: 2A202604039
- **Họ và tên**: Hoàng Quốc Chung
- **Tên nhóm**: P3riod (Lớp K5-L2)
- **Nhánh làm việc**: `feat/chung-oms`

## Phần việc và bằng chứng

1. **Hoàn thiện TODO-6 (Bài 2 — Mặt nạ dây an toàn)** trong `src/kiem_cabin.py` (`todo6_bai2_mat_na`):
   - Kiểm tra 3 quy tắc bắt buộc: `thieu_mat_na` (`person` có `belt=fastened` thiếu mặt nạ `diagonal`), `mat_na_phu_tay` (rasterize toàn bộ polygon bằng `PIL.ImageDraw.polygon` + `numpy`, kiểm cổ tay `10`/`11` Visible có nằm trong mặt nạ `diagonal` không), và `mat_na_trung` (hai mặt nạ chồng nhau > 30% diện tích mặt nạ nhỏ hơn).
   - Tránh cờ nhầm ở các ca hợp lệ/lỗi khác: xử lý đúng mặt nạ tách nhiều polygon quanh bàn tay (ví dụ `CAB-L01` ảnh 11 `ann=64`, `CAB-B01` ảnh 22 `ann=155` & ảnh 24 `ann=167`), không cờ `thieu_mat_na` khi cả hai vai không Visible (thuộc `belt_khong_can_cu`) hoặc khi person gán nhầm `seat` nhưng mặt nạ `diagonal` nằm trong bbox của chính person đó.
   - Kết quả trên `luyen/CAB-L01`: bắt đúng `CAB-L01-021` (`that_day_khong_mask`), `CAB-L01-022` (`mask_phu_tay`), 0 cờ nhầm.

2. **Hoàn thiện TODO-7 (Bài 4 — Pose 17 điểm)** trong `src/kiem_cabin.py` (`todo7_bai4_pose`):
   - Kiểm tra 4 quy tắc bắt buộc: `thieu_pose`, `pose_occ_out` (vừa `occluded=1` vừa `outside=1`), `pose_thieu_scope` (`< 6` điểm Visible nhưng còn mốc đầu `1–5` mà thiếu `UNCERTAIN_SCOPE`), và `pose_dao_lr` (chỉ kiểm vai `x(7) < x(6)` và hông `x(13) < x(12)` theo trái/phải ảnh, **không** kiểm cổ tay).
   - Kết quả trên `luyen/CAB-L01`: bắt đúng `CAB-L01-023` (`pose_dao_lr`), `CAB-L01-025` (`pose_thieu_scope`); 0 cờ nhầm trên `CAB-L01-024` (khoanh tay hợp lệ). Trên `lo/CAB-B01` bắt sạch 4 loại lỗi (`img=23, 26, 28, 31`) và không cờ nhầm `img=24` (khoanh tay) hay `img=29` (đã có `UNCERTAIN_SCOPE`).

3. **Hoàn thiện Nhóm điểm cộng (+4) OMS nâng cao** trong `src/kiem_cabin.py` (`tuychon_oms_nang_cao`) + **Unit tests** trong `tests/test_oms_qc.py`:
   - Cài đặt đủ 4 quy tắc: `seat_theo_hong` (đọc vùng ghế động từ `so_do_ghe.json`, so trung điểm hông `12–13`), `belt_khong_can_cu` (`belt=fastened` khi cả hai vai `6, 7` không Visible), `ghe_tre_lech` (`person` nằm trong bbox `child_seat` nhưng khác `seat`), và `ghe_tre_khong_tre` (mức `thap`, ứng viên ghế trẻ em trống hoặc thiếu nhãn trẻ).
   - Kết quả trên `luyen/CAB-L01`: **OMS bắt buộc đạt 7/7 Recall (100%), 7/7 Precision (100%)**; **OMS nâng cao đạt 3/3 Recall (100%)** (`CAB-L01-014`, `CAB-L01-026`, `CAB-L01-028`), 0 cờ nhầm mẫu đối chứng `CAB-L01-027` (che chân nhưng thấy dây). Bộ OMS hiện có 4 test trong `tests/test_oms_qc.py`; toàn bộ bản tích hợp f62289e chạy 57/57 test đạt.

4. **Xác nhận 100% cờ OMS mức `cao` và mẫu OMS nâng cao trên `lo/CAB-B01`** (Task T19):
   - Mở toàn bộ 18 ảnh OMS bị gắn cờ bằng `src/xem.py oms`, xác nhận **10/10 cờ OMS mức `cao`** (100% lỗi thật: ảnh 3, 9, 12, 17, 19, 21, 23, 26, 28, 31) và **toàn bộ 10 cờ OMS nâng cao** (ảnh 3, 10, 15, 18, 33, 36, 37, 38, 39 — gồm **6 cờ lỗi thật, tương ứng 5 nguyên nhân**, và **4 cờ ghế trẻ em trống hợp lệ**; ảnh 15 có hai cờ `seat_theo_hong`/`ghe_tre_lech` cùng liên quan gán sai ghế).
   - Lưu 16 ảnh cắt bằng chứng vào `ket-qua/issue/oms_*.png` và bàn giao bảng 16 dòng issue chuẩn 11 cột cho Đỗ Tuấn Long hợp nhất vào `ket-qua/issue_list.csv`.
   - Chủ trì tổng hợp Ô 4 (`report/team/group_report.md`) và kiểm chéo phần Hồ sơ của Hoàng Trọng Trà.

## Điều rút ra

Một cờ điển hình bắt buộc phải mở ảnh xác nhận là **`ghe_tre_khong_tre`** (mức `thap`): trên `lo/CAB-B01`, script gắn 5 cờ ở ảnh 10 (`#63`), 18 (`#128`), 36 (`#237`), 37 (`#242`) và 39 (`#257`). Vì script chỉ đọc JSON/CSV mà không nhìn pixel ảnh nên không thể tự phân biệt ghế trẻ em trống với trường hợp người gán nhãn quên vẽ box trẻ. Khi mở ảnh bằng `src/xem.py oms`, 4/5 trường hợp (ảnh 10, 18, 37, 39) là ghế trẻ em **trống hợp lệ** (`hop_le` — giữ nguyên), còn đúng **1 trường hợp (ảnh 36, `#237`)** thực sự có trẻ đang ngồi bên trong nhưng bị thiếu hẳn box `person` (`loi_that` — phải gán bổ sung `person child` + `can_review=true` + pose). Điều này khẳng định nguyên tắc: **báo cáo QC tự động là câu hỏi, không phải kết luận để sửa hàng loạt**, và với quy tắc có giới hạn về mặt thị giác thì cần đặt mức `thap` và luôn kiểm tay qua ảnh trước khi quyết định.

## Kiểm chéo hồ sơ và Ô 4

Theo phản hồi Chung do Trà cung cấp: Chung đã tái tạo độc lập PR #1 tại cd2422d, kiểm chéo đạt logic hồ sơ Trà và cả 29 issue I-001…029, rà Ô 4 và nhất trí Hold. Báo cáo nhóm đã bổ sung giới hạn ghe_tre_khong_tre và dẫn cụ thể mã DMS/OMS. Bản tích hợp sau review Long vẫn giữ 71 cờ và 58 issue; chỉ mô tả EAR được cập nhật. Chung thông báo đã hoàn thiện Ô 5 trên máy riêng và sẵn sàng nộp; chưa có bằng chứng đã nộp LMS trong chat. Chủ báo cáo tự xác nhận lại nội dung và tự nộp riêng Ô 5/URL fork.
