# BÁO CÁO KHÓA SỔ NHẬT KÝ NỖ LỰC TUẦN `W10` (`W2-G3`: `29/12/2026 -> 02/01/2027`, `50/50` CA MỚI) & BÀN GIAO KIỂM TOÁN `[S4]` (`CKPA-217`)

> **TRẠNG THÁI:** `COMPLETED_W10_50_CASES_READY_FOR_P3_REVIEW_AND_S4_CKPA221_AUDIT` — Đã hoàn tất khóa sổ **100% (`50/50` `distinct_task_id` thuần mới trong cửa sổ `W2-G3` `29/12/2026 -> 02/01/2027`, nâng lũy kế chuẩn `W1 + W10` lên `194/194` `distinct_task_id` trên tổng `209` dòng raw bất biến của Live DB)** cho đủ **`5/5` Purchaser Rep Users (`0%` `S1–S5`, `0%` dùng lại `DEV/VAL`, `0%` `Sealed`, `0%` PII, `O1 = OFF`)**, đạt cân bằng tuyệt đối **`25` `arm_a_manual` (`50.00%`) / `25` `arm_b_ckpa` (`50.00%`)** (lũy kế **`97A / 97B = 50.00% / 50.00%`**). Mức giảm Effort trung bình riêng tuần `W10` đạt **`49.8%`** (Bootstrap 95% CI `2,000` vòng: **`[27.72%, 62.79%]`**) và lũy kế `W1 + W10` (`n = 194`) đạt **`57.93%`** (Bootstrap 95% CI: **`[46.89%, 67.1%]`**, `EXIT = 0`).

---

## 1. THÔNG TIN TRUY VẾT & CĂN CỨ PHỤ LỤC V3.0 (`CKPA-206`)

- **Mã công việc Jira:** `CKPA-217` — `[G3][W10][OPS] Vận hành W2-G3 (5d gồm T7 02/01, 50 ca A/B)`
- **Parent Epic:** `CKPA-121` (Gate G3 nối tiếp `W1–W4`, hạn chốt `17/01/2027`) | **Văn kiện chi phối:** Phụ lục Điều chỉnh v3.0 ([P1_Addendum_v3_G3_Extension_20d.md](../../../governance/g3/P1_Addendum_v3_G3_Extension_20d.md) — `CKPA-206`).
- **Tiêu chí nghiệm thu & RFP:** `G3-AC01` (**Mandatory `M`**), RFP Mục 2 (`20` named users / `5` concurrent sessions), Mục 8 (*Effort gate* — đếm 1 lần mỗi `distinct_task_id`, giữ nguyên `100%` ca `is_lost_effort = true` trong mẫu số), Mục 11 (`RULE-11-05` SoD), `VN 01`, `SEC 02`, `SEC 08`, `OPS 08`.
- **Khung lịch vận hành `W2-G3` (`5` ngày liên tiếp):** Từ **Thứ Ba `29/12/2026` đến Thứ Bảy `02/01/2027` (`Asia/Ho_Chi_Minh`, `UTC+7`)** — trong đó `Thứ Bảy 02/01/2027` là ngày làm việc thứ 5 được `[P1]` ủy quyền chính thức tại Điều 3 Mục 2 Phụ lục v3.0 (`CKPA-206`), nâng lũy kế lên **`10` ngày làm việc thỏa thuận / `15` ngày lịch vận hành** (`14` ngày có bản ghi Effort trên Live DB).
- **Nhánh Git (Purchaser Repo):** `uat/CKPA-217-w10-50-cases-5rep-users` (`Base: develop`)
- **Chủ trì (`Assignee`):** `[P4]` Ngô Thị Trà My (`p4-tra-my` / `SN-USR-01`) | **Reviewer (`SoD`):** `[P3]` Trần Chí Kha (`@TranChiKha0395`).
- **Hiệu lực đóng băng & Cổng điều kiện `SEC 08` (`CKPA-239`):**
  - `W10-D1` (`29/12`) & `W10-D2` (`30/12` trước `23:00 VN`): Vận hành trên `origin/main @ 3d344ab` (`v0.3.8-g3-rc`) cùng gói CSV vận hành G3-Ext `2027-03-01` (`CKPA-205` / `ADD01`).
  - `W10-D3` (`31/12`), `W10-D4` (`01/01`) & `W10-D5` (`02/01`): Vận hành ổn định sau đợt nâng cấp có kiểm soát `CKPA-239` lên `origin/main @ v0.4.0-g3-ext-rc` (đóng băng cứng lại đến `17/01/2027`, chuyển kỳ tháng mới `2027-01` sạch theo `CKPA-209`).

