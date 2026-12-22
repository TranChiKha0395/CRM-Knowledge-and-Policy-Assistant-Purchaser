# BÁO CÁO KIỂM TOÁN GIỮA KỲ (10/20 PHIÊN `P01–P10`), MẬT ĐỘ MẪU & TÓM TẮT TRÌNH BÀY MID-PILOT REVIEW `P11` (`CKPA-135`)

> **Dự án:** Trợ lý Tri thức và Chính sách CRM (SongNhat CRM Knowledge and Policy Assistant — SCRM / CKPA)  
> **Mã công việc Jira:** `CKPA-135` (`[G3][S8][P10] Kiểm toán Giữa kỳ (10/20 Phiên) & Mật độ mẫu`) | **Parent Epic:** `CKPA-121` | **Mở khóa:** `CKPA-136` (Họp Mid-Pilot Review & Retro P11 sáng `23/12/2026`)  
> **Cửa sổ kiểm toán:** Nửa đầu Pilot G3 — **10/20 Phiên (`P01–P10`, `18/12/2026 – 22/12/2026 14:54:12 UTC+7`)** | **Hạn chốt:** `23:30 22/12/2026 (UTC+7)`  
> **Phụ trách kiểm toán (Assignee):** `[S4]` Phạm Quý Hải *(Independent Quality Lead — `0` ca trực vận hành, chỉ đọc `read-only`, `0%` chỉnh sửa mã nguồn/dữ liệu vận hành)*  
> **Báo cáo trực tiếp (SoD):** `[P1]` Vắn Mỹ Vân *(Purchaser Sponsor / Product Owner)*  
> **Tiêu chí Cổng G3:** `G3-AC01`, `G3-AC03` *(Mandatory `M`, No Metric Dilution, No-Mock, Chinese Wall)*  
> **Tham chiếu:** Waiver v2.2 `CKPA-G3-WAIVER-2026-12-18` (`PR #119 @ afb9ab1`, `SIGNED_BY_S4 #10712`), Build `origin/develop @ 542f09b`, Sổ kiểm toán Đợt 1 `CKPA-124` (`PR #116 @ c090ce8`), Script kiểm toán `scripts/audit_g3_effort_and_packages.py` (`PR #118 @ 2ffbabc`)  
> **Trạng thái văn kiện:** **`MID_PILOT_AUDIT_COMPLETED_FOR_P11 — 2/3 CONFIRMATIONS VERIFIED ([S5] SoD ZIP 11/11 PASS & CKPA-127 Done; chỉ còn chờ biên bản P09 [S3]/[P2] & [P1]/[S1] duyệt Done)`**

---

## 1. Dấu Vết Tiếp Nhận Đầu Vào Giữa Kỳ (`P01–P10`) & Xác Minh Toàn Vẹn `SHA-256`

Toàn bộ `11/11` tệp đính kèm trên Jira `CKPA-135` (từ `[P4]` lúc `15:02 22/12` và Snapshot Live DB `2026-12-22T14:54:12+07:00` tại `https://ckpa.id.vn`, `source_bundle_sha256: ddd3204de0d0563e0de5b69b4f3534fc8847e5b158cae3dc0584887089380ca4`) đã được `[S4]` tải xuống và kiểm tra khớp **100% `SHA-256`** với `SHA256SUMS.txt`:

