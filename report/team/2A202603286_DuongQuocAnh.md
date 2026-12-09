# Báo cáo cá nhân · Day 23

- **MSSV**: `2A202603286`
- **Họ và tên**: Dương Quốc Anh
- **Tên nhóm**: P3riod (`K5-L2`)
- **Nhánh Git phụ trách**: `feat/anh-dms-events`

## Phần việc và bằng chứng

1. **Code TODO-3 (`todo3_dms_su_kien_vs_frame` trong `src/kiem_cabin.py`)**:
   - Đối chiếu hai chiều `events.csv` ↔ `frames.csv`: bắt `su_kien_vs_frame` (`eyes_closed` chứa frame `eye=open`; `yawn`/`phone` có dưới 50% frame khớp) và `frame_thieu_su_kien` (dùng `doan_lien_tiep()` để tách theo số frame thực tế, áp dụng cho `eye=closed >= 16`, `mouth=yawn >= 30`, `gaze=phone >= 30` không được sự kiện cùng loại phủ `>= 50%`).
   - Bổ sung phần sau giờ học: kiểm `gia_tri_khong_hop_le` trên đủ 4 cột `eye`, `mouth`, `head`, `gaze` theo `GIA_TRI` và `chong_lan` cho các cặp sự kiện cùng loại giao nhau.
   - Khử cờ nhiễu: bỏ qua sự kiện đã quá ngắn (`su_kien_qua_ngan`) khi kiểm `su_kien_vs_frame` và chuẩn hóa `min/max(start, end)` khi kiểm độ phủ để không tạo cờ `frame_thieu_su_kien` giả lên sự kiện đã bị `end_nho_hon_start`.
   - Bằng chứng trên `luyen/CAB-L01`: bắt đúng `CAB-L01-001` (`ngap_lech`), `CAB-L01-003` (`nham_khong_su_kien`), 0 cờ nhầm; unit test mới trong `tests/test_qc.py` (`DmsEventsAndMetricsTest` hiện có 7 test; toàn bộ bản tích hợp 57/57 test đạt).
2. **Code TODO-4 (`todo4_dms_ear` trong `src/kiem_cabin.py`)**:
   - Tính EAR riêng cho `mattrai` và `matphai`, lấy baseline = trung vị EAR lúc `eye=open` của chính clip đó, gắn cờ đoạn `>= 5` frame có `EAR < 45%` mức mở và gộp đoạn giao nhau giữa hai mắt.
   - Bằng chứng trên `luyen/CAB-L01`: bắt đúng `CAB-L01-009` (`cab_9004`, `142-159`), 0 cờ nhầm trên ca đeo kính `CAB-L01-005` (`cab_9002`).
3. **Code điểm cộng Nhóm (+2) (`tuychon_dms_mar_kich_ban` trong `src/kiem_cabin.py`)**:
   - Kiểm `mar_vs_nhan` (MAR môi trong `>= 0.60` liên tục `>= 10` frame nhưng `mouth != yawn`; không cờ nhầm clip nói chuyện `cab_1005` có MAR `<= 0.295`) và `lech_kich_ban` (đối chiếu `su_kien_ky_vong` trong `kich_ban.csv`, cờ cấp clip `vi_tri` rỗng).
4. **Xác nhận cờ DMS trên `lo/CAB-B01` & lập `ket-qua/issue_list.csv`**:
   - Chạy `xem.py ear` và `xem.py dms`, lưu ảnh kiểm chứng trong `ket-qua/issue/` và xác nhận 6 issue (mã nguồn Anh `I-001`…`I-006`, sau gộp là **I-030…I-035**, truy vết tại `ket-qua/long/t23/doi_ma_issue.csv`) gồm: `cab_1003` (`154-171`, `230-277`), `cab_1004` (`92-109`), `cab_1001` (`226-288`), `cab_1007` (`156-185`), `cab_1008` (`126-173`).
5. **Chủ trì quy tắc AI (`ket-qua/prompt_ai.md`)**:
   - Trình bày đầy đủ prompt 4 phần cho `ear_vs_nhan`, 5 điểm sửa/hoàn thiện được ghi trong hồ sơ AI hiện tại (gồm bổ sung đứt frame và bằng chứng riêng từng mắt từ review Long), và kết quả thử nghiệm đạt 5/5 ca sai ra cờ và 5/5 ca đúng ra 0 cờ (không dán ảnh mặt hay dữ liệu thật vào AI).

## Điều rút ra

- **Một cờ bắt buộc phải mở ảnh kiểm tay ("cờ đúng nhưng sửa khác chỗ")**: Ca **I-030** (mã nguồn Anh `I-001`) trên `cab_1003` đoạn frame `154-171` bị script gắn cờ `ear_vs_nhan` (chỉ `mattrai` có EAR TB `0.040 < 45%` mức mở `0.210`). Nếu tin mù quáng vào cờ và sửa hàng loạt `eye=open` → `eye=closed`, ta sẽ phá hỏng nhãn đúng. Khi mở ảnh `ket-qua/issue/xem_cab_1003_f162.png` và đồ thị `xem_cab_1003_ear.png`, thấy rõ cả hai mắt tài xế đang mở bình thường, nhưng tròng kính bên trái ảnh bị một đốm lóa trắng làm sập các điểm landmark Bài 3 (14–21). Vì vậy quyết định đúng là **giữ nguyên `eye=open`** và **sửa lại tọa độ landmark mắt trái**.
- **Lỗi có thể bị bỏ lọt nếu chỉ dựa vào script**: Các đoạn ngáp ngắn hơn 10 frame hoặc bị che khẩu trang (`mouth=occluded`, các điểm môi `outside=1`) không tính được MAR, nên không thể phát hiện bằng `mar_vs_nhan`. Để giảm rủi ro bỏ lọt, cần kết hợp kiểm tay ngẫu nhiên mẫu ngoài cờ (đặc biệt trên clip đeo khẩu trang/kính) trước khi chốt quyết định lô.

## Kiểm chéo và trạng thái bản tích hợp

Long đã review sự kiện/EAR/MAR và prompt AI tại `ket-qua/long/review/REVIEW.md`, bổ sung năm test biên và sửa mô tả EAR gộp để giữ baseline/ngưỡng/đoạn riêng từng mắt. Bản tích hợp f62289e có 57 test đạt, CAB-B01 71 cờ, 58 issue (55 lỗi thật, 3 hợp lệ); không suy ra điểm CAB-B01 từ đáp án luyện. Theo phản hồi Quốc Anh do Trà cung cấp, Quốc Anh đã kiểm chéo Bài 3, 58 issue và các mẫu bổ sung, thống nhất chỉ sửa frame 180 của I-056 và giữ I-057 hợp lệ. Trà đã xác nhận Coach chấp thuận cách thay thế hai đoạn DMS ở T22; giới hạn phạm vi mẫu vẫn được giữ; báo cáo cá nhân, Ô 5 và việc nộp LMS do chủ tài khoản tự xác nhận.
