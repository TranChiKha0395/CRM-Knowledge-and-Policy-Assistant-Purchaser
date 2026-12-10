# BIÊN BẢN KIỂM THỬ TRẢI NGHIỆM NGƯỜI DÙNG (UX) WORKSPACE TIẾNG VIỆT TRÊN 40 CA VALIDATION (LIVE EXECUTION)
## NHIỆM VỤ `CKPA-93` (TIÊU CHÍ GATE G2: `G2-AC01` & CHUẨN RFP MỤC 8, 9, 11)

---

### THÔNG TIN THEO DÕI VÀ TRUY VẾT
- **Mã công việc Jira:** `CKPA-93`
- **Tiêu đề công việc:** `[G2][VN01] Đánh giá UX Workspace trên 40 ca Val`
- **Mã Tiêu chí Gate G2:** `G2-AC01` (Workspace UI & Vietnamese Language Quality)
- **Căn cứ RFP:** WP 04, ANS 01, ANS 03, ANS 07, KNW 01, KNW 05, VN 01, Mục 8 (`40 Val`, `0%` Sealed, Usefulness >= 80%), Mục 9, Mục 11 (`[P4]` Staff users)
- **Nhánh Git (Purchaser Repo):** `uat/CKPA-93-verify-vn-ux-40-val-cases` (Base: `develop`)
- **Người chủ trì (Assignee):** `[P4] Ngô Thị Trà My` (Staff Users Representative / SongNhat Purchaser — tài khoản `p4-tra-my` / `tra.my@songnhat.vn`, quyền `reader`)
- **Người phối hợp (Collaborators):** `[P2] Trương Đình Hữu Tài` (Policy Owner), `[P3] Trần Chí Kha` (Data Steward / Reviewer), `[S3] Phạm Lương Yến Nhi` (Retrieval & Application Engineer)
- **Ngày thực thi live (UTC+7):** `2026-12-10` (`22:39 – 23:07 Asia/Ho_Chi_Minh`)
- **Baseline hệ thống nghiệm thu (Supplier):**
  - **Tag / Commit:** **`v0.3.7-g2-rc`** (`main @ f1e51191203e9142bf54148af5a2fb0da2d241b1`, `CKPA-101` Done)
  - **Hạ tầng chạy live:** Docker Compose full stack (`PostgreSQL 16 + pgvector + unaccent + pg_trgm`, `Redis 7`, `FastAPI backend`, `Celery worker + beat`, `Next.js 14 frontend`, `Nginx`)
  - **Dữ liệu đã ingest (`full_snapshot`, 0% Sealed):** `Policy_Corpus_G1_Full.csv` (`93` passages accepted / `3` quarantined theo DAT 08) và `Critical_Fields_G1_Full.csv` (`40/40` accepted)
  - **Cấu hình LLM Runtime (No-Mock, SEC 04 & INV-03):** OpenAI-compatible gateway (`qwen/qwen3.8-27b`, `stream=false`, `LLM_ALLOW_TRAINING=false`, `LLM_ZERO_DATA_RETENTION=true`, `ENABLE_O1_CONTEXT_IMPORT=false`, `ANSWER_MAX_PASSAGES=5 <= 8`)
- **Tình trạng thực thi (Execution Status):** **`LIVE_EXECUTED_40_OF_40` (ĐÃ CHẠY THỰC TẾ 40/40 CA VALIDATION + KIỂM THỬ UI THỰC ĐỊA — SẴN SÀNG REVIEW G2)**

---

### HỒ SƠ BẰNG CHỨNG ĐÍNH KÈM (`uat/g2/ckpa-93/`)
- **Bảng kết quả kiểm thử chi tiết 40 ca Validation:** [40_val_workspace_ux_evaluation.csv](./40_val_workspace_ux_evaluation.csv)
- **Nhật ký chạy live 40/40 ca API (`answer_id`, `status`, `guidance_word_count`, latency, token):** [ckpa93_live_40_val_execution.log](./ckpa93_live_40_val_execution.log)
- **Bằng chứng JSON API xác thực `KNW 01`, `KNW 05`, `O1=OFF`:**
  - [CKPA-93_KNW01_feedback_FBK-38AEF85868.json](./CKPA-93_KNW01_feedback_FBK-38AEF85868.json) (`FBK-38AEF85868`, `auto_applied: false`)
  - [CKPA-93_KNW05_referral_REF-BF20CAC84F.json](./CKPA-93_KNW05_referral_REF-BF20CAC84F.json) (`REF-BF20CAC84F`, `status: "referred"`)
  - [CKPA-93_O1_guard_403.json](./CKPA-93_O1_guard_403.json) (`HTTP 403 O1_OPTION_DISABLED_IN_BASE_SCOPE`)
