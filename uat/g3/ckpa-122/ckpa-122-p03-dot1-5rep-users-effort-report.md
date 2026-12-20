# BÁO CÁO NHẬT KÝ ĐO THỜI GIAN THỰC TẾ ĐỢT 1 (`P01–P06` / PHIÊN `P03`) — 5 PURCHASER REP USERS (`CKPA-122`)

> **TRẠNG THÁI:** `READY_FOR_P3_REVIEW_AND_S4_AUDIT` (Đã ghi nhận đủ **`5/5` Purchaser Rep Users (`30/30` slot chuẩn Đợt 1 — `30` `distinct_task_id`, `0` trùng lặp, `0% PII`, `0% S1–S5`; tỷ lệ cân bằng `14` `arm_a_manual` [`46.67%`] / `16` `arm_b_ckpa` [`53.33%`], đạt biên `±5%`)**: `[P4]` Ngô Thị Trà My (`6/6`), `[P1]` Vắn Mỹ Vân (`6/6`), `[P2]` Trương Đình Hữu Tài (`6/6`), `[P3]` Trần Chí Kha (`6/6`) và `[P5]` Nguyễn Anh Khoa (`6/6`). Đã đối soát `28/30` slot với `/admin` CSV `pilot_effort_logs_2026-12-20_p06_5of5.csv` [SHA-256 `4bb8828f5cbdad0381bb983d30c61799cd3742fba213c500415a2bef4c08d06c`, xuất `18:05 20/12/2026`]; `2/30` ca mới của `[P4]` (`EFF-79DF1552D8`, `EFF-7CB2031F0B`) đã ghi live lúc `18:38 20/12/2026`, đang chờ `[P3]` xuất bản chụp CSV chốt sau `18:38` và `[S4]` xác nhận tách `16` ca kiểm thử/daily check bổ sung ngày `20/12` tại `CKPA-124`).

---

## 1. THÔNG TIN TRUY VẾT & QUẢN TRỊ

