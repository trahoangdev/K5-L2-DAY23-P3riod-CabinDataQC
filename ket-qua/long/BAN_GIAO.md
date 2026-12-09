# Bàn giao phần Đỗ Tuấn Long · Day 23

MSSV **2A202604066** · P3riod · K5-L2. Nguồn phân công: [Google Sheets](https://docs.google.com/spreadsheets/d/175pjR4_pfA2YVZNmNlSF5VXEn4z_tfIvVTldtj7v1bA/edit?gid=706319692#gid=706319692).

## Kết quả hiện tại sau tích hợp

Đã tích hợp ba nhánh Chung/Anh/Trà vào **codex/long-dms-bai3**, giữ phần TODO-5/vị trí Bài 3 của Long. Xung đột được giải quyết bằng cách giữ cả hai import và các nguồn issue, không ghi đè đóng góp. Đây là bản tích hợp trên nhánh Long, chưa tự đánh dấu T18 đóng băng hoặc chốt quyết định lô thay Trà/Chung.

- **57/57 test đạt**, gồm 3 test đứt frame của Anh, 2 test hồi quy validator và 5 test kiểm chéo sự kiện/EAR/MAR mới. CAB-L01: phần bắt buộc precision/recall **100% (26/26)**, 40/40 điểm script thử. Phần điểm cộng: precision 50%, recall 100% (5/5), cần đọc log để phân biệt ứng viên với lỗi thật. Không suy ra chỉ số CAB-B01 từ đáp án luyện.
- `ket-qua/report_CAB-B01.csv`: **71 cờ**, gồm hồ sơ 29, DMS 22, OMS 20; mức cao tương ứng 26/15/10.
- `ket-qua/issue_list.csv`: **51 dòng** có quyết định từ người phụ trách, **49 loi_that + 2 hop_le**. Đúng 11 cột, khớp report, không trùng cờ, không thiếu ảnh, đủ **10/10 OMS cao**.
- Bảy cờ Bài 3 của Long vẫn ở `issue_bai3_cho_kiem.csv`; chưa có xác nhận bằng mắt nên không đưa vào số dòng đã xác nhận.
- Báo cáo cá nhân Long đã được rà và cập nhật số liệu theo yêu cầu mới; bản trước review được lưu trong `local/review_long/bao_cao_Long_truoc_review.md`. Ô 5 chỉ cập nhật minh chứng/việc cần làm, điểm để cá nhân tự điền và không đưa vào Git.

## Mã issue và nguồn

| Phạm vi | Mã chung | Số dòng | Trạng thái nguồn |
| --- | --- | ---: | --- |
| Hồ sơ Trà | I-001..I-029 | 29 | Đối chiếu bảng; ghi chú vẫn chờ Chung kiểm chéo |
| DMS Anh | I-030..I-035 | 6 | Kết luận kiểm tay của Anh, có ảnh |
| OMS Chung | I-036..I-051 | 16 | Kết luận kiểm tay của Chung, có 16 crop |

OMS cao là **I-036..I-045**. Bốn OMS nâng cao lỗi thật là **I-046..I-049**; đối chứng hợp lệ là **I-050** (ảnh 37) và **I-051** (ảnh 10). Trẻ bị sót ở ảnh 36 `ann=237` là **I-048**.

`t23/doi_ma_issue.csv` giữ toàn bộ mã gốc và nguồn để các báo cáo cũ còn tra được. Script gộp chỉ đổi mã, không tự sửa quyết định/hành động. Chạy lại với cùng bảng đổi mã sẽ giữ nguyên mã đã cấp.

`ket-qua/chung/issue_oms_chung_original.csv` giữ nguyên file nhận. Sáu dòng có dấu phẩy chưa được quote đã được chuẩn hóa ở bản riêng `issue_oms_chung.csv`; xem `ket-qua/chung/README.md`. Không sửa file Zalo gốc.

Các CSV nguồn của Anh và Trà lần lượt ở `ket-qua/anh/issue_dms_anh.csv` và `ket-qua/tra/issue_hoso_tra.csv`, lấy từ đúng nhánh bàn giao. Hash nguồn, commit và số đếm ở `t23/kiem_tra_ban_giao.json`.

## T22 và giới hạn kiểm tay

Report tích hợp gắn cờ cả **8/8 clip DMS**, vì thế không còn clip thỏa DoD gốc “clip không bị cờ”. Không tiếp tục dùng cab_1003/cab_1008 làm mẫu ngoài cờ. Lỗi thiếu sự kiện cab_1003:230–277 đã được script bắt, có mã **I-033**; không còn được tính là lỗi lọt của bản hiện tại.

Có 22 ảnh OMS không cờ. Đã chọn có hệ thống 5 ảnh **1/7/16/29/40**, tại các vị trí cách đều trên danh sách tăng dần. Ảnh đã xuất local, bảng kết quả ở `t23/mau_ngoai_co_CAB-B01.csv`, trạng thái **cho_kiem_tay**, số lỗi để trống. Đây không phải mẫu ngẫu nhiên đại diện toàn lô.

Hai đoạn cab_1001:0–59 và cab_1002:270–329 đã được người dùng báo là đã xem; bảng theo dõi tại `t23/de_xuat_doan_DMS_khong_co.csv`. Các đoạn không có cờ theo report hiện tại, nhưng clip vẫn có cờ ở chỗ khác, không tương đương hai clip hoàn toàn ngoài cờ. Cần hỏi Coach cách nghiệm thu, chưa đánh dấu T22 đạt. Chưa có kết luận chi tiết/người xem hoặc phản hồi Coach trong repo.

**Chưa có kết quả kiểm tay cho 7 cờ Bài 3/5 OMS hoặc tỷ lệ lỗi lọt được nghiệm thu. Không điền 0 lỗi/0%.** Theo yêu cầu không đưa ảnh mặt/video vào AI ở bảng phân công và mẫu prompt, trợ lý chỉ phân tích code/bảng/tọa độ và xuất ảnh local. Nguồn xác nhận bằng mắt của 22 issue DMS/OMS là Anh/Chung; không ghi 51 dòng issue là 51 lần mở ảnh. Hồ sơ 29 dòng chỉ đối chiếu bảng và có các clip dùng chung phiếu.

## Trạng thái công việc của Long

| Task | Trạng thái hiện tại |
| --- | --- |
| T10, T16 | Code đã xong; 5/5 lỗi trong phạm vi Long trên CAB-L01; chờ Anh kiểm chéo |
| T21 | 7 cờ/ảnh/crop/tọa độ đã đủ; còn xác nhận bằng mắt và phân biệt lỗi điểm/hộp/tư thế hợp lệ |
| T22 | Đã chọn lại 5 OMS; chưa kiểm tay; không có DMS ngoài cờ theo DoD gốc |
| T23 | Gộp 51 dòng và soát đạt; đủ 100% OMS cao; chưa xem là đóng băng toàn bộ hồ sơ trước khi nhóm chốt các phần còn lại |
| T26 | Báo cáo cá nhân và Ô 5 local có sẵn; người dùng tự xác nhận, tự chấm và nộp LMS |

Kiểm chạy phần Anh: đã đồng bộ commit **a672c7c**, dùng `doan_lien_tiep` tách theo số frame tăng đúng 1 cho TODO-3/4 và MAR, không nối qua frame bị thiếu. Ba test đứt frame và bộ 5 sai/5 đúng trong prompt đều đạt; I-030/I-031 phân biệt sửa điểm do lóa kính với sửa nhãn eye. Lần review hiện tại sửa bằng chứng EAR từng mắt sau khi gộp ở **ddf5b2e**, cập nhật prompt và bổ sung các test biên; xem `review/REVIEW.md`. Chưa xác nhận trình bày phút 55–60 hoặc nghiệm thu kiểm tay thay người xem.

Validator đã cho phép `vi_tri` trống ở DMS cấp clip. Cờ này vẫn phải khớp report có vị trí trống, không được ghép với cờ có đoạn frame; vị trí OMS/hồ sơ vẫn bắt buộc. Hai test hồi quy xác nhận cả trường hợp chấp nhận và các trường hợp cần từ chối, gồm phát hiện cờ cấp clip trùng.

Đã tái tạo lại CAB-B01 (71 dòng) và CAB-L01 (46 dòng) theo code sau review, đồng bộ các report đang lưu. So với bản trước review, vị trí/loại/mức/số cờ không đổi; chỉ mô tả 2 cờ EAR CAB-B01 và 1 cờ EAR CAB-L01 được cập nhật. Kết quả ở `review/report_changes.json` và `t23/doi_chieu_tai_tao.json`. 51 issue và đủ 10/10 OMS cao vẫn soát đạt; không sửa dữ liệu hoặc thêm quyết định kiểm tay.

## Tái tạo và chuyển giao

```powershell
.\.venv\Scripts\python.exe -X utf8 -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -X utf8 src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv
.\.venv\Scripts\python.exe -X utf8 src/gop_issue.py --source tra=ket-qua/tra/issue_hoso_tra.csv --source anh=ket-qua/anh/issue_dms_anh.csv --source chung=ket-qua/chung/issue_oms_chung.csv
.\.venv\Scripts\python.exe -X utf8 src/soat_issue.py
```

Lệnh gộp từ chối nguồn còn chờ kiểm, cờ không khớp, trùng cờ, thiếu ảnh hoặc thiếu OMS cao; không tự sửa quyết định. Log hiện tại ở `t23/kiem_thu_tich_hop.txt`, `t23/cham_CAB-L01.txt`, `t23/soat_issue.txt`.

`src/ban_giao_long.py` xuất lại bằng chứng Bài 3 và report hiện tại; baseline đọc snapshot phát hành đã lưu, không tính lại từ các hàm hồ sơ đã được Trà thay đổi. Bảng mẫu cũ `mau_ngoai_co.csv` chỉ là lịch sử, dùng bảng `t23/` cho lần bàn giao này.

Chưa tự gửi tin, chưa điền Ô 4 hoặc quyết định lô, chưa cập nhật Google Sheets hoặc nộp LMS. Giữ nguyên dữ liệu `lo/`, `luyen/` và Ô 5 chỉ ở `local/`.

Kết quả review, hai file Anh cần trả kết luận, câu hỏi Coach và phản hồi để người dùng tự chuyển Trà nằm trong **review/REVIEW.md**. T21/T22 chưa chốt; T23 chỉ đạt phần kiểm tra gộp/độ phủ, chưa đóng băng hồ sơ cả nhóm.