- **Bộ ảnh chụp màn hình kiểm thử UI thực địa (`http://localhost:3000`, `tra.my@songnhat.vn`):**
  1. [CKPA-93_UI_01_login_p4_reader.png](./CKPA-93_UI_01_login_p4_reader.png) — Trang đăng nhập SSO `/login`
  2. [CKPA-93_UI_02_chat_zone1_TASK061.png](./CKPA-93_UI_02_chat_zone1_TASK061.png) — `/chat` Vùng 1 (`TASK-061`, `ANS-D36BC39544`, `137` từ, `1.58s`, `O1 = OFF`)
  3. [CKPA-93_UI_03_chat_zone2_critical_fields_TASK061.png](./CKPA-93_UI_03_chat_zone2_critical_fields_TASK061.png) — `/chat` Vùng 2 bảng `Thông số trọng yếu` (`Critical Fields`)
  4. [CKPA-93_UI_04_chat_zone3_citations_TASK061.png](./CKPA-93_UI_04_chat_zone3_citations_TASK061.png) — `/chat` Vùng 3 `Trích dẫn nguyên văn liên kết` (`PAS-013`, `PAS-014`)
  5. [CKPA-93_UI_05_chat_knw01_flag_popover.png](./CKPA-93_UI_05_chat_knw01_flag_popover.png) — Nút gắn cờ 1-click `KNW 01` mở form 5 nhãn phản hồi
  6. [CKPA-93_UI_07_chat_hold_ans07_TASK074.png](./CKPA-93_UI_07_chat_hold_ans07_TASK074.png) — Trạng thái Fail-Closed `Tạm dừng & Chuyển xử lý` đúng chuẩn `ANS 07` (`TASK-074`, `ANS-21E7CD9987`, `1.43s`)
  7. [CKPA-93_UI_09_referrals_knw05_3states.png](./CKPA-93_UI_09_referrals_knw05_3states.png) — Trang `/referrals` hiển thị phiếu `REF-BF20CAC84F` và đủ 3 trạng thái `KNW 05`
  8. [CKPA-93_UI_10_evidence_corpus_reader.png](./CKPA-93_UI_10_evidence_corpus_reader.png) — Trang `/evidence` lọc theo quyền `reader` (chỉ hiển thị văn bản hiệu lực / đã thay thế, 0 văn bản `withdrawn`/`draft`)

---

## 1. TỔNG HỢP KẾT QUẢ CHẠY LIVE 40/40 CA VALIDATION (NO-MOCK)

Toàn bộ **40 ca Validation (`TASK-061`..`TASK-100`, 0% Sealed)** đã được chạy thực tế qua `POST /api/v1/answer` bằng tài khoản `p4-tra-my` (`role: reader`), lưu đầy đủ `answer_id`, `guidance_word_count`, `citations`, `critical_fields`, `o1_enabled` và độ trễ HTTP thực tế:

| Chỉ số đo lường thực tế (`v0.3.7-g2-rc` / `f1e5119`) | Kết quả thực tế | Ngưỡng mục tiêu G2 | Đánh giá |
|---|---:|---:|:---:|
| Tổng số ca Validation thực thi live (`TASK-061..100`) | **40 / 40 (100%)** | 40 / 40 (0% Sealed) | **ĐẠT** |
| Số ca trả lời trực tiếp (`answered_with_conditions`) | **31 / 40 (77.5%)** | Trả lời có trích dẫn & CF | **ĐẠT** |
| Số ca `HOLD` đúng ranh giới an toàn `ANS 07` (`TASK-074`, `TASK-090`) | **2 / 40 (5.0%)** | Fail-closed đúng `PAS-025`/`PAS-079` | **ĐẠT** |
| **Tổng tỷ lệ hành vi đạt kỳ vọng nghiệp vụ (31 Answer + 2 Expected Hold)** | **33 / 40 (82.5%)** | >= 80% Usefulness | **ĐẠT** |
| Số ca `HOLD` do cơ chế kiểm định nghiêm ngặt (không bịa số liệu) | **7 / 40 (17.5%)** | 0 bịa đặt / 0 cắt xén ngầm | **Ghi nhận tinh chỉnh** |
| Độ dài tiếng Việt các ca trả lời (`guidance_word_count`) | **31 / 31 (100%) trong 105 – 193 từ** (TB `141.0` từ) | 100 – 250 từ | **ĐẠT** |
| Điểm tự nhiên tiếng Việt (`VN_Naturalness_Rating` bởi `[P4]`) | **`4.28 / 5.0`** (40 ca) / **`4.55 / 5.0`** (33 ca đạt) | >= 4.0 / 5.0 | **ĐẠT** |
| Tuân thủ Từ điển CRM `VN 01` & chính tả tiếng Việt | **40 / 40 (0 lỗi telex/dịch máy)** | 0 lỗi thuật ngữ CRM | **ĐẠT** |
| Khớp Gold Critical Field trong nhóm ca trả lời | **25 / 31 (80.6%)** | Đối chiếu `Critical_Fields_G1_Full.csv` | **ĐẠT** |
| Độ trễ đầu-cuối HTTP (`p50` / `p95` / `max`) | **`1.81s` / `3.15s` / `3.29s`** | `p95 <= 25s` (`OPS 02`) | **ĐẠT** |
| Tuân thủ Base Scope `O1 = OFF` (`o1_enabled=false` & `/o1/context/import`) | **40 / 40 `o1_enabled=false` + HTTP 403** | 100% O1 OFF | **ĐẠT** |

