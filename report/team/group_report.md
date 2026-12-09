# Hồ sơ gói dữ liệu cabin GĐ2 — Ô 4: QC tự động CAB-B01

Người tổng hợp: Hoàng Trọng Trà — 2A202603342, có Codex hỗ trợ. Đồng chủ trì/rà soát Ô 4: Hoàng Quốc Chung — 2A202604039. Ngày 2026-12-09 (GMT+7). Guideline: Day21-DMS, Day22-OMS và quy ước Day23 trong repo. Nền tích hợp: `ae5c10bb22eec392e0a676bba0b0d232950b90f6` của nhánh Long, gồm phần Trà/Anh/Chung.

Theo phản hồi kiểm chéo của Chung do Trà cung cấp, Chung đã tái tạo độc lập PR #1 tại `cd2422d`: 52/52 test đạt, CAB-L01 bắt buộc 100% precision/recall, CAB-B01 71 cờ và chênh lệch report (0, 0); validator đạt 58 issue, đủ 10/10 OMS cao, đầu vào không thay đổi. Chung đã đối chiếu trực tiếp 29 issue hồ sơ, rà Ô 4 và đồng ý quyết định Hold. Đây là ghi nhận phản hồi của Chung; các phần kiểm chéo khác và thống nhất của cả nhóm vẫn cần hoàn tất.

Theo phản hồi của Dương Quốc Anh — 2A202603286 do Trà cung cấp, Quốc Anh đã kiểm chéo đạt logic Bài 3 (T10/T16), bảng 58 issue và bảy cờ I-052…058 sau khi tự mở đủ bảy crop, đối chiếu CSV; xác nhận 6 lỗi thật/1 hợp lệ và chỉ sửa frame 180 ở I-056. Quốc Anh báo 52/52 test đạt, CAB-L01 40/40 điểm thử bắt buộc và bắt đủ 5/5 lỗi điểm cộng (không phải xác nhận điểm cộng cuối cùng của Coach). Quốc Anh cũng đã tự mở lại năm ảnh OMS và hai contact sheet DMS, xác nhận không thấy lỗi bổ sung trong phạm vi mẫu, đồng ý cách ghi giới hạn T22 và quyết định Hold. Đã nhận bàn giao Long kiểm chéo sự kiện/EAR/MAR và prompt AI tại ed631ef; xem cập nhật tích hợp bên dưới.

Nhận thêm hai commit Long `ddf5b2e`/`ed631ef`: review DMS và prompt AI của Anh, sửa bằng chứng EAR để giữ riêng số liệu mỗi mắt, thêm 5 test biên. Bản tích hợp hiện đạt **57/57 test**; vẫn 71 cờ CAB-B01 và 58 issue, chỉ thay mô tả `chi_tiet` của hai cờ EAR CAB-B01 (một cờ EAR CAB-L01). Phần bàn giao Long còn số 51/chờ kiểm là snapshot trước các xác nhận Chung/Anh; bản hiện tại giữ đủ 58 issue và kết quả kiểm chéo. Không sửa dữ liệu đầu vào. Trà đã xác nhận trong chat rằng Coach chấp thuận dùng hai đoạn DMS đã kiểm làm mẫu thay thế ở T22. Đây là chấp thuận cách thay thế, không đổi hai đoạn thành hai clip hoàn toàn ngoài cờ. URL fork và Ô 5 hiện chưa nộp theo thông tin Trà cung cấp.

## 1. Máy quét gì

| Phần | Phạm vi | Số cờ | Cờ cao |
| --- | --- | ---: | ---: |
| Hồ sơ | 354 dòng manifest; phiếu, người, chia tập và 15 ô ma trận | 29 | 26 |
| DMS | 8 clip, 2.880 frame, 11 sự kiện, 143.695 dòng face points | 22 | 15 |
| OMS | 40 ảnh, 264 annotation COCO, 1.632 dòng pose | 20 | 10 |
| Tổng | Report 7 cột do script hiện tại sinh | **71** | **51** |

Lô luyện CAB-L01: 46 cờ; precision/recall bắt buộc 100%/100% (26/26 lỗi), 40/40 điểm script thử. Phần cộng: precision 50%, recall 100% (5/5). Có cờ lặp nguyên nhân phiếu nên số cờ không phải số lỗi độc lập. Không có đáp án CAB-B01 để công bố precision/recall toàn lô chấm. Log tái chạy ở `ket-qua/tra/final/`.

## 2. Phần đã đối chiếu và cách chọn