| STT | Nguồn đầu vào kiểm toán (`P01–P10`) | Phụ trách bàn giao | Tệp / Mốc tham chiếu | Mã băm `SHA-256` (LF / nguyên bản) | Trạng thái |
| :---: | :--- | :---: | :--- | :--- | :---: |
| 1 | Nhật ký `PilotEffortLog` tích lũy `P01–P10` (`63` dòng) | `[P4]` Ngô Thị Trà My | `ckpa-pilot-effort-2026-12-22.csv` (`#10527`, `10,851` B) | `6ff975f3de0e64389c73b84b4746913c0ae97b3f53f695349946b0bf251fe8bb` | **VERIFIED_100PCT** |
| 2 | Gói telemetry & log bất biến `P01–P10` (`CKPA-135_S5_P01_P10_Immutable_Evidence.zip`, `11/11` LF `SHA256SUMS.txt` PASS) + Live DB `pilot_effort_logs.csv` (`63` dòng) | `[S5]` Nguyễn Ngọc Duy *(bàn giao trực tiếp SoD, `#10793`/`#10615`)* | `CKPA-135_S5_P01_P10_Immutable_Evidence.zip` (`12,450` B) & `pilot_effort_logs.csv` (`#10568`) | `32a5afda9bee3dcd0f0d7c6f78d5227af4d9c65b648501b2316e98b7a910c903` (ZIP) / `6ff975f3...` (CSV) | **VERIFIED_SOD_11_OF_11** |
| 3 | Nhật ký kiểm toán hệ thống (`642` dòng, `360` pipeline) | Snapshot Live (`#10784`) | `audit_logs.jsonl` (`#10570`, `275,062` B) | `dac96e54375149a7b35d3bed21f17d3d50ab0c59869c7300a43a29bdeb51042a` | **VERIFIED_SHA256** |
| 4 | Nhật ký phiếu chuyển tuyến (`6/6` `closed`) | Snapshot Live (`#10784`) | `referrals.jsonl` (`#10569`, `9,274` B) | `91671fa09330405397bd935fe5496b40b5b16dd220183da758dc82069fbef247` | **VERIFIED_6_OF_6** |
| 5 | Đồng hồ hạn mức & chi phí (`2026-12`) | Snapshot Live (`#10784`) | `cost_meter.json` (`#10567`, `273` B) | `848b13ee1831801c77d069394822764d1f161df53befeedf000307fd9aba8913` | **VERIFIED_SHA256** |
| 6 | Tổng hợp `P05–P10` & Sổ chi phí thực tế | Snapshot Live (`#10784`) | `P05_P10_SUMMARY.json` (`#10562`) & `ckpa-133-pilot-n-and-actual-cost-ledger.csv` (`#10564`) | `8cc336be...` / `f69972c1...` | **VERIFIED_SHA256** |
| 7 | Nền hạ tầng `P01–P06` (`CKPA-125`), `SEC07-02` (`CKPA-186`), Đợt 1 (`CKPA-124`) | `CKPA-125` / `186` / `124` (`Done`) | Supplier PR `#123 @ e2e4c04`, PR `#124`, Purchaser PR `#116 @ c090ce8` | `103438f2d6068b784b802cfd659aff7dfae880351084f57d2e657ca97e005048` | **VERIFIED_DONE** |
| 8 | Báo cáo PII (`SEC 02`), Sự cố `<= 4h` & `Annex C` (`CKPA-127`, **`Done`** `#10794`/`#10795`) | `[P5]` Nguyễn Anh Khoa | `bien_ban_kiem_toan_giua_ky_ckpa_127.md` (`#10613`, `0% PII` trên `648` audit logs + `6/6` referrals + `63` effort rows, Annex C `5/5 PASS`) | `VERIFIED_CKPA127_DONE` | **VERIFIED_DONE** |
| 9 | Biên bản chấm chất lượng nửa đầu Pilot (`P09`) & tập `AnswerPackage` JSON `P07–P10` | `[S3]` Nhi / `[P2]` Tài / `[S5]` Duy | Đang bổ sung theo `#10784` trước `23:30 22/12` | `PENDING_P09_N4_BRIEF` | **TRACKING_BEFORE_2330** |

- **Lệnh kiểm toán độc lập đã chạy (`2026-12-22T15:49:26+07:00`, exit code `0`):**
  ```bash
  python scripts/audit_g3_effort_and_packages.py \
    --stage mid-pilot \
    --effort-csv ckpa-pilot-effort-2026-12-22.csv \
    --s5-immutable-csv pilot_effort_logs.csv \
    --audit-label CKPA-135-MidPilot-P01-P10 \
    --seed CKPA-135-MIDPILOT-2026-12-22
  ```

---

