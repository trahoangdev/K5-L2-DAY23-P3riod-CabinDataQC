# Nhờ trợ lý AI viết quy tắc kiểm — TODO-4 (`ear_vs_nhan`) & Nhóm (+2) (`mar_vs_nhan`)

- **Người thực hiện**: Dương Quốc Anh (`2A202603286`) · Nhóm **P3riod** (`K5-L2`)
- **Quy tắc áp dụng**: `ear_vs_nhan` (TODO-4 — đối chiếu EAR từng mắt với nhãn `eye=open` theo ngưỡng riêng của từng clip)
- **Phạm vi bộ 5 sai / 5 đúng**: kiểm quy tắc EAR. MAR/kịch bản được review và thử riêng, không diễn giải bộ EAR này thành 10 ca thử MAR.
- **Cam kết bảo mật dữ liệu**: Tuyệt đối không dán ảnh mặt, video, hay dữ liệu thật vào trợ lý AI; chỉ cung cấp schema cột và tọa độ điểm giả định (synthetic) đã giả danh hóa.

---

## 1. Prompt 4 phần đã gửi cho trợ lý AI

1. **Dữ liệu vào**:
   - `dms/frames.csv` gồm các cột `clip, frame, eye, mouth, head, gaze, can_review` (tốc độ 30 fps; khoảng `start-end` tính cả hai đầu).
   - `dms/face_points.csv` gồm các cột `clip, frame, point_id, x, y, occluded, outside`.
   - Đã có sẵn các hàm tiện ích trong `src/cabin_chuan.py`: `ear_mat(diem, mat)` (tính EAR mắt 8 điểm bằng 6 điểm), `runs(day_bool)` (trả về danh sách đoạn `(start, end)` liên tiếp `True`), và hàm `diem_dung_duoc(L, clip, frame)` lọc bỏ điểm `outside == "1"` hoặc thiếu tọa độ. Bản hiện tại dùng `doan_lien_tiep(rows, conds)` trong `src/kiem_cabin.py` để tách đoạn theo số frame thực tế tăng đúng 1; chỉ số hàng kề nhau chưa đủ chứng minh frame liên tục.
2. **Quy tắc (chép nguyên từ guideline Day 21 & Day 23, không để AI đoán)**:
   - Mắt trái theo ảnh (`mattrai`): điểm 14–21, khoé `(14, 18)`, 2 cặp đứng `(15, 21)` và `(17, 19)`.
   - Mắt phải theo ảnh (`matphai`): điểm 22–29, khoé `(22, 26)`, 2 cặp đứng `(23, 29)` và `(25, 27)`.
   - Mức "mắt mở" (baseline) của **từng clip và từng mắt** = **trung vị (`statistics.median`)** các giá trị EAR ở các frame có `eye == "open"` của chính clip đó. Tuyệt đối không dùng ngưỡng cứng `0.2`.
   - Gắn cờ mọi đoạn liên tục `>= 5` frame có `eye == "open"` nhưng `EAR < 0.45 * baseline` (xét riêng từng mắt).
3. **Kết quả ra**:
   - Gọi `flag("dms", clip, f"{f0}-{f1}", "ear_vs_nhan", "cao", "DMS × Bài 3", chi_tiet)` để ghi vào `ket-qua/report_CAB-B01.csv` đúng 7 cột `phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet`.
4. **Ràng buộc**:
   - Chỉ dùng thư viện chuẩn Python (`math`, `statistics`, `csv`) và các hàm có sẵn trong `cabin_chuan.py`.
   - Viết gọn trong hàm `todo4_dms_ear(L)`, không đọc ảnh/video, không sửa dữ liệu gốc.

---

## 2. Những chỗ phải rà soát và sửa lại từ code AI viết

Sau khi nhận code nháp từ AI và chạy thử trên bộ test giả định + lô luyện `CAB-L01`, nhóm đã phát hiện và sửa các điểm sau. Mục 4–5 là bổ sung trong lần kiểm chéo hiện tại:

1. **Sửa lỗi cờ trùng khi cả hai mắt cùng nhắm**:
   - *Code AI ban đầu*: Lặp `for mat in ("mattrai", "matphai")` và gọi `flag(...)` độc lập cho mỗi mắt. Khi cả hai mắt cùng nhắm trong `cab_9004` (frame `142-159`) hoặc `cab_1004` (`92-109`), script sinh **2 dòng cờ trùng vị trí** (làm tăng số cờ dư thừa khi kiểm tay).
   - *Đã sửa*: Vẫn tính baseline và tìm đoạn `>= 5` frame **riêng cho từng mắt** (để không bỏ sót ca lóa kính 1 bên mắt như `cab_1003` frame `154-171`), sau đó **gộp các đoạn giao nhau** giữa `mattrai` và `matphai` thành 1 cờ duy nhất và ghi rõ `mattrai+matphai` hoặc `mattrai` ở cột `chi_tiet`.
2. **Sửa lỗi lấy chỉ số mảng thay cho số frame thực tế**:
   - *Code AI ban đầu*: Dùng trực tiếp chỉ số `i0, i1` từ `runs(thap)` để xuất `f"{i0}-{i1}"`. Nếu `frames.csv` bị thiếu frame hoặc không đánh số từ `0`, vị trí frame sẽ bị lệch.
   - *Đã sửa*: Ánh xạ lại `f0, f1 = int(rows[i0]["frame"]), int(rows[i1]["frame"])` để luôn xuất đúng số frame trong `frames.csv`.
3. **Bổ sung kiểm tra `ear_mo` rỗng**:
   - *Code AI ban đầu*: Gọi thẳng `statistics.median(ear_mo)` sẽ ném `StatisticsError` nếu một clip không có frame nào `eye=open` có đủ điểm mắt.
   - *Đã sửa*: Thêm `if not ear_mo: continue` trước khi tính trung vị.

4. **Tách đoạn khi thiếu số frame** (bản sửa của Anh, `a672c7c`):
   - Hai hàng kế nhau có frame 2 và 50 không tạo thành đoạn liên tục. Chỉ đổi chỉ số hàng sang số frame ở đầu/cuối vẫn chưa xử lý lỗi này.
   - Dùng `doan_lien_tiep` cho TODO-3, TODO-4 và MAR; chỉ nối khi frame sau bằng frame trước + 1. Chỉ gộp các đoạn EAR của hai mắt khi chúng giao nhau, không gộp vì hai đoạn sát nhau.
   - Ba test `test_missing_frame_gap_splits_todo3_events`, `test_missing_frame_gap_splits_todo4_ear`, `test_missing_frame_gap_splits_mar` kiểm cả trường hợp ngắn không cờ và đoạn sau đủ dài phải có cờ đúng vị trí.

5. **Giữ bằng chứng riêng của từng mắt sau khi gộp cờ EAR** (kiểm chéo của Long):
   - Bản trước giữ tên cả hai mắt nhưng chỉ giữ EAR trung bình và baseline của mắt đầu tiên. Điều kiện phát hiện vẫn tính riêng từng mắt, nhưng diễn giải đó có thể gây hiểu sai khi baseline hai mắt khác nhau.
   - `chi_tiet` hiện giữ đoạn frame, EAR trung bình, mức mở và ngưỡng riêng của từng mắt. Không thay đổi điều kiện gắn cờ hoặc sửa nhãn dữ liệu.
   - Test `test_merged_ear_evidence_retains_each_eye_baseline_and_interval` dùng baseline trái 0.30, phải 0.20, hai đoạn thấp giao nhau 10–15/13–19: tạo một cờ 10–19 và giữ đủ hai bộ số liệu. Test thất bại trên bản cũ và đạt sau khi sửa.

---

## 3. Bộ thử kiểm chứng (5 ca SAI cố ý + 5 ca ĐÚNG)

Tất cả 10 ca thử đều dùng tọa độ giả định (không dùng ảnh mặt hay dữ liệu thật) và được chạy trực tiếp với `todo4_dms_ear(L)`:

### A. 5 ca SAI cố ý (kỳ vọng: **5/5 ra cờ**)

