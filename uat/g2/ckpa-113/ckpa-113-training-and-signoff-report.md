# BIÊN BẢN ĐÀO TẠO THỰC HÀNH & KHUNG ĐIỂM DANH KÝ XÁC NHẬN 5 REP USERS / 20 NAMED USERS (`v0.3.7-g2-rc`)
## NHIỆM VỤ `CKPA-113` (TIÊU CHÍ GATE G2: `G2-AC08` | RFP MỤC 8, 9, 11, KNW 01, KNW 02)

---

### THÔNG TIN TRUY VẾT & QUẢN TRỊ
- **Mã công việc Jira:** `CKPA-113` — `[G2][Mục9] Ký Hoàn tất Đào tạo 5 NSD & 20 Users`
- **Parent Epic Gate G2:** `CKPA-85` — `[G2][WP04-05] Hoàn thiện Workspace & Kiểm định Độc lập G2`
- **Mã Tiêu chí G2:** `G2-AC08` | **Quan hệ phụ thuộc:** `blocks CKPA-119` (`[G2][Mục12] Ký G2 (25%) & Mở 20 ngày Pilot G3`)
- **Căn cứ RFP:** Mục 8 (Observed effort 20 ngày & Usefulness), Mục 9 (G2 staff users trained & Fallback ready), Mục 11 (5 Purchaser Rep Users ngoài S1–S5), KNW 01, KNW 02, KNW 05, KNW 07, OPS 05, SEC 01.
- **Nhánh Git (Purchaser Repo):** `uat/CKPA-113-sync-v037-live-training-walkthrough` (Base: `develop`)
- **Người chủ trì (Assignee / Lead Trainer):** `[P4] Ngô Thị Trà My` (Staff Users Representative / SongNhat Purchaser — `p4-tra-my`, quyền `reader`)
- **Collaborators:** `[P2] Trương Đình Hữu Tài` (Policy Owner), `[P3] Trần Chí Kha` (Data Steward), `[S1] Hoàng Tiến` (hỗ trợ môi trường — **ZERO S1–S5** trong danh sách 5 Rep Users và 20 Named Users)
- **Baseline phần mềm đã kiểm chứng thực tế:** Supplier **`v0.3.7-g2-rc`** (`main @ f1e51191203e9142bf54148af5a2fb0da2d241b1`, `CKPA-101` Done)
- **Ngày cập nhật kiểm chứng live:** `2026-12-10` (`23:48 – 23:53 Asia/Ho_Chi_Minh`)
- **Trạng thái thực thi (Execution Status):** **`GUIDE_AND_6_MODULES_LIVE_VERIFIED_ON_V037` / `PENDING_19_OF_20_HUMAN_SIGNOFFS`** *(Giáo trình & kiểm chứng kỹ thuật 6/6 học phần + 20/20 IAM đã hoàn tất live 100% trên `v0.3.7-g2-rc`; tuân thủ No-Mock giữ nguyên 19/20 ô chữ ký cá nhân chờ xác nhận thực tế từ học viên).*

---

