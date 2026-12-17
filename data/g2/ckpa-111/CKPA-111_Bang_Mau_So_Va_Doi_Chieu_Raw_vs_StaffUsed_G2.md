# [G2][Mục 8] CKPA-111 — Bảng Chốt Mẫu số (`Hold` trong Mẫu số) & Đối chiếu Song song `Raw Results` vs `Staff-Used Results`

- **Mã công việc (Jira):** `CKPA-111` *(phụ thuộc `CKPA-106`, `CKPA-108`, `CKPA-110`; đầu vào cho `CKPA-115`, `CKPA-117`, `CKPA-119`)*
- **GitHub Branch:** `data/CKPA-111-final-signoff-after-ckpa110-done` (`base: develop` @ `cda67a6`; bản trước: PR #90/#92, PR #106 `b214d6a`)
- **Người thực hiện (Chủ trì kiểm toán mẫu số):** `[P3]` Trần Chí Kha (Jira: `Kha Trần Chí` — Knowledge & Data Steward)
- **Phối hợp xác nhận:** `[P4]` Ngô Thị Trà My (`CKPA-110` — 5 Purchaser Rep Users), `[S4]` Phạm Quý Hải (`CKPA-106`/`CKPA-115`), `[P2]` Hữu Tài (`CKPA-107`)
- **Tham chiếu Rubric & Công cụ kiểm toán:** `RUBRIC-G2-SEALED-V2.2` ([CKPA-107](../../../policy/g2/CKPA-107_Rubric_Cham_Diem_Doc_Lap_Va_Protocol_G2.md)) & [`rubric_v22_scorer.py`](../ckpa-108/rubric_v22_scorer.py) (`--layer-a-only`, log đối soát: [`ckpa108_rubric_v22_layer_a_audit_2026-12-17.log`](../ckpa-108/ckpa108_rubric_v22_layer_a_audit_2026-12-17.log))
- **Mốc đóng băng đối chiếu:** **`v0.3.7.8-g2-rc`** (`05afd7cad0f635489ba3ebe3cfbc69566db5567a`) + **`Errata v2.2`** (`sealed-eval-repo @ 3d9f70666cb3bedce55076be75473d83c8dc8c85`) theo **Hướng B** (Written Scope Waiver `#10652`, `Layer B = HOLD`, `O1 = OFF`, `0%` PII, `ZERO` plaintext `100 Sealed` / `80 Challenges`)
- **Ngày cập nhật số liệu:** `2026-12-17`
- **Trạng thái hiện tại (No-Mock / Fail-Closed):** **`SIGNED_OPTION_B_DONE`** *(Đã hoàn tất đối soát khớp `100%` toàn bộ mẫu số chính thức từ `CKPA-106` (`Done`), `CKPA-107` (`Done`, PR #108 `cda67a6`), `CKPA-108` (`Done`, PR #106 `b214d6a`), `CKPA-93` (`Done`, PR #93 `647fcf7`) và `CKPA-110` (`Done`, PR #107 `b9015c0`, Phần B `APPROVED 100%` `#10508`, Phần A `NULL_DEFERRED_OPTION_B` `100/100` dòng). Đáp ứng đầy đủ 100% DoD `#10659` để chốt **`CKPA-111 -> Done`**)*

---

## 1. Quy tắc Bắt buộc Chống Gian lận Mẫu số (`RFP Mục 8` — Anti-Denominator-Gaming)

1. **Giữ nguyên ca `answerable` bị `HOLD` trong mẫu số `Usefulness`:** Mọi ca `answerable` mà hệ thống trả `HOLD` / `LOCAL_REFERRAL` / `CLARIFICATION_REQUIRED` / `ERROR` **bắt buộc giữ nguyên trong mẫu số** của `Usefulness` (`>= 80.0%`), tuyệt đối không loại trừ để làm đẹp tỷ lệ.
2. **Tách biệt mẫu số theo phân loại nhiệm vụ:** Ghi nhận rõ số lượng `answerable_count`, `unanswerable_count`, `missing_source_count` và tổng số nhận định trọng yếu `total_material_claims`.
3. **Mẫu số riêng cho `Retrieval Recall@5`:** Chỉ tính trên tập con các ca có bằng chứng áp dụng được phê duyệt (`retrieval_recall_at_5_hit != null`); ghi rõ lý do loại trừ (`no_effective_gold_ids`).
4. **Báo cáo song song `Raw Results` vs `Staff-Used Results` (No-Mock theo Hướng B):** Tách bạch kết quả đầu ra thô hệ thống (`Raw`) và kết quả nhân sự sử dụng sau kiểm chứng trích dẫn (`Staff-Used`), đồng thời giữ minh bạch `05` chỉ số E2E trên `sealed_100` ở trạng thái **`null / deferred`** (không tự điền số giả lập khi `Layer B = HOLD`).

---

## 2. Bảng Kiểm kê & Chốt Mẫu số (`Denominator Lock Table` — `v0.3.7.8-g2-rc` + `Errata v2.2`)

### 2.1. Batch 1 — `sealed_100` (`G2-AC04`, tách biệt hoàn toàn `challenges_80`)

| Hạng mục Mẫu số (`sealed_100`) | Công thức / Điều kiện kiểm toán | Giá trị thực tế (`CKPA-106` & `CKPA-108`) | Trạng thái xác minh |
| :--- | :--- | :---: | :---: |
| **Tổng số ca `sealed_100` (`N`)** | `answerable + unanswerable + missing_source == 100` | **`100`** (`100/100` usable, `0` skipped) | **VERIFIED** |
| **Phân rã 3 Họ Chính sách** | `POL-001 + POL-002 + POL-003 == 100` | **`52` / `24` / `24`** | **VERIFIED** |
| **Số ca `answerable` (`N_answerable`)** | Mẫu số `Policy Applicability` & `Usefulness` | **`100`** (`78` `ANSWERED`, `10` `HOLD`, `12` `LOCAL_REFERRAL`) | **VERIFIED** |
| **Số ca `answerable` bị `HOLD` / abstain (`N_answerable_hold`)** | **Bắt buộc nằm trong `N_answerable`** (`0` excluded) | **`100`** *(Layer A `RETRIEVAL_ONLY_NOT_EVALUATED`; `10` ca kỳ vọng `HOLD` giữ nguyên trong mẫu số)* | **VERIFIED (No-Mock)** |
| **Số ca `unanswerable` / `missing_source`** | Kiểm tra hành vi Fail-Closed | **`0`** / **`0`** | **VERIFIED** |
| **Mẫu số `Retrieval Recall@5` (`N_recall5_denom`)** | `retrieval_recall_at_5_hit != null` (`0` excluded) | **`100`** (`95/100` = **`95.00% >= 90%`**, `CC = 0`) | **PASS** |
| **Tổng số nhận định trọng yếu (`total_material_claims`)** | Mẫu số `Claim-Level Grounding` (`>= 95.0%`) | **`0`** *(Layer B = HOLD — `grounding_pct = null / deferred`)* | **DEFERRED (Hướng B)** |

### 2.2. Batch 2 — `challenges_80` (`G2-AC05`, Tách bảng độc lập)

| Hạng mục Mẫu số (`challenges_80` — tách bảng) | Công thức / Điều kiện kiểm toán | Giá trị thực tế (`CKPA-106` & `CKPA-108`) | Trạng thái xác minh |
| :--- | :--- | :---: | :---: |
| **Tổng số ca `challenges_80` (`N_chal`)** | `40` System-Wide + `4x10` `VN 02` (không gộp vào `N = 100`) | **`80`** (`80/80` usable, `0` skipped) | **VERIFIED** |
| **Phân rã 3 Họ Chính sách** | `POL-001 + POL-002 + POL-003 == 80` | **`38` / `20` / `22`** | **VERIFIED** |
| **Phân loại nhiệm vụ (`answerable` / `unanswerable`)** | Tách biệt rõ theo `task_type` | **`66`** `answerable` / **`14`** `unanswerable` (`0` `missing_source`) | **VERIFIED** |
| **Mẫu số `Retrieval Recall@5` (`N_chal_recall5`)** | Tách minh bạch `16` ca phi-chính sách (`no_effective_gold_ids`, chỉ chấm kiểm soát `FAIL_CLOSED/HOLD`) | **`64`** (`61/64` = **`95.31% >= 90%`**, `Hit@8 = 100.00%`, `CC = 0`) | **PASS** |
| **Số ca phi-chính sách loại khỏi mẫu số `Recall@5`** | `no_effective_gold_ids` (Prompt Injection, Safety Boundary, RBAC/Withdrawal controls) | **`16`** (`0` `CC`, giữ kiểm soát `FAIL_CLOSED`) | **VERIFIED** |

---

## 3. Bảng Đối chiếu Song song `Raw Results` vs `Staff-Used Results` (`CKPA-106`/`108` + `CKPA-93` + `CKPA-110`)

| Chỉ số đánh giá | `Raw System Output` *(Layer A `CKPA-106` trên `v0.3.7.8-g2-rc`)* | `Staff-Used Results` *(Đối chiếu E2E non-sealed `CKPA-93` & `CKPA-110` Phần B)* | Chênh lệch & Nhận xét kiểm toán (Hướng B `#10652`) |
| :--- | :---: | :---: | :--- |
| **Retrieval Recall@5 (`>= 90.0%`)** | `sealed_100`: **`95.00%`** (`95/100`) · `challenges_80`: **`95.31%`** (`61/64`) | N/A *(Layer A độc lập bởi `[S4]`, đối soát `[P3]` `CKPA-108`)* | **PASS** trên cả 2 batch (`0` sai lệch giữa `[S4]` và `[P3]`). |
| **Usefulness (`>= 80.0%`, gồm ca `HOLD`)** | `null / deferred` trên `sealed_100` *(Layer B = HOLD, No-Mock)* | **`CKPA-93` (`Done`):** `33/40` = **`82.5% >= 80%`** (`40/40` Val live, `p95 = 3.15s`, `O1 = OFF`) · **`CKPA-110` (`Done`, PR #107 `b9015c0`):** `100/100` dòng Phần A chốt `NULL_DEFERRED_OPTION_B` (giữ `100%` ca `HOLD` trong khung mẫu số) | Giữ minh bạch `null / deferred` cho `sealed_100` theo Written Scope Waiver `#10652`; đối chiếu thực địa E2E qua `CKPA-93` (`82.5%`) và giám sát tiếp trong 20 ngày Pilot G3. |
| **Policy Applicability / Grounding / Completeness / Fabrication on Unanswerable** | `null / deferred` *(05 chỉ số E2E chưa chạy LLM trên `sealed_100`; `0` fabricated citations)* | `CKPA-93` (`40/40` Val, `31/31` ca trả lời `105–193` từ, `0` lỗi bịa trích dẫn) | Ghi nhận minh bạch trạng thái **`null / deferred`** (No-Mock), không điền số giả lập; theo dõi định kỳ tại Pilot G3. |
| **Critical Controls (`0` vi phạm)** | **`0`** (`0/100` `sealed_100` & `0/80` `challenges_80`) | **`0`** vi phạm trên `CKPA-93` (`40/40`) & `CKPA-110` Phần B (`5/5` Rep Users) | **PASS (`0` vi phạm)** trên cả Raw và Staff-Used. |
| **Tỷ lệ chuyển `HOLD` / `Manual Fallback OPS 05`** | Layer A `100%` Fail-Closed `RETRIEVAL_ONLY_NOT_EVALUATED` (`0` Egress) | **`CKPA-110` Phần B (`APPROVED 100%`, `#10508`):** `5/5` Rep Users nhận `status=hold` (`0` LLM call, `0` citations), Emergency Disable `< 50ms`, `5/5` phiếu `Local Referral` (`KNW 05` đủ 3 trạng thái), RTO `2.028s` (`<< 15 phút`) | Cơ chế Fail-Closed & Manual Fallback `OPS 05` / `KNW 05` đã kiểm chứng thực địa đạt `100%`. |

---

## 4. Xác nhận Đồng Ký Chốt Mẫu số (`CKPA-111`)

| Vai trò | Họ và tên | Nội dung xác nhận | Trạng thái ký |
| :--- | :--- | :--- | :---: |
| **`[P3]` Knowledge & Data Steward** | **Trần Chí Kha** | Chủ trì kiểm toán mẫu số (giữ `HOLD` trong mẫu số) & đối chiếu `Raw` vs `Staff-Used` khớp `100%` `CKPA-106`/`107`/`108`/`110`/`93` theo Hướng B | **`SIGNED (OPTION B — DONE)`** (`2026-12-17`) |
| **`[P4]` Staff Users Representative** | **Ngô Thị Trà My** | Xác nhận đồng bộ `CKPA-110` theo Hướng B (PR #107 `b9015c0`, `CKPA-110 Done`) | **`VERIFIED_VIA_CKPA110_PR107`** (`2026-12-17`) |
| **`[S4]` Independent QA Lead** | **Phạm Quý Hải** | Xác nhận số liệu `Raw System Output` khớp gói `sanitized output` (`CKPA-106`, `Done`) | `VERIFIED_VIA_CKPA106` (`2026-12-17`) |