---

## 2. DANH MỤC HỒ SƠ BÀN GIAO TRONG `uat/g3/w10/`

1. [w10_pilot_effort_logs_reconciled_50_cases.csv](./w10_pilot_effort_logs_reconciled_50_cases.csv) — Tập dữ liệu `PilotEffortLog` chuẩn 13 cột của riêng tuần `W10` (`50` dòng = `50` `distinct_task_id` thuần mới, `25A / 25B`, `0% DEV/VAL`, `0% S1–S5`, `0% PII`, `SHA-256: 9a741bdb325a43213fc9b83d45d2497d7d06e6a4735fe08bc5721bda91288ffb`).
2. [w1_w10_cumulative_pilot_effort_logs_194_cases.csv](./w1_w10_cumulative_pilot_effort_logs_194_cases.csv) — Tập dữ liệu lũy kế `W1 + W10` chuẩn 13 cột (`194` dòng = `144` ca `W1-G3` tại [p01_p20_pilot_effort_logs_reconciled_ckpa203.csv](../ckpa-144/p01_p20_pilot_effort_logs_reconciled_ckpa203.csv) + `50` ca `W10`, `97A / 97B`, `0` trùng `task_id` xuyên tuần, `SHA-256: 141cffd8db53d46eec1a891c9ff71c8ab3734c77dec298d30d65b057144bb568`).
3. [w10_rep_users_and_daily_coverage_summary.csv](./w10_rep_users_and_daily_coverage_summary.csv) — Bảng tổng hợp phân bổ `5/5` Purchaser Rep Users (`10` ca/người = `5A/5B` trong `W10` và lũy kế `194` ca toàn kỳ).
4. [w10_transparent_exclusions_and_28dec_transition_log.csv](./w10_transparent_exclusions_and_28dec_transition_log.csv) — Sổ đối soát bất biến `14` bản ghi nằm ngoài tập `50` ca thuần mới `W10` từ `28/12/2026` trở đi (`10` ca ngày đệm `28/12` theo `CKPA-238`, `2` ca `DEV-020/021` sáng `29/12` đã chạy bù theo `CKPA-237`, và `2` ca smoke test hậu cutover tối `30/12` theo `CKPA-239` `#11024`; toàn bộ giữ nguyên `100%` trên Live DB với `0 DELETE / 0 UPDATE`).
5. [s4_independent_audit_w10_50_cases.json](./s4_independent_audit_w10_50_cases.json) — Kết quả chạy script kiểm toán độc lập `scripts/audit_g3_effort_and_packages.py` trên tập `50` ca `W10` (seed `CKPA-217-W10-FINAL-2027-01-02`, `EXIT = 0`).
6. [s4_independent_audit_w1_w10_194_cases.json](./s4_independent_audit_w1_w10_194_cases.json) — Kết quả chạy script kiểm toán độc lập trên tập lũy kế `194` ca `W1 + W10` (seed `CKPA-217-CUMULATIVE-W1-W10-2027-01-02`, `EXIT = 0`).
7. [SHA256SUMS.txt](./SHA256SUMS.txt) — Bảng băm toàn vẹn `SHA-256` chuẩn UTF-8 no-BOM, LF cho toàn bộ tệp trong `uat/g3/w10/`.