### HỒ SƠ ĐÍNH KÈM TRONG `uat/g2/ckpa-113/`
1. [tai-lieu-huong-dan-su-dung-tieng-viet-g2.md](./tai-lieu-huong-dan-su-dung-tieng-viet-g2.md) — Giáo trình tiếng Việt 6 học phần đã đồng bộ 100% sang **`v0.3.7-g2-rc`** (`f1e5119`).
2. [20_named_users_training_attendance_and_signoff_matrix.csv](./20_named_users_training_attendance_and_signoff_matrix.csv) — Ma trận điểm danh & ký xác nhận 5 Purchaser Rep Users + 15 Named Users (`SN-USR-01..20`, `16 reader`, `1 policy_owner`, `1 steward`, `2 administrator`, `0% S1–S5`).
3. [CKPA-113_Live_6Modules_20Users_Verification_2026-12-10.log](./CKPA-113_Live_6Modules_20Users_Verification_2026-12-10.log) & [CKPA-113_Live_6Modules_20Users_Verification_2026-12-10.json](./CKPA-113_Live_6Modules_20Users_Verification_2026-12-10.json) — Bằng chứng chạy live 6/6 học phần + 20/20 tài khoản Named Users IAM + chặn SoD `S4` trên `v0.3.7-g2-rc`.
4. Bộ 4 ảnh chụp màn hình UI thực hành trực tiếp trên `http://localhost:3000` (`v0.3.7-g2-rc`):
   - [CKPA-113_UI_01_hp01_hp02_chat_3zones.png](./CKPA-113_UI_01_hp01_hp02_chat_3zones.png) — Học phần 1 & 2 (`/chat`: `Ngày hiệu lực`, phạm vi 6 chiều, `O1=OFF`, `ANS-178CB01CD4`, `138 từ`, `1.60s`)
   - [CKPA-113_UI_02_hp06_chat_effort_bar_logged.png](./CKPA-113_UI_02_hp06_chat_effort_bar_logged.png) — Học phần 6 (`EffortBar` trên `/chat` ghi nhận live: `Đã ghi nhận ca · 00:57 · Giải quyết được`)
   - [CKPA-113_UI_03_hp03_feedback_queue_5labels.png](./CKPA-113_UI_03_hp03_feedback_queue_5labels.png) — Học phần 3 (`/referrals` tab `Hàng đợi phản hồi`: đủ 5 nhãn `KNW 07` `FBK-55A0AA1AF5`..`FBK-665DB92382`, `Chờ rà soát`, `auto_applied=false`)
   - [CKPA-113_UI_04_hp06_admin_pilot_effort_logs.png](./CKPA-113_UI_04_hp06_admin_pilot_effort_logs.png) — Học phần 6 (`/admin` tab `Nhật ký nỗ lực Pilot`: `2` ca, TB `00:59`, `100%` giải quyết, nút `Xuất CSV (UTF-8)`)

---

## 1. KẾT QUẢ KIỂM CHỨNG LIVE 6/6 HỌC PHẦN & 20/20 IAM TRÊN `v0.3.7-g2-rc`

Trước khi tổ chức phiên thu xác nhận ký của 19 nhân sự còn lại, `[P4]` Lead Trainer đã trực tiếp thực hành và kiểm chứng toàn bộ 6 học phần cùng danh mục 20 tài khoản IAM trên bản chốt cuối **`v0.3.7-g2-rc`** (`main @ f1e5119`):

| Hạng mục kiểm chứng | Kết quả thực tế trên `v0.3.7-g2-rc` (`2026-12-10`) | Trạng thái |
|---|---|:---:|
| **IAM 20/20 Named Users & SoD** | `20/20` tài khoản trong `G1_NAMED_USERS_DIRECTORY` đăng nhập (`/identity/token`) → kiểm tra hồ sơ (`/identity/me`) → đăng xuất (`/identity/logout`) thành công; `[S4]` (`independent_evaluator`) gọi `POST /api/v1/audit/effort-logs` bị chặn **`HTTP 403`** đúng SoD. | **PASS** |
| **HP-01: Ngày chi phối `UTC+7`** | Chặn `allow_future_preview=true` đối với `reader` (`HTTP 403 FUTURE_PREVIEW_FORBIDDEN`); truy vấn ngày lịch sử `2026-10-15` trả về `ANS-647A86C20D` kèm `is_historical=True`. | **PASS** |
| **HP-02: `Citation-First` & 3 vùng `ANS 03`** | Truy vấn live `ANS-3524218586` (`138` từ, `o1_enabled=false`) và trên UI `ANS-178CB01CD4` (`138` từ, `1.60s`); kiểm chứng chu kỳ `active_view_refresh_interval_seconds=60` và chặn `/o1/context/import` (`HTTP 403`). | **PASS** |
| **HP-03: Đủ 5 nhãn `KNW 07`** | Gửi thành công 5/5 nhãn (`missing_source`, `outdated_rule`, `wrong_scope`, `missing_exception`, `rejected`) trả `HTTP 201`, `100% auto_applied=false` (`FBK-55A0AA1AF5`..`FBK-665DB92382`), hiển thị rõ trên `/referrals` (`CKPA-113_UI_03`). | **PASS** |
| **HP-04: `Local Referral` 3 trạng thái `KNW 05`** | Tạo phiếu `REF-5A95A74DBF` bởi `p4-tra-my` và `[P2]` hoàn tất đủ 3 trạng thái `referred -> owner_responded -> closed` (HTTP 200). | **PASS** |
| **HP-05: `Manual Fallback OPS 05`** | Đã hoàn tất diễn tập live 5/5 Rep Users (`U1..U5`) + UI thực địa tại `CKPA-110` PR #94 (đã merge `develop @ 74c972b`, bật/tắt `< 50ms`, fail-closed UI `0.07s`, RTO `<< 15 phút`). | **PASS** |
| **HP-06: `Observed Effort` 20 ngày (`EffortBar`)** | Ghi nhận thành công qua API (`EFF-47965EF3A3`, `60s`, `resolved`) và trực tiếp trên UI `EffortBar` (`TASK-D3F9FEAC`, `00:57`, `Giải quyết được`); kiểm chứng hiển thị bảng `/admin` tab `Nhật ký nỗ lực Pilot` và xuất CSV (`GET /api/v1/audit/effort-logs/export.csv` HTTP 200). | **PASS** |

