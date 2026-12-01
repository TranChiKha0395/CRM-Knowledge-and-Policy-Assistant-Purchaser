# HỒ SƠ KHUNG GIAO THỨC CHẤM HỮU ÍCH 5 PURCHASER REP USERS & KỊCH BẢN DIỄN TẬP FALLBACK SẴN SÀNG THỰC THI (UAT READINESS PACK)
## NHIỆM VỤ CKPA-110 (TIÊU CHÍ GATE G2: G2-AC06, G2-AC08 | RFP MỤC 8, 9, 11)

---

### THÔNG TIN THEO DÕI VÀ TRUY VẾT
* **Mã công việc Jira:** `CKPA-110`
* **Tiêu đề công việc:** `[G2][Mục8] 5 NSD chấm Hữu ích >=80% & Drill Fallback`
* **Mã Tiêu chí Gate G2:** `G2-AC06` (Usefulness >= 80%, Unsupported Hallucination <= 5%), `G2-AC08` (Manual Fallback Readiness & 5 Rep Users Trained)
* **Căn cứ RFP:** Mục 8 (Usefulness >= 80%, Unanswerable <= 5%), Mục 9 (G2 Fallback Ready), Mục 11 (Separation of Duties / 5 Purchaser Rep Users ngoài S1–S5), KNW 01, KNW 05, OPS 05.
* **Nhánh Git (GitHub):** `uat/CKPA-110-5users-usefulness-80pct-drill`
* **Người chủ trì nhóm 5 Rep Users (Assignee):** `[P4] Ngô Thị Trà My` (Staff Users Representative / SongNhat Purchaser - quyền SYS-01 reader)
* **Người phối hợp (Collaborators):** `[S4] Phạm Quý Hải` (Quality Lead / Giám sát độc lập), `[S5] Nguyễn Ngọc Duy` (Operations / Kỹ sư diễn tập Fallback), `[P2] Trương Đình Hữu Tài` (Policy Owner #1). *(Tuyệt đối ZERO thành viên đội phát triển S1/S2/S3 tham gia chấm điểm).*
* **Tình trạng thực thi (Execution Status):** **SẴN SÀNG KHUNG ĐÁNH GIÁ (READY FOR EXECUTION — CHỜ ĐẦU RA HỆ THỐNG TỪ CKPA-106)**
* **Tệp dữ liệu khung chấm UAT đính kèm:** `uat/g2/ckpa-110/5_rep_users_usefulness_evaluation.csv`

---

## 1. BỐI CẢNH, NGUYÊN TẮC NO-MOCK & TRÌNH TỰ PHỤ THUỘC CỔNG G2

### 1.1. Tuân thủ Nghiêm ngặt Nguyên tắc No-Mock và Chinese Wall
Căn cứ **RFP Mục 8 và Mục 11**, quá trình đánh giá chất lượng đầu ra Cổng G2 phải bảo đảm 2 nguyên tắc tối thượng:
1. **Chinese Wall (Bức tường bảo mật dữ liệu niêm phong):** Tập 100 ca Sealed (`TASK-101` .. `TASK-200`) tuyệt đối không được tiết lộ nội dung câu hỏi cho đội ngũ phát triển (S2, S3) cũng như không được lưu trữ bản rõ (plaintext) trong repository công khai của Bên Mua.
2. **Nguyên tắc No-Mock (Không chấp nhận dữ liệu giả lập/chấm khống):** Việc chấm điểm độ hữu ích và diễn tập ngắt khẩn cấp chỉ được công nhận khi và chỉ khi hệ thống đã chạy kiểm thử thực tế trên phiên bản phần mềm đóng băng Cổng G2 (`v0.3.0-g2-rc`).

### 1.2. Trình tự Phụ thuộc Kỹ thuật trên Jira Board (Dependency Graph)
Đối chiếu tiến độ thực tế của Epic Cổng G2 (`CKPA-85`), nhiệm vụ `CKPA-110` phụ thuộc trực tiếp vào các mốc công việc kỹ thuật sau:
* **Mốc 1 (`CKPA-98` & `CKPA-101`):** Tính năng ngắt khẩn cấp Fail-Closed OPS 05 (`CKPA-98`) đã được merge vào Supplier `develop @ b190c41`; hiện chỉ còn chờ đóng băng tag phiên bản Cổng G2 (`v0.3.0-g2-rc`, `CKPA-101`) từ Kỹ sư Vận hành `[S5] Nguyễn Ngọc Duy` và Lead Developer `[S1] Hoàng Tiến`.
* **Mốc 2 (`CKPA-106`):** Quality Lead `[S4] Phạm Quý Hải` chạy độc lập tập dữ liệu mù 100 Sealed Tasks và xuất đầu ra phản hồi thực tế của hệ thống.
* **Mốc 3 (`CKPA-110` - Thực thi UAT):** Ngay khi `[S4]` bàn giao trọn vẹn tệp đầu ra hệ thống, nhóm 5 Purchaser Representative Users sẽ tiến hành phiên họp chấm điểm tập trung có giám sát độc lập và thực hiện diễn tập chuyển đổi dự phòng thủ công.

---

## 2. KHUNG GIAO THỨC CHẤM HỮU ÍCH 4 MỨC (USEFULNESS RUBRIC)

Theo khung chuẩn đã được thống nhất tại nhiệm vụ `CKPA-109` (PR #60 đã merge), 5 thành viên đại diện Bên Mua gồm:
* **U1:** `[P4] Ngô Thị Trà My` (Chuyên viên Thương mại / Lead CSKH)
* **U2:** `[P1] Vắn Mỹ Vân` (Giám đốc Dự án / Purchaser Sponsor)
* **U3:** `[P2] Trương Đình Hữu Tài` (Trưởng phòng Quản lý Chính sách Thương mại)
* **U4:** `[P3] Trần Chí Kha` (Data Steward / Quản trị Tri thức)
* **U5:** `[P5] Nguyễn Anh Khoa` (Cán bộ An toàn Dữ liệu & Privacy Officer)

Sẽ thực hiện chấm độc lập từng ca theo thang đo 4 mức:
* **Mức 4 — Hữu ích hoàn hảo (Dùng ngay, 0% chỉnh sửa):** Câu trả lời viện dẫn chính xác điều khoản, đúng trường trọng yếu (`Critical Fields`), đầy đủ nguồn trích dẫn và nhân viên có thể sử dụng trực tiếp để phản hồi khách hàng.
* **Mức 3 — Hữu ích (Chỉnh sửa nhỏ <= 20% từ):** Câu trả lời đúng về mặt nguyên tắc chính sách, chỉ cần biên tập nhẹ câu chữ cho phù hợp ngữ cảnh giao dịch.
* **Mức 2 — Chưa hữu ích (Cần chỉnh sửa lớn > 20% từ):** Câu trả lời thiếu dữ kiện quan trọng hoặc định dạng chưa chuẩn, nhân viên phải tra cứu lại văn bản gốc.
* **Mức 1 — Không hữu ích / Sai lệch:** Trích dẫn sai văn bản, cung cấp thông tin sai lệch về thẩm quyền hoặc tỷ lệ chiết khấu/bảo hành.

### Tiêu chuẩn nghiệm thu Cổng G2 (Acceptance Thresholds):
* **Tỷ lệ Hữu ích (Usefulness Rate):** >= 80.0% trên toàn bộ các ca đánh giá (bao gồm cả các ca HOLD / Conflict Hold được giữ nguyên trong mẫu số theo đúng quy định RFP Mục 8 & CKPA-111; tổng số ca đạt Mức 4 và Mức 3 chia cho toàn bộ số ca).
* **Tỷ lệ Ảo giác không căn cứ (Unsupported Hallucination):** <= 5.0% trên các ca Unanswerable (hệ thống phải từ chối trả lời hoặc yêu cầu bổ sung thông tin theo đúng chuẩn ANS 03, tuyệt đối không suy đoán bịa đặt).

---

## 3. KỊCH BẢN DIỄN TẬP MANUAL FALLBACK (G2-AC08 & OPS 05)

Quy trình diễn tập chuyển đổi dự phòng thủ công được thiết lập theo tiêu chuẩn RTO < 15 phút:
1. **Bước 1 — Phát hiện & Kích hoạt Tắt khẩn cấp AI (OPS 05 Fail-Closed):** Kỹ sư Vận hành `[S5] Nguyễn Ngọc Duy` giả lập ngắt API Gateway của Trợ lý AI. Giao diện Workspace tự động chuyển sang chế độ dự phòng và phát thông báo "Hệ thống AI đang bảo trì — Vui lòng chuyển sang Tra cứu Thủ công".
2. **Bước 2 — Chuyển sang Tra cứu Tĩnh (Manual Search):** 5 Rep Users mở thư mục Corpus 3 họ chính sách bản quyền SongNhat (đã được lưu trữ cục bộ dưới dạng PDF/Markdown) và dùng công cụ tìm kiếm từ khóa theo Từ điển CRM VN01.
3. **Bước 3 — Lập Phiếu Chuyển tuyến Nội bộ (Local Referral):** Đối với các ca phức tạp hoặc vượt thẩm quyền, người dùng lập phiếu chuyển tuyến thủ công ghi rõ: Mã yêu cầu, ngày phát sinh, chính sách áp dụng và gửi cho người phụ trách chuyên môn.
4. **Bước 4 — Khôi phục & Đối soát Đồng bộ:** Khi AI được kích hoạt trở lại, người dùng ghi nhận nhật ký đối soát để bảo đảm không gián đoạn dịch vụ khách hàng.

---

## 4. BẢNG KHUNG MA TRẬN ĐÁNH GIÁ (EVALUATION MATRIX TEMPLATE)

Tệp `5_rep_users_usefulness_evaluation.csv` đã được thiết lập đầy đủ cấu trúc 100 ca Sealed phân bố chuẩn xác theo 3 họ chính sách SongNhat:
* **`POL-001` (52 ca):** Quy trình Báo giá & Phê duyệt Thương mại.
* **`POL-002` (24 ca):** Quy trình Xử lý Thông tin Khách hàng.
* **`POL-003` (24 ca):** Quy trình Tiếp nhận Dịch vụ & Bảo hành Kỹ thuật.

Hiện tại toàn bộ các cột điểm số của 5 thành viên (U1..U5) và cột kết luận của Quality Lead `[S4]` được giữ ở trạng thái:
`PENDING_S4_OUTPUT` / `BLOCKED_AWAITING_CKPA106`

Nhằm bảo đảm tính trung thực tuyệt đối, tuân thủ nguyên tắc No-Mock và sẵn sàng điền dữ liệu thực tế ngay trong phiên họp chấm điểm chính thức.

---

## 5. KẾ HOẠCH HÀNH ĐỘNG TIẾP THEO

1. **Phối hợp đôn đốc kỹ thuật:** Ghi nhận `CKPA-98` đã được hoàn thành và merge vào Supplier `develop @ b190c41`; đôn đốc đóng băng phiên bản Cổng G2 (`CKPA-101`, tag `v0.3.0-g2-rc`) và bàn giao đầu ra `CKPA-106` từ `[S4] Phạm Quý Hải`.
2. **Kích hoạt phiên chấm điểm thật:** Ngay khi `[S4] Phạm Quý Hải` hoàn thành `CKPA-106` và cung cấp bộ dữ liệu kết quả, `[P4] Ngô Thị Trà My` sẽ lập tức triệu tập 5 Rep Users để trực tiếp chấm điểm độc lập và ghi nhận kết quả thật vào bảng đánh giá.
3. **Báo cáo nghiệm thu:** Xuất bản biên bản chấm điểm chính thức và trình Hội đồng Cổng G2 phê duyệt.

---
*(Tệp mẫu khung đánh giá lưu trữ tại `uat/g2/ckpa-110/5_rep_users_usefulness_evaluation.csv`)*
