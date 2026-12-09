# Soát hồ sơ nộp Day 23 — P3riod · K5-L2

Ngày 2026-12-09 (GMT+7). Trà tổng hợp, có Codex hỗ trợ. Đối chiếu [SUBMISSION](../../SUBMISSION.md), [rubric](../../RUBRIC.md), [checkpoints](../../CHECKPOINTS.md), [quy định](../../RULES.md), bảng mã và hai tab Phan_Cong_Chi_Tiet/Checklist_Nop_Bai của [bảng phân công](https://docs.google.com/spreadsheets/d/175pjR4_pfA2YVZNmNlSF5VXEn4z_tfIvVTldtj7v1bA/edit).

**Kết luận kỹ thuật: hồ sơ trên nhánh tích hợp đủ các tệp và kiểm tra chạy lại; chưa được ghi là đã nộp bài.** Cần chốt bản trên main và bốn thành viên tự nộp URL fork/Ô 5 trên LMS. Trà đã xác nhận Coach chấp thuận cách thay thế T22; URL và Ô 5 chưa nộp vì đang chờ Trà review.

Runtime được kiểm ở **f62289e4e4c227be9b588ec3ed2bdeac5339998c**. Các sửa sau lượt soát này chỉ đồng bộ tài liệu, trạng thái T22 và dẫn chứng hồ sơ; không sửa code, test hoặc dữ liệu đầu vào. Hash code, kết quả và trạng thái GitHub tại thời điểm soát trước commit tài liệu nằm trong [audit.json](submission_audit/audit.json).

## 1. Tệp và nội dung bắt buộc

| Hạng mục | Kết quả | Bằng chứng/phạm vi |
| --- | --- | --- |
| Fork public, đúng tên, từ repo khóa học | Đạt | GitHub xác nhận public fork `trahoangdev/K5-L2-DAY23-P3riod-CabinDataQC`, parent VinUni-AI20k |
| TEAM.md | Đạt | Đủ P3riod/K5-L2, URL, bốn MSSV, vai trò và người kiểm chéo |
| TODO-1…7 và mô-đun đi kèm | Đạt kiểm tra hiện tại | 57/57 unittest; checker không đọc đáp án, không có mã clip/lô cố định ngoài docstring; main không gọi checker phiếu ngây thơ |
| report_CAB-B01.csv | Đạt | Chạy đúng lệnh nộp: 71 dòng, đúng bảy cột, khớp bản đã lưu toàn bộ nội dung và số lần lặp |
| issue_list.csv | Đạt | 58 dòng, 11 cột; 55 loi_that/3 hop_le; đủ 10/10 OMS cao; không trùng mã/cờ, không còn dòng ví dụ |
| Ảnh/tọa độ/bảng gốc | Đạt | 29 đường dẫn ảnh DMS/OMS được Git theo dõi và verify PNG; 29 hồ sơ được đối chiếu, 43 tham chiếu dòng CSV và 40 tên cột hợp lệ |
| Mã issue và nguồn | Đạt | Gộp lại bốn nguồn khớp 11 cột; bảng đổi mã giữ nguyên; không sửa kết luận khi gộp |
| prompt_ai.md | Đạt cấu trúc/ca thử EAR | Đủ bốn phần, năm ca sai đều bắt đúng/năm ca đúng không cờ; S4 có hai đoạn nên bộ sai tạo sáu cờ, không phải sáu ca; có chỗ sửa code AI và giới hạn |
| Ô 4 | Đủ nội dung | Số liệu, cách chọn mẫu, precision quan sát có giới hạn, rủi ro, Hold và mã issue; có phản hồi Chung/Anh và bàn giao review Long |
| Bốn báo cáo cá nhân | Đủ cấu trúc/bằng chứng | Mỗi file có MSSV/tên/nhóm, phần việc và bài học; đã đồng bộ chi tiết kỹ thuật, chủ báo cáo tự xác nhận trước nộp |
| Giữ đầu vào chuẩn | Đạt | Git đối chiếu `lo/` và `luyen/` với bản phát hành 5a1bdee: không đổi, không thêm tệp đầu vào |
| Ô 5 riêng | Bảo vệ đúng, chưa nộp | Không có `local/` hoặc `tu_cham_<MSSV>.csv` trong file tracked/lịch sử Git; cả bốn đường dẫn mẫu được ignore. Không suy ra tiến độ máy riêng từ máy Trà |

## 2. Kết quả tái chạy

- **57/57 test đạt**; môi trường `pip check` không có dependency hỏng.
- CAB-L01: **46 cờ**, bắt buộc precision/recall **100%/100% (26/26)**, 40/40 điểm script thử. Phần cộng precision 50%, recall 100% (5/5); không coi là điểm cộng cuối cùng hoặc điểm CAB-B01.
- CAB-B01: **71 cờ**: hồ sơ 29 (26 cao), DMS 22 (15 cao), OMS 20 (10 cao). Không có đáp án lô chấm để công bố điểm/precision/recall thật.
- Ba lệnh viewer theo README xuất được EAR, DMS, OMS PNG; chỉ kiểm khả năng chạy/file ảnh trong lượt soát này, không gọi đó là một lượt người kiểm tay mới.
- Đã chạy `soat_issue.py` và tái gộp bốn nguồn sau sửa dẫn chứng: 58 dòng đạt, mã không đổi.

Log mới ở [submission_audit](submission_audit/audit.json): `tests.txt`, `checker_CAB-B01.txt`, `checker_CAB-L01.txt`, `grader_CAB-L01.txt`, `gop_issue.txt`, `soat_issue.txt`, `viewer_*.txt`, `environment.txt`. Ảnh demo mới nằm trong `out/submission_audit/viewer/` được ignore; không cần thêm bản trùng vào hồ sơ nộp.

## 3. Chi tiết đã sửa khi soát

1. **I-020…I-022:** manifest cung cấp cột `source`; `split` thuộc chia_tap.csv. Sửa tên cột trong bảng nguồn Trà, issue list và tài liệu đối chiếu; giữ nguyên mã, vị trí report, kết luận và hành động.
2. **Báo cáo Anh:** phân biệt mã nguồn I-001…006 với mã chung I-030…035; dùng helper frame liên tục hiện tại; cập nhật số test và năm điểm hoàn thiện trong prompt.
3. **Báo cáo Chung:** mười cờ OMS nâng cao gồm sáu cờ lỗi thật tương ứng năm nguyên nhân và bốn ghế trống hợp lệ; không nhầm số cờ với số nguyên nhân. Ghi số test hiện tại rõ ràng.
4. **Báo cáo Long/Trà:** bỏ trạng thái chờ kiểm cũ khỏi phần hiện tại, ghi nhận kết quả kiểm chéo đã nhận; giữ lịch sử và phương pháp kiểm để truy vết.
5. **T22:** cập nhật xác nhận của Trà rằng Coach đã chấp thuận cách thay thế. Không tự tạo lời trích dẫn, ngày hay tài liệu xác nhận của Coach khi chưa được cung cấp.

## 4. T22 và các giới hạn được giữ

Có 22 ảnh OMS không cờ, đã kiểm năm ảnh 1/7/16/29/40. Có **0 clip DMS hoàn toàn không cờ**; mẫu thay thế là cab_1001:0–59 và cab_1002:270–329, **hai đoạn/120 frame**. Quốc Anh đã tự mở các mẫu và xác nhận không thấy lỗi bổ sung trong phạm vi này theo phản hồi do Trà cung cấp. **Coach đã chấp thuận cách thay thế theo xác nhận của Trà**, nên T22 được ghi nhận theo cách đó; không biến hai đoạn thành hai clip và không suy ra tỷ lệ lỗi lọt toàn lô bằng 0%.

Lượt đối chiếu trực quan ban đầu có AI hỗ trợ trên sơ đồ mô phỏng vẫn được khai báo. Bảng phân công và mẫu prompt yêu cầu chỉ cung cấp schema/code/tọa độ cho AI; lượt kiểm tay sau đó không xóa lịch sử phương pháp ban đầu. Không tự tuyên bố mọi bước đều tuân thủ tuyệt đối giới hạn này hoặc xóa thông tin AI để làm hồ sơ trông như chỉ có người kiểm.

**Hold là quyết định chất lượng lô dữ liệu, không phải kết luận chưa làm xong bài lab.** Bài yêu cầu tìm lỗi, xác nhận và đề xuất xử lý; không sửa đầu vào để làm report sạch. Còn 13 cờ ngoài tập 58 dòng issue không bắt buộc phải biến thành lỗi thật hoặc mở hết để đạt mức tối thiểu của repo.

## 5. Đối chiếu phân công và phần còn lại

| Task | Trạng thái theo bằng chứng |
| --- | --- |
| T01 | Setup/test/viewer trên máy hiện tại đạt; chưa có xác nhận setup đủ 4/4 máy |
| T02, T07, T08, T14, T20 | Đã có sản phẩm và Chung kiểm chéo hồ sơ |
| T03, T04, T09, T15, T24 | Đã có code/prompt, test và review Long |
| T05 | Có sáu cờ DMS/bằng chứng và ca trình bày; chưa có xác nhận việc trình bày trên lớp |
| T06 | Có các nhánh và lịch sử tích hợp; thực tế dùng PR tổng hợp #1, chưa có đủ bốn PR riêng như quy trình kế hoạch, không ghi giả đã có |
| T10, T16, T21, T23 | Bài 3/bảng 58 issue đã có Quốc Anh kiểm chéo và validator đạt |
| T11, T12, T17, T19 | Có code/test OMS, 16 crop và đủ 10/10 OMS cao; đã soát khi tích hợp |
| T13, T18 | Chỉ số kỹ thuật và report đạt; hoàn tất phần chốt main khi merge bản đã kiểm |
| T22 | Đã kiểm và Coach chấp thuận cách thay thế theo xác nhận Trà; giữ giới hạn mẫu |
| T25 | Ô 4 đủ mục, Chung rà/đồng chủ trì và Anh đồng ý Hold; không tự xác nhận đã họp đủ bốn người |
| T26, T27 | Bốn báo cáo có đủ nội dung; chưa hoàn tất nộp URL/Ô 5 trên LMS. Mỗi người tự rà và nộp bằng tài khoản riêng |

Bảng Sheets được đọc ở lần sửa cuối `2026-12-09T10:18:31.120Z`; nhiều trạng thái chưa theo kịp repo. Lượt soát này không sửa Sheet hoặc tự điền điểm rubric. Trước nộp: chốt PR vào main, kiểm lại URL fork mở đúng bản cuối, cập nhật checklist theo bằng chứng, rồi mỗi thành viên tự nộp URL và Ô 5 trước hạn LMS. Chưa có bằng chứng nộp thì không đánh dấu đã nộp.
