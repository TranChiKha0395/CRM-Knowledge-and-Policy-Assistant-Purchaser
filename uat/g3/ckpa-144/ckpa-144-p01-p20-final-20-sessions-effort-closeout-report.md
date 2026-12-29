# BÁO CÁO KHÓA SỔ NHẬT KÝ NỖ LỰC 20 PHIÊN (`P01–P20`) & BÀN GIAO KIỂM TOÁN ĐỘC LẬP `[S4]` (`CKPA-144`)

> **TRẠNG THÁI:** `COMPLETED_20_SESSIONS_READY_FOR_P3_REVIEW_AND_S4_DEL03_AUDIT` — Đã hoàn tất khóa sổ **100% (`144/144` `distinct_task_id` duy nhất sau đối soát `CKPA-203` trên `145` dòng raw bất biến từ `/admin`)** cho đủ **`5/5` Purchaser Rep Users (`100%` ngoài `S1–S5`, `0% PII`, `O1 = OFF`)**, đạt cân bằng tuyệt đối **`72` `arm_a_manual` (`50.00%`) / `72` `arm_b_ckpa` (`50.00%`)** và vượt xa ngưỡng Gate G3 (`>= 20%`) với mức giảm nỗ lực trung bình **`59.72%`** (Bootstrap 95% CI `2,000` vòng, seed chuẩn `CKPA-149-G3-FINAL-2026-12-28`: **`[46.95%, 69.49%]`**, `EXIT = 0`).

---

## 1. THÔNG TIN TRUY VẾT & QUẢN TRỊ

- **Mã công việc Jira:** `CKPA-144` — `[G3][S8][P13] Đợt 2: 5 NSD ghi Effort, Fallback & Xuất CSV 20 Phiên`
- **Parent Epic:** `CKPA-121` — `[G3][WP05-06] Vận hành 10 Ngày (20 Phiên) Giám sát & Nghiệm thu G3`
- **Tiêu chí nghiệm thu G3:** `G3-AC01`, `G3-AC02` (**Mandatory `M`**) | **Tham chiếu RFP:** Mục 2 (`20` named users / `5` concurrent sessions), Mục 8 (*Effort gate* — đủ 6 thành phần thời gian, đếm 1 lần mỗi `distinct_task_id`, giữ đủ 100% ca Hold/Fallback trong mẫu số), Mục 9–10, `KNW 05–07`, `VN 06`.
- **Khung lịch trình Waiver:** Thực thi trọn cửa sổ **10 Ngày lịch / 20 Phiên (`P01–P20`: `18/12/2026 -> 27/12/2026 UTC+7`)** theo biên bản ngoại lệ lịch trình học thuật `CKPA-G3-WAIVER-2026-12-18` v2.2 (`CKPA-133`).
- **Nhánh Git (Purchaser Repo):** `uat/CKPA-144-p20-final-20-sessions-effort-handover` (`Base: develop`)
- **Chủ trì (Assignee):** `[P4]` Ngô Thị Trà My (`p4-tra-my` / `SN-USR-01`, *Lead Rep User*, Nhóm `N2`)
- **Phối hợp 5/5 Purchaser Rep Users (`0% S1–S5`):**
  - `[P4]` Ngô Thị Trà My (`p4-tra-my` / `SN-USR-01`)
  - `[P1]` Vắn Mỹ Vân (`p1-my-van` / `SN-USR-02`)
  - `[P2]` Trương Đình Hữu Tài (`p2-huu-tai` / `SN-USR-03`)
  - `[P3]` Trần Chí Kha (`p3-chi-kha` / `SN-USR-04`)
  - `[P5]` Nguyễn Anh Khoa (`p5-anh-khoa` / `SN-USR-05`)
  - *15 suất còn lại (`SN-USR-06..20`):* Giữ nguyên trạng thái `RESERVED_CAPACITY_SLOT` theo `P1 Scope Clarification (#10589)`.
