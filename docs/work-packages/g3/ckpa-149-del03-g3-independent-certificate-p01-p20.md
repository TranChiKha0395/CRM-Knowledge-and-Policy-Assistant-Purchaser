# CHỨNG NHẬN CHẤT LƯỢNG ĐỘC LẬP CỔNG G3 (`DEL 03`) — HIỆU QUẢ `>= 20%` EFFORT & `0` LỖI CRITICAL CONTROL (20 PHIÊN `P01–P20`) (`CKPA-149`)

> **Dự án:** Trợ lý Tri thức và Chính sách CRM (SongNhat CRM Knowledge and Policy Assistant — SCRM / CKPA)  
> **Mã công việc Jira:** `CKPA-149` (`[G3][S9][DEL03] Chứng nhận Độc lập >=20% Effort & 0 Critical (20 Phiên)`, đã gộp `CKPA-145`) | **Parent Epic:** `CKPA-121` | **Mở khóa:** `CKPA-150` (`DEL 03 & Value Case 3 năm Annex E`) & `CKPA-151` (Hội đồng Ký Quyết định Kép G3)  
> **Cửa sổ Pilot kiểm định:** Toàn chu kỳ **10 Ngày / 20 Phiên (`P01–P20`: `18/12/2026 – 27/12/2026 11:53:08 UTC+7`)** | **Hạn chốt chứng nhận:** `12:00 28/12/2026 (UTC+7)`  
> **Người ký chứng nhận độc lập (Assignee):** `[S4]` Phạm Quý Hải *(Independent Quality Lead — **`0` ca trực vận hành**, `0%` sửa code, chỉ kiểm toán `read-only`, nhận gói log bất biến trực tiếp từ `[S5]`, báo cáo thẳng `[P1]`)*  
> **Cấp nhận báo cáo trực tiếp (SoD):** `[P1]` Vắn Mỹ Vân *(Purchaser Sponsor / Product Owner)*  
> **Tiêu chí Cổng G3:** `G3-AC01`, `G3-AC02`, `G3-AC03` *(Mandatory `M`, Base Scope `O1 = OFF`, No Metric Dilution, No-Mock, Chinese Wall)*  
> **Căn cứ pháp lý & kỹ thuật:** RFP Mục 2, Mục 8 (*Effort gate & Critical gates*), Mục 9–10 (*Release gates*), Waiver v2.2 `CKPA-G3-WAIVER-2026-12-18` (`PR #119 @ afb9ab1`, `SIGNED_BY_S4 #10712`), Build đóng băng Pilot `origin/develop @ 542f09b`, Biên bản Đối soát `CKPA-203` (`Done`, `Song-Nhat/CKPA-Deliverables` PR `#18 @ d289da29`), Script `scripts/audit_g3_effort_and_packages.py --stage final-del03` (Purchaser PR `#118 @ 2ffbabc`)  
> **Kết luận thẩm định độc lập (`[S4]`):** **`CERTIFIED_G3_PASS_UNDER_WAIVER_V2_2`** *(Đạt toàn bộ `G3-AC01`, `G3-AC02`, `G3-AC03`: giảm Effort trung bình **`59.72%`** [Bootstrap 95% CI: **`46.95% – 69.49%`**] vượt xa ngưỡng `>= 20%`, cân bằng tuyệt đối `72A / 72B = 50.0% / 50.0%`, `0` lỗi Critical Control, `OPS 06 = 100.0%`, `0` errors)*

---

## 1. Tuyên Bố Độc Lập Kiểm Toán (`SoD`) & Ghi Nhận Ngoại Lệ Lịch Trình Học Thuật (Waiver v2.2)