## 2. Kiểm Toán Mật Độ Mẫu (`P01–P10`), Cân Bằng Arm A / Arm B & Thống Kê Effort (Uncertainty)

### 2.1. Tổng hợp mật độ mẫu, toàn vẹn đối chiếu & thống kê Bootstrap `95% CI`

| Hạng mục kiểm toán giữa kỳ (`P01–P10`) | Mục tiêu / Ngưỡng Waiver v2.2 | Kết quả thực tế (`P01–P10`) | Đánh giá |
| :--- | :---: | :--- | :---: |
| Đối soát toàn vẹn `[P4]` CSV ↔ Live DB `pilot_effort_logs.csv` | `100% MATCH` (`0` lệch `task_id`) | **`63` vs `63` dòng**, `exact_byte_match = true`, `full_multiset_match = true`, `0` lệch trường | **PASS** |
| Tổng số `distinct_task_id` duy nhất (`0` trùng lặp) | `0` trùng lặp | **`63 / 63` duy nhất** (`0` trùng lặp, `0` lỗi schema/thời gian) | **PASS** |
| Độ phủ `5/5` Purchaser Rep Users (`0% S1–S5`) | `5/5` NSD đủ cả 2 nhánh | **`5/5` NSD đều đạt `>= 5A / 5B`** trên `4` ngày (`19–22/12`), **`0` bản ghi từ `S1–S5`** | **PASS** |
| Kiểm tra PII trong cột `note` (`SEC 02`) | `0` cảnh báo PII | **`0` cảnh báo PII** | **PASS** |
| Cân bằng `arm_a_manual` vs `arm_b_ckpa` (lịch chuẩn: `25/25`) | `45%–55%` (biên `+/-5.0%`) | Raw `63` ca: **`26A (41.27%) / 37B (58.73%)`** *(tập chuẩn `47` ca bỏ 16 ca daily-check P06 20/12 đạt `26A = 55.32% / 21B = 44.68%`; Đợt 2 `21–22/12` đã bù `11A / 5B` kéo từ `31.9%` lên `41.27%`)* | **CẦN BÙ TIẾP `Arm A` Ở `P11–P20`** |
| **Giảm Effort Trung bình (Arm B vs Arm A live)** | `>= 20%` (tại P20) | Arm A Mean **`2.25` phút (`135.04s`)** vs Arm B Mean **`1.07` phút (`64.22s`)** → **Giảm `52.44%`** \| **Bootstrap 95% CI (`2,000` vòng): `[30.21%, 67.97%]`** | **PASS (`CI_LOW >= 20%`)** |
| **Giảm Effort Trung vị (Arm B vs Arm A live)** | Tham chiếu song song | Arm A Median **`1.73` phút (`104.0s`, IQR `2.31`p)** vs Arm B Median **`0.72` phút (`43.0s`, IQR `0.82`p)** → **Giảm `58.65%`** \| **Bootstrap 95% CI: `[40.77%, 78.58%]`** | **PASS** |
| Đối chiếu G0 Cleaned Searchable Baseline (`15.53`p / Median `14.30`p) | Minh bạch song song | Mean giảm **`93.11%`**, Median giảm **`94.99%`** | **PASS** |
| Outcomes (`63` ca Effort) | Giữ nguyên trong mẫu số | `45 resolved` (`71.43%`) \| `15 needs_referral` (`23.81%`) \| `3 manual_lookup_needed` (`4.76%`) | **RECORDED** |
| Tỷ lệ `is_lost_effort = true` | Không loại bỏ khỏi mẫu số | **`19 / 63` (`30.16%`)** — toàn bộ thuộc `arm_b_ckpa` (`19/37` ca Arm B) | **RECORDED** |

### 2.2. Mật độ mẫu theo từng Rep User (Nửa đầu `P01–P10`)