- **Môi trường vận hành Live Pilot:** `https://ckpa.id.vn` (`APP_ENV=isolated-test`, `ENABLE_O1_CONTEXT_IMPORT=false`, `ENABLE_ANSWER_STREAMING=false`, `LLM_ALLOW_TRAINING=false`, `LLM_ZERO_DATA_RETENTION=true`, giữ nguyên G3 Code Freeze `SEC 08`).

---

## 2. DANH MỤC HỒ SƠ BÀN GIAO TRONG `uat/g3/ckpa-144/`

1. [p01_p20_pilot_effort_logs_reconciled_ckpa203.csv](./p01_p20_pilot_effort_logs_reconciled_ckpa203.csv) — Tập dữ liệu `PilotEffortLog` chuẩn 13 cột (`144` dòng = `144` `distinct_task_id` duy nhất, `72A / 72B`) đã áp dụng quy tắc đối soát chính thức `CKPA-203` (`Song-Nhat/CKPA-Deliverables#18`, `APPROVED_BY_S4_RECONCILIATION`).
2. [p01_p20_rep_users_and_daily_coverage_summary.csv](./p01_p20_rep_users_and_daily_coverage_summary.csv) — Bảng tổng hợp phân bổ tác vụ, tỷ lệ cân bằng `Arm A / Arm B` và nỗ lực trung bình của `5/5` Purchaser Rep Users xuyên suốt `P01–P20`.
3. [p01_p20_fallback_referral_and_knw07_master_log.csv](./p01_p20_fallback_referral_and_knw07_master_log.csv) — Sổ Master tổng hợp `46` sự kiện vận hành toàn kỳ: `34` ca Lost Effort / Hold / Manual Fallback / Rework (giữ nguyên 100% trong mẫu số `Arm B`), `6` phiếu `Local Referral` (`KNW 05`, `6/6 closed`), và `6` mục `feedback_candidate` (`KNW 07`, `6/6 auto_applied = false`).
4. [s4_independent_audit_p01_p20_final_del03.json](./s4_independent_audit_p01_p20_final_del03.json) — Kết quả chạy script kiểm toán độc lập `[S4]` (`scripts/audit_g3_effort_and_packages.py --stage final-del03`, seed chuẩn đồng bộ `CKPA-212` / `ADD08`: `CKPA-149-G3-FINAL-2026-12-28`, `EXIT = 0`).
5. [SHA256SUMS.txt](./SHA256SUMS.txt) — Bảng băm toàn vẹn `SHA-256` chuẩn UTF-8 no-BOM, LF cho toàn bộ tệp trong gói bàn giao `uat/g3/ckpa-144/`.

---

## 3. ĐỐI SOÁT NGUỒN DỮ LIỆU GỐC `/admin` & BIÊN BẢN `CKPA-203`

- **Tệp xuất gốc bất biến từ `GET /api/v1/audit/effort-logs/export.csv` (`27/12/2026 11:16 UTC+7`):**
  - Tên tệp gốc: `ckpa-pilot-effort-2026-12-27.csv` (`145` dòng raw, `28,907` bytes, UTF-8 no-BOM, LF, `13` cột).
  - Mã băm `SHA-256` tệp gốc `145` dòng: `2c9169c9ef75689e80e69a0b1d29857ede35fa6d513245e195fdc1adadc2e897` (dùng để `[S4]` đối chiếu byte-level trực tiếp với gói log bất biến `CKPA-147` từ `[S5]` và `DEL03_Evidence/G3_Pilot/Daily_Snapshots` trên `Song-Nhat/CKPA-Deliverables`).
  - Live DB được giữ **bất biến 100%** (`0` lệnh `UPDATE`/`DELETE` ngầm, tuân thủ `SEC 01`, `SEC 06`, `SEC 08`).
