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
- **Ngày cập nhật hồ sơ & kế hoạch đợt 2:** `2026-12-13` *(phản hồi yêu cầu đồng bộ `#10584` của `[P3]`: đồng bộ mốc target `v0.3.7.3-g2-rc @ 12b80aa` và bổ sung kế hoạch triển khai đào tạo + thu chữ ký thực tế `15/20` Named Users `SN-USR-06..20` sau khi PR #98 đã chốt đủ `5/5` Rep Users vào `develop @ 28d0dc3` ngày `2026-12-11`)*
- **Trạng thái thực thi (Execution Status):** **`GUIDE_AND_6_MODULES_LIVE_VERIFIED` / `5_OF_20_SIGNED_5_OF_5_REP_USERS` / `PENDING_15_OF_20_STAFF_SIGNOFFS_SCHEDULED`** *(Giáo trình & kiểm chứng kỹ thuật 6/6 học phần + 20/20 IAM đã được `[P3]`/`[S1]`/`[P1]` duyệt đạt 100%; nhóm `5/5` Purchaser Rep Users đã ký đủ và merge PR #98; tuân thủ No-Mock giữ nguyên `15/20` Named Users vận hành `SN-USR-06..20` ở trạng thái `PENDING_LIVE_TRAINING / PENDING_SIGNOFF` theo lịch chia 3 đợt tại Mục 3).*

---

### HỒ SƠ ĐÍNH KÈM TRONG `uat/g2/ckpa-113/`
1. [tai-lieu-huong-dan-su-dung-tieng-viet-g2.md](./tai-lieu-huong-dan-su-dung-tieng-viet-g2.md) — Giáo trình tiếng Việt 6 học phần đã đồng bộ 100% theo giao diện Workspace G2 (kiểm chứng live trên `f1e5119` / `v0.3.6.1-g2-rc`; đồng bộ target đóng băng mới nhất **`v0.3.7.3-g2-rc @ 12b80aa`**).
2. [20_named_users_training_attendance_and_signoff_matrix.csv](./20_named_users_training_attendance_and_signoff_matrix.csv) — Ma trận điểm danh & ký xác nhận 5 Purchaser Rep Users + 15 Named Users vận hành (`SN-USR-01..20`: `15 reader`, `1 policy_owner/reader` cho `[P1]`, `1 policy_owner`, `1 steward`, `2 administrator`, **`0% S1–S5`**; đã cập nhật đủ **5/5 Rep Users** và 19/19 dòng học viên đều là **6 học phần `HP-01..HP-06`**).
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

Tuân thủ tuyệt đối nguyên tắc **No-Mock** (chỉ ghi nhận chữ ký cá nhân khi chính thành viên đã xác nhận trên Jira; giữ nguyên `15/20` Named Users vận hành ở `PENDING_SIGNOFF`):

| Mã User | Họ và tên | Vai trò RFP | RBAC (`SEC 01`) | Trạng thái cập nhật (`2026-12-13`) |
|:---:|---|---|:---:|:---|
| `SN-USR-01` | **Ngô Thị Trà My** | `[P4]` Staff users / Lead Trainer | `reader` | **`TRAINER_LIVE_VERIFIED & SIGNED`** — Đã chạy thực hành live 6/6 học phần trên `f1e5119` (`v0.3.6.1-g2-rc`) & ký cam kết (`2026-12-10`, PR #95 / PR #98) |
| `SN-USR-02` | **Vắn Mỹ Vân** | `[P1]` Purchaser Sponsor | `policy_owner / reader` *(đồng bộ IAM)* | **`SIGNED (Jira #10509)`** — Đã duyệt Blocker #2 (`APPROVED 100%`) và ký cam kết `Citation-First` + `Observed Effort` 20 ngày `T1..T6` (`2026-12-11`) |
| `SN-USR-03` | **Trương Đình Hữu Tài** | `[P2]` Policy Owner | `policy_owner` | **`SIGNED (Jira #10513)`** — Đã rà soát đủ 6 học phần `HP-01..HP-06`, thực hành live `CKPA-95` + Drill `CKPA-110` và ký cam kết `Citation-First` + `Observed Effort` 20 ngày (`2026-12-11`) |
| `SN-USR-04` | **Trần Chí Kha** | `[P3]` Data Steward | `steward` | **`SIGNED (Jira #10503)`** — Đã rà soát giáo trình, kiểm chứng thực hành `HP-01..HP-06` (`/admin` Effort CSV, 5 nhãn `KNW 07`, Drill `CKPA-110`) và ký cam kết `Citation-First` + `Observed Effort` 20 ngày (`2026-12-10`) |
| `SN-USR-05` | **Nguyễn Anh Khoa** | `[P5]` Privacy & Security Owner | `administrator` | **`SIGNED (Jira #10514)`** — Đã rà soát đủ 6 học phần `HP-01..HP-06`, kiểm toán bảo mật `0% PII`/RBAC + Drill `CKPA-110` và ký cam kết `Citation-First` + `Observed Effort` 20 ngày (`2026-12-11`) |
| `SN-USR-06..20` | **15 Named Users vận hành** | `STAFF-01..STAFF-15` | `14 reader`, `1 administrator` | **`PENDING_LIVE_TRAINING` / `PENDING_SIGNOFF` (`0/15`)** — Giữ nguyên No-Mock; đã lập lịch thực hành 3 đợt (`5` người/đợt, `2026-12-14..15`) trên **`v0.3.7.3-g2-rc @ 12b80aa`** theo Mục 3 bên dưới |

---

## 3. KẾ HOẠCH & LỊCH TRÌNH ĐÀO TẠO + THU CHỮ KÝ `15/20` NAMED USERS VẬN HÀNH (`SN-USR-06..20`)

Phản hồi yêu cầu đồng bộ của `[P3]` tại Jira `CKPA-113 #10584` (`2026-12-13`), `[P4]` thiết lập kế hoạch chạy song song trong lúc chờ `[P5]` Security Sign-off + `[P1]` GO mới và thực thi `CKPA-106` trên **`v0.3.7.3-g2-rc` (`12b80aa`)**, bảo đảm **`CKPA-113` không làm treo đường găng chốt Gate G2 (`CKPA-117` / `CKPA-119`)**:

### 3.1. Phân chia 3 đợt thực hành (đúng trần `5` phiên đồng thời & bám sát họ chính sách)

| Đợt đào tạo | Thời gian dự kiến (`UTC+7`) | Danh sách học viên (`5` người/đợt — `0% S1–S5`) | Trọng tâm chính sách & Học phần bắt buộc | Người điều phối & Đồng kiểm |
|:---:|:---:|---|---|---|
| **Đợt 1** | `2026-12-14` (`09:00–10:30`) | `SN-USR-06` (`STAFF-01` Đỗ Thu Thảo), `SN-USR-10` (`STAFF-05` Hoàng Văn Bách), `SN-USR-11` (`STAFF-06` Trần Thị Kim Oanh), `SN-USR-12` (`STAFF-07` Vũ Đình Trọng), `SN-USR-19` (`STAFF-14` Tạ Thanh Hương) | **POL-001 (Báo giá & Chiết khấu)** — Thực hành đủ `HP-01..HP-06` (trọng tâm ngưỡng chiết khấu `<=5% / 5-15% / >15%`, Gross Margin, `Citation-First`, `EffortBar`) | `[P4]` chủ trì; `[P2]` hỗ trợ thẩm định tình huống POL-001 |
| **Đợt 2** | `2026-12-14` (`14:00–15:30`) | `SN-USR-07` (`STAFF-02` Lê Hoàng Nam), `SN-USR-13` (`STAFF-08` Bùi Mai Phương), `SN-USR-14` (`STAFF-09` Đặng Quốc Việt), `SN-USR-15` (`STAFF-10` Dương Thùy Linh), `SN-USR-20` (`STAFF-15` Trần Đình Khang — `administrator`) | **POL-002 (Xử lý thông tin KH & 0% PII) + Quản trị IT** — Thực hành đủ `HP-01..HP-06`; riêng `SN-USR-20` diễn tập thêm bật/tắt `Manual Fallback` tại `/admin` & tải CSV dự phòng | `[P4]` chủ trì; `[P3]` & `[P5]` hỗ trợ đối soát POL-002 / RBAC |
| **Đợt 3 & Vét ca** | `2026-12-15` (`09:00–10:30`) | `SN-USR-08` (`STAFF-03` Nguyễn Thanh Tùng), `SN-USR-09` (`STAFF-04` Phạm Minh Tuấn), `SN-USR-16` (`STAFF-11` Nguyễn Hải Đăng), `SN-USR-17` (`STAFF-12` Phan Thị Ngọc Ánh), `SN-USR-18` (`STAFF-13` Lê Văn Hùng) | **POL-003 (Dịch vụ & Bảo hành)** — Thực hành đủ `HP-01..HP-06` (trọng tâm 03 chứng từ bắt buộc, đổi mới 7 ngày, Tuyến 1/Tuyến 2, từ chối ngoài phạm vi `ANS 07` / Ex-d) | `[P4]` chủ trì; `[P2]` hỗ trợ thẩm định tình huống POL-003 |

### 3.2. Quy trình kiểm chứng & cơ chế thu chữ ký xác nhận thực tế (No-Mock)

1. **Điều kiện hoàn tất thực hành cho từng học viên (`HP-01..HP-06`):** Mỗi học viên trực tiếp thao tác đủ 6 học phần trên môi trường Workspace G2 (`v0.3.7.3-g2-rc @ 12b80aa`, không dùng dữ liệu Sealed): nhập `Governing Date (UTC+7)`, đối chiếu Hộp trích dẫn & Critical Fields (`Citation-First`), gắn cờ 5 nhãn `KNW 07`, tạo/xem vòng đời `Local Referral` 3 trạng thái, thao tác tra cứu khi bật `Manual Fallback` và ghi 1 ca thử nghiệm `Observed Effort` (`T1..T6`) trên `EffortBar`.
2. **Thu xác nhận ký thật cho 15 nhân sự không có tài khoản Jira (`STAFF-01..15`):**
   - Mỗi học viên xác nhận cam kết cá nhân (*tuân thủ quy tắc Citation-First & quy trình ghi nhận Observed Effort 20 ngày Pilot G3*) qua phiếu điểm danh/biên bản xác nhận nội bộ Song Nhật ghi rõ mã `SN-USR-xx`, họ tên, phòng ban, kết quả đạt `6/6` học phần và mốc thời gian xác nhận `UTC+7` (hoặc xác nhận trực tiếp theo hình thức được `[P1]` / `[P3]` thống nhất trước phiên Đợt 1).
   - `[P4]` tuyệt đối giữ nguyên trạng thái `PENDING_LIVE_TRAINING / PENDING_SIGNOFF` cho bất kỳ nhân sự nào chưa hoàn tất thực hành và ký xác nhận thật.
3. **Mốc chốt PR `20/20` & đóng `CKPA-113 -> Done`:**
   - **Mục tiêu hoàn tất:** Chậm nhất **`2026-12-15` (`17:00 UTC+7`)** (hoặc đồng bộ ngay sau khi `CKPA-106` công bố kết quả, bảo đảm dư thời gian trước lịch chốt hồ sơ Gate G2 `CKPA-117` / `CKPA-119` và mở Pilot G3 ngày `2027-01-04`).
   - Sau khi thu đủ `15/15` xác nhận ký thật còn lại, `[P4]` cập nhật `20_named_users_training_attendance_and_signoff_matrix.csv` đạt **`20/20` chữ ký thật**, chạy `scripts/ci_purchaser_guard.py` (`0` lỗi), mở PR cuối cùng vào `develop` cho `[P3]` / `[P1]` rà soát và chuyển `CKPA-113` sang **`Done`**.

---

## 4. TỔNG HỢP ĐIỀU KIỆN ĐÓNG `Done` CHO `CKPA-113` (GỠ BLOCK `CKPA-117` & `CKPA-119`)

1. **Đã hoàn tất 100% Blocker #2 & đủ `5/5` chữ ký Purchaser Rep Users (`SN-USR-01..05`):** Giáo trình 6 học phần, bằng chứng kiểm chứng live (`f1e5119` / `v0.3.6.1-g2-rc`) và 4 điểm rà soát Pre-Main của `[P3]` (`#10518`) đã được merge sạch vào `develop` (PR #95 `5c4bcf9`, PR #98 `28d0dc3`); hồ sơ đã đồng bộ mốc target đóng băng mới nhất **`v0.3.7.3-g2-rc @ 12b80aa`**.
2. **Blocker #1 còn lại (`15/20` chữ ký Named Users vận hành `SN-USR-06..20`):** Triển khai 3 đợt đào tạo thực hành theo lịch `2026-12-14..15` ở Mục 3, mở PR chốt `20/20` chữ ký thật vào `develop` để đóng **`Done`** cho `CKPA-113` (gỡ block `CKPA-117` và `CKPA-119`).