`ket-qua/issue_list.csv` có **58 dòng: 55 loi_that, 3 hop_le**, gồm 29 hồ sơ, 13 DMS và 16 OMS. Mã nguồn được giữ trong `ket-qua/long/t23/doi_ma_issue.csv`:

| Nguồn | Mã chung | Phương pháp và kết quả |
| --- | --- | --- |
| Trà | I-001…029 | Đối chiếu bảng, khóa và cột gốc; 29 lỗi hồ sơ; đã kiểm chéo bởi Chung trên cd2422d |
| Anh | I-030…035 | 6 cờ DMS có kết luận và bằng chứng do Anh bàn giao; 6 lỗi thật |
| Chung | I-036…051 | 16 cờ OMS có kết luận và crop do Chung bàn giao; 14 lỗi thật, 2 hợp lệ |
| Bổ sung Bài 3 | I-052…058 | Lượt đầu có AI hỗ trợ; Quốc Anh đã tự mở bảy crop và đối chiếu CSV để kiểm chéo, xác nhận 6 lỗi thật, 1 hợp lệ |

Tất cả **10/10 OMS mức cao** có kết luận (I-036…045). Tập cờ DMS/OMS có bằng chứng gồm 29 cờ, 26 lỗi thật và 3 hợp lệ: precision quan sát **26/29 ≈ 89,7%** trong tập được chọn. Tập này ưu tiên OMS cao và các quy tắc cần kiểm, không ngẫu nhiên; không suy ra chất lượng toàn lô. 22 cờ đầu kế thừa kết luận kiểm của Anh/Chung, không phải 22 lần AI mở lại ảnh. 29 hồ sơ là đối chiếu bảng, có nhiều clip dùng chung phiếu; không tính thành 29 lần mở ảnh hoặc dùng 55/58 làm precision ảnh.

Bảy cờ Bài 3 đã mở frame đại diện và đối chiếu CSV toàn đoạn; riêng nhảy điểm đã mở cả 179/180/181. Kết quả chi tiết ở `ket-qua/long/issue_bai3_da_kiem.csv` và `ket-qua/tra/xac_nhan_bai3.json`. I-056 phải sửa điểm ở frame **180**, không sửa mù cả 180–181. I-057 là tư thế ngửa hợp lệ, giữ nhãn/điểm. `nguoi_xu_ly` là người được giao xử lý, không phải chữ ký đã review của người đó. Ảnh/video lab là sơ đồ mô phỏng, không có người thật; lượt kiểm bổ sung được ghi rõ trong từng dòng.

### Mẫu ngoài cờ

Quốc Anh đã tự mở lại đầy đủ các mẫu dưới đây và xác nhận kết quả theo phản hồi do Trà cung cấp. Đây là kiểm chéo phần mẫu đã chọn. Sau đó Trà xác nhận Coach đã chấp thuận cách thay thế hai đoạn DMS; T22 được ghi nhận hoàn thành theo cách thay thế đã chấp thuận, vẫn giữ đơn vị hai đoạn/120 frame và giới hạn phạm vi mẫu.

- OMS: chọn có hệ thống 5 ảnh **1/7/16/29/40** cách đều trong 22 ảnh không cờ. Đã đối chiếu sơ đồ, box, ghế, age/can_review, belt, mask và pose; **chưa thấy lỗi bổ sung trong 5 ảnh**. Bằng chứng và phạm vi ở `ket-qua/long/t23/mau_ngoai_co_CAB-B01.csv`. Các ngoại lệ hợp lệ gồm người lớn bế trẻ cùng S3, trẻ `can_review=true` và pose bị che có `UNCERTAIN_SCOPE`. Không diễn giải 0/5 thành tỷ lệ lỗi lọt toàn lô bằng 0%.
- DMS: **8/8 clip đều có cờ**, nên không có clip thỏa điều kiện gốc “clip không bị cờ”. Đã kiểm bổ sung đủ 60 frame cab_1001:0–59 và 60 frame cab_1002:270–329 qua hai contact sheet có số frame; đối chiếu eye/mouth và khoảng sự kiện, chưa thấy lỗi bổ sung trong phạm vi này. Các lần chớp mắt ngắn phù hợp nhãn và dưới ngưỡng sự kiện; đoạn ngáp bắt đầu 46 khớp event 46–103. Đây là hai đoạn không cờ bên trong clip có cờ, **không phải hai clip ngoài cờ; được dùng làm mẫu thay thế theo chấp thuận Coach do Trà xác nhận**. Xem `ket-qua/tra/mau_doan_dms_da_kiem.csv` và `kiem_ngoai_co_dms_toa_do.csv`.

## 3. Rủi ro và phần chưa thể kết luận