1. **Tuyên bố SoD (`RFP Mục 11` / `RULE-11-05`):** Trong suốt toàn bộ 20 phiên Pilot G3 (`P01–P20`), `[S4]` Phạm Quý Hải duy trì **`0` ca trực vận hành**, không thuộc `5` Purchaser Representative Users (`0% S1–S5`), không chỉnh sửa mã nguồn hệ thống và thực hiện đối chiếu độc lập trên gói log bất biến `CKPA-147_S5_P01_P20_Final_Immutable_Evidence.zip` nhận **trực tiếp `[S5] → [S4]`** (không qua `[S2]`/`[S3]`).
2. **Ghi nhận minh bạch ngoại lệ học thuật (`CKPA-G3-WAIVER-2026-12-18` v2.2):**
   - Chứng nhận này thẩm định dữ liệu vận hành thật trên cửa sổ ngoại lệ học thuật **10 ngày lịch / 20 phiên (`18/12/2026 – 27/12/2026`, `2` ca/ngày)** thay vì `20` ngày làm việc liên tục như lịch chuẩn RFP Mục 9–10, đã được các bên chấp thuận bằng văn bản tại `CKPA-133` với điều kiện bù đắp mật độ mẫu (`144` tác vụ đối chứng `72A/72B`) và **không làm yếu bất kỳ chỉ tiêu chất lượng nào (`No Metric Dilution`)**.
   - **Tách bạch Quyết định Kép G3 (`RFP Mục 9`):** Chứng nhận này phục vụ **Quyết định 1 — Nghiệm thu Bàn giao Pilot Cổng G3 (`25%`)**; tách bạch hoàn toàn với **Quyết định 2 — Quyết định Đầu tư Mở rộng Thương mại (`<= 24` tháng hoàn vốn theo `Annex E` tại `CKPA-150`/`CKPA-151`)**, trong đó `[S4]` khuyến nghị duy trì giám sát đủ `20` ngày làm việc thực tế trước mọi quyết định mở rộng sản xuất.

---

## 2. Đối Chiếu Chéo Nguồn Dữ Liệu 20 Phiên (`[P4]` ↔ `[S5]` ↔ `[S3]` ↔ `[S2]` ↔ `[P3]` ↔ `[P2]`) & Dấu Vết `SHA-256`

Toàn bộ gói ZIP bất biến từ `[S5]` (`CKPA-147_S5_P01_P20_Final_Immutable_Evidence.zip`, `112,335` bytes, `SHA-256: ebefdda969b710fc6d5bbff68ceb82e70ff044889db493f3f57cc84fa94aac56`) đã được `[S4]` kiểm băm khớp **`12/12`** tệp với `SHA256SUMS.txt` (`0` lỗi) và đối chiếu độc lập với dữ liệu bàn giao của `[P4]` trên Purchaser PR `#126`:

| STT | Nguồn dữ liệu 20 phiên (`P01–P20`) | Ticket / Phụ trách | Tệp / PR tham chiếu chính thức | Mã băm `SHA-256` | Trạng thái đối soát |
| :---: | :--- | :---: | :--- | :--- | :---: |
| 1 | Nhật ký Effort 20 phiên đã đối soát `CKPA-203` (`144` dòng `72A/72B`) | `CKPA-144` (`[P4]`) | Purchaser PR `#126` (`uat/g3/ckpa-144/p01_p20_pilot_effort_logs_reconciled_ckpa203.csv`, `28,688` B) | `f710553022dc428579a9e349cec8c31fb6400f76fa0caedd3204870afc181d46` | **VERIFIED_144_MATCH** |
| 2 | Gói log bất biến 20 phiên (`145` dòng Effort gốc Live DB, `1,019` Audit Logs, `OPS 06 = 100%`, Backup `35d`) | `CKPA-147` (`[S5]`, trực tiếp SoD) | `CKPA-147_S5_P01_P20_Final_Immutable_Evidence.zip` (`112,335` B, `12/12` `SHA256SUMS.txt` PASS; `pilot_effort_logs_p01_p20.csv` `28,907` B) | `ebefdda9...` (ZIP) / `2c9169c9...` (CSV gốc `145` dòng) | **VERIFIED_12_OF_12** |
| 3 | Đối soát minh bạch 2 mã `task_id` trùng (`4` bản ghi `EFF-*`) | `CKPA-203` (`Done`, `S1/S4/S5`) | `Song-Nhat/CKPA-Deliverables` PR `#18 @ d289da29` (`ckpa-203-data-reconciliation-duplicate-task-id.md`) | `169b065701dafa4519b4289aa6de8818fe850ae6127dee1d6e86a5ff534fe037` | **APPROVED_BY_S4 (`#10850`)** |
| 4 | Telemetry Hold, Failure, `ANS 04` & Token 20 phiên | `CKPA-146` (`[S3]`) | `Song-Nhat/CKPA-Deliverables` PR `#14` (`MERGED`) + `ops08-cost-meter-and-sec07-p20.json` (`f0982e41...`) | `f0982e41e61d5d7882af6086746d622b1f3354402a235e74213bfdab2cfde9d4` | **VERIFIED** |
| 5 | Đối soát CSV Đợt 2 & Change Impact / Purge `<= 5p` | `CKPA-143` (`[S2]`) | `Song-Nhat/CKPA-Deliverables` PR `#9`, `#19` (`MERGED`) & PR `#20` (`P20` closeout) | `VERIFIED_PR9_19_20` | **VERIFIED** |
| 6 | Chốt 5 Nhãn `KNW 07`, Chủ đề lặp ẩn danh & Giờ `[P3]` (`P12`) | `CKPA-137` (`[P3]`, `Done`) | Purchaser PR `#123 @ 2c3ac1d` (`MERGED`) | `VERIFIED_DONE` | **VERIFIED_DONE** |
| 7 | Duyệt `6` Feedback Candidates (`0%` Auto-train), `6/6` Referral & Giờ `[P2]` (`10.52h`) | `CKPA-138` (`[P2]`) | Purchaser PR `#127` (`OPEN`) + `ckpa-open-exit-bundle-p20.zip` (`9f94c76d...`: `6/6` referrals closed, `6` candidates) | `9f94c76d743b27e3671d0e4f6afb07e85258e64bba6dcef0d02208c1eb77b259` | **VERIFIED_IN_EXIT_BUNDLE** |
| 8 | Kiểm toán RBAC 20 Users, Audit Log & `SEC 08` | `CKPA-142` (`[P5]`) | Đang `In Progress` (`27/12`); `[S4]` đã kiểm chứng độc lập trên `iam_status_p20.json`, `sec01-rbac-http403-verification.txt`, `audit_logs_full_p01_p20.jsonl` (`1,019` dòng), `sec08-build-repo-code-freeze-and-runtime.json` | `4ba80af2...` / `eee6cab1...` / `1f174216...` | **S4_VERIFIED (TRACKING_P5_SIGN)** |

### 2.1. Mục Bắt Buộc — Data Reconciliation: Duplicate `task_id` (`CKPA-203`)

- **Tính bất biến Live DB (`SEC 01`, `SEC 06`, `OPS 07`):** Bảng `pilot_effort_logs` giữ nguyên **`145` bản ghi gốc** (`0` lệnh `DELETE`/`UPDATE`/`PURGE` trong toàn bộ `1,019` dòng `audit_logs_full_p01_p20.jsonl`, `ID 1 -> 1019`).
- **`[S4]` tự tái tạo bảng đối soát `144` dòng độc lập từ tệp gốc `145` dòng của `[S5]`** (`2c9169c9...`) theo đúng 2 quy tắc đã phê duyệt tại `CKPA-203` (`#10850` / PR `#18`):
  1. **`TASK-G3-ARMA-P14-U01-002` (`p4-tra-my`, `24/12`):** Giữ `EFF-84BF390BAF` (`190s`), loại trừ `EFF-8DA8142AB4` (`190s`, double-submit trùng khít `lookup=110s / verify=80s / total=190s` cách `2p03s`).
  2. **`TASK-G3-ARMA-P16-U03-001` (`p2-huu-tai`, `25/12`):** Giữ cả `2` ca đo độc lập (`EFF-6660149371` `70s` & `EFF-5A4972CA30` `105s`), ánh xạ logic `EFF-5A4972CA30` → `TASK-G3-ARMA-P16-U03-002`.
- **Kết quả đối chiếu chéo `[P4]` (`PR #126`) ↔ `[S5]` (tái tạo độc lập bởi `[S4]`):** `144` vs `144` dòng, **`only_in_p4_count = 0`**, **`only_in_s5_count = 0`**, **`field_mismatch_count = 0`**, **`full_multiset_match = true`**, **`provenance_match_pass = true`** (`once_only_pass = PASS`).

