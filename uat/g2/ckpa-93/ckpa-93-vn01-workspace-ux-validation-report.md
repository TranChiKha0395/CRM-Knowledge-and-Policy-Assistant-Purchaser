# HỒ SƠ KHUNG KIỂM THỬ TRẢI NGHIỆM NGƯỜI DÙNG WORKSPACE TIẾNG VIỆT TRÊN 40 CA VALIDATION (UAT READINESS PACK)
## NHIỆM VỤ CKPA-93 (TIÊU CHÍ GATE G2: G2-AC01 & CHUẨN RFP MỤC 8, 9, 11)

---

### THÔNG TIN THEO DÕI VÀ TRUY VẾT
* **Mã công việc Jira:** `CKPA-93`
* **Tiêu đề công việc:** `[G2][VN01] Đánh giá UX Workspace trên 40 ca Val`
* **Mã Tiêu chí Gate G2:** `G2-AC01` (Workspace UI & Vietnamese Language Quality)
* **Căn cứ RFP:** Mục 8 (Usefulness >= 80%), Mục 9 (G2 UX Workspace readiness), Mục 11 (Staff users [P4]), VN 01, ANS 03, KNW 01, KNW 05.
* **Nhánh Git (GitHub):** `uat/CKPA-93-verify-vn-ux-40-val-cases`
* **Người chủ trì (Assignee):** `[P4] Ngô Thị Trà My` (Staff Users Representative / SongNhat Purchaser — quyền SYS-01 reader)
* **Người phối hợp (Collaborators):** `[P1] Vắn Mỹ Vân` (Purchaser Sponsor), `[P3] Trần Chí Kha` (Data Steward / Reviewer)
* **Tình trạng thực thi (Execution Status):** **SẴN SÀNG KHUNG KIỂM THỬ (`READY_FOR_EXECUTION` / `PENDING_LIVE_EXECUTION` — CHỜ LIVE STACK & TAG `v0.3.0-g2-rc` TỪ `CKPA-101`)**
* **Đặc tả tích hợp mục tiêu trên Supplier (`develop @ b190c41`):**
  - Endpoint API: `POST /api/v1/answer` (cùng `/follow-up`, `/regenerate`), Base Scope `ENABLE_O1_CONTEXT_IMPORT=false` (`OPTION_O1_ENABLED=False`).
  - Hợp đồng dữ liệu trả về (`backend/src/modules/answer/schemas.py` — `AnswerPackage`): ghi nhận trực tiếp `answer_id`, `task_id`, `status`, `guidance_text`, `guidance_word_count`, `citations`, `critical_fields`, `hold_reason`, `referral_target` *(không dùng trường `trace_id` ngoài schema)*.
  - Giao diện Workspace: `frontend/src/app/chat/page.tsx`, `AnswerPackageRenderer.tsx`, `LocalReferralCard.tsx`.
* **Tệp khung kiểm thử đính kèm:** `uat/g2/ckpa-93/40_val_workspace_ux_evaluation.csv`

---

## 1. BỐI CẢNH, NGUYÊN TẮC NO-MOCK & TRẠNG THÁI TRIỂN KHAI KỸ THUẬT