- **Quy tắc đối soát minh bạch `CKPA-203` (`Song-Nhat/CKPA-Deliverables#18`, commit `d289da29`):**
  1. **Loại trừ `1` dòng double-submit:** `EFF-8DA8142AB4` (`p4-tra-my`, `2026-12-24 10:58:40`, bấm gửi đúp cùng ca `TASK-G3-ARMA-P14-U01-002` cách `EFF-84BF390BAF` 2 phút).
  2. **Ánh xạ logic `1` dòng ghi nhầm hậu tố mã ca:** `EFF-5A4972CA30` (`p2-huu-tai`, `2026-12-25 10:46:49`, ca thực thi độc lập slot `G3-P16-SN-USR-03-ADD1` `105s`, khác với `EFF-6660149371` `70s` lúc `10:17:14`) được ánh xạ từ `TASK-G3-ARMA-P16-U03-001` sang `TASK-G3-ARMA-P16-U03-002`.
  3. **Ngoài 2 trường hợp đã khóa tại `CKPA-203`:** Toàn bộ các phiên `P17–P20` (`26–27/12/2026`) phát sinh **`0` mã `task_id` trùng mới**.
- **Tệp sau đối soát chính thức ([p01_p20_pilot_effort_logs_reconciled_ckpa203.csv](./p01_p20_pilot_effort_logs_reconciled_ckpa203.csv)):**
  - Số bản ghi hợp lệ: **`144` dòng = `144` `distinct_task_id` duy nhất** (`once_only_pass = PASS`).
  - Mã băm `SHA-256` tệp đối soát `144` dòng: `f710553022dc428579a9e349cec8c31fb6400f76fa0caedd3204870afc181d46`.

---

## 4. TỔNG KẾT KẾT QUẢ VẬN HÀNH 20 PHIÊN (`P01–P20`)

### 4.1. Phân bổ tác vụ theo 5/5 Purchaser Rep Users (`0% S1–S5`)

| Mã User | Tài khoản Live | Họ và tên (`Vai trò`) | Dòng Raw | `arm_a_manual` | `arm_b_ckpa` | Tổng đối soát | Mean Arm A (p) | Mean Arm B (p) | Trạng thái |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `SN-USR-01` | `p4-tra-my` | Ngô Thị Trà My (`[P4]`) | `29` | `14` | `14` | **`28`** | `3.32` | `1.14` | `COMPLETED (100%)` |
| `SN-USR-02` | `p1-my-van` | Vắn Mỹ Vân (`[P1]`) | `28` | `14` | `14` | **`28`** | `1.35` | `0.66` | `COMPLETED (100%)` |
| `SN-USR-03` | `p2-huu-tai` | Trương Đình Hữu Tài (`[P2]`) | `28` | `14` | `14` | **`28`** | `1.48` | `1.12` | `COMPLETED (100%)` |
| `SN-USR-04` | `p3-chi-kha` | Trần Chí Kha (`[P3]`) | `28` | `14` | `14` | **`28`** | `0.59` | `0.26` | `COMPLETED (100%)` |
| `SN-USR-05` | `p5-anh-khoa` | Nguyễn Anh Khoa (`[P5]`) | `32` | `16` | `16` | **`32`** | `3.71` | `1.09` | `COMPLETED (100%)` |
| **TỔNG** | **`5/5` Rep Users** | **`0%` nhân sự `S1–S5`** | **`145`** | **`72` (`50.00%`)** | **`72` (`50.00%`)** | **`144`** | **`2.13`** | **`0.86`** | **`PASS` (`50.0% / 50.0%`)** |

### 4.2. Phân bổ lũy kế theo Ngày lịch (`18/12/2026 -> 27/12/2026`)

