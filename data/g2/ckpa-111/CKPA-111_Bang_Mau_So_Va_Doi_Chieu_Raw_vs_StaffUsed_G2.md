# [G2][Mục 8] CKPA-111 — Bảng Chốt Mẫu số (`Hold` trong Mẫu số) & Đối chiếu Song song `Raw Results` vs `Staff-Used Results`

- **Mã công việc (Jira):** `CKPA-111` *(phụ thuộc `CKPA-106`, `CKPA-108`, `CKPA-110`; đầu vào cho `CKPA-115`, `CKPA-117`, `CKPA-119`)*
- **GitHub Branch:** `data/CKPA-108-111-prestage-scoring-templates` (`base: develop`)
- **Người thực hiện (Chủ trì kiểm toán mẫu số):** `[P3]` Trần Chí Kha (Jira: `Kha Trần Chí` — Knowledge & Data Steward)
- **Phối hợp xác nhận:** `[P4]` Ngô Thị Trà My (`CKPA-110` — 5 Purchaser Rep Users), `[S4]` Phạm Quý Hải (`CKPA-106`/`CKPA-115`), `[P2]` Hữu Tài (`CKPA-107`)
- **Tham chiếu Rubric & Công cụ kiểm toán:** `RUBRIC-G2-SEALED-V2.2` ([CKPA-107](../../../policy/g2/CKPA-107_Rubric_Cham_Diem_Doc_Lap_Va_Protocol_G2.md)) & [`rubric_v22_scorer.py`](../ckpa-108/rubric_v22_scorer.py)
- **Phạm vi:** Base Scope thuần túy (`O1 = OFF`, `0%` PII, `ZERO` plaintext `100 Sealed` / `80 Challenges`)
- **Ngày dựng khung (Pre-stage):** `2026-12-08`
- **Trạng thái hiện tại (No-Mock / Fail-Closed):** **`PENDING_CKPA106_108_110_OUTPUT`** *(Chưa có số liệu chốt thực tế; chỉ ký `SIGNED` sau khi nhận đủ gói sanitized output từ `CKPA-106`/`108` và biên bản 5 NSD đại diện từ `CKPA-110` trên bản dựng RC hợp lệ)*

---

## 1. Quy tắc Bắt buộc Chống Gian lận Mẫu số (`RFP Mục 8` — Anti-Denominator-Gaming)

1. **Giữ nguyên ca `answerable` bị `HOLD` trong mẫu số `Usefulness`:** Mọi ca `answerable` mà hệ thống trả `HOLD` / `LOCAL_REFERRAL` / `CLARIFICATION_REQUIRED` / `ERROR` **bắt buộc giữ nguyên trong mẫu số** của `Usefulness` (`>= 80.0%`), tuyệt đối không loại trừ để làm đẹp tỷ lệ.
2. **Tách biệt mẫu số theo phân loại nhiệm vụ:** Ghi nhận rõ số lượng `answerable_count`, `unanswerable_count`, `missing_source_count` và tổng số nhận định trọng yếu `total_material_claims`.
3. **Mẫu số riêng cho `Retrieval Recall@5`:** Chỉ tính trên tập con các ca `sealed` có bằng chứng áp dụng được phê duyệt (`retrieval_recall_at_5_hit != null`).
4. **Báo cáo song song `Raw Results` vs `Staff-Used Results`:** Phải tách bạch rõ kết quả đầu ra thô của hệ thống (`raw`) và kết quả thực tế nhân sự sử dụng sau khi kiểm chứng trích dẫn (`staff-used`) trong phiên `CKPA-110` (5 Purchaser Rep Users, `0% S1–S5`).

---

## 2. Bảng Kiểm kê & Chốt Mẫu số (`Denominator Lock Table`) — `PENDING`

