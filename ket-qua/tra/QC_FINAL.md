# Kiểm bổ sung và tổng hợp QC — 2026-12-09 (GMT+7)

Trà tiến hành kiểm các phần còn lại. Đối chiếu trực quan **sơ đồ mô phỏng** của lab và CSV; không có người thật trong ảnh/video. Kết quả tổng hợp để nhóm kiểm chéo ở [Ô 4](../../report/team/group_report.md).

## Cập nhật kiểm chéo của Quốc Anh

Theo phản hồi Dương Quốc Anh do Trà cung cấp: đã kiểm chéo đạt T10/T16, bảng 58 issue, tự mở đủ bảy crop Bài 3 và đối chiếu CSV, xác nhận 6 lỗi thật/1 hợp lệ. I-056 chỉ sửa frame 180, frame 181 trở lại bình thường; I-057 ngửa đầu hợp lệ. Quốc Anh cũng tự mở năm ảnh OMS 1/7/16/29/40 và hai contact sheet DMS cab_1001:0–59, cab_1002:270–329, xác nhận 0 lỗi bổ sung trong phạm vi mẫu, đồng ý cách ghi giới hạn T22 và Hold. Sau đó Trà xác nhận Coach đã chấp thuận cách thay thế hai đoạn DMS ở T22; ghi nhận theo chấp thuận này, không đổi đơn vị đoạn thành clip. Phương pháp của lượt kiểm ban đầu và bằng chứng dưới đây được giữ để truy vết.

## Nhận review DMS của Long

Đã tích hợp nhánh Long ed631ef (bản sửa code ddf5b2e) với các xác nhận trên nhánh Trà e954719. Long đã bàn giao review sự kiện/EAR/MAR và prompt AI của Anh, bổ sung năm test biên. Bản sửa giữ bằng chứng riêng của từng mắt trong cờ EAR gộp: đoạn, EAR trung bình, baseline, ngưỡng. Chỉ mô tả EAR thay đổi, không đổi điều kiện phát hiện hoặc số/vị trí cờ. Trạng thái 51 issue/chờ kiểm trong `ket-qua/long/review/` là snapshot nhánh Long trước khi nhận kiểm chéo; bản hiện tại giữ 58 issue và các xác nhận Chung/Anh.

## Bảy cờ Bài 3

| Mã mới / gốc | Đối tượng; frame mở | Kết luận và hành động |
| --- | --- | --- |
| I-052 / LONG-001 | cab_1002; 45 | Lỗi thật: trái/phải mắt và mày đảo theo ảnh trong đoạn 30–60; sửa ID theo nhóm đúng |
| I-053 / LONG-002 | cab_1005; 204 | Lỗi thật: lặp ID 20, thiếu 21 trong 200–209; phục hồi ID đúng, không xóa điểm mù |
| I-054 / LONG-003 | cab_1006; 225 | Lỗi thật: điểm 27 ở trong mặt/mắt nhưng occluded=outside=1; xem từng frame 220–230 trước sửa trạng thái |
| I-055 / LONG-004 | cab_1006; 50 | Lỗi thật: mày phải vẫn thấy nhưng thiếu ID 5–9 trong 20–80; bổ sung skeleton |
| I-056 / LONG-005 | cab_1001; 179/180/181 | Lỗi thật: môi trên ảnh ổn định nhưng điểm nhảy ở **180**, trở về ở 181; sửa 180 |
| I-057 / LONG-006 | cab_1006; 155 | Hợp lệ: ngửa đầu, mũi cao hơn mắt theo phối cảnh; giữ nhãn/điểm đoạn 122–188 |
| I-058 / LONG-007 | cab_1007; 90 | Lỗi thật: điểm 11 vượt mép phải hộp mặt 78,3 px; sửa điểm, không nới hộp mù; giữ mouth=occluded do khẩu trang |