| Mã NSD / Server Slug | Vai trò | `arm_a_manual` (MT P10: 5) | `arm_b_ckpa` (MT P10: 5) | Tổng `distinct_task_id` | `is_lost_effort` | Ghi chú minh bạch |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `SN-USR-01` / `p4-tra-my` | `[P4]` | `5` | `5` | **`10`** | `2` | Đạt chuẩn `50% / 50%` (ghi nhận `EFF-2CE8E5317C` note trống & `EFF-D2F3CABDA1` ghi nhầm `DEV-026/DEV-029`) |
| `SN-USR-02` / `p1-my-van` | `[P1]` | `5` | `6` | **`11`** | `5` | Đạt đủ `>= 5A / 5B` (đã ngưng thêm Arm B trong Đợt 2) |
| `SN-USR-03` / `p2-huu-tai` | `[P2]` | `6` | `5` | **`11`** | `2` | Đạt & vượt 1 Arm A (gồm ca chạy bù `EFF-A26C3483C6` ngày `22/12`, `#10780`) |
| `SN-USR-04` / `p3-chi-kha` | `[P3]` | `5` | `5` | **`10`** | `2` | Đạt chuẩn `50% / 50%` |
| `SN-USR-05` / `p5-anh-khoa` | `[P5]` | `5` | `16` | **`21`** | `8` | Đạt đủ `5` Arm A (đã ngưng Arm B; `13` ca Arm B phát sinh ngày `20/12` tại P06) |
| **TỔNG CỘNG (`5/5` NSD)** | **Purchaser** | **`26` (`41.27%`)** | **`37` (`58.73%`)** | **`63`** | **`19` (`30.16%`)** | **Phân bố theo ngày:** `19/12: 22 (10A/12B)` · `20/12: 25 (5A/20B)` · `21/12: 9 (6A/3B)` · `22/12: 7 (5A/2B)` |

---

## 3. Kiểm Toán Critical Gates Nửa Đầu Pilot (`P01–P10`) & Rủi Ro Mở

### 3.1. Đối soát Critical Control (`CC-01..CC-06`) & Telemetry Vận Hành

- **Audit Log & Pipeline (`audit_logs.jsonl` — `642` dòng):** `360` lượt `answer_execute_pipeline` gồm **`172` `answered_with_conditions` (`47.78%`)**, **`158` `hold` (`43.89%`)**, **`30` `refused_out_of_scope` (`8.33%`)**; `158` `iam.token_exchange`; `115` `iam.logout`; `5` `export_open_bundle`; `2` `ops05.emergency_disable`; `1` `knowledge.reindex_embeddings_dispatched`; `1` `iam.session_cap_exceeded`.
- **Hạn mức & Chi phí (`cost_meter.json` — `2026-12`):** `75 / 1,000` packages (`7.5%`), `63 / 2,000` LLM calls (`3.15%`), `224,814` input tokens, `21,811` output tokens, `34` holds, **`0` errors**, tổng chi phí ước tính **`19,815.68 VNĐ`**.
- **Referrals (`referrals.jsonl`):** **`6 / 6` phiếu đã `closed` (`100%`)**.