| Ngày lịch (`UTC+7`) | Phiên tương ứng | Số ca `arm_a_manual` | Số ca `arm_b_ckpa` | Tổng ca đối soát trong ngày | Lũy kế `distinct_task_id` | Ghi chú vận hành |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `2026-12-18` | `P01–P02` | `0` | `0` | `0` | `0` | Ký Waiver `CKPA-133`, nạp Batch CSV Đợt 1 (`CKPA-126`/`129`), kiểm tra Entry Readiness (`CKPA-125`) |
| `2026-12-19` | `P03–P04` | `10` | `12` | `22` | `22` | Mở chạy thực địa 5/5 Rep Users Đợt 1 (`CKPA-122`) & xử lý Referral Đợt 1 (`CKPA-128`) |
| `2026-12-20` | `P05–P06` | `5` | `20` | `25` | `47` | Chốt Đợt 1 (`CKPA-122` / `CKPA-124`) & xác minh sau bản vá `CKPA-185` |
| `2026-12-21` | `P07–P08` | `6` | `3` | `9` | `56` | Mở Đợt 2, nạp CSV `P07` & đóng 3 phiếu Referral `DAT 04 Hold` |
| `2026-12-22` | `P09–P10` | `5` | `2` | `7` | `63` | Chốt mốc Mid-Pilot Audit 10/20 phiên (`CKPA-135`, `CKPA-127`, `P09` Quality Check) |
| `2026-12-23` | `P11–P12` | `5` | `3` | `8` | `71` | Thực thi `RETRO-P11-01/02` (`CKPA-136`) & kiểm định 5 nhãn `KNW 07` (`CKPA-137`) |
| `2026-12-24` | `P13–P14` | `8` | `5` | `13` | `84` | Đã loại trừ 1 dòng gửi đúp `EFF-8DA8142AB4` theo `CKPA-203` |
| `2026-12-25` | `P15–P16` | `10` | `7` | `17` | `101` | Đã ánh xạ `EFF-5A4972CA30` sang `TASK-G3-ARMA-P16-U03-002` theo `CKPA-203` |
| `2026-12-26` | `P17–P18` | `15` | `12` | `27` | `128` | Nạp CSV Ngày 9 (`CKPA-Deliverables#19`); `P4` & `P5` hoàn tất sớm 100% chỉ tiêu |
| `2026-12-27` | `P19–P20` | `8` | `8` | `16` | **`144`** | Nạp CSV Ngày 10 (`P20`); `P3`, `P1`, `P2` hoàn tất đủ `144/144` trước `11:15` |
| **TOÀN KỲ** | **`P01–P20`** | **`72`** | **`72`** | **`144`** | **`144`** | **Phủ đủ 10 ngày lịch Waiver (`9` ngày có bản ghi Effort trên Live DB)** |

### 4.3. Kết quả Thống kê Kiểm toán Độc lập (`--stage final-del03`, `EXIT = 0`)

| Chỉ tiêu kiểm toán G3 (`CKPA-144` -> `CKPA-149`) | Giá trị đo được (`n = 144`) | Ngưỡng yêu cầu RFP / Gate G3 | Kết luận |
| :--- | :--- | :---: | :---: |
| Tổng số tác vụ riêng biệt (`distinct_task_id`) | **`144/144`** (`0` trùng lặp) | `N >= 100`, `once_only_pass = true` | **PASS** |
| Lỗi schema / thành phần thời gian / SoD / PII | **`0` / `0` / `0` / `0`** | `0` vi phạm | **PASS** |
| Tỷ lệ cân bằng `Arm A` vs `Arm B` | **`72A (50.00%) / 72B (50.00%)`** | `50% +/- 5.0%` (`45%–55%`) | **PASS** |
| Thời gian `Arm A` (`arm_a_manual`, `n = 72`) | Mean **`2.13` phút** (`128.10s`) · Median **`1.73` phút** (`104.00s`, IQR `2.26`p) | Nhánh đối chứng thủ công | **VERIFIED** |
| Thời gian `Arm B` (`arm_b_ckpa`, `n = 72`) | Mean **`0.86` phút** (`51.60s`) · Median **`0.58` phút** (`35.00s`, IQR `0.49`p) | Nhánh sử dụng CKPA | **VERIFIED** |
| **Mức giảm Effort trung bình (`Arm B` vs `Arm A`)** | **`59.72%`** · Bootstrap 95% CI (`2,000` vòng): **`[46.95%, 69.49%]`** | **`>= 20.0%`** (RFP Mục 8 & Mục 9) | **PASS** |
| **Mức giảm Effort trung vị (`Arm B` vs `Arm A`)** | **`66.35%`** · Bootstrap 95% CI (`2,000` vòng): **`[58.33%, 80.00%]`** | Báo cáo song song cùng IQR & CI | **PASS** |
| Đối chiếu G0 Cleaned Searchable Baseline (`15.53`p / `14.30`p) | Mean giảm **`94.46%`** · Median giảm **`95.92%`** | Tham chiếu Baseline G0 (`CKPA-7`) | **PASS** |
| Tỷ lệ `Lost Effort` (`is_lost_effort = true`) | **`34/144` (`23.61%`)** — toàn bộ thuộc `Arm B` (`34/72 = 47.22%`) | Giữ nguyên 100% trong mẫu số | **PASS** |