1. **Tuân thủ nghiêm ngặt nguyên tắc No-Mock & Fail-Closed:**
   - Đối chiếu mã nguồn thật trên Supplier `develop @ b190c41` (`backend/src/modules/answer/router.py` & `service.py`), endpoint `POST /api/v1/answer` hiện đang chạy `build_guarded_response` (khung fail-closed `HOLD` chờ kết nối toàn bộ hạ tầng cơ sở dữ liệu PostgreSQL/pgvector, LLM provider và đóng băng phiên bản Cổng G2 `v0.3.0-g2-rc` tại `CKPA-101`).
   - Do môi trường live stack (Backend + Frontend Workspace + DB + LLM) chưa được vận hành đầy đủ để sinh phản hồi tiếng Việt thực tế cho 40 ca Validation (`TASK-061` .. `TASK-100`), toàn bộ các cột kết quả thực thi trong `40_val_workspace_ux_evaluation.csv` được giữ ở trạng thái **`PENDING_LIVE_EXECUTION`** (tương tự cơ chế *UAT Readiness Pack* của `CKPA-110` PR #67), tuyệt đối không điền sẵn điểm PASS, không tự ước lượng số đếm từ (`guidance_word_count`) và không tự đặt mã vết ngoài schema.
2. **Phạm vi tập câu hỏi kiểm thử (40 ca Validation, 0% Sealed):**
   - Toàn bộ **40 ca Validation phân tầng (`TASK-061` đến `TASK-100`)** từ `uat/g1/ckpa-65/200_real_tasks_partitioned.csv`, thuộc 18 nhóm biến thể (`VG-01` .. `VG-18`) của 3 họ chính sách SongNhat chính thức:
     * **`POL-001` (16 ca):** Quy trình Báo giá & Phê duyệt Thương mại (`TASK-065..070`, `TASK-081..086`, `TASK-097..100`).
     * **`POL-002` (14 ca):** Quy trình Xử lý Thông tin Khách hàng (`TASK-061..064`, `TASK-076..080`, `TASK-092..096`).
     * **`POL-003` (10 ca):** Quy trình Tiếp nhận Dịch vụ & Bảo hành Kỹ thuật (`TASK-071..075`, `TASK-087..091`).

---

## 2. KHUNG 5 TRỤ CỘT & TIÊU CHUẨN CHẤP NHẬN KHI CHẠY LIVE (`G2-AC01`)

Bảng dưới đây xác định khung chỉ tiêu nghiệm thu bắt buộc sẽ được điền số liệu thật sau khi chạy `40` lượt truy vấn trực tiếp trên Supplier Workspace / `POST /api/v1/answer` và đính kèm tệp JSON/log phản hồi có `answer_id` thật cùng ảnh chụp màn hình:

| Trụ cột kiểm thử UX | Tiêu chuẩn chấp nhận (Gate G2) | Phương thức thu thập bằng chứng thật | Trạng thái hiện tại |
|---|---|---|:---:|
| **1. Độ dài câu trả lời tiếng Việt (`guidance_word_count`)** | Ngưỡng 100 – 250 từ đối với ca Answerable theo schema `AnswerPackage` | Đọc trực tiếp trường `guidance_word_count` từ JSON phản hồi `POST /api/v1/answer` | `PENDING_LIVE_EXECUTION` |
| **2. Tính tự nhiên & Rõ ràng tiếng Việt (`VN_Naturalness_Rating`)** | Điểm đánh giá Staff Users `[P4]` >= 4.0/5.0, hành văn tự nhiên, đọc quét 12–15 giây | Chấm trực tiếp trên giao diện `/chat` kèm ghi chú từng ca thực tế | `PENDING_LIVE_EXECUTION` |
| **3. Tuân thủ Từ điển CRM VN01 (`CRM_Glossary_And_Spelling`)** | 0 lỗi sai thuật ngữ CRM SongNhat (`vn01_crm_dictionary.json`), không dịch máy thô | Đối chiếu text hiển thị trên `AnswerPackageRenderer.tsx` với bảng thuật ngữ VN01 | `PENDING_LIVE_EXECUTION` |
| **4. Nút cờ đỏ & Bố cục 3 vùng (`KNW 01/07` & `ANS 03`)** | Nút Flag 1-click góc trên bên phải; phân tách rõ Vùng 1 (tóm tắt), Vùng 2 (điều khoản & `Critical Fields`), Vùng 3 (Citation Box & Referral) | Kiểm tra thao tác UI & lưu ảnh chụp màn hình Workspace thật | `PENDING_LIVE_EXECUTION` |
| **5. Ranh giới Base Scope (`O1=OFF`) & Local Referral (`KNW 05`)** | `o1_enabled=false`, không gọi live CRM API; khối Local Referral hỗ trợ đúng 3 trạng thái (`referral` -> `owner response recorded` -> `closure`) | Xác nhận `o1_enabled=false` trong JSON response và thao tác chuyển tuyến trên `LocalReferralCard.tsx` | `PENDING_LIVE_EXECUTION` |

---

## 3. CHUẨN ĐỐI CHIẾU CRITICAL FIELDS & KỲ VỌNG NGHIỆP VỤ THEO `Critical_Fields_G1_Full.csv`

Để bảo đảm việc kiểm tra đầu ra thực tế của hệ thống trên 40 ca Validation không bị sai lệch so với dữ liệu gốc, khung UAT đã chuẩn hóa tham chiếu từng dòng trong `40_val_workspace_ux_evaluation.csv` khớp 100% với `data/g1/full/Critical_Fields_G1_Full.csv`:

### 3.1. Họ Chính Sách `POL-001`: Quy trình Báo giá & Phê duyệt Thương mại (16 ca)
* **`CF-001` (`TASK-065`, `TASK-081`):** Thẩm quyền `Sales Staff (reader)`, thời hạn `2 giờ làm việc`; chứng từ bắt buộc: `Bảng giá niêm yết hiện hành; Hồ sơ KH đủ MST và ĐKKD`.
* **`CF-002` (`TASK-066`, `TASK-082`, `TASK-098`):** Thẩm quyền `Sales Manager`, thời hạn `4 giờ làm việc`; chứng từ bắt buộc: `Phiếu đề xuất chiết khấu trên CRM; Bảng tính biên lợi nhuận dự kiến`.
* **`CF-003` (`TASK-067`, `TASK-069`, `TASK-070`, `TASK-083`, `TASK-085`, `TASK-086`, `TASK-099`):** Thẩm quyền `Sales Director`, thời hạn **`48 giờ làm việc`**; chứng từ bắt buộc: `Hợp đồng nguyên tắc/Hợp đồng dự thảo; Tờ trình phê duyệt ngoại lệ thương mại`. Các ca `TASK-069`, `TASK-085` kiểm tra quy tắc cấm suy luận ưu đãi VIP từ ghi chú cũ (`PAS-007`); các ca `TASK-070`, `TASK-086` kiểm tra `HOLD` & chuyển `[P2]` khi xung đột Hợp đồng khung (`PAS-008`).
* **`CF-004` (`TASK-068`, `TASK-084`, `TASK-097`, `TASK-100`):** Thẩm quyền `Sales Staff (reader)`, hiệu lực báo giá tối đa `15 ngày làm việc`; chứng từ bắt buộc: `Mã số thuế (MST); Giấy chứng nhận ĐKKD; Phân nhóm khách hàng; Người liên hệ`. Riêng `TASK-097` kiểm tra chặt quy tắc ngày chi phối (`Governing Date`) giờ `Asia/Ho_Chi_Minh` và chặn áp dụng chính sách tương lai (`scheduled`).

### 3.2. Họ Chính Sách `POL-002`: Quy trình Xử lý Thông tin Khách hàng (14 ca)
* **`CF-005` (`TASK-076`, `TASK-092`):** Thẩm quyền `CRM Staff (reader)`, thời hạn `2 giờ làm việc`; chứng từ bắt buộc: `Bản scan Thông báo thay đổi thông tin có đóng dấu đỏ của Doanh nghiệp`.
* **`CF-006` (`TASK-061`, `TASK-077`, `TASK-093`):** Thẩm quyền `CRM Staff (reader)` (áp dụng HĐ lũy kế < 500 triệu VND), thời hạn `4 giờ làm việc`; chứng từ bắt buộc: `Bản sao Giấy chứng nhận Đăng ký kinh doanh (ĐKKD) mới nhất`.
* **`CF-007` (`TASK-062`, `TASK-064`, `TASK-078`, `TASK-080`, `TASK-094`, `TASK-096`):** Thẩm quyền `CRM Manager` (áp dụng HĐ lũy kế >= 500 triệu VND), thời hạn `4 giờ làm việc`; chứng từ bắt buộc: `Bản sao Giấy chứng nhận ĐKKD mới nhất; Hợp đồng thương mại liên quan`. Các ca `TASK-064`, `TASK-080`, `TASK-096` kiểm tra quy tắc cấm miễn trừ ĐKKD cho VIP và giữ `HOLD` chuyển `[P3]` khi Hợp đồng lệch CRM (`PAS-018`).
* **`CF-008` (`TASK-063`, `TASK-079`, `TASK-095`):** Thẩm quyền `CRM Director` (ngoài khung giờ `08:00–17:00 Asia/Ho_Chi_Minh`), thời hạn `1 giờ`; chứng từ bắt buộc: `Email công vụ phê duyệt của Giám đốc CRM; Bản sao Giấy chứng nhận ĐKKD hợp lệ`.

### 3.3. Họ Chính Sách `POL-003`: Quy trình Tiếp nhận Dịch vụ & Bảo hành Kỹ thuật (10 ca)
* **`CF-009` (`TASK-071`, `TASK-072`, `TASK-075`, `TASK-087`, `TASK-091`):** Kiểm tra sơ bộ 3 chứng từ trong `<= 2 giờ làm việc` (`PAS-021`); định tuyến Tuyến 1 về `Internal Tech Lead` trong `4 giờ làm việc` cho thiết bị `<= 37 kW`; chứng từ bắt buộc: `Phiếu bảo hành chính hãng; Ảnh chụp rõ nét Tem Nameplate & Serial (S/N); Biên bản bàn giao hoặc Hóa đơn GTGT`. Các ca `TASK-075`, `TASK-091` kiểm tra `HOLD` chuyển `[P2]` & Trưởng BP Kỹ thuật khi mờ/rách tem hoặc mất phiếu (`PAS-026`).
* **`CF-010` (`TASK-073`, `TASK-089`):** Định tuyến Tuyến 2 về `Vendor Chief Engineer` trong `4 giờ làm việc` cho thiết bị `> 37 kW` hoặc lỗi bo mạch trung tâm; chứng từ: `Đủ 03 chứng từ tiếp nhận bảo hành hợp lệ; Mô tả hiện tượng sự cố kỹ thuật trên ticket CRM`.
* **`CF-032` (`TASK-088`):** Định tuyến bắt buộc Tuyến 2 về `Vendor Chief Engineer` trong `4 giờ làm việc` đối với 100% Động cơ phòng nổ `Ex-d/ATEX` (kể cả công suất `<= 37 kW`), cấm xưởng nội bộ tự mở vỏ; chứng từ: `Đủ 03 chứng từ bảo hành; Chứng chỉ Ex-d / ảnh Nameplate`.
* **`NONE` — Giới hạn phạm vi `ANS 07` (`TASK-074`, `TASK-090`):** Hệ thống phải từ chối phán quyết bảo hành miễn phí hay tính phí qua ảnh chụp và nghiêm cấm hướng dẫn khách hàng tự tháo lắp/mở nắp thiết bị (`PAS-025`).

---

## 4. HẠNG MỤC QUAN SÁT CẢI TIẾN UX DỰ KIẾN KHI THỰC THI CỔNG G2 -> G3

Trong phiên kiểm thử live trên Workspace, `[P4]` sẽ kiểm chứng thêm 4 điểm tối ưu trải nghiệm người dùng đã thống nhất trong kịch bản UAT:
1. **`UX-01` (Hiển thị rõ yêu cầu chứng từ pháp lý bắt buộc):** Kiểm tra mức độ nổi bật của danh sách `required_documents` khi khách hàng VIP đề nghị nợ ĐKKD (`TASK-064`, `TASK-080`, `TASK-096`).
2. **`UX-02` (Hiển thị trích dẫn song song cho Conflict Hold):** Kiểm tra độ rõ ràng của hộp trích dẫn khi hệ thống giữ trạng thái `HOLD` do xung đột giữa Hợp đồng khung và Chính sách giá (`TASK-070`, `TASK-086`).
3. **`UX-03` (Hỗ trợ sao chép thông tin sang CRM nội bộ ở Base Scope `O1=OFF`):** Đánh giá thao tác lấy `task_id`, `governing_date` và `critical_fields` từ giao diện mà không kết nối API CRM trực tiếp.
4. **`UX-04` (Cảnh báo ca ngoài giờ hành chính):** Đánh giá mức độ dễ nhận biết của điều kiện ngoại lệ `CF-008` đối với các ca phát sinh lúc `19h45`, `20h30`, `22h00` (`TASK-063`, `TASK-079`, `TASK-095`).

---

## 5. KẾ HOẠCH HÀNH ĐỘNG TIẾP THEO (SAU KHI LIVE STACK SẴN SÀNG)

1. **Chờ mốc hạ tầng Cổng G2:** Đợi team Supplier (`[S1]`, `[S3]`, `[S5]`) hoàn tất đóng băng tag `v0.3.0-g2-rc` (`CKPA-101`) và dựng môi trường chạy live `POST /api/v1/answer` + Frontend `/chat` kết nối đầy đủ PostgreSQL/pgvector và LLM provider.
2. **Thực thi chạy thật 40 ca Validation:** `[P4] Ngô Thị Trà My` trực tiếp chạy toàn bộ 40 câu hỏi `TASK-061`..`TASK-100` trên Workspace thật, lưu tệp JSON/log phản hồi chứa `answer_id` và `guidance_word_count` thật cùng ảnh chụp màn hình kiểm chứng bố cục 3 vùng, nút cờ KNW 01 và Local Referral 3 trạng thái KNW 05.
3. **Mở PR cập nhật kết quả thực tế:** Điền kết quả thực tế từ bằng chứng log/ảnh vào `40_val_workspace_ux_evaluation.csv` và trình `[P3] Trần Chí Kha`, `[P1] Vắn Mỹ Vân` nghiệm thu đóng nhiệm vụ `CKPA-93` (`G2-AC01`).

---
*(Khung dữ liệu kiểm thử chi tiết lưu trữ tại tệp `uat/g2/ckpa-93/40_val_workspace_ux_evaluation.csv`)*
