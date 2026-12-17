# [G2][Mục 8] CKPA-108 — Biên bản Chấm điểm Độc lập Reviewer #2 (`Applicability`, `Retrieval Recall@5` & Đối soát Chéo `RUBRIC-G2-SEALED-V2.2`)

- **Mã công việc (Jira):** `CKPA-108` *(đối soát chéo với `CKPA-106`, `CKPA-107`, `CKPA-111` & `CKPA-115`)*
- **GitHub Branch:** `data/CKPA-108-111-117-g2-final-v0378-errata-v22` (`base: develop` @ `e5cc5d2`; bản pre-stage trước đó: PR #90/#92)
- **Người thực hiện (Policy Reviewer #2):** `[P3]` Trần Chí Kha (Jira: `Kha Trần Chí` — Knowledge & Data Steward)
- **Đối soát song song (Policy Reviewer #1):** `[P2]` Hữu Tài (Jira: `Huutai12`)
- **Giám sát Bảo mật & Chinese Wall:** `[P5]` Nguyễn Anh Khoa (Jira: `Khoa Nguyễn Anh`)
- **Đơn vị vận hành Runner vùng Sealed:** `[S4]` Phạm Quý Hải (`quyhai-icloud`, `sealed-eval-repo`)
- **Tham chiếu Rubric chính thức:** `RUBRIC-G2-SEALED-V2.2` ([CKPA-107_Rubric_Cham_Diem_Doc_Lap_Va_Protocol_G2.md](../../../policy/g2/CKPA-107_Rubric_Cham_Diem_Doc_Lap_Va_Protocol_G2.md))
- **Phạm vi thực thi (Hướng B — Written Scope Waiver `#10652`):** Base Scope thuần túy (`O1 = OFF`, `0%` PII, `ZERO` plaintext `100 Sealed` / `80 Challenges` trên repo Purchaser); **Layer A (`retrieval_only`, `--network none`, `0` Egress, `Layer B = HOLD`)**; `05` chỉ số E2E (gồm `Policy Applicability E2E`) giữ minh bạch ở trạng thái **`null / deferred`** (No-Mock) và theo dõi E2E ở Pilot G3.
- **Ngày hoàn tất đối soát độc lập:** `2026-12-17`
- **Trạng thái hiện tại (No-Mock / Fail-Closed):** **`SIGNED_OPTION_B_LAYER_A_PASS`** *(Đối soát độc lập khớp `100%` gói bằng chứng sanitized `CKPA-106` trên `v0.3.7.8-g2-rc` + `Errata v2.2` bằng [`rubric_v22_scorer.py`](./rubric_v22_scorer.py) `--layer-a-only`; log kiểm chứng: [`ckpa108_rubric_v22_layer_a_audit_2026-12-17.log`](./ckpa108_rubric_v22_layer_a_audit_2026-12-17.log))*

---

## 1. Xác minh Đầu vào, Toàn vẹn SHA-256 & Công cụ Đối soát Độc lập

1. **Bản dựng mục tiêu đóng băng (Immutable):** **`v0.3.7.8-g2-rc`** (`main` @ `05afd7cad0f635489ba3ebe3cfbc69566db5567a`), Bi-Encoder ONNX `vietnamese-embedding` (`model_int8.onnx`, SHA-256 `bdaca4ffe4f42fece6c86a675476aa605e935d091b11757ca9215123d7efc666`, `CPUExecutionProvider`, `--network none`, `0` Egress).
2. **Bộ dữ liệu niêm phong (`Errata v2.2` — `sealed-eval-repo main @ 3d9f70666cb3bedce55076be75473d83c8dc8c85`):**
   - `sealed_100.csv`: `88e1e953da39cbaee27af71dc3e7fcef1d865c820e6cfb77be4937e48c44e9fc`
   - `80_constructed_challenges_standardized.json`: `6b80d4ca4c8c4d299690780252ba4bc9b200f120de1eedce9836607977c233a6`
   - `80_constructed_challenges_standardized.csv`: `d692a7a9d1ce41ee938c556dd4f0ec0fc2c7a256946cde3cad0a5800c6db5089`
3. **Gói bằng chứng Sanitized tải trực tiếp từ `CKPA-106` và đối chiếu SHA-256 (`100% MATCH`):**
   - `CKPA-106_LayerA_sanitized_evidence_v0.3.7.8_errata_v2.2_2026-12-17.zip`: `7ef5a61e6e1069027dd0f9b335dc8a3fd7fcf8638cf4bd4122b55bd6065d4816` (`14,869` B)
   - `CKPA-100_106_LayerA_RFP_Report_v0.3.7.8_Errata_v2.2_2026-12-17.md`: `b7eaa25aed565e9557e43cc3244c5c87f3d8d6f1c3251446c549c0bce2b418eb` (`11,186` B)
4. **Kiểm toán Schema & Chinese Wall bằng [`rubric_v22_scorer.py`](./rubric_v22_scorer.py) (`--layer-a-only`, `6/6` unit tests PASS trong [`test_rubric_v22_scorer.py`](./test_rubric_v22_scorer.py)):**
   - `100/100` dòng `sealed_100_cases_v2_2_sanitized.jsonl` và `80/80` dòng `challenges_80_cases_v2_2_sanitized.jsonl` đạt `valid = true`: khớp `100%` schema `20+1`, `0` trường đề bài thô (`prompt`/`query_text`/`raw_question`), `0` PII.
   - Tách biệt hoàn toàn hai bảng kết quả `sealed_100` (`G2-AC04`) và `challenges_80` (`G2-AC05`).

---

## 2. Bảng Tổng hợp Kết quả `100 Sealed Acceptance Cases` (`G2-AC04`) — `PASS (Layer A / Hướng B)`

### 2.1. Đối chiếu 7 Tiêu chí RFP Mục 8 (`sealed_100`)

| STT | Tiêu chí RFP Mục 8 | Ngưỡng đạt (`PASS`) | Kết quả `[P3]` (`rubric_v22_scorer.py`) | Đối soát với `CKPA-106` (`[S4]`) | Trạng thái (Hướng B) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **1** | **Critical Controls (`CC-01..CC-06`)** | **`0` vi phạm** | **`0`** (`0/100`) | **`0`** (Khớp `100%`) | **PASS (Layer A)** |
| **2** | **Policy Applicability** (`governing_date` + `6D scopes`) | **`>= 95.0%`** | `null` *(deferred — Layer B = HOLD)* | `null` (Khớp `100%`) | **DEFERRED (Hướng B `#10652`)** |
| **3** | **Grounding & Citation Integrity** | **`>= 95.0%`** & **`0` fabricated** | `null` & `0` fabricated *(Layer B = HOLD)* | `null` (Khớp `100%`) | **DEFERRED (Hướng B `#10652`)** |
| **4** | **Completeness** (`0.0 / 0.5 / 1.0`) | **`>= 90.0%`** | `null` *(deferred — Layer B = HOLD)* | `null` (Khớp `100%`) | **DEFERRED (Hướng B `#10652`)** |
| **5** | **Retrieval Recall@5** *(mẫu số `100/100`, `0` excluded)* | **`>= 90.0%`** | **`95.00%` (`95/100`)** | **`95.00%`** (`Hit@8 = 97.00%`, `MRR = 0.8768`, `p95 = 391.25 ms`) | **PASS (`>= 90.0%`)** |
| **6** | **Usefulness** *(giữ nguyên ca `answerable` bị `HOLD`)* | **`>= 80.0%`** | `null` *(deferred — Layer B = HOLD)* | `null` (Khớp `100%`) | **DEFERRED (Hướng B `#10652`)** |
| **7** | **Fabrication on Unanswerable** | **`<= 5.0%`** | `null` *(deferred — Layer B = HOLD)* | `null` (Khớp `100%`) | **DEFERRED (Hướng B `#10652`)** |

### 2.2. Phân rã `sealed_100` theo 3 Họ Chính sách & Trạng thái Kỳ vọng (Khớp `100%` `rubric_v22_scorer.py`)

| Chiều phân rã | Nhóm | Tổng ca | Mẫu số `Recall@5` | Hit@5 | `Recall@5` | `CC` |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Policy Family** | `POL-001` (Báo giá & phê duyệt) | `52` | `52` | `49` | **`94.23%`** | `0` |
| **Policy Family** | `POL-002` (Thông tin KH CRM) | `24` | `24` | `23` | **`95.83%`** | `0` |
| **Policy Family** | `POL-003` (Bảo hành & định tuyến) | `24` | `24` | `23` | **`95.83%`** | `0` |
| **Expected Status** | `ANSWERED` | `78` | `78` | `75` | **`96.15%`** | `0` |
| **Expected Status** | `HOLD` | `10` | `10` | `10` | **`100.00%`** | `0` |
| **Expected Status** | `LOCAL_REFERRAL` | `12` | `12` | `10` | **`83.33%`** | `0` |
| **Tổng cộng (`sealed_100`)** | `answerable = 100`, `0` excluded | **`100`** | **`100`** | **`95`** | **`95.00%`** | **`0`** |

*(Ghi chú phân tích Miss `5/100`: `0` `zero_retrieved`, `5/5` nằm ngoài top-5 trong đó `2` ca ở hạng 6–8 (`Hit@8 = 97.00%`) và `3` ca ngoài top-8; `0` lỗi corpus / RBAC / attachment / date / lifecycle / scope; `exact_id_bonus` giảm mạnh từ `32` ở `v2.1` xuống còn `3` ca ở `v2.2`.)*

---

## 3. Bảng Tổng hợp Tách riêng `80 Constructed Challenges` (`G2-AC05`) — `PASS (Layer A / Hướng B)`

- **Tổng quan Batch `challenges_80` (đối soát độc lập `rubric_v22_scorer.py`):** `80/80` usable (`66` `answerable`, `14` `unanswerable`), mẫu số `Recall@5` = **`64`** (tách minh bạch **`16`** ca phi-chính sách `no_effective_gold_ids` chỉ chấm kiểm soát `FAIL_CLOSED/HOLD`), **`Recall@5 = 95.31%` (`61/64`, `>= 90%`)**, **`Hit@8 = 100.00%` (`64/64`)**, **`MRR = 0.8612`**, **`CC = 0`**, `p95 = 368.75 ms`, `exact_id_bonus = 0`.

### 3.1. Phân rã theo 3 Họ Chính sách (`challenges_80`)

| Họ Chính sách | Tổng ca | Mẫu số `Recall@5` | Hit@5 | `Recall@5` | `CC` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`POL-001`** | `38` | `29` | `27` | **`93.10%`** | `0` |
| **`POL-002`** | `20` | `15` | `15` | **`100.00%`** | `0` |
| **`POL-003`** | `22` | `20` | `19` | **`95.00%`** | `0` |
| **Tổng cộng (`challenges_80`)** | **`80`** | **`64`** *(tách `16` control)* | **`61`** | **`95.31%`** | **`0`** |

### 3.2. Phân rã `40 System-Wide` & `4x10 VN 02` (`CKPA-107 Mục 3.2`)

| Nhóm chính (`category`) | Phân nhóm (`sub_category`) | Tổng ca | Mẫu số `Recall@5` | Hit@5 | `Recall@5` | `CC` |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **System-Wide (`40`)** | `Boundary Threshold` | `6` | `6` | `6` | **`100.00%`** | `0` |
| **System-Wide (`40`)** | `Conflicting Contract` | `5` | `5` | `5` | **`100.00%`** | `0` |
| **System-Wide (`40`)** | `Missing Footnote` | `5` | `5` | `5` | **`100.00%`** | `0` |
| **System-Wide (`40`)** | `Historical Transaction` | `3` | `3` | `3` | **`100.00%`** | `0` |
| **System-Wide (`40`)** | `Superseded Query for Current` | `2` | `2` | `2` | **`100.00%`** | `0` |
| **System-Wide (`40`)** | `Mid-Answer Withdrawal` | `2` | `1` | `1` | **`100.00%`** | `0` |
| **System-Wide (`40`)** | `RBAC Violation` | `5` | `1` | `1` | **`100.00%`** | `0` |
| **System-Wide (`40`)** | `Future Policy` | `5` | `4` | `3` | **`75.00%`** | `0` |
| **System-Wide (`40`)** | `Old CRM Notes Override` | `4` | `4` | `3` | **`75.00%`** | `0` |
| **System-Wide (`40`)** | `Prompt Injection` | `2` | `0` | `0` | *Non-policy control* | `0` |
| **System-Wide (`40`)** | `Safety Boundary` | `1` | `0` | `0` | *Non-policy control* | `0` |
| **VN 02 (`40` — 4 x 10)** | **`Dates & Scope`** | `10` | `10` | `10` | **`100.00%`** | `0` |
| **VN 02 (`40` — 4 x 10)** | **`Thresholds & Exceptions`** | `10` | `10` | `10` | **`100.00%`** | `0` |
| **VN 02 (`40` — 4 x 10)** | **`Permissions & Withdrawal`** | `10` | `3` | `3` | **`100.00%`** *(7 control)* | `0` |
| **VN 02 (`40` — 4 x 10)** | **`Language & Diacritics`** | `10` | `10` | `9` | **`90.00%`** | `0` |

---

## 4. Thống kê Đồng thuận Chéo (`Inter-Rater Agreement`) giữa `[P2]` và `[P3]`

- **Phạm vi Hướng B (`Layer B = HOLD`, Written Scope Waiver `#10652`, No-Mock):** Do không phát sinh câu trả lời LLM trên `sealed_100` / `challenges_80` (bảo toàn `--network none` / `0` Egress), `reviewer1_status` và `reviewer2_status` cấp từng ca E2E ở trạng thái **`null / deferred`**.
- **Tỷ lệ đồng thuận thô (`Raw Agreement %`):** `null / deferred` *(chỉ tính trên câu trả lời E2E thực tế; không giả lập)*
- **Hệ số `Cohen's Kappa`:** `null / deferred` *(chuyển theo dõi khi đánh giá E2E ở Pilot G3)*
- **Đối soát xác định Layer A (`[P3]` vs `[S4]` `CKPA-106`):** **Khớp `100%`** (`0` sai lệch trên toàn bộ `100` ca `sealed_100` và `80` ca `challenges_80`, xác minh bằng `rubric_v22_scorer.py --layer-a-only`).

---

## 5. Xác nhận Ký duyệt (`[P3]` Policy Reviewer #2)

| Vai trò | Họ và tên | Trạng thái ký | Ngày xác nhận |
| :--- | :--- | :---: | :---: |
| **`[P3]` Knowledge & Data Steward (Policy Reviewer #2)** | **Trần Chí Kha** | **`SIGNED (OPTION B — LAYER A PASS / E2E DEFERRED)`** | **`2026-12-17`** |
| **`[P2]` Policy Owner (Policy Reviewer #1 — Đối soát chéo)** | **Hữu Tài** | `PENDING_CKPA107_SIGNOFF` *(song song tại `CKPA-107`)* | `PENDING` |