### 4.4. Giải trình Minh bạch về 6 Thành phần Thời gian, Ca Phản hồi Nhanh & Nhãn Phiên

1. **6 thành phần thời gian RFP Mục 8 (`preparation`, `search/query`, `checking/verification`, `failed attempts`, `corrections/rework`, `fallback/unused`):**
   - Trên toàn bộ `144/144` dòng, 3 trường số nguyên trực tiếp từ `EffortBar` / API (`lookup_seconds`, `verify_seconds`, `manual_rework_seconds`) thỏa mãn tuyệt đối `lookup_seconds + verify_seconds + manual_rework_seconds == total_seconds` (`0` dòng sai lệch; trong đó `manual_rework_seconds` gom thời gian thử lỗi, làm lại và tra cứu thủ công fallback để bảo toàn cờ `is_lost_effort`).
   - Có `20` dòng đầu kỳ (`19–22/12`, trước quyết định chuẩn hóa `RETRO-P11-02`) để trống cột `note` và `23` dòng ghi `slot=/session=/family=` không ghi trường phụ `prep=`. Toàn bộ các dòng không ghi chú phụ được giữ nguyên giá trị quan sát trực tiếp trên đồng hồ (`prep_extra = 0s`, `offtab_extra = 0s`), tuyệt đối không cộng hay nội suy nhân tạo (No-Mock).
2. **Minh bạch về `34` ca `Lost Effort` (No Metric Dilution):**
   - Phân rã `outcome` nhánh `Arm A` (`n = 72`): `72/72` `resolved` (`0` `is_lost_effort`).
   - Phân rã `outcome` nhánh `Arm B` (`n = 72`): `39` `resolved` (trong đó `1` ca `EFF-CDE43FC48A` có `manual_rework_seconds = 120s` nên vẫn tính `is_lost_effort = true`), `30` `needs_referral`, `3` `manual_lookup_needed`, `0` `unused_or_abandoned`. Toàn bộ `34` ca này được giữ nguyên 100% trong mẫu số tính Mean/Median của `Arm B`.
   - Có `5` ca `Arm B` của `p3-chi-kha` có `total_seconds` từ `7s` đến `9s` (`EFF-7F52F3AA7A`, `EFF-EDA5EE2974`, `EFF-D38BE6DF4F`, `EFF-0FD290EA50`, `EFF-6045F219B7`), phản ánh trung thực thời gian hệ thống trả `hold` fail-closed tức thời hoặc câu trả lời ngắn đã thuộc điều khoản của Data Steward.
3. **Nhãn slot `P19–P20` chạy sớm ngày `26/12`:**
   - `p4-tra-my` hoàn tất sớm 2 slot `G3-P19-SN-USR-01` (`EFF-AEE17A5263`) và `G3-P20-SN-USR-01` (`EFF-4D2AE4B56B`) trong ca trực ngày `26/12` (cột `note` ghi `session=P18; slot=G3-P19/P20-SN-USR-01`); `p5-anh-khoa` hoàn tất sớm 4 slot `P19–P20` ngày `25–26/12`. Ngày lịch cuối `27/12` vẫn có đủ `16` ca thực thi trực tiếp từ `p3-chi-kha` (`6`), `p1-my-van` (`6`) và `p2-huu-tai` (`4`).

