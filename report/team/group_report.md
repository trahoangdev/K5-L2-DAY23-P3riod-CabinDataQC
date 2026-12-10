# Hồ sơ gói dữ liệu cabin GĐ2 — Ô 4: QC CAB-B01

Người tổng hợp: Hoàng Trọng Trà — 2A202603342, có Codex hỗ trợ. Đồng chủ trì/rà soát: Hoàng Quốc Chung — 2A202604039. Nhóm P3riod, K5-L2. Ngày 2026-12-09 (GMT+7). Guideline: Day21-DMS, Day22-OMS và quy ước Day23 trong repo.

## 1. Máy quét gì

| Phần | Phạm vi | Cờ | Cờ cao |
| --- | --- | ---: | ---: |
| Hồ sơ | 354 dòng manifest; phiếu, người, chia tập và 15 ô ma trận | 29 | 26 |
| DMS | 8 clip, 2.880 frame, 11 sự kiện, 143.695 dòng face points | 22 | 15 |
| OMS | 40 ảnh, 264 annotation COCO, 1.632 dòng pose | 20 | 10 |
| Tổng | [Report chính](../../ket-qua/report_CAB-B01.csv), đúng 7 cột | **71** | **51** |

CAB-L01 có 46 cờ; precision/recall bắt buộc 100%/100% (26/26), 40/40 điểm script thử. Phần cộng precision 50%, recall 100% (5/5). Cờ lặp nguyên nhân phiếu không phải lỗi độc lập. Không có đáp án CAB-B01 để công bố precision/recall hoặc điểm lô chấm. Chạy lại theo README bằng checker và grader đi kèm repo.

## 2. Phần đã xác nhận và cách chọn

[Issue list](../../ket-qua/issue_list.csv) có **58 dòng: 55 loi_that, 3 hop_le**, gồm 29 hồ sơ, 13 DMS, 16 OMS. Mỗi dòng có bảng/khóa/cột hoặc ảnh, điều khoản, quyết định, hành động và người xử lý.

| Phạm vi | Mã chung | Kết quả và nguồn xác nhận |
| --- | --- | --- |
| Hồ sơ Trà | I-001…029 | 29 lỗi thật; Chung đối chiếu trực tiếp bảng gốc và kiểm chéo trên cd2422d, theo phản hồi do Trà cung cấp |
| DMS Anh | I-030…035 | 6 lỗi thật; ảnh và kết luận Anh bàn giao; Long review sự kiện/EAR/MAR và prompt AI tại ed631ef |
| OMS Chung | I-036…051 | 14 lỗi thật, 2 hợp lệ; Chung mở ảnh và bàn giao 16 crop; đủ **10/10 OMS cao I-036…045** |
| Bài 3 Long | I-052…058 | 6 lỗi thật, 1 hợp lệ; Quốc Anh tự mở bảy crop và đối chiếu CSV, theo phản hồi do Trà cung cấp |

Tập cờ DMS/OMS có bằng chứng gồm 29 cờ: 26 lỗi thật, 3 hợp lệ; precision quan sát **26/29 ≈ 89,7%** trong tập được chọn. Tập này ưu tiên toàn bộ OMS cao và mẫu các quy tắc cần kiểm, không ngẫu nhiên và không đại diện toàn lô. 29 hồ sơ là đối chiếu bảng, không phải 29 lần mở ảnh; không dùng 55/58 làm precision ảnh.

Bài 3: I-052 đảo trái/phải; I-053 lặp ID 20/thiếu 21; I-054 Occ+Out; I-055 thiếu mày phải; I-056 nhảy môi; I-057 ngửa đầu hợp lệ; I-058 điểm ngoài mặt. I-056 chỉ sửa frame **180**: tâm môi 179=(633.82,436.03), 180=(676.73,422.51), 181=(633.59,435.53), nhảy khoảng 18% rộng mặt rồi trở về. Xem [179](../../ket-qua/issue/tra_review/xem_cab_1001_f179.png), [180](../../ket-qua/issue/tra_review/xem_cab_1001_f180.png), [181](../../ket-qua/issue/tra_review/xem_cab_1001_f181.png). I-057 giữ nhãn/điểm; không ép tư thế ngửa theo thứ tự dọc của mặt nhìn thẳng.

Lượt đối chiếu sơ đồ mô phỏng ban đầu có AI hỗ trợ được khai báo trong issue; Quốc Anh sau đó tự mở và kiểm chéo các mẫu nêu trên. Đây không phải tuyên bố mọi thành viên đã ký hoặc có review GitHub. Ảnh/video lab là mô phỏng, không có người thật. Yêu cầu hạn chế đưa ảnh vào AI trong mẫu repo vẫn được giữ minh bạch, không xóa lịch sử phương pháp ban đầu. Trường người xử lý là phân công sửa, không thay xác nhận đã sửa xong dữ liệu.

### Mẫu ngoài cờ

Có 22 ảnh OMS không cờ. Chọn có hệ thống năm ảnh cách đều trên danh sách tăng dần; Quốc Anh đã tự mở lại và xác nhận **chưa thấy lỗi bổ sung trong phạm vi năm ảnh**, theo phản hồi do Trà cung cấp:

| Ảnh | Bằng chứng | Kết luận trong mẫu |
| --- | --- | --- |
| 1 | [Ảnh 1](../../ket-qua/issue/tra_review/xem_oms_1.png) | Hai người lớn S1/S2, box/ghế/dây/pose phù hợp |
| 7 | [Ảnh 7](../../ket-qua/issue/tra_review/xem_oms_7.png) | Người lớn bế trẻ cùng S3 là ngoại lệ hợp lệ; child can_review=true |
| 16 | [Ảnh 16](../../ket-qua/issue/tra_review/xem_oms_16.png) | Hai người lớn S1/S2, nhãn và mặt nạ phù hợp |
| 29 | [Ảnh 29](../../ket-qua/issue/tra_review/xem_oms_29.png) | ann=198 có 5 điểm Visible và UNCERTAIN_SCOPE, belt=unknown do che; hợp lệ |
| 40 | [Ảnh 40](../../ket-qua/issue/tra_review/xem_oms_40.png) | Child S3/adult S4 bị che chân; can_review và belt phù hợp |

Cả **8/8 clip DMS có cờ**, không có clip hoàn toàn ngoài cờ. Mẫu thay thế là hai đoạn không cờ bên trong clip có cờ:

| Đoạn | Bằng chứng đủ 60 frame/đoạn | Kết quả trong phạm vi eye/mouth/sự kiện |
| --- | --- | --- |
| cab_1001:0–59 | [Contact sheet](../../ket-qua/issue/tra_review/cab_1001_0-59_all_frames.png) | Blink 24–26 dưới ngưỡng event; nhãn yawn bắt đầu 46 khớp event 46–103; chưa thấy lỗi bổ sung |
| cab_1002:270–329 | [Contact sheet](../../ket-qua/issue/tra_review/cab_1002_270-329_all_frames.png) | Blink 319–321 dưới ngưỡng event; mouth=closed phù hợp; chưa thấy lỗi bổ sung |

Quốc Anh đã tự mở cả hai contact sheet và đối chiếu. **Trà xác nhận Coach chấp thuận cách thay thế T22.** Vẫn ghi đúng **hai đoạn/120 frame**, không gọi thành hai clip ngoài cờ. Đây không phải kiểm toàn bộ 50 điểm từng frame hay toàn clip; không suy ra tỷ lệ lỗi lọt toàn lô bằng 0%.

## 3. Rủi ro và giới hạn

Script có thể lọt box lỏng, người/nhãn thiếu hẳn, nhãn sai nhưng hình học hợp lệ, sự kiện ngoài điều kiện hiện tại và danh tính ngoài mẫu regex. Tập mô phỏng và mẫu có chủ đích không đại diện ảnh cabin thực tế. EAR tự hiệu chuẩn có thể sai nếu đa số nhãn open sai; MAR có giới hạn khi che môi/thiếu điểm và ngưỡng 0.60 không bảo đảm cho mọi tư thế.

`thu_tu_doc` có thể báo nhầm khi ngửa đầu (I-057). `ghe_tre_khong_tre` có 5 cờ: theo kiểm của Chung, 4 ghế trống hợp lệ ở ảnh 10/18/37/39 (I-051/I-050 là hai đối chứng đã ghi trong issue list) và 1 sót trẻ thật ở ảnh 36 (I-048). Script không đọc pixel nên giữ mức thap và xem ảnh; không xóa cờ chỉ vì đa số hợp lệ.

Còn **13/71 cờ** ngoài tập 58 dòng (9 DMS, 4 OMS); không mặc định là lỗi thật. Hai cờ ảnh 18/39 được Chung xác nhận hợp lệ nhưng chưa có dòng riêng. Các phản hồi kiểm chéo được ghi nhận từ thành viên/Trà; chưa có xác nhận đã nộp LMS hoặc họp đủ bốn người.

## 4. Quyết định lô: HOLD

**Hold CAB-B01**, Chung đã rà soát và nhất trí, Quốc Anh cũng đồng ý theo phản hồi do Trà cung cấp. Lý do: thiếu phiếu I-003/I-017; phiếu đã rút hoặc chưa hợp lệ I-004…019, sai người I-007; lộ danh tính/vị trí/biển số I-001…002, I-027…029; synthetic trong test I-020…022; rò rỉ người P002 I-023; thiếu phủ I-024…026 (7/10, 0/10, 8/10). Kèm lỗi DMS **I-030…035, I-052…056, I-058** và OMS **I-036…049**, nhất là I-037 sai age ghế lái, I-041 mặt nạ phủ tay, I-045 thiếu pose, I-048 sót trẻ.

Trước chuyển khách: xử lý đồng ý và clip/nhãn liên quan, ẩn metadata, sửa chia tập/bù phủ, sửa nhãn theo bằng chứng, chạy lại QC và nghiệm thu phần bị ảnh hưởng. Giữ nguyên I-057 và I-050/I-051 hợp lệ. Các hành động mới là đề xuất cho bản vận hành; **không sửa lo/ hoặc luyen/ của bài**. Hold là kết luận chất lượng dữ liệu, không đòi sửa đầu vào lab để ép Release. Theo hướng dẫn mới của Coach do Trà cung cấp, đủ 4 CSV Ô 5 đã được đưa lên fork trong `local/`; mỗi thành viên tự rà báo cáo và tự nộp URL fork public trên LMS.