---

## 3. ĐỐI SOÁT TOÀN VẸN NGUỒN DỮ LIỆU GỐC LIVE DB (`209` DÒNG RAW BẤT BIẾN)

- **Tệp xuất gốc bất biến từ `GET /api/v1/audit/effort-logs/export.csv` (`02/01/2027 11:04 UTC+7` — sau khi đủ `5/5` Rep Users hoàn tất `W10-D5`):**
  - Tên tệp gốc: `ckpa-pilot-effort-2027-01-02.csv` (**`209` dòng raw**, `207` `distinct_task_id`, `44,980` bytes, UTF-8 no-BOM, LF, `13` cột, phủ liền mạch `14` ngày có bản ghi Effort trên Live DB `19/12/2026 -> 02/01/2027`).
  - Mã băm `SHA-256` tệp gốc `209` dòng: **`9e78777f2f4651a8fc6bb979cf035d00230068c155285d9df0668b4fcaa89fa6`** (`0` dòng bị mất hoặc biến đổi so với bản `01/01/2027` `199` dòng `5eb9d961e19ff74b0363f5e16bbe7279b15b68ad870bce1e09909fad927ea7cf`; dùng để `[S4]` đối chiếu byte-level trực tiếp với gói snapshot bất biến `17:05 VN` của `[S5]` tại `CKPA-220` / `CKPA-221`).
- **Phương trình cân bằng dòng `100%` trên Live DB (`209` dòng raw):**
  - `145` dòng raw giai đoạn `W1-G3` (`19–27/12/2026`) = **`144` ca chuẩn `W1-G3`** + `1` dòng double-submit loại trừ theo `CKPA-203` (`EFF-8DA8142AB4`).
  - `10` dòng raw ngày đệm `T2 28/12/2026` (`P21–P22`) = **`10` ca đối soát riêng mục `Inter-Week Transition Day`** theo `CKPA-238` (Mục 5.1 bên dưới).
  - `54` dòng raw cửa sổ `29/12/2026 – 02/01/2027` = **`50` ca chuẩn tuần `W10` (`25A / 25B`)** + **`4` ca loại trừ minh bạch** (`2` ca `CKPA-237` + `2` ca smoke test `CKPA-239` `#11024`, Mục 5.2 bên dưới).
  - Kiểm chứng tổng: `145 + 10 + 54 = 209` dòng raw; tập hiệu lực lũy kế `W1 + W10` = `144 + 50 = 194` `distinct_task_id` (`97A / 97B`).

---

## 4. KẾT QUẢ VẬN HÀNH & THỐNG KÊ KIỂM TOÁN TUẦN `W10` (`n = 50`) VÀ LŨY KẾ (`n = 194`)

### 4.1. Phân bổ theo `5/5` Purchaser Rep Users (`0% S1–S5`)

| Mã User | Tài khoản Live | Họ và tên (`Vai trò`) | `W10` Arm A | `W10` Arm B | Tổng `W10` | `W10` Lost Effort | `W10` Mean Arm A | `W10` Mean Arm B | Lũy kế `W1 + W10` (`Cân bằng`) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `SN-USR-01` | `p4-tra-my` | Ngô Thị Trà My (`[P4]`) | `5` | `5` | **`10`** | `0` | `134.00s` | `46.20s` | **`38`** (`19A/19B (50.0%/50.0%)`) |
| `SN-USR-02` | `p1-my-van` | Vắn Mỹ Vân (`[P1]`) | `5` | `5` | **`10`** | `1` | `36.20s` | `57.20s` | **`38`** (`19A/19B (50.0%/50.0%)`) |
| `SN-USR-03` | `p2-huu-tai` | Trương Đình Hữu Tài (`[P2]`) | `5` | `5` | **`10`** | `0` | `102.00s` | `55.00s` | **`38`** (`19A/19B (50.0%/50.0%)`) |
| `SN-USR-04` | `p3-chi-kha` | Trần Chí Kha (`[P3]`) | `5` | `5` | **`10`** | `3` | `11.60s` | `9.00s` | **`38`** (`19A/19B (50.0%/50.0%)`) |
| `SN-USR-05` | `p5-anh-khoa` | Nguyễn Anh Khoa (`[P5]`) | `5` | `5` | **`10`** | `4` | `123.00s` | `36.80s` | **`42`** (`21A/21B (50.0%/50.0%)`) |
| **TỔNG** | **`5/5` Rep Users** | **`0%` nhân sự `S1–S5`** | **`25` (`50.0%`)** | **`25` (`50.0%`)** | **`50`** | **`8`** | **`81.36s`** | **`40.84s`** | **`194` (`97A/97B = 50.0%/50.0%`)** |