### 4.5. Tổng hợp `Local Referral` (`KNW 05`) & `Feedback Candidate` (`KNW 06/07`)

- **Phiếu `Local Referral` (`referrals.jsonl`):** Tổng **`6/6` phiếu đã `closed`** (`REF-1EAB260F79` do `p1-my-van` đóng chéo theo SoD; `REF-9526B33877`, `REF-C0B9632DF6`, `REF-2F91697D9B`, `REF-4C9CFC36CC`, `REF-732EB32B84` do Policy Owner `p2-huu-tai` đóng), `0` phiếu tồn đọng, `0` false approval, `0%` PII.
- **Hàng đợi phản hồi 5 nhãn `KNW 07` (`feedback_candidates.jsonl`):** Tổng **`6/6` bản ghi phủ đủ 5 nhãn RFP** (`2` `missing_source`: `FBK-B6C9520F76` gắn `ANS-2EC148B2AE` và `FBK-6C34277208` `answer_package_id = null` phục vụ kiểm thử ẩn danh `k >= 5`; `1` `outdated_rule`: `FBK-72F2744229`; `1` `wrong_scope`: `FBK-7B7FFC16E4`; `1` `missing_exception`: `FBK-CA17948ABF`; `1` `rejected`: `FBK-723C1B41F4` gắn `ANS-2EC148B2AE`). Toàn bộ `6/6` bản ghi giữ **`auto_applied = false` (`0%` auto-train)** và đã được `[P2]` rà soát thủ công tại `CKPA-138`.

---

## 5. TUYÊN BỐ PHÂN TÁCH TRÁCH NHIỆM (`SoD`) & BÀN GIAO CHO `[S4]` (`CKPA-149`)

- `[P4]` chỉ bàn giao dữ liệu quan sát thực tế và minh bạch (không chỉnh sửa Live DB, không loại bỏ bất kỳ ca Hold/Fallback/Rework nào khỏi mẫu số).
- Việc đối soát độc lập với gói log bất biến từ `[S5]` (`CKPA-147`), telemetry từ `[S3]` (`CKPA-146`) và ký **Chứng nhận Độc lập Cổng G3 (`DEL 03`)** do **`[S4]` Phạm Quý Hải** thực hiện hoàn toàn độc lập tại `CKPA-149` (báo cáo trực tiếp `[P1]`).

| Vai trò | Họ và tên | Nội dung xác nhận bàn giao khóa sổ 20 phiên | Trạng thái | Ngày (`UTC+7`) |
| :--- | :--- | :--- | :---: | :---: |
| **`[P4]` Lead Rep User (Bên giao)** | Ngô Thị Trà My | Khóa sổ `144/144` ca (`72A/72B`), `5/5` Rep Users (`0% S1–S5`, `0% PII`), đủ `34` ca Lost Effort & hồ sơ `SHA-256` | `SUBMITTED_FINAL` | `2026-12-27` |
| **`[P3]` Knowledge Steward (Duyệt PR)** | Trần Chí Kha | Đối soát khớp `/admin` CSV gốc (`2c9169c9...`), chuẩn `CKPA-203` (`f7105530...`) & Purchaser CI v2 | `PENDING_REVIEW` | `2026-12-27` |
| **`[P2]` Policy Owner (Phối hợp)** | Trương Đình Hữu Tài | Đồng bộ `6/6` Referral `closed` & `6/6` `KNW 07` candidate (`0%` auto-train) tại `CKPA-138` | `VERIFIED_INPUT` | `2026-12-27` |
| **`[S4]` Independent QA (`CKPA-149`)** | Phạm Quý Hải | Tiếp nhận độc lập bộ CSV 20 phiên để đối chiếu log bất biến `[S5]` & ký Chứng nhận `DEL 03` | `READY_FOR_S4` | `2026-12-28` |
