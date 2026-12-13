# BIÊN BẢN ĐÀO TẠO THỰC HÀNH & KHUNG ĐIỂM DANH KÝ XÁC NHẬN 5 REP USERS / 20 NAMED USERS (`v0.3.7.3-g2-rc`)
## NHIỆM VỤ `CKPA-113` (TIÊU CHÍ GATE G2: `G2-AC08` | RFP MỤC 8, 9, 11, KNW 01, KNW 02)

---

### THÔNG TIN TRUY VẾT & QUẢN TRỊ
- **Mã công việc Jira:** `CKPA-113` — `[G2][Mục9] Ký Hoàn tất Đào tạo 5 NSD & 20 Users`
- **Parent Epic Gate G2:** `CKPA-85` — `[G2][WP04-05] Hoàn thiện Workspace & Kiểm định Độc lập G2`
- **Mã Tiêu chí G2:** `G2-AC08` | **Quan hệ phụ thuộc:** `blocks CKPA-119` (`[G2][Mục12] Ký G2 (25%) & Mở 20 ngày Pilot G3`)
- **Căn cứ RFP:** Mục 8 (Observed effort 20 ngày & Usefulness), Mục 9 (G2 staff users trained & Fallback ready), Mục 11 (5 Purchaser Rep Users ngoài S1–S5), KNW 01, KNW 02, KNW 05, KNW 07, OPS 05, SEC 01.
- **Nhánh Git (Purchaser Repo):** `uat/CKPA-113-sync-v0373-15staff-training-plan` (Base: `develop`)
- **Người chủ trì (Assignee / Lead Trainer):** `[P4] Ngô Thị Trà My` (Staff Users Representative / SongNhat Purchaser — `p4-tra-my`, quyền `reader`)
- **Collaborators:** `[P2] Trương Đình Hữu Tài` (Policy Owner), `[P3] Trần Chí Kha` (Data Steward), `[S1] Hoàng Tiến` (hỗ trợ môi trường — **ZERO S1–S5** trong danh sách 5 Rep Users và 20 Named Users)
- **Baseline phần mềm đã kiểm chứng live (`2026-12-10`):** Commit **`f1e51191203e9142bf54148af5a2fb0da2d241b1`** *(thời điểm chạy mang tag `v0.3.7-g2-rc`, nay Supplier re-tag thành **`v0.3.6.1-g2-rc`**; các bản trung gian `v0.3.7-g2-rc @ ea133c73`, `v0.3.7.1-g2-rc @ 0a095672`, `v0.3.7.2-g2-rc @ 51951488` đã được thay thế bởi bản đóng băng mới nhất **`v0.3.7.3-g2-rc @ 12b80aa78e7ecb541ce3f95825191bcf192d99ba`** — Runtime Handover PASS tại `CKPA-100 #10582` & Same Cleaned Corpus `14/14 MATCH` tại `#10583`)*
- **Ngày cập nhật hoàn tất (Scope Clarification):** `2026-12-13` *(cập nhật trên **PR #102** theo đề xuất Scope Clarification của `[P3]` `#10586`, xác nhận của `[S1]` `#10588` và phê duyệt **`APPROVED`** của `[P1]` `#10589`: chốt điều kiện hoàn tất `CKPA-113` gồm `5/5` Purchaser Rep Users ký thật + giáo trình 6 học phần + kiểm chứng live `20/20` IAM PASS; chuyển `15` suất `SN-USR-06..20` sang `RESERVED_CAPACITY_SLOT` và đồng bộ target `v0.3.7.3-g2-rc @ 12b80aa`)*
- **Trạng thái thực thi (Execution Status):** **`COMPLETED_READY_FOR_DONE` / `5_OF_5_REP_USERS_SIGNED` / `15_RESERVED_CAPACITY_SLOTS_P1_APPROVED`** *(Đạt `100%` điều kiện hoàn tất `G2-AC08`: giáo trình & kiểm chứng kỹ thuật 6/6 học phần + 20/20 IAM đã được `[P3]`/`[S1]`/`[P1]` duyệt đạt `100%`; `5/5` Purchaser Rep Users `SN-USR-01..05` đã ký thật trên Jira và merge PR #98; `15` suất `SN-USR-06..20` được ghi nhận là `RESERVED_CAPACITY_SLOT (N/A - 5 Rep Pilot | P1 Scope Clarification)` theo nguyên văn RFP Trang 4, 11, 13 — giữ sạch `100%` No-Mock).*

---

### HỒ SƠ ĐÍNH KÈM TRONG `uat/g2/ckpa-113/`
1. [tai-lieu-huong-dan-su-dung-tieng-viet-g2.md](./tai-lieu-huong-dan-su-dung-tieng-viet-g2.md) — Giáo trình tiếng Việt 6 học phần đã đồng bộ 100% theo giao diện Workspace G2 (kiểm chứng live trên `f1e5119` / `v0.3.6.1-g2-rc`; đồng bộ target đóng băng mới nhất **`v0.3.7.3-g2-rc @ 12b80aa`**).
2. [20_named_users_training_attendance_and_signoff_matrix.csv](./20_named_users_training_attendance_and_signoff_matrix.csv) — Ma trận điểm danh & ký xác nhận `5` Purchaser Rep Users + `15` suất định danh dự phòng (`SN-USR-01..20`: `15 reader`, `1 policy_owner/reader` cho `[P1]`, `1 policy_owner`, `1 steward`, `2 administrator`, **`0% S1–S5`**; đã ký thật **`5/5` Rep Users (`100%`)** và ghi nhận `15` suất `SN-USR-06..20` là **`RESERVED_CAPACITY_SLOT`** theo Scope Clarification `[P1]` `#10589` / `[S1]` `#10588` / `[P3]` `#10586`).
3. [CKPA-113_Live_6Modules_20Users_Verification_2026-12-10.log](./CKPA-113_Live_6Modules_20Users_Verification_2026-12-10.log) & [CKPA-113_Live_6Modules_20Users_Verification_2026-12-10.json](./CKPA-113_Live_6Modules_20Users_Verification_2026-12-10.json) — Bằng chứng chạy live 6/6 học phần + 20/20 tài khoản seed IAM trong `G1_NAMED_USERS_DIRECTORY` + chặn SoD `S4` trên commit `f1e5119` (nay re-tag `v0.3.6.1-g2-rc`).
4. Bộ 4 ảnh chụp màn hình UI thực hành trực tiếp trên `http://localhost:3000` (`f1e5119` / `v0.3.6.1-g2-rc`):
   - [CKPA-113_UI_01_hp01_hp02_chat_3zones.png](./CKPA-113_UI_01_hp01_hp02_chat_3zones.png) — Học phần 1 & 2 (`/chat`: `Ngày hiệu lực`, phạm vi 6 chiều, `O1=OFF`, `ANS-178CB01CD4`, `138 từ`, `1.60s`)
   - [CKPA-113_UI_02_hp06_chat_effort_bar_logged.png](./CKPA-113_UI_02_hp06_chat_effort_bar_logged.png) — Học phần 6 (`EffortBar` trên `/chat` ghi nhận live: `Đã ghi nhận ca · 00:57 · Giải quyết được`)
   - [CKPA-113_UI_03_hp03_feedback_queue_5labels.png](./CKPA-113_UI_03_hp03_feedback_queue_5labels.png) — Học phần 3 (`/referrals` tab `Hàng đợi phản hồi`: đủ 5 nhãn `KNW 07` `FBK-55A0AA1AF5`..`FBK-665DB92382`, `Chờ rà soát`, `auto_applied=false`)
   - [CKPA-113_UI_04_hp06_admin_pilot_effort_logs.png](./CKPA-113_UI_04_hp06_admin_pilot_effort_logs.png) — Học phần 6 (`/admin` tab `Nhật ký nỗ lực Pilot`: `2` ca, TB `00:59`, `100%` giải quyết, nút `Xuất CSV (UTF-8)`)

---

## 1. KẾT QUẢ KIỂM CHỨNG LIVE 6/6 HỌC PHẦN & 20/20 IAM (`2026-12-10` TRÊN `f1e5119`)

Trước khi thu xác nhận ký của các thành viên, `[P4]` Lead Trainer đã trực tiếp thực hành và kiểm chứng toàn bộ 6 học phần cùng danh mục 20 tài khoản seed IAM trên commit **`f1e5119`** *(thời điểm chạy `10/12` mang tag `v0.3.7-g2-rc`, nay Supplier re-tag thành **`v0.3.6.1-g2-rc`**; bản target đóng băng đánh giá độc lập mới nhất hiện là **`v0.3.7.3-g2-rc @ 12b80aa`**)*:

| Hạng mục kiểm chứng | Kết quả thực tế trên `f1e5119` (`v0.3.6.1-g2-rc`, `2026-12-10`) | Trạng thái |
|---|---|:---:|
| **IAM 20/20 Seed Directory & SoD** | `20/20` tài khoản trong `G1_NAMED_USERS_DIRECTORY` đăng nhập (`/identity/token`) → kiểm tra hồ sơ (`/identity/me`) → đăng xuất (`/identity/logout`) thành công; `[S4]` (`independent_evaluator`) gọi `POST /api/v1/audit/effort-logs` bị chặn **`HTTP 403`** đúng SoD. | **PASS** |
| **HP-01: Ngày chi phối `UTC+7`** | Chặn `allow_future_preview=true` đối với `reader` (`HTTP 403 FUTURE_PREVIEW_FORBIDDEN`); truy vấn ngày lịch sử `2026-10-15` trả về `ANS-647A86C20D` kèm `is_historical=True`. | **PASS** |
| **HP-02: `Citation-First` & 3 vùng `ANS 03`** | Truy vấn live `ANS-3524218586` (`138` từ, `o1_enabled=false`) và trên UI `ANS-178CB01CD4` (`138` từ, `1.60s`); kiểm chứng `POST /api/v1/validation/verify` trả `active_view_refresh_interval_seconds=60` *(lưu ý kỹ thuật trong JSON: `is_valid: false` do payload test chỉ gửi citation rút gọn để kiểm tra endpoint & chu kỳ làm tươi `60s`, không phải lỗi gói trả lời)* và chặn `/o1/context/import` (`HTTP 403`). | **PASS** |
| **HP-03: Đủ 5 nhãn `KNW 07`** | Gửi thành công 5/5 nhãn (`missing_source`, `outdated_rule`, `wrong_scope`, `missing_exception`, `rejected`) trả `HTTP 201`, `100% auto_applied=false` (`FBK-55A0AA1AF5`..`FBK-665DB92382`), hiển thị rõ trên `/referrals` (`CKPA-113_UI_03`). | **PASS** |
| **HP-04: `Local Referral` 3 trạng thái `KNW 05`** | Tạo phiếu `REF-5A95A74DBF` bởi `p4-tra-my` và `[P2]` hoàn tất đủ 3 trạng thái `referred -> owner_responded -> closed` (HTTP 200). | **PASS** |
| **HP-05: `Manual Fallback OPS 05`** | Đã hoàn tất diễn tập live 5/5 Rep Users (`U1..U5`) + UI thực địa tại `CKPA-110` PR #94 (đã merge `develop @ 74c972b`, bật/tắt `< 50ms`, fail-closed UI `0.07s`, RTO `<< 15 phút`). | **PASS** |
| **HP-06: `Observed Effort` 20 ngày (`EffortBar`)** | Ghi nhận thành công qua API (`EFF-47965EF3A3`, `60s`, `resolved`) và trực tiếp trên UI `EffortBar` (`TASK-D3F9FEAC`, `00:57`, `Giải quyết được`); kiểm chứng hiển thị bảng `/admin` tab `Nhật ký nỗ lực Pilot` và xuất CSV (`GET /api/v1/audit/effort-logs/export.csv` HTTP 200). | **PASS** |

> **Giải trình tách bạch 2 danh mục 20 tài khoản (đối soát SoD `0% S1–S5`):** Tệp `CKPA-113_Live_6Modules_20Users_Verification_2026-12-10.json` thực hiện kiểm thử kỹ thuật đối với **20 tài khoản seed trong `G1_NAMED_USERS_DIRECTORY`** của backend `f1e5119` (trong đó có 5 tài khoản Supplier `s1..s5` nhằm kiểm thử đăng nhập SSO và xác minh quy tắc chặn SoD `S4 HTTP 403` trên `/api/v1/audit/effort-logs`). Danh mục kiểm thử kỹ thuật này **tách biệt hoàn toàn** với danh sách **20 học viên Named Users vận hành `SN-USR-01..SN-USR-20`** trong `20_named_users_training_attendance_and_signoff_matrix.csv` (gồm 5 Purchaser Rep Users `P1..P5` + 15 nhân sự vận hành Song Nhật `STAFF-01..15`, bảo đảm tuyệt đối **`0% S1–S5`** đúng RFP Mục 11).

---

## 2. TRẠNG THÁI ĐIỂM DANH & KÝ XÁC NHẬN 5 PURCHASER REP USERS / 20 NAMED USERS (NO-MOCK)

Tuân thủ tuyệt đối nguyên tắc **No-Mock** (chỉ ghi nhận chữ ký cá nhân khi chính thành viên đã xác nhận trên Jira; ghi nhận đúng bản chất `15` suất `SN-USR-06..20` là `RESERVED_CAPACITY_SLOT` theo Scope Clarification đã được `[P1]` phê duyệt `#10589` & `[S1]` xác nhận `#10588`):

| Mã User | Họ và tên | Vai trò RFP | RBAC (`SEC 01`) | Trạng thái cập nhật (`2026-12-13`) |
|:---:|---|---|:---:|:---|
| `SN-USR-01` | **Ngô Thị Trà My** | `[P4]` Staff users / Lead Trainer | `reader` | **`TRAINER_LIVE_VERIFIED & SIGNED`** — Đã chạy thực hành live 6/6 học phần trên `f1e5119` (`v0.3.6.1-g2-rc`) & ký cam kết (`2026-12-10`, PR #95 / PR #98) |
| `SN-USR-02` | **Vắn Mỹ Vân** | `[P1]` Purchaser Sponsor | `policy_owner / reader` *(đồng bộ IAM)* | **`SIGNED (Jira #10509)`** — Đã duyệt Blocker #2 (`APPROVED 100%`) và ký cam kết `Citation-First` + `Observed Effort` 20 ngày `T1..T6` (`2026-12-11`) |
| `SN-USR-03` | **Trương Đình Hữu Tài** | `[P2]` Policy Owner | `policy_owner` | **`SIGNED (Jira #10513)`** — Đã rà soát đủ 6 học phần `HP-01..HP-06`, thực hành live `CKPA-95` + Drill `CKPA-110` và ký cam kết `Citation-First` + `Observed Effort` 20 ngày (`2026-12-11`) |
| `SN-USR-04` | **Trần Chí Kha** | `[P3]` Data Steward | `steward` | **`SIGNED (Jira #10503)`** — Đã rà soát giáo trình, kiểm chứng thực hành `HP-01..HP-06` (`/admin` Effort CSV, 5 nhãn `KNW 07`, Drill `CKPA-110`) và ký cam kết `Citation-First` + `Observed Effort` 20 ngày (`2026-12-10`) |
| `SN-USR-05` | **Nguyễn Anh Khoa** | `[P5]` Privacy & Security Owner | `administrator` | **`SIGNED (Jira #10514)`** — Đã rà soát đủ 6 học phần `HP-01..HP-06`, kiểm toán bảo mật `0% PII`/RBAC + Drill `CKPA-110` và ký cam kết `Citation-First` + `Observed Effort` 20 ngày (`2026-12-11`) |
| `SN-USR-06..20` | **15 Suất định danh dự phòng** | `STAFF-01..STAFF-15` | `14 reader`, `1 administrator` | **`RESERVED_CAPACITY_SLOT (N/A - 5 Rep Pilot \| P1 Scope Clarification)`** — 15 suất năng lực dự phòng theo trần `20 named users` (RFP Trang 4 Mục 2), không yêu cầu chữ ký trong Pilot 5 Rep Users (`[P3]` `#10586`, `[S1]` `#10588`, `[P1]` `#10589` `APPROVED`) |

---

## 3. XÁC NHẬN PHẠM VI (`SCOPE CLARIFICATION`) THEO RFP GỐC & ĐIỀU KIỆN ĐÓNG `Done` CHO `CKPA-113`

### 3.1. Căn cứ nguyên văn 28 trang RFP gốc & chuỗi phê duyệt (`2026-12-13`)

1. **RFP Trang 4 (Mục 2 — Base Scope ceiling):** *"One SongNhat company; 20 named users and five concurrent sessions."* — Con số `20 named users` là trần cấu hình năng lực tài khoản hệ thống (đã kiểm chứng kỹ thuật live **`20/20` IAM PASS** tại PR #95), không phải yêu cầu bắt buộc 20 nhân sự thật ký điểm danh tại Cổng G2.
2. **RFP Trang 13 (Mục 11 — Staff users):** *"Five representative users join observation."* — RFP quy định chính xác **`5` Representative Users** tham gia kiểm thử và quan sát Pilot G2 → G3 (`SN-USR-01..05` = `[P1..P5]`, `0% S1–S5`), đã hoàn tất **`5/5` chữ ký thật (`100%`)** tại `#10503`, `#10509`, `#10513`, `#10514` và PR #95/#98.
3. **RFP Trang 11 (Mục 9 — Gate G2 & G4):** Gate G2 yêu cầu *"owners trained and fallback available"* (`CKPA-112` `Done`, `CKPA-110` Phần B `PASS` tại PR #94 / `#10508`); Gate G4 yêu cầu *"training accepted"* (nghiệm thu bộ tài liệu/giáo trình bàn giao `DEL 04`).
4. **Quyết định Scope Clarification chính thức trên Jira `CKPA-113` (`2026-12-13`):**
   - **`[P3]` Trần Chí Kha (`#10586`):** Đề xuất chuẩn hóa phạm vi theo nguyên văn RFP, không triển khai lịch thu ký 3 đợt (`14–15/12`) cho 15 suất dự phòng chưa có nhân sự thật và chuyển `SN-USR-06..20` sang `RESERVED_CAPACITY_SLOT (N/A - 5 Rep Pilot | P1 Scope Clarification)`.
   - **`[S1]` Hoàng Tiến — Reporter (`#10588`):** Xác nhận đồng thuận duyệt đề xuất `#10586`.
   - **`[P1]` Vắn Mỹ Vân — PO / Purchaser Sponsor (`#10589`):** Phê duyệt chính thức (**`APPROVED`**) chốt điều kiện hoàn tất `CKPA-113` (`G2-AC08`) gồm **`5/5` Purchaser Rep Users ký thật (`100%`) + giáo trình 6 học phần + kiểm chứng kỹ thuật live `20/20` IAM PASS**, ghi nhận `15` suất `SN-USR-06..20` là `RESERVED_CAPACITY_SLOT`.

### 3.2. Kết luận hoàn tất `CKPA-113` (`G2-AC08` — Gỡ block `CKPA-117` & `CKPA-119`)

- **Blocker #2 (Giáo trình 6 học phần & kiểm chứng live `6/6` học phần + `20/20` IAM):** **ĐẠT `100%` (`APPROVED`)** — đã merge `develop` (PR #95 `5c4bcf9`, PR #98 `28d0dc3`) và đồng bộ target đóng băng mới nhất **`v0.3.7.3-g2-rc @ 12b80aa`**.
- **Blocker #1 (Chữ ký xác nhận thực hành — No-Mock):** **ĐẠT `100%` (`5/5` Purchaser Rep Users ký thật; `15` suất `SN-USR-06..20` chuyển `RESERVED_CAPACITY_SLOT` theo `[P1]` `#10589` & `[S1]` `#10588`)**.
- **Hành động chốt:** Sau khi `[P3]` và `[P1]` duyệt merge **PR #102** vào `develop`, thẻ **`CKPA-113`** đủ `100%` điều kiện chuyển sang **`Done`** (gỡ block trực tiếp cho `CKPA-117` và `CKPA-119`).