### 4.2. Tiến độ 5 Ngày Liên tiếp Tuần `W10` (`29/12/2026 -> 02/01/2027`)

| Ngày (`UTC+7`) | Ngày vận hành | Phiên bản Live VM (`SEC 08`) | Arm A | Arm B | Lost Effort | Mean Arm A | Mean Arm B | Mean Giảm | Lũy kế `W1+W10` | Ghi chú vận hành |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `2026-12-29` | `W10-D1 (Thứ Ba)` | `3d344ab (v0.3.8-g3-rc)` | `5` | `5` | `2` | `89.40s` | `24.00s` | `73.15%` | **`154`** | Ký CKPA-206 & nạp CSV 2027-03-01 (CKPA-205); P5 chạy bù 2 ca sạch DEV/VAL theo CKPA-237 |
| `2026-12-30` | `W10-D2 (Thứ Tư)` | `3d344ab (v0.3.8-g3-rc)` | `5` | `5` | `0` | `78.40s` | `37.00s` | `52.81%` | **`164`** | Hoàn tất 10/10 ca trước 20:03 VN; tách riêng 2 ca smoke test hậu cutover 23:05-23:13 (CKPA-239 #11024) |
| `2026-12-31` | `W10-D3 (Thứ Năm)` | `v0.4.0-g3-ext-rc (CKPA-239)` | `5` | `5` | `2` | `80.80s` | `52.80s` | `34.65%` | **`174`** | Ngày vận hành đầy đủ đầu tiên trên v0.4.0-g3-ext-rc; hoàn tất trước cửa sổ yên tĩnh 23:55-00:05 (CKPA-209) |
| `2027-01-01` | `W10-D4 (Thứ Sáu)` | `v0.4.0-g3-ext-rc (CKPA-239)` | `5` | `5` | `2` | `78.60s` | `47.20s` | `39.95%` | **`184`** | Kỳ tháng mới 2027-01 (OPS 08 rollover CKPA-209); vận hành xuyên lễ theo Điều 3 Phụ lục v3.0 |
| `2027-01-02` | `W10-D5 (Thứ Bảy)` | `v0.4.0-g3-ext-rc (CKPA-239)` | `5` | `5` | `2` | `79.60s` | `43.20s` | `45.73%` | **`194`** | Ngày làm việc thứ 5 được [P1] ủy quyền tại CKPA-206; chốt đủ 50/50 ca tuần W10 trước 12:00 VN |
| **TUẦN `W10`** | **`5/5` Ngày (`W10-D1..D5`)** | **`3d344ab` -> `v0.4.0-g3-ext-rc`** | **`25`** | **`25`** | **`8`** | **`81.36s`** | **`40.84s`** | **`49.8%`** | **`194`** | **Đạt `100%` chỉ tiêu `50` ca thuần mới (`0% DEV/VAL`)** |

### 4.3. Phân bổ theo 3 Họ Chính sách SongNhat & Phân tầng 2 Cohort (`SEC 08` Điều 4 Mục 2.5)

- **Phân bổ 3 họ chính sách trong `50` ca `W10`:**
  - `POL-001` (Báo giá & Phê duyệt Thương mại): **`17` ca** (`9A / 8B`)
  - `POL-002` (Xử lý Thông tin Khách hàng CRM): **`16` ca** (`7A / 9B`)
  - `POL-003` (Tiếp nhận & Định tuyến Bảo hành): **`17` ca** (`9A / 8B`)
- **Phân tích phân tầng 2 Cohort trong tuần `W10` (theo yêu cầu Điều 4 Mục 2.5 Phụ lục v3.0):**
  - **Cohort 1 trong `W10` (`W10-D1..D2` `@ 3d344ab`, `n = 20`, `10A / 10B`):** Mean Arm A = `83.90s`, Mean Arm B = `30.50s`, Mean giảm **`63.65%`**, Lost Effort = `2/20`. *(Nếu gộp toàn bộ Cohort 1 `W1 + W10-D1..D2` `@ 3d344ab`: `144 + 20 = 164` ca, `82A / 82B`).*
  - **Cohort 2 trong `W10` (`W10-D3..D5` `@ v0.4.0-g3-ext-rc`, `n = 30`, `15A / 15B`):** Mean Arm A = `79.67s`, Mean Arm B = `47.73s`, Mean giảm **`40.08%`**, Lost Effort = `6/30`. Cả 2 Cohort đều vượt xa ngưỡng Gate G3 `>= 20.0%`.

### 4.4. Bảng Chỉ tiêu Kiểm toán Độc lập (`audit_g3_effort_and_packages.py`, `EXIT = 0`)

| Chỉ tiêu kiểm toán (`G3-AC01` / `CKPA-217` -> `CKPA-221`) | Riêng Tuần `W10` (`n = 50`) | Lũy kế `W1 + W10` (`n = 194`) | Ngưỡng RFP / Phụ lục v3.0 | Kết luận |
| :--- | :--- | :--- | :---: | :---: |
| Số `distinct_task_id` duy nhất (`once_only_pass`) | **`50/50`** (`0` trùng) | **`194/194`** (`0` trùng xuyên tuần) | `0` trùng `task_id` | **PASS** |
| Tỷ lệ dùng lại câu hỏi `60 DEV` / `40 VAL` / `100 Sealed` | **`0%` (`0/50`)** | `W10 = 0%` (tách sạch từ `29/12`) | `0% DEV/VAL` từ `29/12` | **PASS** |
| Lỗi schema 13 cột / thời gian / SoD (`S1–S5`) / PII (`SEC 02`) | **`0 / 0 / 0 / 0`** | **`0 / 0 / 0 / 0`** | `0` vi phạm | **PASS** |
| Cân bằng nhánh `Arm A` vs `Arm B` | **`25A (50.0%) / 25B (50.0%)`** | **`97A (50.0%) / 97B (50.0%)`** | `50% +/- 5.0%` | **PASS** |
| Thời gian `Arm A` (`arm_a_manual`) | Mean **`1.36`p** (`81.36s`) · Med **`1.67`p** (`100.0s`, IQR `1.47`p) | Mean **`1.93`p** (`116.05s`) · Med **`1.72`p** (`103.0s`, IQR `2.17`p) | Nhánh đối chứng thủ công | **VERIFIED** |
| Thời gian `Arm B` (`arm_b_ckpa`) | Mean **`0.68`p** (`40.84s`) · Med **`0.65`p** (`39.0s`, IQR `0.7`p) | Mean **`0.81`p** (`48.82s`) · Med **`0.58`p** (`35.0s`, IQR `0.53`p) | Nhánh sử dụng CKPA | **VERIFIED** |
| **Mức giảm Effort trung bình (`Arm B` vs `Arm A`)** | **`49.8%`** · CI 95%: **`[27.72%, 62.79%]`** | **`57.93%`** · CI 95%: **`[46.89%, 67.1%]`** | **`>= 20.0%`** (RFP Mục 8) | **PASS** |
| **Mức giảm Effort trung vị (`Arm B` vs `Arm A`)** | **`61.0%`** · CI 95%: **`[-16.67%, 75.45%]`** | **`66.02%`** · CI 95%: **`[58.0%, 72.01%]`** | Báo cáo song song | **PASS** |
| Đối chiếu G0 Cleaned Searchable Baseline (`15.53`p / `14.30`p) | Mean giảm **`95.62%`** · Med giảm **`95.45%`** | Mean giảm **`94.76%`** · Med giảm **`95.92%`** | Tham chiếu Baseline G0 | **PASS** |
| Tỷ lệ `Lost Effort` (`is_lost_effort = true`) giữ trong mẫu số | **`8/50` (`16.0%`)** (`6` `needs_referral`, `2` `manual_lookup_needed`) | **`42/194` (`21.65%`)** (`100%` thuộc `Arm B`) | Giữ 100% trong mẫu số | **PASS** |

---

## 5. ĐỐI SOÁT BẤT BIẾN CỤM NGÀY ĐỆM `28/12/2026` (`CKPA-238`) & BẢNG LOẠI TRỪ MINH BẠCH `W10`

### 5.1. Mục đối soát riêng: `Inter-Week Transition Day (28/12/2026, P21–P22)` theo `CKPA-238` (`10` bản ghi)

Theo quyết định đối soát trung lập `CKPA-238` (`Done`) và Điều 5 Mục 2 Phụ lục v3.0 (`CKPA-206`), `10` bản ghi tối `28/12/2026` (`5A / 5B`, gồm đủ `3` ca `is_lost_effort = true`) thuộc ngày đệm chuyển tiếp trước thời điểm ban hành gói thẻ Phụ lục v3.0 (`20:48–20:51 28/12`), được bảo toàn nguyên trạng `100%` trên Live DB (`0 DELETE / 0 UPDATE`) và kê khai tách bạch dưới đây để khớp `100%` tổng raw DB & Telemetry tháng `2026-12`:

| Giờ (`UTC+7`) | Tài khoản | Mã `EFF` | Nhánh | `task_id` | `answer_package_id` | Outcome (`is_lost_effort`) | Thời lượng | Ghi chú đối soát `CKPA-238` |
| :---: | :---: | :---: | :---: | :--- | :---: | :--- | :---: | :--- |
| `18:41:53` | `p4-tra-my` | `EFF-BD2E2C8C93` | `arm_b_ckpa` | `TASK-6BEB0D35` | `ANS-3517590FA3` | `resolved` (`false`) | `35s` | Executed 18:41-19:16 VN before Addendum v3.0 creation at 20:48-20:51 VN; accounted separately per CKPA-238 & Addendum v3.0 Art. 5 |
| `18:44:09` | `p4-tra-my` | `EFF-4959403384` | `arm_a_manual` | `TASK-G3-ARMA-P21-U01-001` | `N/A` | `resolved` (`false`) | `160s` | Executed 18:41-19:16 VN before Addendum v3.0 creation at 20:48-20:51 VN; accounted separately per CKPA-238 & Addendum v3.0 Art. 5 |
| `18:58:48` | `p5-anh-khoa` | `EFF-7EF8CB8210` | `arm_b_ckpa` | `TASK-89E86DD9` | `ANS-7780AFF8E0` | `needs_referral` (`true`) | `69s` | Executed 18:41-19:16 VN before Addendum v3.0 creation at 20:48-20:51 VN; accounted separately per CKPA-238 & Addendum v3.0 Art. 5 |
| `19:03:48` | `p2-huu-tai` | `EFF-422D896B08` | `arm_a_manual` | `TASK-G3-ARMA-P21-U03-001` | `N/A` | `resolved` (`false`) | `105s` | Executed 18:41-19:16 VN before Addendum v3.0 creation at 20:48-20:51 VN; accounted separately per CKPA-238 & Addendum v3.0 Art. 5 |
| `19:04:02` | `p5-anh-khoa` | `EFF-B7F6CB0EF3` | `arm_a_manual` | `TASK-G3-ARMA-P21-U05-001` | `N/A` | `resolved` (`false`) | `160s` | Executed 18:41-19:16 VN before Addendum v3.0 creation at 20:48-20:51 VN; accounted separately per CKPA-238 & Addendum v3.0 Art. 5 |
| `19:09:26` | `p2-huu-tai` | `EFF-650EFB862B` | `arm_b_ckpa` | `TASK-AE12AFD4` | `ANS-3238CB7C51` | `resolved` (`false`) | `95s` | Executed 18:41-19:16 VN before Addendum v3.0 creation at 20:48-20:51 VN; accounted separately per CKPA-238 & Addendum v3.0 Art. 5 |
| `19:15:26` | `p1-my-van` | `EFF-6B13763498` | `arm_b_ckpa` | `TASK-AF281B55` | `ANS-19433A11E1` | `needs_referral` (`true`) | `29s` | Executed 18:41-19:16 VN before Addendum v3.0 creation at 20:48-20:51 VN; accounted separately per CKPA-238 & Addendum v3.0 Art. 5 |
| `19:16:31` | `p1-my-van` | `EFF-D3E759C2A1` | `arm_a_manual` | `TASK-G3-ARMA-P21-U02-001` | `N/A` | `resolved` (`false`) | `56s` | Executed 18:41-19:16 VN before Addendum v3.0 creation at 20:48-20:51 VN; accounted separately per CKPA-238 & Addendum v3.0 Art. 5 |
| `21:56:31` | `p3-chi-kha` | `EFF-9EBECAEA70` | `arm_a_manual` | `TASK-G3-ARMA-P21-U04-001` | `N/A` | `resolved` (`false`) | `31s` | Executed 21:56 VN on Inter-Week Transition Day (0% DEV/VAL); accounted separately per CKPA-238 & Addendum v3.0 Art. 5 |
| `21:56:44` | `p3-chi-kha` | `EFF-7D5773F0BE` | `arm_b_ckpa` | `TASK-F4E7F95F` | `ANS-FC50AD857F` | `needs_referral` (`true`) | `12s` | Executed 21:56 VN on Inter-Week Transition Day (0% DEV/VAL); accounted separately per CKPA-238 & Addendum v3.0 Art. 5 |

### 5.2. Bảng Loại trừ Minh bạch trong Cửa sổ `29/12/2026 – 02/01/2027` (`4` bản ghi — `0 DELETE / 0 UPDATE`)

| Căn cứ Jira | Thời điểm (`UTC+7`) | Tài khoản | Mã `EFF` | Nhánh | `task_id` | Outcome (`is_lost_effort`) | Thời lượng | Lý do loại trừ khỏi tập `50` ca chuẩn `W10` |
| :---: | :---: | :---: | :---: | :---: | :--- | :--- | :---: | :--- |
| `CKPA-237` | `2026-12-29T09:03:12` | `p5-anh-khoa` | `EFF-2D130CAE28` | `arm_a_manual` | `TASK-G3-ARMA-P23-U05-001` | `resolved` (`false`) | `140s` | Excluded from W10 50-case set (reused DEV-020 on 29/12 09:03 before rerun); replaced by EFF-8C76D86DB6; retained 100% immutable in Live DB |
| `CKPA-237` | `2026-12-29T09:07:25` | `p5-anh-khoa` | `EFF-9AD48DFE10` | `arm_b_ckpa` | `TASK-0E6AB863` | `resolved` (`false`) | `108s` | Excluded from W10 50-case set (reused DEV-021 on 29/12 09:07 before rerun); replaced by EFF-018F98BAFB; retained 100% immutable in Live DB |
| `CKPA-239` | `2026-12-30T23:05:42` | `s1-hoang-tien` | `EFF-01C70FA415` | `arm_b_ckpa` | `TASK-DEDD254A` | `resolved` (`false`) | `12s` | Excluded from W10 50-case set ([S1] post-cutover v0.4.0-g3-ext-rc smoke test at 30/12 23:05, declared in CKPA-217 #11024); 0% S1-S5 enforced |
| `CKPA-239` | `2026-12-30T23:13:20` | `p1-my-van` | `EFF-4D702D0EFC` | `arm_b_ckpa` | `TASK-8AA1D389` | `needs_referral` (`true`) | `62s` | Excluded from W10 50-case set ([S1] accidental p1-my-van login during post-cutover smoke test at 30/12 23:13, declared in CKPA-217 #11024) |

---

## 6. PHỐI HỢP QUẢN TRỊ TRI THỨC (`KNW 05/07`) & BÀN GIAO CHO `[P3]` / `[S4]` (`CKPA-221`)

- **Kỷ luật phiên & bảo mật (`SEC 02`, `SEC 04`, `OPS 08`):** `5/5` Rep Users tuân thủ đăng nhập chuỗi `sso:songnhat:<uid>` và đăng xuất ngay sau mỗi lượt (`<= 5` CCU), `O1 = OFF` (`ENABLE_O1_CONTEXT_IMPORT=false`), `0%` PII trong toàn bộ câu hỏi và cột `note`, `0%` auto-train (`auto_applied = false`).
- **Liên kết kiểm toán đồng bộ:**
  - `[P3]` Trần Chí Kha (`CKPA-219`): Đã duy trì đầy đủ chuỗi refresh CSV G3-Ext (`2027-03-01`) trong biên `<= 25h` xuyên suốt `W10-D1..D5` (lượt `W10-D5` nạp lúc `00:54:13+07:00 02/01/2027`, `0` STALE) và review độc lập PR `uat/CKPA-217-w10-50-cases-5rep-users` này.
  - `[P2]` Trương Đình Hữu Tài (`CKPA-218`): Rà soát thủ công `100%` phiếu `Local Referral` (`KNW 05`) và góp ý `KNW 07` tự nhiên phát sinh trong tuần `W10` tại `PURCH: policy/g3/w10/`.
  - `[S4]` Phạm Quý Hải (`CKPA-221`): Tiếp nhận bộ `25` mã `AnswerPackage` nhánh `Arm B` trong [w10_pilot_effort_logs_reconciled_50_cases.csv](./w10_pilot_effort_logs_reconciled_50_cases.csv) đối chiếu độc lập với gói snapshot bất biến `17:05 VN` từ `[S5]` (`CKPA-220`) để bốc mẫu `>= 20%` (`>= 10` gói) chấm `CC-01..CC-06`.

| Vai trò | Họ và tên | Nội dung xác nhận khóa sổ tuần `W10` (`CKPA-217`) | Trạng thái | Ngày (`UTC+7`) |
| :--- | :--- | :--- | :---: | :---: |
| **`[P4]` Lead Rep User (`Assignee`)** | Ngô Thị Trà My | Khóa sổ `50/50` ca thuần mới `W10` (`25A/25B`, lũy kế `194/194`), `0% DEV/VAL`, `0% PII`, đối soát đầy đủ `209` dòng DB | `SUBMITTED_W10_FINAL` | `2027-01-02` |
| **`[P3]` Knowledge Steward (`Reviewer`)** | Trần Chí Kha | Đối soát khớp `/admin` CSV, kiểm tra `ci_purchaser_guard.py` (`PASS`) và phê duyệt SoD PR `uat/g3/w10/` | `PENDING_P3_REVIEW` | `2027-01-02` |
| **`[S4]` Independent QA (`CKPA-221`)** | Phạm Quý Hải | Tiếp nhận độc lập `50` ca `W10` (`25` gói `Arm B`) để đối chiếu snapshot `[S5]` & bốc mẫu `>= 20%` `CC-01..CC-06` | `READY_FOR_S4_AUDIT` | `2027-01-03` |