- **Mã công việc Jira:** `CKPA-122` — `[G3][S7][P03] Đợt 1: 5 NSD (ngoài S1-S5) ghi Effort Arm A/B`
- **Parent Epic:** `CKPA-121` — `[G3][WP05-06] Vận hành 10 Ngày (20 Phiên) Giám sát & Nghiệm thu G3`
- **Tiêu chí nghiệm thu G3:** `G3-AC01`, `G3-AC02` (**Mandatory `M`**) | **RFP:** Mục 2 (`20` named users, `5` concurrent sessions), Mục 8 (*Effort gate* — đủ 6 thành phần thời gian: preparation, checking, failed attempts, corrections, unused answers, fallback), VN 06, Waiver `CKPA-G3-WAIVER-2026-12-18` v2.2 (`20` phiên).
- **Nhánh Git (Purchaser Repo):** `uat/CKPA-122-p03-dot1-5rep-effort-arm-ab` (`Base: develop`)
- **Chủ trì (Assignee):** `[P4]` Ngô Thị Trà My (`p4-tra-my`, *Staff Users Lead*, Nhóm `N2`)
- **Phối hợp (Collaborators):** `[P1]` Vắn Mỹ Vân, `[P2]` Trương Đình Hữu Tài, `[P3]` Trần Chí Kha, `[P5]` Nguyễn Anh Khoa (**`100%` ngoài `S1–S5`, `0% S3`, `0% S4`**); `[S1]` Hoàng Tiến chỉ hỗ trợ kỹ thuật L1 (tuyệt đối **không** nhập/sửa hộ Effort); `[S4]` Phạm Quý Hải kiểm toán độc lập (`CKPA-124`).
- **Lịch vận hành theo Waiver `v2.2` (`CKPA-133` PR #119):**
  - Toàn kỳ G3: **10 Ngày / 20 Phiên (`P01–P20`: `18–27/12/2026`)**, Hội đồng G3 `17:00 28/12/2026`.
  - Đợt 1 (Sprint 7): **`P01–P06` (`18–20/12/2026`)**.
  - Phiên trọng tâm `CKPA-122`: **`P03` (`00:00–12:00 19/12/2026 UTC+7`)**, hạn chốt `12:00 19/12/2026`.
- **Điều kiện mở khóa đã xác nhận `Done`:**
  - `CKPA-184` (`Done`, Supplier PR #118 @ `542f09b`, CI `13/13 PASS`, live `OPS 02` `p95 = 6.76s <= 25.0s`, `0` failures/throttling).
  - `CKPA-133` (`Done`, Supplier PR #119 @ `afb9ab1`, Waiver `v2.2`, reset đồng hồ Pilot về `0/1000` packages & `0/2000` calls, `5/5` Purchaser Rep Users `LOCKED_VERIFIED`).
- **Môi trường thực thi Live Pilot:** `https://20.46.119.178.sslip.io` (Azure `Japan East`, build đóng băng `v0.3.8-g3-rc @ 542f09b`, `OPTION_O1_ENABLED = False`, `LLM_ALLOW_TRAINING = False`, `LLM_ZERO_DATA_RETENTION = True`, `0% PII`, Code Freeze).

---

## 2. HỒ SƠ ĐÍNH KÈM TRONG `uat/g3/ckpa-122/`

1. [p01_p06_arm_a_vs_arm_b_balancing_schedule.csv](./p01_p06_arm_a_vs_arm_b_balancing_schedule.csv) — Lịch phân tầng bắt chéo `arm_a_manual` (Thư viện sạch) vs `arm_b_ckpa` (Hệ thống CKPA) cho 5 Purchaser Rep Users trong Đợt 1 (`P01–P06`, trọng tâm `P03`).
2. [p01_p06_observed_effort_log.csv](./p01_p06_observed_effort_log.csv) — Nhật ký đo Observed Effort chi tiết đủ 6 thành phần RFP Mục 8 (`prep_min`, `search_or_query_min`, `verify_min`, `failed_attempts_min`, `corrections_rework_min`, `unused_answer_min`, `fallback_min`), đối chiếu & gộp trùng `distinct_task_id` từ `/admin` CSV (`pilot_effort_logs.csv`, 13 cột).
3. [p01_p06_fallback_and_knw07_log.csv](./p01_p06_fallback_and_knw07_log.csv) — Nhật ký cờ phản hồi 5 nhãn `KNW 07`, phiếu `Local Referral` (`KNW 05`) và các ca `Manual Fallback` phát sinh trong Đợt 1 (`P01–P06`).

---

## 3. TỔNG HỢP KẾT QUẢ VẬN HÀNH ĐỢT 1 (`P01–P06` / PHIÊN `P03`)

### 3.1. Độ phủ phiên & tham gia của 5 Purchaser Rep Users (`100%` ngoài `S1–S5`)

| Mã User | Tài khoản Live | Họ và tên | Vai trò / RBAC | Số ca `arm_a_manual` | Số ca `arm_b_ckpa` | Tổng `distinct_task_id` | Ngoại lệ ngẫu nhiên hóa | Trạng thái |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `SN-USR-01` | `p4-tra-my` | Ngô Thị Trà My | `[P4]` (`reader`) | `3` | `3` | `6` | `0` | `COMPLETED_BATCH1_LIVE (6/6 — 50%/50%)` |
| `SN-USR-02` | `p1-my-van` | Vắn Mỹ Vân | `[P1]` (`policy_owner`, `reader`) | `3` | `3` | `6` | `0` | `COMPLETED_BATCH1_LIVE (6/6 — 50%/50%)*` |
| `SN-USR-03` | `p2-huu-tai` | Trương Đình Hữu Tài | `[P2]` (`policy_owner`) | `2` | `4` | `6` | `0` | `COMPLETED_BATCH1_LIVE (6/6 — 2A/4B)` |
| `SN-USR-04` | `p3-chi-kha` | Trần Chí Kha | `[P3]` (`steward`) | `3` | `3` | `6` | `0` | `COMPLETED_BATCH1_LIVE (6/6 — 50%/50%)` |
| `SN-USR-05` | `p5-anh-khoa` | Nguyễn Anh Khoa | `[P5]` (`administrator`, `privacy_security_owner`) | `3` | `3` | `6` | `0` | `COMPLETED_BATCH1_LIVE (6/6 — 50%/50%)*` |
| `SN-USR-06..20` | `15` suất dự phòng | `STAFF-01..15` | `RESERVED_CAPACITY_SLOT` | `N/A` | `N/A` | `N/A` | `N/A` | `P1 Scope Clarification (#10589)` |
| **TỔNG ĐỢT 1 (30 slot chuẩn 5/5)** | **5/5 Rep Users (`0% S1–S5`)** | — | — | **`14` (`46.67%`)** | **`16` (`53.33%`)** | **`30`** | **`0`** | **ĐẠT biên `±5%` (`45%–55%`)**; chờ `[P3]` xuất CSV sau `18:38` |

*\*Ghi chú minh bạch (No-Mock) về `16` bản ghi `arm_b_ckpa` phát sinh thêm trong ngày `20/12/2026` trên raw `/admin` CSV (`pilot_effort_logs_2026-12-20_p06_5of5.csv`, tổng `44` dòng tại `18:05` → `46` dòng sau khi cộng `2` ca mới của `[P4]` lúc `18:38`):*
- `p5-anh-khoa`: phát sinh thêm **`13` ca `arm_b_ckpa`** (`10:41–11:00 20/12`, không có Arm A đối ứng) làm kéo tỷ trọng trên tập raw toàn server (`44` dòng tại `18:05`: `13A/31B = 29.55%/70.45%`; `46` dòng sau `18:38`: `14A/32B = 30.43%/69.57%`) lệch khỏi biên `±5%`. Đã đề nghị `[P5]` xác nhận tách rõ `6` slot chuẩn Đợt 1 (`3A/3B` ngày `19/12`) với `13` ca kiểm thử bổ sung ngày `20/12` để `[S4]` (`CKPA-124`) đối chiếu nhất quán.
- `p1-my-van`: phát sinh thêm **`3` ca `arm_b_ckpa`** daily P06 check (`17:09–17:29 20/12`), trong đó `2` bản ghi (`EFF-0627BC883B`, `EFF-D7E4F91104`) ghi nhận `lookup_seconds = 0` — đã đề nghị `[P1]` ghi chú nguyên nhân để `[S4]` kiểm toán minh bạch.

### 3.2. Phân bổ theo 3 Họ Chính sách (`POL-001`, `POL-002`, `POL-003`) — 30 slot chuẩn Đợt 1

| Họ Chính sách | Mô tả nghiệp vụ | Số ca `arm_a_manual` | Số ca `arm_b_ckpa` | Tổng Đợt 1 | Tỷ lệ đủ 6 thành phần RFP Mục 8 | Số ca trùng `distinct_task_id` |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `POL-001` | Báo giá, chiết khấu & phê duyệt thương mại | `4` | `9` | `13` | `100%` (`5/5` Rep Users) | `0` |
| `POL-002` | Quản trị thông tin khách hàng CRM & bảo mật | `6` | `3` | `9` | `100%` (`5/5` Rep Users) | `0` |
| `POL-003` | Dịch vụ kỹ thuật & bảo hành thiết bị | `4` | `4` | `8` | `100%` (`5/5` Rep Users) | `0` |
| **TỔNG (`5/5` Rep Users)** | **03 họ chính sách** | **`14`** | **`16`** | **`30`** | **`100%`** | **`0`** |

### 3.3. Quy tắc kỹ thuật ghi `POST /api/v1/audit/effort-logs` & Đối chiếu `/admin` CSV

- **Tách bạch nhánh đối chứng (`pilot_arm`):**
  - `arm_b_ckpa`: Ghi trực tiếp qua `EffortBar` trên `/chat` (hoặc `POST /api/v1/audit/effort-logs` với `pilot_arm="arm_b_ckpa"`, gắn `answer_package_id`). Chỉ bấm `Ca mới` khi đổi tác vụ nghiệp vụ; không bấm `Ca mới` khi `/follow-up`, `/regenerate` hoặc gặp `HOLD`.
  - `arm_a_manual`: Ghi qua `POST /api/v1/audit/effort-logs` với `pilot_arm="arm_a_manual"`, `answer_package_id=null`, mã chuẩn `TASK-G3-ARMA-P{01..06}-U{01..05}-{SEQ3}` (ví dụ `TASK-G3-ARMA-P03-U01-001`).
- **Bảo toàn chỉ số `is_lost_effort` (Phương án A):**
  - `manual_rework_seconds` **chỉ ghi** thời gian làm lại, thử lỗi, tra tay bổ sung hoặc fallback thật sự (`failed_attempts_min + corrections_rework_min + fallback_min`).
  - Thời gian chuẩn bị (`prep_min`) và thời gian đối chiếu ngoài tab (`offtab_verify_min`) ghi chuẩn hóa tại cột `note` (không PII): `prep=<X>m; offtab=<Y>m` để đối chiếu 1–1 giữa `/admin` `pilot_effort_logs.csv` và sổ 6 thành phần RFP Mục 8.
- **Tổng hợp kết quả Đợt 1 (`5/5` Rep Users — `30/30` slot chuẩn Đợt 1):**
  - Tổng tác vụ chuẩn Đợt 1 (`distinct_tasks`): **`30`** (`0` trùng lặp `distinct_task_id`, `admin_merged_row_count = 1` cho `30/30` dòng); trên server raw `/admin` tính tới `18:38 20/12/2026` có **`46` dòng** (`44` dòng trong bản chụp `18:05` `SHA-256: 4bb8828f5cbdad0381bb983d30c61799cd3742fba213c500415a2bef4c08d06c` + `2` ca mới `EFF-79DF1552D8`, `EFF-7CB2031F0B` của `[P4]`).
  - Cân bằng Arm A / Arm B trên `30` slot chuẩn Đợt 1 (`5/5`): **`14` `arm_a_manual` (`46.67%`)** vs **`16` `arm_b_ckpa` (`53.33%`)** — **ĐẠT** biên dung sai `±5%` (`45%–55%`) của `CKPA-124`.
  - Phân loại `outcome` (`arm_b_ckpa`, `n=16` trên `30` slot chuẩn): `resolved`: **`10`** (`2` `[P4]` + `2` `[P5]` + `3` `[P2]` + `3` `[P3]`), `needs_referral`: **`4`** (`1` `[P4]` kèm `REF-9526B33877` + `3` `[P1]`), `manual_lookup_needed`: **`2`** (`1` `[P2]` kèm `REF-1EAB260F79` + `1` `[P5]` kèm `REF-C0B9632DF6`), `unused_or_abandoned`: **`0`**.
  - Cờ phản hồi `KNW 07` (`auto_applied = false`): `0` ca (`missing_source`: `0`, `outdated_rule`: `0`, `wrong_scope`: `0`, `missing_exception`: `0`, `rejected`: `0`).
  - Ca `HOLD` / `Local Referral` / `Manual Fallback`: `7` sự kiện ghi nhận trong `p01_p06_fallback_and_knw07_log.csv` (đồng bộ `CKPA-128` PR #119: **`3/3` phiếu `Local Referral` thật đã `closed`** gồm `REF-9526B33877` [`TASK-B88B0E01`], `REF-C0B9632DF6` [`TASK-C8891A43`] và `REF-1EAB260F79` [`TASK-1CF1C295`, xử lý qua tài khoản có thẩm quyền khác `p1-my-van` theo SoD chống tự duyệt]).

---

## 4. KIỂM TRA TUÂN THỦ & BÀN GIAO CHO `[S4]` (`CKPA-124`)

- [x] `100%` tác vụ trong [p01_p06_observed_effort_log.csv](./p01_p06_observed_effort_log.csv) (`30/30` slot chuẩn, `5/5` Rep Users) có `distinct_task_id` duy nhất (`0` trùng).
- [x] `100%` tác vụ ghi nhận đủ 6 thành phần thời gian RFP Mục 8 (`prep_min`, `search_or_query_min`, `verify_min`, `failed_attempts_min`, `corrections_rework_min`, `unused_answer_min`, `fallback_min`).
- [x] `0%` nhân sự Supplier (`S1–S5`) trong 5 Purchaser Rep Users (`SN-USR-01..05`); `[S1]` không nhập/sửa hộ Effort.
- [x] `0% PII` trong toàn bộ báo cáo & CSV (đã chạy `python scripts/ci_purchaser_guard.py` — **PASS**).
- [x] Đã nhận bản chụp `pilot_effort_logs_2026-12-20_p06_5of5.csv` từ `[P3]` (`18:05 20/12`), đồng thời đề nghị `[P3]` xuất bản chụp chốt sau `18:38` (bổ sung `2` ca mới của `[P4]`) và thông báo `[S4]` Phạm Quý Hải kiểm toán độc lập cho `CKPA-124`.

| Vai trò | Họ và tên | Trạng thái xác nhận Đợt 1 | Ngày xác nhận (`UTC+7`) |
| :--- | :--- | :---: | :---: |
| **`[P4]` Staff Users Lead (Lập báo cáo)** | Ngô Thị Trà My | `SUBMITTED_FOR_REVIEW (5/5 — 30/30)` | `2026-12-20` |
| **`[P3]` Data Steward (Trích xuất `/admin` & Duyệt PR `/uat/`)** | Trần Chí Kha | `PENDING_REVIEW` | `TBD` |
| **`[S4]` Quality Lead (Kiểm toán độc lập `CKPA-124`)** | Phạm Quý Hải | `PENDING_AUDIT` | `TBD` |