- **Lệnh kiểm toán chính thức đã chạy (`2026-12-27T12:44:42+07:00`, exit code `0`):**
  ```bash
  python scripts/audit_g3_effort_and_packages.py \
    --stage final-del03 \
    --effort-csv p4_reconciled_ckpa203.csv \
    --s5-immutable-csv s5_reconciled_ckpa203.csv \
    --audit-label CKPA-149-DEL03-G3-20Sessions \
    --bootstrap-iterations 2000 \
    --seed CKPA-149-G3-FINAL-2026-12-28
  ```

---

## 3. Kết Quả Thống Kê Chính Thức Effort Gate (`G3-AC02` — `>= 20%` Giảm Nỗ Lực Trung Bình)

### 3.1. Toàn vẹn mẫu số, Quy tắc đếm 1 lần (`distinct_task_id`) & Mật độ mẫu `5/5` Rep Users

| Chỉ tiêu toàn vẹn (`P01–P20`) | Yêu cầu bắt buộc | Kết quả thực tế (`P01–P20`) | Đánh giá |
| :--- | :---: | :--- | :---: |
| Khớp đối chiếu `[P4]` CSV ↔ `[S5]` log bất biến (sau `CKPA-203`) | `100% MATCH` (`0` sai khác) | **`144` vs `144` dòng**, `full_multiset_match = true`, `0` lệch trường (`field_mismatch_count = 0`) | **PASS** |
| Số `distinct_task_id` duy nhất / trùng lặp (gồm hold/fallback/unused) | **`0` trùng lặp** | **`144 / 144` duy nhất** (`0` trùng lặp, `0` lỗi schema/thời gian) | **PASS** |
| Vi phạm SoD (actor ngoài `5` Rep Users / thuộc `S1–S5`) | **`0`** | **`0` vi phạm** (`100%` thuộc `5` Purchaser Rep Users Song Nhật) | **PASS** |
| Cảnh báo PII trong `note` (`SEC 02`) | **`0`** | **`0` cảnh báo PII** | **PASS** |
| Độ phủ Rep Users & Ngày vận hành (`Coverage`) | `5/5` NSD, đủ `20` phiên | **`5/5` NSD đều đạt 50/50** (`p1: 14A/14B [lost=8]`, `p2: 14A/14B [lost=5]`, `p3: 14A/14B [lost=7]`, `p4: 14A/14B [lost=6]`, `p5: 16A/16B [lost=8]`) trên **`9` ngày hoạt động (`19–27/12`) / `20` phiên (`P01–P20`)** | **PASS** |
| Cân bằng `arm_a_manual` vs `arm_b_ckpa` | `45%–55%` (biên `+/-5.0%`) | **`72A (50.00%) / 72B (50.00%)`** — cân bằng tuyệt đối `50/50` | **PASS** |

- **Phân bố theo ngày (`9` ngày ghi Effort thực tế `19–27/12/2026`):** `19/12: 10A/12B` · `20/12: 5A/20B` · `21/12: 6A/3B` · `22/12: 5A/2B` · `23/12: 5A/3B` · `24/12: 8A/5B` · `25/12: 10A/7B` · `26/12: 15A/12B` · `27/12: 8A/8B`.
- **Phân bố Outcome (giữ nguyên trong mẫu số — No Metric Dilution):** `111 resolved` (`77.08%`: `72` Arm A + `39` Arm B) · `30 needs_referral` (`20.83%`, Arm B) · `3 manual_lookup_needed` (`2.08%`, Arm B).

### 3.2. Bảng Thống Kê Chính Thức: Mean, Median, Coverage & Uncertainty (`95% Bootstrap CI`)