Script kiểm hình học và tính nhất quán; vẫn có thể lọt box lỏng, người/nhãn thiếu hẳn, nhãn sai nhưng hình học hợp lệ, sự kiện không được các điều kiện hiện tại bao phủ và danh tính ngoài các mẫu đã viết. Tập mô phỏng và mẫu có chủ đích không đại diện ảnh cabin thực tế. Quy tắc thứ tự dọc Bài 3 báo nhầm khi ngửa đầu (I-057); phải xem tư thế. Đồng ghế người lớn bế trẻ, ghế trẻ em có trẻ và can_review của trẻ không tự coi là lỗi.

Quy tắc OMS báo nhầm nhiều là `ghe_tre_khong_tre`: 5 cờ trên CAB-B01, theo đối chiếu của Chung gồm 4 ghế trẻ em trống hợp lệ ở ảnh **10, 18, 37, 39** (I-051 ở ảnh 10 và I-050 ở ảnh 37 là hai đối chứng đã ghi trong issue list), và 1 lỗi sót nhãn trẻ thật ở ảnh **36, I-048**. Script không đọc pixel nên không phân biệt được ghế trống với trẻ bị thiếu box; giữ mức `thap` và kiểm trực quan qua ảnh, không xóa cờ chỉ vì đa số là hợp lệ. Ảnh 18/39 được ghi nhận theo phản hồi của Chung, chưa thêm thành dòng issue mới; số issue vẫn là 58.

Còn **13/71 cờ** ngoài tập 58 dòng trong issue list (9 DMS, 4 OMS); không mặc định chúng là lỗi thật. Trong đó, hai cờ ảnh 18/39 đã được Chung xác nhận hợp lệ như nêu trên nhưng chưa có dòng riêng trong issue list. Mẫu bổ sung DMS chỉ kiểm eye/mouth/sự kiện, không xác nhận toàn bộ 50 điểm mỗi frame. Kết luận CSV toàn đoạn về cấu trúc không tương đương mở từng frame. Điều kiện gốc clip hoàn toàn ngoài cờ không có mẫu phù hợp; Coach đã chấp thuận cách thay thế bằng hai đoạn theo xác nhận của Trà. Các phản hồi kiểm chéo đã được ghi nhận; chưa có bằng chứng xác nhận trình bày trên lớp, họp chốt đủ bốn người hoặc nộp LMS.

## 4. Quyết định lô: HOLD

**Hold lô CAB-B01**, đã được Chung rà soát và nhất trí, Quốc Anh cũng đồng ý theo phản hồi do Trà cung cấp, vì còn các lỗi chặn sử dụng dữ liệu: thiếu phiếu I-003/I-017; phiếu đã rút C021 tại I-004/I-005 và các dòng liên quan; sai người I-007; lộ danh tính/vị trí/biển số I-001…002 và I-027…029; synthetic trong test I-020…022; rò rỉ người P002 giữa train/test I-023; thiếu phủ ma trận I-024…026 (7/10, 0/10, 8/10). Đạt chỉ số lô luyện không đủ căn cứ Release lô chấm.

Các lỗi nhãn DMS cần xử lý gồm **I-030…035, I-052…056 và I-058**; I-057 là tư thế ngửa hợp lệ. Các lỗi OMS cần xử lý gồm **I-036…049**, đặc biệt **I-037** (nhãn trẻ sai ở ghế lái), **I-041** (mặt nạ dây phủ bàn tay), **I-045** (thiếu skeleton pose) và **I-048** (sót nhãn trẻ trong ghế trẻ em). I-050/I-051 là đối chứng hợp lệ, giữ nguyên.

Trước khi chuyển khách: xử lý phiếu và các clip/nhãn liên quan theo trạng thái đồng ý, ẩn danh tính/metadata, sửa chia tập và bù phủ đúng mục tiêu; sửa các lỗi nhãn DMS/OMS theo bằng chứng, đặc biệt I-052…056/I-058. Giữ nguyên I-057 và hai đối chứng OMS hợp lệ. Chỉ thực hiện xử lý trên bản vận hành riêng; **giữ nguyên `lo/` và `luyen/` của bài**. Hiện mới có đề xuất hành động, chưa tuyên bố dữ liệu đã được sửa.

Sau xử lý cần chạy lại checker, soát issue, kiểm mẫu bổ sung và nghiệm thu phần bị ảnh hưởng. Các kết quả kiểm chéo và cách thay thế T22 đã được ghi nhận. Nhóm rà bản cuối, chốt hồ sơ và đưa bản đã kiểm vào main trước khi nộp URL fork. Ô 5 và URL fork do từng thành viên tự nộp trên LMS.