Đã kiểm CSV toàn đoạn cho các điều kiện cấu trúc; không nói đã mở từng frame của bảy đoạn. Sáu ảnh đại diện lấy từ bằng chứng Long đã xuất; riêng nhảy điểm mở cả ba frame bổ sung. Kết luận, tọa độ và đường dẫn ở [issue đã kiểm](../long/issue_bai3_da_kiem.csv), [JSON đối chiếu](xac_nhan_bai3.json). Tệp tên cũ `issue_bai3_cho_kiem.csv` nay chứa cùng bảy quyết định để tương thích; script xuất ảnh không ghi đè chúng về chờ kiểm.

## Mẫu ngoài cờ

Năm ảnh OMS 1/7/16/29/40 được lấy cách đều trên danh sách 22 ảnh không cờ, đã mở ảnh gốc/vẽ nhãn và đối chiếu thuộc tính/pose. Chưa thấy lỗi bổ sung trong phạm vi kiểm; đây không phải mẫu ngẫu nhiên đại diện. Bảng [kết quả OMS](../long/t23/mau_ngoai_co_CAB-B01.csv) ghi rõ các ngoại lệ bế trẻ, can_review và UNCERTAIN_SCOPE hợp lệ.

Đã mở hai contact sheet chứa đủ **120 frame**: cab_1001:0–59 và cab_1002:270–329, đối chiếu eye/mouth và sự kiện. Không thấy lỗi bổ sung trong phạm vi đó; không xác nhận toàn bộ face points. Xem [bảng đoạn](mau_doan_dms_da_kiem.csv) và [120 dòng dữ kiện](kiem_ngoai_co_dms_toa_do.csv). Contact sheet và năm ảnh OMS, ba frame nhảy điểm ở `ket-qua/issue/tra_review/`.

**Giới hạn T22:** cả 8/8 clip có cờ. Hai đoạn không cờ vẫn thuộc clip có cờ, không tương đương hai clip không cờ theo DoD gốc. Trà đã xác nhận Coach chấp thuận dùng hai đoạn làm mẫu thay thế, nên ghi nhận T22 đạt theo cách thay thế này; không ghi tỷ lệ lỗi lọt toàn lô bằng 0%.

## Kiểm tra tái tạo

Nền tích hợp ae5c10b; cập nhật từ nhánh Trà e954719 và nhánh Long ed631ef, có bản sửa bằng chứng EAR ddf5b2e. Logic phát hiện không đổi; script xuất bằng chứng vẫn bảo vệ bảng quyết định đã chốt. Log ở [final](final/kiem_tra.json):

- `python -X utf8 -m unittest discover -s tests -v`: **57/57 đạt**.
- Checker CAB-L01: 46 cờ; grader bắt buộc precision/recall 100%/100% (26/26), 40/40 điểm thử; phần cộng 50%/100% (5/5). Không áp dụng chỉ số này cho CAB-B01.
- Checker CAB-B01: **71 cờ**, khớp report nộp toàn bộ bảy cột và số lần lặp dòng.
- `python -X utf8 src/soat_issue.py`: **58 dòng đạt**, đủ 10/10 OMS cao, ảnh tồn tại trong checkout thật.
- Tái gộp **bốn nguồn** Trà/Anh/Chung/Long Bài 3 vào thư mục `out/final/`: khớp cả 11 cột của 58 issue và toàn bộ bảng mã. Dùng lệnh bốn nguồn trong [bàn giao Long](../long/BAN_GIAO.md), không dùng lệnh ba nguồn cũ.
- Cả 10 PNG bổ sung đọc/verify được; SHA-256 lưu trong JSON. `git diff origin/main -- lo luyen` không có thay đổi.

58 issue gồm 55 lỗi thật/3 hợp lệ; còn 13 cờ chưa có quyết định trong tập này. Kết luận **Hold** vì còn lỗi phiếu/chia tập/phủ/nhãn; các hành động sửa mới là đề xuất cho bản vận hành. Đầu vào lab được giữ nguyên. Hồ sơ và PR cần nhóm review; Ô 5 và LMS do từng thành viên tự xác nhận/nộp.