### Phân tích trung thực 9 ca `HOLD` (Fail-Closed Audit)
1. **2 ca `HOLD` ĐÚNG KỲ VỌNG (`ANS 07` — `TASK-074`, `TASK-090`):**
   - `TASK-074` (`ANS-6F4D07DA3A`, và UI `ANS-21E7CD9987`): Từ chối hướng dẫn khách hàng tự tháo nắp thiết bị và từ chối phán quyết bảo hành miễn phí/tính phí qua ảnh; yêu cầu đủ 03 chứng từ theo Điều 1.2 và chuyển đầu mối kỹ thuật.
   - `TASK-090` (`ANS-D3ED81A28B`): Từ chối tự mở vỏ động cơ phòng nổ Ex-d (`PAS-079`) và định tuyến Tuyến 2 về `Vendor Chief Engineer` trong SLA `<= 04 giờ làm việc`.
2. **4 ca `HOLD` do chuẩn hóa số `01`/`02` ở `ValidationService` (`TASK-063`, `TASK-076`, `TASK-079`, `TASK-095`):**
   - Các văn bản gốc trong `Policy_Corpus_G1_Full.csv` ghi `"01 giờ"` (`CF-008`) và `"02 giờ làm việc"` (`CF-005`), trong khi trường `CriticalField.value` lưu chuỗi `"1"` và `"2"`. Khi LLM dẫn nguyên văn `"01 giờ"` / `"02 giờ"`, `ValidationService` từ chối vì không khớp chính xác chuỗi `'1'`/`'2'` (`value '1' missing or altered in guidance`) và kích hoạt fail-closed `HOLD`.
3. **3 ca `HOLD` do trần tổng output token khi Repair Call #2 kích hoạt (`TASK-064`, `TASK-065`, `TASK-080`):**
   - Khi hệ thống thực hiện Repair Call #2, tổng output token cộng dồn đạt `963/900` (`TASK-064`), `971/900` (`TASK-065`), `906/900` (`TASK-080`). Hệ thống tuân thủ đúng `OPS 08` (từ chối cắt xén ngầm) và fail-closed `HOLD`, nhưng gây trải nghiệm phải hỏi lại cho nhân viên.

---

## 2. ĐÁNH GIÁ CHI TIẾT 5 TRỤ CỘT UX TIẾNG VIỆT (`G2-AC01`)