| # | Mô tả ca thử giả định | Kỳ vọng | Kết quả script | Trạng thái |
|---|---|---|---|---|
| S1 | Cả 2 mắt `eye=open`, baseline EAR = `0.30`, đoạn frame `10-15` (6 frame) cả 2 mắt tụt EAR = `0.05` (`< 0.135`) | 1 cờ (`10-15`) | 1 cờ `ear_vs_nhan` (`10-15`, `mattrai+matphai`) | Đạt |
| S2 | Người đeo kính: baseline EAR = `0.20`, đoạn frame `20-26` (7 frame) mắt trái lóa kính tụt EAR = `0.04` (`< 0.09`), mắt phải bình thường (`0.20`) | 1 cờ (`20-26`) | 1 cờ `ear_vs_nhan` (`20-26`, `mattrai`) | Đạt |
| S3 | Chỉ mắt phải tụt EAR = `0.06` trong đúng biên tối thiểu 5 frame (`5-9`), baseline = `0.28` (`< 0.126`) | 1 cờ (`5-9`) | 1 cờ `ear_vs_nhan` (`5-9`, `matphai`) | Đạt |
| S4 | Một clip có 2 đoạn sai tách rời (`4-9` và `20-25`) đều `eye=open` với EAR = `0.05` (baseline `0.28`) | 2 cờ (`4-9`, `20-25`) | 2 cờ `ear_vs_nhan` (`4-9`, `20-25`) | Đạt |
| S5 | Frame đánh số không bắt đầu từ 0 (`100..129`), đoạn `112-118` (7 frame) `eye=open` nhưng EAR = `0.04` | 1 cờ (`112-118`) | 1 cờ `ear_vs_nhan` (`112-118`) | Đạt |

**Tổng kết bộ SAI**: **5/5 ca ra đúng cờ** (đúng vị trí frame, không cờ trùng).

### B. 5 ca ĐÚNG hợp lệ (kỳ vọng: **0/5 ra cờ**)

| # | Mô tả ca thử giả định | Kỳ vọng | Kết quả script | Trạng thái |
|---|---|---|---|---|
| D1 | Người đeo kính: `eye=open` suốt 30 frame với EAR thấp đều `0.19`–`0.21` (bẫy ngưỡng cứng `0.2`) | 0 cờ | 0 cờ | Đạt |
| D2 | Chớp mắt ngắn: `eye=open` nhưng EAR tụt `0.05` chỉ trong **4 frame** (`10-13`, nhỏ hơn ngưỡng `5` frame) | 0 cờ | 0 cờ | Đạt |
| D3 | Nhắm mắt được gán đúng nhãn: đoạn `10-25` có EAR = `0.04` nhưng nhãn đã là `eye=closed` (không phải `open`) | 0 cờ | 0 cờ | Đạt |
| D4 | Mắt bị che/ngoài khung hình: đoạn `10-20` điểm mắt có `outside=1` (`ear_mat` trả `None`), `eye=open` | 0 cờ | 0 cờ | Đạt |
| D5 | Hai mắt tụt EAR ngắn lệch nhau (mắt trái `10-12` = 3 frame, mắt phải `13-15` = 3 frame; không mắt nào đạt `>= 5` frame) | 0 cờ | 0 cờ | Đạt |

**Tổng kết bộ ĐÚNG**: **0 cờ nhầm trên 5/5 ca hợp lệ**.

---

## 4. Kết quả kiểm chứng trên lô luyện `CAB-L01` và lô chấm `CAB-B01`

- Trên `luyen/CAB-L01`: bắt trúng `CAB-L01-009` (`cab_9004`, `142-159`), **0 cờ nhầm** trên ca đeo kính `CAB-L01-005` (`cab_9002`, EAR mở ~`0.21`).
- Trên `lo/CAB-B01`: phát hiện đúng 2 ca `ear_vs_nhan`:
  - `cab_1003` (`154-171`, chỉ `mattrai`): mở `xem_cab_1003_f162.png` xác nhận **lóa kính làm sập điểm Bài 3** (`eye=open` đúng).
  - `cab_1004` (`92-109`, `mattrai+matphai`): mở `xem_cab_1004_f100.png` xác nhận **mắt nhắm thật bị gán sai nhãn `eye=open`**.
