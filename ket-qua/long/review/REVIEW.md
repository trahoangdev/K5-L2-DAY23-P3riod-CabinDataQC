> Ghi chú tích hợp của Trà: tài liệu này là snapshot nhánh Long ed631ef, trước khi nhận các xác nhận Chung/Anh trên nhánh Trà. Các số 51 issue và trạng thái T21/T22 chờ kiểm bên dưới được giữ để truy vết; trạng thái hiện tại là 58 issue, Bài 3 và mẫu đã được Quốc Anh kiểm chéo, T22 vẫn có giới hạn clip ngoài cờ. Xem [bàn giao hiện tại](../BAN_GIAO.md) và [Ô 4](../../../report/team/group_report.md).

# Kiểm chéo của Long · DMS, prompt AI và hồ sơ bàn giao

Phạm vi: `todo3_dms_su_kien_vs_frame`, `todo4_dms_ear`, `tuychon_dms_mar_kich_ban`, `ket-qua/prompt_ai.md`, T21–T23 và hồ sơ cá nhân. Bản sửa đứt frame của Anh `a672c7c` đã có trong nhánh Long; lần review này sửa bằng chứng EAR ở **ddf5b2e**. Người dùng tự chuyển phản hồi cho Anh/Trà/Coach; chưa gửi tin qua công cụ.

## Review sự kiện / EAR / MAR

- Điều kiện sự kiện đã đối chiếu: `eyes_closed` không chứa `eye=open`; yawn/phone cần ít nhất 50% frame khớp; nhãn→sự kiện dùng ngưỡng 16/30/30 frame. Kiểm giá trị đủ eye/mouth/head/gaze và chồng lấn cùng loại tính cả hai đầu. Biên 14/30 phải cờ, 15/30 hợp lệ; eye=closed 15 frame chưa đủ, 16 frame đủ.
- EAR dùng trung vị của từng clip và từng mắt, ngưỡng thấp hơn 45%, tối thiểu 5 frame. Đúng bằng 45% không cờ; thiếu toàn bộ baseline không làm script lỗi. Ba test đứt frame và kiểm gộp đoạn giao nhau đạt.
- MAR dùng ngưỡng đã chọn 0.60, ít nhất 10 frame không phải yawn. Đúng 0.60/10 frame có cờ, 9 frame hoặc MAR 0.599 không cờ. Đây là ngưỡng thực nghiệm của nhóm, không phải hằng số bảo đảm cho mọi người/tư thế. Số sự kiện kịch bản dùng cờ cấp clip, vị trí trống.
- **Phát hiện đã sửa:** sau khi gộp EAR hai mắt, cột `chi_tiet` trước đây dùng baseline/EAR trung bình của mắt đầu tiên để mô tả cả đoạn. Test với baseline trái 0.30, phải 0.20 và đoạn thấp giao nhau 10–15/13–19 đã tái hiện sai sót. Nay cờ 10–19 giữ đủ khoảng, EAR trung bình, mức mở và ngưỡng của từng mắt; điều kiện phát hiện không đổi.
- Mỗi cờ vẫn là câu hỏi kiểm tay. Mức mở tự hiệu chuẩn có thể không đáng tin nếu đa số nhãn `eye=open` trong clip sai; MAR không xử lý tốt môi bị che/thiếu điểm. Khoảng sự kiện đảo được checker cơ bản gắn cờ; bước kiểm độ phủ có chuẩn hóa khoảng để tránh thêm cờ trùng, không có nghĩa annotation đảo đã hợp lệ.

## Review `prompt_ai.md`

Đủ bốn phần: dữ liệu vào, quy tắc, kết quả ra, ràng buộc. Có 5 ca sai và 5 ca đúng được chạy trong `test_prompt_ai_5_error_and_5_valid_ear_cases`: 5/5 ca sai phát hiện đúng vị trí, 5/5 ca đúng không cờ. Tổng bộ sai tạo 6 cờ vì S4 có hai đoạn sai độc lập; không diễn giải là phải có đúng 5 dòng report.