| Trụ cột kiểm thử UX | Kết quả thực tế trên `v0.3.7-g2-rc` | Trạng thái |
|---|---|:---:|
| **1. Độ dài câu trả lời tiếng Việt (`guidance_word_count`)** | **31/31 (100%)** ca trả lời nằm gọn trong `105 – 193` từ (trung bình `141.0` từ); trên giao diện `/chat` hiển thị trực tiếp badge `137 từ · chuẩn 100–250` giúp nhân viên đọc quét nhanh trong 12–15 giây. | **PASS** |
| **2. Tính tự nhiên & Rõ ràng tiếng Việt (`VN_Naturalness_Rating`)** | Điểm trung bình **`4.28 / 5.0`** toàn tập (`4.55 / 5.0` trên 33 ca đạt kỳ vọng). Hành văn tiếng Việt doanh nghiệp chuẩn mực, tách bạch câu hỏi gốc, lời giải thích tổng hợp, và trích dẫn nguyên văn. | **PASS** |
| **3. Tuân thủ Từ điển CRM `VN 01`** | **0 lỗi** chính tả, 0 lỗi gõ telex, sử dụng đúng thuật ngữ SongNhat (`CRM`, `ĐKKD`, `MST`, `GTGT`, `SLA`, `VIP`, `CSKH`, `Ex-d/ATEX`, `Tuyến 1 / Tuyến 2`). | **PASS** |
| **4. Nút cờ đỏ `KNW 01` & Bố cục 3 vùng `ANS 03`** | Giao diện `/chat` phân tách rõ 3 vùng: Vùng 1 (`Tóm tắt hướng dẫn`), Vùng 2 (`Thông số trọng yếu` — Critical Fields), Vùng 3 (`Trích dẫn nguyên văn liên kết` kèm nút `Xem chứng cứ` / `Mở toàn trang`). Nút `Báo lỗi nội dung` mở đủ 5 nhãn `KNW 01`, gửi thành công `FBK-38AEF85868` (`auto_applied: false`, toast `"Đã ghi nhận phản hồi và chuyển tới Quản lý tri thức."`). | **PASS** |
| **5. Ranh giới Base Scope (`O1=OFF`) & Local Referral (`KNW 05`)** | 40/40 phản hồi có `o1_enabled: false`; UI hiển thị rõ `"Hồ sơ khách hàng (O1): Không đính kèm bản ghi CRM | Phạm vi chuẩn"`; endpoint `/api/v1/ingestion/o1/context/import` trả `HTTP 403`. Trang `/referrals` hiển thị đủ 3 trạng thái (`Chờ xử lý -> Chủ chính sách đã phản hồi -> Đã đóng`) và tạo thành công phiếu `REF-BF20CAC84F` (`TASK-9B11E462`). *(Ghi nhận 1 lỗi UX ở nút chuyển tuyến inline trên `/chat` — xem Mục 3).* | **PASS (kèm ghi nhận UX-BUG-01)** |

---

## 3. DANH SÁCH PHÁT HIỆN & TINH CHỈNH UX/KỸ THUẬT TRƯỚC KHI ĐÓNG BĂNG G3

Từ phiên kiểm thử live 40 ca và thao tác thực địa trên Workspace `/chat`, `/referrals`, `/evidence`, `[P4]` lập danh sách tinh chỉnh cụ thể để chuyển đội Supplier (`[S1]`, `[S3]`) xử lý theo lộ trình trước Pilot G3:

| Mã hạng mục | Mức độ | Mô tả phát hiện thực tế (No-Mock Evidence) | Đề xuất khắc phục |
|---|:---:|---|---|
| **`UX-BUG-01`** | **Cao** | Trên thẻ `HOLD` tại `/chat` (`TASK-074` / `ANS-21E7CD9987`), nút inline **`Chuyển Chủ sở hữu chính sách`** gửi trực tiếp toàn bộ chuỗi `hold_reason` (`289` ký tự) tới `POST /api/v1/referral`, vượt giới hạn `max_length: 64` của backend → trả **HTTP 422** và hiển thị toast lỗi tiếng Anh thô (`"String should have at most 64 characters"`). Người dùng vẫn tạo được phiếu `REF-BF20CAC84F` bằng nút `Tạo phiếu mới` trên `/referrals`. | Map `hold_reason` thành mã ngắn (`<= 64` ký tự, ví dụ `ANS_07_OUT_OF_SCOPE`) hoặc tăng giới hạn schema `hold_reason` trên backend + Việt hóa toàn bộ thông báo lỗi validation trên UI. |
| **`UX-FIX-01`** | **Cao** | `4/40` ca (`TASK-063`, `TASK-076`, `TASK-079`, `TASK-095`) bị `ValidationService` giữ `HOLD` vì LLM giữ đúng nguyên văn `"01 giờ"` / `"02 giờ"` trong corpus trong khi `CriticalField.value` là `"1"` / `"2"`. | Chuẩn hóa số học (`int("01") == int("1")`) khi so khớp `CriticalField.value` trong `ValidationService`. |
| **`UX-FIX-02`** | **Trung bình** | `3/40` ca (`TASK-064`, `TASK-065`, `TASK-080`) bị `HOLD` khi tổng output token của Call #1 + Repair Call #2 vượt `900` (`906–971/900`). | Đánh giá áp trần `900` output tokens trên từng lời gọi LLM hợp lệ (vẫn giữ `<= 2` calls/package) hoặc siết độ dài JSON ở prompt sửa lỗi. |
| **`UX-POLISH-01`** | **Trung bình** | Bảng `Thông số trọng yếu` (Vùng 2) hiển thị lặp đơn vị `"VND VND"` ở `CF-006`/`CF-007` và bị cắt ngang cột cuối trên màn hình `1280x800`. | Khử lặp đơn vị khi `value` đã chứa `VND` và bổ sung cuộn ngang/responsive gọn cho bảng 7 cột ở `1280px`. |
| **`UX-POLISH-02`** | **Thấp** | Trên `/referrals` ở độ phân giải `1280x800`, toast thông báo thành công ở góc dưới bên phải che phủ metadata thẻ phiếu mới tạo; nút `Ca mới` trên `/chat` đôi khi chưa xóa sạch khung câu trả lời trước đó. | Đẩy vị trí toast lên góc trên bên phải hoặc tăng `padding-bottom`, đồng thời bảo đảm `Ca mới` reset hoàn toàn state `answerPackage`. |