---

## 2. TRẠNG THÁI ĐIỂM DANH & KÝ XÁC NHẬN 5 PURCHASER REP USERS / 20 NAMED USERS (NO-MOCK)

Tuân thủ tuyệt đối nguyên tắc **No-Mock** (không tự điền thay chữ ký cá nhân của các thành viên khác):

| Mã User | Họ và tên | Vai trò RFP | RBAC (`SEC 01`) | Trạng thái cập nhật (`2026-12-10`) |
|:---:|---|---|:---:|:---|
| `SN-USR-01` | **Ngô Thị Trà My** | `[P4]` Staff users / Lead Trainer | `reader` | **`TRAINER_LIVE_VERIFIED`** — Đã chạy thực hành live 6/6 học phần trên `v0.3.7-g2-rc` & ký cam kết (`2026-12-10`) |
| `SN-USR-02` | **Vắn Mỹ Vân** | `[P1]` Purchaser Sponsor | `reader` | Đã xác minh tài khoản & HP-04/05 trong Drill `CKPA-110` PR #94; chờ xác nhận ký cá nhân `PENDING_SIGNOFF` |
| `SN-USR-03` | **Trương Đình Hữu Tài** | `[P2]` Policy Owner | `policy_owner` | Đã thực hành live `CKPA-95` WP05 & HP-04/05 Drill `CKPA-110` PR #94; chờ xác nhận ký cá nhân `PENDING_SIGNOFF` |
| `SN-USR-04` | **Trần Chí Kha** | `[P3]` Data Steward | `steward` | Đã xác minh live `CKPA-117` & HP-04/05 Drill `CKPA-110` PR #94; chờ xác nhận ký cá nhân `PENDING_SIGNOFF` |
| `SN-USR-05` | **Nguyễn Anh Khoa** | `[P5]` Privacy & Security Owner | `administrator` | Đã xác minh tài khoản & HP-04/05 trong Drill `CKPA-110` PR #94; chờ xác nhận ký cá nhân `PENDING_SIGNOFF` |
| `SN-USR-06..20` | **15 Named Users vận hành** | `STAFF-01..STAFF-15` | `14 reader`, `1 administrator` | `PENDING_LIVE_TRAINING` / `PENDING_SIGNOFF` (đã cập nhật mục tiêu sang `v0.3.7-g2-rc`) |

---

## 3. BƯỚC TIẾP THEO ĐỂ CHỐT `Done` CHO `CKPA-113` (GỠ BLOCK `CKPA-119`)

1. **Đã xử lý xong hoàn toàn Blocker #2 của `[S1]` (`#10489`):** Giáo trình tiếng Việt và toàn bộ ma trận đã đồng bộ sang **`v0.3.7-g2-rc` (`main @ f1e5119`)**, kèm bằng chứng chạy live `6/6` học phần và `20/20` tài khoản IAM.
2. **Thu xác nhận ký thực tế của `19/20` nhân sự còn lại (Blocker #1):** Kính đề nghị `[P1]`, `[P2]`, `[P3]`, `[P5]` xác nhận hoàn tất đào tạo & ký cam kết *Citation-First + Effort 20 ngày* trực tiếp trên Jira `CKPA-113` cùng danh sách điểm danh 15 Named Users vận hành (`SN-USR-06..20`) để `[P4]` cập nhật commit cuối chốt `20/20` chữ ký thật và đóng `Done` cho `CKPA-113`.