Đã bổ sung quy tắc số frame liên tục, bản sửa của Anh, và test bằng chứng từng mắt sau khi gộp. Đã ghi rõ bộ 5+5 thuộc EAR; không dùng nó để tuyên bố đã có 10 ca thử MAR. Không thêm ảnh mặt/video vào AI; review này chỉ đọc code, nhãn và tọa độ, ảnh được xuất local cho người kiểm.

## Kết quả chạy và report tái tạo

- **57/57 test đạt**, log `tests.txt`; gồm 52 test trước và 5 test kiểm chéo mới.
- CAB-L01: 46 cờ, phần bắt buộc precision/recall **100% (26/26)**, 40/40 điểm script thử. Điểm cộng precision 50%, recall 100%; không suy ra chất lượng CAB-B01 từ đáp án luyện. Log `grader_CAB-L01.txt`.
- CAB-B01: **71 cờ**, hoso 29 / dms 22 / oms 20. Số cờ, loại, vị trí, mức và bài không thay đổi sau review. Chỉ `chi_tiet` của 2 cờ EAR CAB-B01 và 1 cờ EAR CAB-L01 được cập nhật. Các report đã xuất lại đồng bộ; xem `report_changes.json`.
- **51 issue** vẫn hợp lệ: 49 `loi_that`, 2 `hop_le`, đủ **10/10 OMS cao**, không trùng cờ, không thiếu đường dẫn ảnh. Log `soat_issue.txt`. Mã giữ nguyên I-001..I-051, bảng đổi mã vẫn ở `../t23/doi_ma_issue.csv`.

## T21–T23: bằng chứng và phần cần Anh chốt

| Phần | Đã kiểm được bằng máy | Phần chưa chốt |
| --- | --- | --- |
| T21 · 7 cờ Bài 3 | Mã LONG-001..007, vị trí, crop/frame và tọa độ khớp report; có thêm ảnh 179/181 cho LONG-005 để so trước–sau | Anh/Long mở ảnh, điền `loi_that`/`hop_le`, việc cần làm và người/ngày xác nhận; hiện chưa có kết luận được cung cấp |
| T22 · 5 OMS | Ảnh 1/7/16/29/40 không có cờ trong report hiện tại, đường dẫn hợp lệ | Ghi kết quả kiểm tay; còn trống số lỗi, chưa có tỷ lệ lỗi lọt |
| T23 · tổng hợp | Định dạng, độ phủ, mã, đường dẫn của 51 dòng đều đạt; I-030..035 là DMS Anh, I-036..051 là OMS Chung | Chưa đóng băng hồ sơ chung khi T21/T22/Ô 4 còn chờ; không đưa 7 dòng chưa xác nhận vào số đã kiểm |

Hai file cần Anh trả kết luận:

1. `ket-qua/long/issue_bai3_cho_kiem.csv` (11 cột): điền quyết định, việc cần làm, người/ngày xác nhận trong ghi chú. Giữ LONG-xxx và đường dẫn để Long cấp mã I-xxx sau khi có xác nhận. Không chỉnh dữ liệu `lo/` hoặc `luyen/` để xử lý issue của lab.
2. `ket-qua/long/t23/mau_ngoai_co_CAB-B01.csv`: ghi số lỗi và mô tả bằng chứng sau khi xem. Không điền 0 nếu chưa xem.

Không có chữ ký/quyết định kiểm tay của Anh trong repo tại lần review này; chưa thể báo T21 hoặc T22 đã đạt. Với LONG-006 (head=up), cần phân biệt tư thế ngửa hợp lệ với lỗi điểm; LONG-007 cần phân biệt sai hộp với sai điểm; LONG-005 cần so 179/180/181 để chọn chỗ sửa.

## T22: câu hỏi gửi Coach, chưa đánh dấu đạt

> Coach cho nhóm hỏi cách nghiệm thu T22: bản script tích hợp gắn cờ 8/8 clip DMS nên không có clip hoàn toàn ngoài cờ. Nhóm đã xem hai đoạn không cờ cab_1001:0–59 và cab_1002:270–329, nhưng hiểu rằng hai đoạn không tương đương hai clip ngoài cờ. Coach cho phép dùng các đoạn này làm mẫu thay thế, yêu cầu xem toàn clip/nguồn bổ sung, hay nghiệm thu bằng cách khác? Xin xác nhận đơn vị và mẫu số nếu tính tỷ lệ lỗi lọt. Nhóm giữ T22 chưa đạt đến khi được hướng dẫn.