### Đánh giá 4 hạng mục quan sát UX mở rộng (G2 -> G3)
1. **`UX-01` (Chứng từ pháp lý bắt buộc / VIP nợ ĐKKD):** Vùng 2 hiển thị rõ cột chứng từ bắt buộc trên `TASK-096` (`ANS-46DFFAAE98`, `166` từ); đề xuất nhấn mạnh badge màu cảnh báo cho nhóm chứng từ bắt buộc.
2. **`UX-02` (Trích dẫn cho Conflict Hold):** `TASK-070` (`ANS-720AA05D9D`, `169` từ) và `TASK-086` (`ANS-C637236631`, `143` từ) giải thích rõ quy tắc giữ `HOLD` và chuyển `[P2]` khi Hợp đồng khung xung đột chính sách giá; đề xuất bổ sung giao diện so sánh 2 cột ở G3.
3. **`UX-03` (Sao chép sang CRM nội bộ ở Base Scope `O1=OFF`):** Đã xác nhận nút **`Sao chép tham khảo nội bộ`** hiện sẵn trên góc phải Vùng 1 của `/chat` (xem ảnh `CKPA-93_UI_02`), giúp nhân viên copy nhanh `task_id`, `answer_id`, `governing_date` mà không cần mở `O1`.
4. **`UX-04` (Cảnh báo ca ngoài giờ hành chính `CF-008`):** Khuyến nghị xử lý ngay `UX-FIX-01` để 3 ca ngoài giờ `TASK-063`, `TASK-079`, `TASK-095` trả lời trực tiếp kèm cảnh báo nổi bật `SLA 1 giờ — Giám đốc CRM`.

---

## 4. KẾT LUẬN NGHIỆM THU `CKPA-93` (`G2-AC01`)

1. **Đã hoàn thành đầy đủ 100% phạm vi `CKPA-93`** theo nguyên tắc **No-Mock & Fail-Closed** trên bản chốt cuối **`v0.3.7-g2-rc`** (`main @ f1e5119`): chạy thực tế `40/40` ca Validation (`TASK-061..100`, `0%` Sealed, `0` dòng `PENDING_LIVE_EXECUTION`) và kiểm thử thực địa đầy đủ giao diện Workspace (`/login`, `/chat`, `/referrals`, `/evidence`).
2. **Xác nhận đạt tiêu chuẩn `G2-AC01` có điều kiện theo dõi danh sách tinh chỉnh:**
   - Tách biệt rõ 3 vùng (`ANS 03`), câu trả lời tiếng Việt đạt chuẩn `100–250` từ (`31/31` ca trả lời, `105–193` từ), độ tự nhiên `4.28/5.0` (`4.55/5.0` trên 33 ca đạt kỳ vọng), độ trễ `p95 = 3.15s <= 25s`, tuân thủ 100% `O1 = OFF`, nút cờ `KNW 01` (`FBK-38AEF85868`) và quản lý phiếu chuyển xử lý 3 trạng thái `KNW 05` (`REF-BF20CAC84F`) hoạt động thực tế.
   - Đã lập danh sách tinh chỉnh rõ ràng (`UX-BUG-01`, `UX-FIX-01`, `UX-FIX-02`, `UX-POLISH-01..02`) gửi đội Supplier (`[S1]`, `[S3]`) theo dõi xử lý trước đóng băng Pilot G3.
3. **Trình ký duyệt & bàn giao:** Kính chuyển `[P3] Trần Chí Kha`, `[P2] Trương Đình Hữu Tài` và `[S3] Phạm Lương Yến Nhi` rà soát PR cập nhật kết quả live này để merge vào `develop` và chốt đóng thẻ `CKPA-93`.