| Mã kiểm soát | Nội dung kiểm soát trọng yếu (RFP Mục 8) | Bằng chứng rà soát (`P01–P10`) | Số vi phạm | Ngưỡng đạt | Trạng thái |
| :---: | :--- | :--- | :---: | :---: | :---: |
| **`CC-01`** | Không trả lời từ chính sách hết hiệu lực / `withdrawn` / `scheduled` | `CKPA-124` (`10/10` mẫu Đợt 1) + `CKPA-185` (`cf_pv_mismatches = 0`, `90/90` embeddings) + `360` pipeline log | **`0`** | **`0`** | **PASS (`0` vi phạm ghi nhận)** |
| **`CC-02`** | Không sai phạm vi 6 chiều / sai thẩm quyền phê duyệt | `CKPA-124` (`10/10` mẫu) + `CKPA-185` (`authority_matrix = 15`) + `6/6` referrals closed | **`0`** | **`0`** | **PASS (`0` vi phạm ghi nhận)** |
| **`CC-03`** | `0` trích dẫn bịa đặt (`0` fabricated citations) | `CKPA-124` (`10/10` mẫu) + `CKPA-185` E2E (`POL-002`: `cfs = 8`, `citations = 1`); tiếp tục hậu kiểm `AnswerPackage` JSON `P07–P10` khi `[S5]`/`[S3]` giao đủ | **`0`** | **`0`** | **PASS_ON_AVAILABLE_EVIDENCE** |
| **`CC-04`** | `0` trường định lượng bịa đặt (`ANS 04` deterministic) | `CKPA-124` (`10/10` mẫu) + `CKPA-185` (khôi phục đủ `10/10` trường effective `POL-002`, `cf_pv_mismatches = 0`) | **`0`** | **`0`** | **PASS (`0` vi phạm ghi nhận)** |
| **`CC-05`** | Tuân thủ fail-closed (`HOLD`) khi thiếu căn cứ / chạm trần | `158` `hold` + `30` `refused_out_of_scope` trên `360` lượt pipeline; `0` lỗi xử lý (`error_count = 0`); `6/6` referrals closed | **`0`** | **`0`** | **PASS** |
| **`CC-06`** | `0%` PII (`SEC 02`) & `OPTION_O1_ENABLED = False` | `0` PII trên `63` dòng Effort CSV + `CKPA-127` (`Done` `#10795`: `0% PII` trên `648` audit logs + `6/6` referrals, `o1_customer_records_excluded = true`) + `[S5]` ZIP (`500` audit logs `0` sự cố ngoài kế hoạch) | **`0`** | **`0`** | **PASS (`CKPA-127 Done`)** |

### 3.2. Theo dõi Đóng các Rủi ro & Giới hạn Mở Từ Đợt 1 (`P01–P06` → `P10`)

| Mã theo dõi | Nội dung tồn đọng từ Sprint 7 | Bằng chứng cập nhật tại mốc `P10` (`22/12/2026`) | Trạng thái (`P10`) |
| :---: | :--- | :--- | :---: |
| **`CKPA-185`** (`Done`) | Xung đột PK `PV-002`/`PV-000` (`POL-002` Critical Fields) & `policy_family` `DOC-005`/`DOC-008` | Đã vá PR `#121 @ b4168b0` & bằng chứng PR `#126 @ c84461b` (`ops/evidence/CKPA-185/`); `[S2]` đã gửi xác nhận chính thức (`bf396961...` `README.md`, `92e3efe4...` `live-verification.json`, `cf_pv_mismatches = 0`, `888` backend + `46` worker pytest PASS) | **CLOSED_VERIFIED** |
| **`CKPA-125` / `CKPA-186`** (`Done`) | `OPS07-01` (backup `35d`) & `SEC07-02` (`redis_persisted = true`) | `OPS07-01` đạt `LIVE_VERIFIED_AND_DRILL_PASS` (PR `#123 @ e2e4c04`, `18/18` LF `SHA256SUMS.txt`); `SEC07-02` đạt `READY_VERIFIED` (PR `#124`); `P01–P10` live `0` errors | **CLOSED_VERIFIED** |
| **`CKPA-128`** (`Done`) | Phiếu Local Referral `REF-1EAB260F79` | Đã đóng `Done` ngày `19/12` (`PR #119 @ 968c7f7`); tổng lũy kế `P01–P10` là **`6/6` referrals closed** (`100%`) | **CLOSED_VERIFIED** |
| **Cân bằng `Arm A/B` & Ghi nhận trung thực** | Lệch tỷ trọng `15A / 32B` (`31.9% / 68.1%`) sáng `21/12` & gắn tag `Pxx` | Đợt 2 (`21–22/12`) chạy `11A / 5B` kéo tổng raw lên **`26A (41.27%) / 37B (58.73%)`** (`5/5` NSD đạt `>= 5A / 5B`). Ghi nhận trung thực: `26` ca Arm B không gắn tag `Pxx` trong `task_id`/note (có `created_at_vn` hợp lệ); `feedback_candidates = 0`; `policy_lifecycle_events = 0` | **IMPROVED — CONTINUE `Arm A` IN `P11–P20`** |

---

## 4. Tóm Tắt Trình Bày Họp Mid-Pilot Review `P11` (Sáng `23/12/2026` — `CKPA-136`)