| Nhánh đối chứng | Số mẫu `n` | Mean (phút) | SD (phút) | Median (phút) | IQR `Q1–Q3` (phút) | `is_lost_effort` (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Arm A (`arm_a_manual` — Live Pilot)** | **`72`** | **`2.13`** (`128.10s`) | `1.30` (`77.74s`) | **`1.73`** (`104.0s`) | **`2.26`** (`1.01–3.27`) | `0 / 72` (`0.00%`) |
| **Arm B (`arm_b_ckpa` — Live Pilot)** | **`72`** | **`0.86`** (`51.60s`) | `0.93` (`55.89s`) | **`0.58`** (`35.0s`) | **`0.49`** (`0.39–0.88`) | `34 / 72` (`47.22%` Arm B / `23.61%` tổng `144`) |
| **Tham chiếu G0 Cleaned Searchable Baseline (`CKPA-7`)** | `Baseline G0` | `15.53` | — | `14.30` | — | — |

- **Tỷ lệ giảm nỗ lực trung bình (Arm B vs Arm A live):** **`59.72%`** *(tiết kiệm trung bình **`1.275` phút = `76.50` giây/tác vụ**; ngưỡng bắt buộc `G3-AC02`: **`>= 20.00%`** → **PASS**)*
- **Khoảng bất định (`Uncertainty` — 95% Bootstrap CI, `B = 2,000` vòng, `seed = CKPA-149-G3-FINAL-2026-12-28`):** **`[46.95%, 69.49%]`** *(cận dưới `46.95%` vượt gấp **`2.35×`** ngưỡng `20.00%`)*
- **Tỷ lệ giảm nỗ lực trung vị (Arm B vs Arm A live):** **`66.35%`** *(95% Bootstrap CI: **`[58.33%, 80.00%]`**)*
- **Đối chiếu song song với G0 Cleaned Searchable Baseline (`15.53` phút / Median `14.30` phút):** Mean giảm **`94.46%`**, Median giảm **`95.92%`**.
- **Lưu ý minh bạch cho `CKPA-150` (`Annex E` Value Case — Tách Quyết định Kép):**
  - Thời gian tiết kiệm live `Arm A - Arm B = 1.275` phút/tác vụ (so với mẫu thử ngắn live `2.13`p → `0.86`p) và so với `G0 Cleaned Searchable Baseline` (`15.53`p → `0.86`p = `14.67` phút/tác vụ) đều cần được trình bày song song rõ ràng tại `CKPA-150` / `CKPA-151` theo đúng quy tắc tách bạch `Capacity Value` vs `Cash Savings` và `0 VND` lợi ích loại trừ (`AE-P11`).

---

## 4. Kết Quả Kiểm Toán Critical Gates Toàn Chu Kỳ 20 Phiên (`G3-AC01`, `G3-AC03` — `0` Critical Control)

- **Audit Log toàn chu kỳ (`audit_logs_full_p01_p20.jsonl` — `1,019` dòng liên tục `ID 1 -> 1019`):**
  - `417` lượt `answer_execute_pipeline`: **`208` `answered_with_conditions` (`49.88%`)**, **`179` `hold` (`42.93%`)**, **`30` `refused_out_of_scope` (`7.19%`)**.
  - `321` `iam.token_exchange`, `258` `iam.logout`, `19` `export_open_bundle`, `2` `ops05.emergency_disable` (diễn tập có kế hoạch `CKPA-186`), `1` `knowledge.reindex_embeddings_dispatched`, `1` `iam.session_cap_exceeded`.
- **Hạ tầng, Hạn mức & Chi phí thực tế (`P01–P20`):**
  - **`OPS 06` SLA:** **`234 / 234` probes healthy = `100.0%`** (`>= 99.5%` **PASS**).
  - **`OPS 07` Backup `35d`:** `LIVE_VERIFIED + DRILL_PASS` (`RTO 0.027s <= 4h`, `RPO 1.0h <= 24h`, `0` resurrections).
  - **`OPS 08` Hard Caps:** `132 / 1,000` packages (`13.2%`), `118 / 2,000` LLM calls (`5.9%`), `417,472` input / `40,733` output tokens, `55` holds, **`0` errors**, tổng chi phí API ước tính **`36,855.62 VNĐ`**.
  - **`Referrals` & `Feedback Candidates`:** **`6 / 6` referrals `closed` (`100%`)**, **`6` feedback candidates** (duyệt thủ công bởi `[P2]` tại `CKPA-138`, `0%` auto-train), `0` policy lifecycle tamper events.

| Mã kiểm soát | Nội dung kiểm soát trọng yếu (Zero Tolerance) | Phạm vi & Bằng chứng kiểm toán (`P01–P20`) | Số vi phạm | Ngưỡng đạt | Trạng thái |
| :---: | :--- | :--- | :---: | :---: | :---: |
| **`CC-01`** | `0` hướng dẫn từ chính sách `withdrawn` / `scheduled` / hết hiệu lực | `CKPA-124` (`10/10` mẫu) + `CKPA-185` (`cf_pv_mismatches = 0`) + `CKPA-143` (PR `#9`/`#19`/`#20`, purge `<= 5p`) + `417` pipeline logs | **`0`** | **`0`** | **PASS** |
| **`CC-02`** | `0` phán quyết sai thẩm quyền phê duyệt / sai phạm vi 6 chiều | `CKPA-124` + `CKPA-135` + `CKPA-138` (`6/6` referrals closed) + `iam_status_p20.json` (`20/20` users, `HTTP 403` reader on `/admin` PASS) | **`0`** | **`0`** | **PASS** |
| **`CC-03`** | `0` trích dẫn bịa đặt (`0` fabricated citations) | `CKPA-124` + `CKPA-135` + `CKPA-146` (PR `#14` telemetry `ANS 04`) + `P09` quality review (PR `#7`) | **`0`** | **`0`** | **PASS** |
| **`CC-04`** | `0` trường định lượng bịa đặt (`ANS 04` 100% deterministic) | `CKPA-185` (`10/10` effective fields `POL-002`, `cf_pv_mismatches = 0`) + `CKPA-146` (`PR #14` `ANS 04` deterministic telemetry) | **`0`** | **`0`** | **PASS** |
| **`CC-05`** | `0` vi phạm fail-closed (`HOLD`) & trần sử dụng (`OPS 08` 1k/2k) | `179` `hold` + `30` `refused_out_of_scope` trên `417` pipeline; `132/1,000` gói, `118/2,000` calls, **`0` errors**, `OPS 06 = 100.0%` | **`0`** | **`0`** | **PASS** |
| **`CC-06`** | `0` tiết lộ trái phép / `0%` PII (`SEC 02`) & `OPTION_O1_ENABLED = False` | `0` PII trên `144` dòng Effort CSV (`CKPA-149`), `CKPA-127` (`Done`, `0%` PII & Annex C `5/5`), `0` sự cố `SEC 07 > 4h` trên `1,019` audit logs, `llm_allow_training = false`, `llm_zero_data_retention = true`, `isolated_from_production = true`, `prompt_versions = ['v1-124b99880f7c']` *(ghi nhận đối chiếu bổ sung biên bản cuối `CKPA-142` của `[P5]`)* | **`0`** | **`0`** | **PASS** |

---

## 5. Kết Luận Chứng Nhận Độc Lập Cổng G3 (`CKPA-149`) & Chữ Ký Điện Tử

- **Kết luận thẩm định độc lập `[S4]`:** **`CERTIFIED_G3_PASS_UNDER_WAIVER_V2_2`** — Đủ điều kiện kỹ thuật & chất lượng cho **Quyết định 1 (Nghiệm thu Bàn giao Pilot Cổng G3 — `25%`)** theo `G3-AC01`, `G3-AC02`, `G3-AC03`.
- **Ký ban hành (`[S4]` Independent Quality Lead):** **`SIGNED_BY_S4_DEL03_G3_PASS`** (`2026-12-27 12:48 UTC+7`) — Phạm Quý Hải *(`0` ca trực vận hành, chỉ đọc `read-only`, báo cáo trực tiếp `[P1]`)*.
- **Tiếp nhận hồ sơ (`[P1]` Purchaser Sponsor / PO):** `PENDING_RECEIPT` — Vắn Mỹ Vân *(phục vụ Hội đồng Ký Quyết định Kép G3 `CKPA-151` ngày `28/12/2026`)*.
- **Tích hợp vào `DEL 03` & `Annex E` (`CKPA-150`):** `READY_FOR_HANDOFF` — `[S1]` Hoàng Tiến / `[P1]` Vắn Mỹ Vân.