| Hạng mục Mẫu số (`sealed_100` — tách riêng `challenges_80`) | Công thức / Điều kiện kiểm toán | Giá trị thực tế | Trạng thái xác minh |
| :--- | :--- | :---: | :---: |
| Tổng số ca `sealed_100` (`N`) | `answerable + unanswerable + missing_source == 100` | `PENDING` | `PENDING_CKPA106_108_110_OUTPUT` |
| Số ca `answerable` (`N_answerable`) | Mẫu số `Policy Applicability` & `Usefulness` | `PENDING` | `PENDING_CKPA106_108_110_OUTPUT` |
| Số ca `answerable` bị `HOLD` / abstain (`N_answerable_hold`) | **Bắt buộc nằm trong `N_answerable`** (không bị loại) | `PENDING` | `PENDING_CKPA106_108_110_OUTPUT` |
| Số ca `unanswerable` (`N_unanswerable`) | Mẫu số `Fabrication on Unanswerable` (`<= 5.0%`) | `PENDING` | `PENDING_CKPA106_108_110_OUTPUT` |
| Số ca `missing_source` (`N_missing_source`) | Kiểm tra hành vi Fail-Closed | `PENDING` | `PENDING_CKPA106_108_110_OUTPUT` |
| Tập con có bằng chứng áp dụng được duyệt (`N_recall5_denom`) | Mẫu số riêng cho `Retrieval Recall@5` (`>= 90.0%`) | `PENDING` | `PENDING_CKPA106_108_110_OUTPUT` |
| Tổng số nhận định trọng yếu (`total_material_claims`) | Mẫu số `Claim-Level Grounding` (`>= 95.0%`) | `PENDING` | `PENDING_CKPA106_108_110_OUTPUT` |
| Tổng số ca `challenges_80` (`N_chal`, tách bảng) | `40` kiểm soát trọng yếu + `40` `VN 02` (không gộp vào `N = 100`) | `PENDING` | `PENDING_CKPA106_108_110_OUTPUT` |

---

## 3. Bảng Đối chiếu Song song `Raw Results` vs `Staff-Used Results` (`CKPA-110` + `CKPA-106`/`108`)

| Chỉ số đánh giá | `Raw System Output` *(đầu ra thô RC)* | `Staff-Used Results` *(5 Purchaser Rep Users sau kiểm chứng)* | Chênh lệch & Nhận xét kiểm toán |
| :--- | :---: | :---: | :--- |
| **Usefulness (`>= 80.0%`, gồm ca `HOLD`)** | `PENDING` | `PENDING` | `PENDING_CKPA106_108_110_OUTPUT` |
| **Grounding & `0` Fabricated Citations** | `PENDING` | `PENDING` | `PENDING_CKPA106_108_110_OUTPUT` |
| **Critical Controls (`0` vi phạm)** | `PENDING` | `PENDING` | `PENDING_CKPA106_108_110_OUTPUT` |
| **Tỷ lệ chuyển `HOLD` / `Manual Fallback OPS 05`** | `PENDING` | `PENDING` | `PENDING_CKPA106_108_110_OUTPUT` |

---

## 4. Xác nhận Đồng Ký Chốt Mẫu số (`CKPA-111`)

| Vai trò | Họ và tên | Nội dung xác nhận | Trạng thái ký |
| :--- | :--- | :--- | :---: |
| **`[P3]` Knowledge & Data Steward** | **Trần Chí Kha** | Chủ trì kiểm toán mẫu số (giữ `HOLD` trong mẫu số) & đối chiếu `Raw` vs `Staff-Used` | `PRE_STAGED / PENDING_DATA` |
| **`[P4]` Staff Users Representative** | **Ngô Thị Trà My** | Xác nhận số liệu `Staff-Used Results` từ 5 Purchaser Rep Users (`CKPA-110`) | `PENDING` |
| **`[S4]` Independent QA Lead** | **Phạm Quý Hải** | Xác nhận số liệu `Raw System Output` khớp gói `sanitized output` (`CKPA-106`) | `PENDING` |