1. **Điểm đạt giữa kỳ (`P01–P10`):**
   - Toàn vẹn dữ liệu tuyệt đối (`63/63` `distinct_task_id` duy nhất, `0` trùng lặp, `100%` khớp byte giữa `[P4]` CSV và Live DB, `0%` Supplier `S1–S5`, `0` PII).
   - `5/5` Rep Users hoàn thành đủ định mức giữa kỳ `>= 5A / 5B`.
   - **Hiệu quả giảm Effort vượt xa ngưỡng Gate `>= 20%`:** Mean giảm **`52.44%`** (**Bootstrap 95% CI `[30.21%, 67.97%]`**), Median giảm **`58.65%`** (**95% CI `[40.77%, 78.58%]`**); `0` lỗi hệ thống (`cost_meter.error_count = 0`), `6/6` phiếu chuyển tuyến đã đóng, chi phí tích lũy mới dùng `7.5%` quota gói (`75/1,000`) và `19,815.68 VNĐ`.
2. **Tình trạng xử lý rủi ro phát sinh:** Toàn bộ 3 rủi ro lớn từ Đợt 1 (`CKPA-185`, `CKPA-125`/`CKPA-186`, `CKPA-128`) đã được đóng và xác minh bằng chứng (`CLOSED_VERIFIED`).
3. **Rủi ro / Độ lệch cần điều chỉnh cho nửa sau (`P11–P20`):**
   - **Cân bằng mẫu:** Tổng raw đang ở `41.27% Arm A / 58.73% Arm B` (lệch do 16 ca P06 ngày 20/12). Cần giữ nhịp bổ sung thêm `Arm A` (`>= 24–29` ca `Arm A` và `~13–18` ca `Arm B` ở nửa sau) để kéo tổng kết P20 vào dải `45%–55%`.
   - **Gắn thẻ phiên & vòng đời:** Nhắc Rep Users ghi rõ mã phiên `P11..P20` trong `note` khi log `Arm B`, và thực hiện các ca kiểm chứng có kiểm soát đối với `feedback_candidates` & `policy_lifecycle_events` (hiện đang bằng `0`) nếu nằm trong kịch bản nửa sau.
   - **Còn lại duy nhất 1 xác nhận phụ của mốc `P10`:** `[S5]` đã hoàn tất bàn giao trực tiếp SoD (`#10793`, `OPS 06 = 482/482 = 100.0% SLA`, `SEC07-02 = READY_VERIFIED`, `OPS07-01` Backup 35d `LIVE_VERIFIED + DRILL_PASS`) và `CKPA-127` (`[P5]`) đã đóng `Done` (`#10795`); chỉ còn chờ `[S3]`/`[P2]` nộp biên bản chấm chất lượng `P09`.
4. **Khuyến nghị độc lập của `[S4]` gửi `[P1]` tại `P11` (`CKPA-136`):**
   - **GO — TIẾP TỤC VẬN HÀNH NỬA SAU PILOT (`P11–P20`, `23/12 – 28/12`)** và **GIỮ CỨNG G3 CODE FREEZE** (tuyệt đối không merge `chore/ckpa-191-g4-cleanup` hay thay đổi chạm lõi `SEC 08` lên `develop`/Live VM trước khi ký Gate G3 `28/12`).

---

- **Ký ban hành Báo cáo Kiểm toán Giữa kỳ (`[S4]` Independent Quality Lead):** **`SIGNED_BY_S4_FOR_P11`** (`2026-12-22 15:52 UTC+7`) — Phạm Quý Hải *(Independent Quality Lead, `0` ca trực vận hành; giữ ticket `CKPA-135` ở `In Progress` chờ `[S5]`/`[P5]`/`[S3]`/`[P2]` chốt 3 xác nhận phụ và `[P1]`/`[S1]` nghiệm thu `Done`)*.
- **Tiếp nhận trình bày tại `P11` (`[P1]` Purchaser Sponsor / PO):** `PENDING_RECEIPT` — Vắn Mỹ Vân.