Việc hai đoạn đã được xem là thông tin người dùng cung cấp; chưa có người/ngày xem, kết luận chi tiết hoặc phản hồi Coach trong repo. Không đổi thành hai clip hợp lệ, không suy ra 0 lỗi/0%, không tự đánh dấu nghiệm thu. 5 OMS cũng vẫn chờ kết quả kiểm tay. Ô 4 chưa được điền thay Chung hoặc chốt quyết định lô.

## Rà báo cáo cá nhân và Ô 5

| Người | Kết quả rà | Phần chủ báo cáo cần xác nhận |
| --- | --- | --- |
| Long | Đã cập nhật số liệu hiện tại, kết quả review và trạng thái T21/T22/T23; giữ nội dung người dùng đã sửa, có bản trước review trong local | Tự đọc, xác nhận nội dung và tự chấm Ô 5 |
| Anh | Có MSSV, phần việc, bằng chứng và bài học; code/prompt đã review | Cập nhật `runs` sang helper mới, mã cũ I-001..006 sang I-030..035 hoặc ghi là mã nguồn; làm rõ số test 11/11 là snapshot nào |
| Chung | Có đủ thông tin và bằng chứng OMS; nguồn 16 dòng đã giữ nguyên kết luận | Phân biệt số cờ với số nguyên nhân: 10 cờ nâng cao gồm 6 cờ lỗi thật và 4 ghế trống, nhưng có 5 nguyên nhân thật do lỗi seat ảnh 15 có hai cờ; ghi rõ số test cũ là snapshot |
| Trà | Có thông tin, bằng chứng 29 cờ hồ sơ và phần còn chờ | Đánh dấu 34 cờ / recall 61,5% / 15 test là snapshot trước tích hợp; số hiện tại là 71 cờ / 100% bắt buộc / 57 test |

Không ký hoặc tự xác nhận báo cáo thay ba thành viên khác. Báo cáo cá nhân Long đã được cập nhật theo yêu cầu rà hồ sơ lần này; các chỉnh sửa trước của người dùng được lưu bản sao trong `local/review_long/bao_cao_Long_truoc_review.md`.

Ô 5 của Long ở `local/tu_cham_2A202604066.csv`: chỉ cập nhật minh chứng/việc cần làm Day 23; điểm tự chấm và các ngày chưa có lịch sử vẫn để cá nhân điền. Trên máy này chưa có Ô 5 của ba thành viên khác, không suy ra họ chưa làm trên máy riêng. Kiểm `git check-ignore` và danh sách file tracked để bảo đảm Ô 5 không lên Git. Chưa nộp LMS.

## Nội dung phản hồi để người dùng chuyển Trà

> Trà ơi, Long đã review sự kiện/EAR/MAR của Anh và prompt AI. Ba test đứt frame và bộ EAR 5 sai/5 đúng đạt; bổ sung 5 test biên, tổng 57/57. Có sửa phần bằng chứng cờ EAR gộp hai mắt ở ddf5b2e: giữ riêng baseline/ngưỡng/EAR trung bình/đoạn của từng mắt; không đổi điều kiện phát hiện. Report đã tái tạo: vẫn 71 cờ, 51 issue đúng cấu trúc, đủ 10/10 OMS cao; chỉ phần mô tả EAR được cập nhật. T21 còn chờ Anh chốt 7 dòng, 5 OMS chưa có kết quả kiểm tay. Hai đoạn DMS đã xem chưa thay cho hai clip ngoài cờ; T22 giữ chưa đạt và cần hỏi Coach. Long đã rà hồ sơ cá nhân, cập nhật bản của mình và minh chứng Ô 5 local, không tự điền điểm hay push Ô 5. Chi tiết/bằng chứng ở ket-qua/long/review/REVIEW.md; commit bàn giao cuối sẽ kèm bản này trên nhánh Long.
