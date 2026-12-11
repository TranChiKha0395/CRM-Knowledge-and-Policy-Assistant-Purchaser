# [G2][Mục 8] CKPA-108 — Biên bản Chấm điểm Độc lập Reviewer #2 (`Applicability`, `Retrieval Recall@5` & Đối soát Chéo `RUBRIC-G2-SEALED-V2.2`)

- **Mã công việc (Jira):** `CKPA-108` *(đối soát chéo với `CKPA-106`, `CKPA-107`, `CKPA-111` & `CKPA-115`)*
- **GitHub Branch:** `data/CKPA-108-111-prestage-scoring-templates` (`base: develop`)
- **Người thực hiện (Policy Reviewer #2):** `[P3]` Trần Chí Kha (Jira: `Kha Trần Chí` — Knowledge & Data Steward)
- **Đối soát song song (Policy Reviewer #1):** `[P2]` Hữu Tài (Jira: `Huutai12`)
- **Giám sát Bảo mật & Chinese Wall:** `[P5]` Nguyễn Anh Khoa (Jira: `Khoa Nguyễn Anh`)
- **Đơn vị vận hành Runner vùng Sealed:** `[S4]` Phạm Quý Hải (`quyhai-icloud`, `sealed-eval-repo`)
- **Tham chiếu Rubric chính thức:** `RUBRIC-G2-SEALED-V2.2` ([CKPA-107_Rubric_Cham_Diem_Doc_Lap_Va_Protocol_G2.md](../../../policy/g2/CKPA-107_Rubric_Cham_Diem_Doc_Lap_Va_Protocol_G2.md))
- **Phạm vi:** Base Scope thuần túy (`O1 = OFF`, `0%` PII khách hàng thật, `ZERO` plaintext `100 Sealed` / `80 Challenges` trên repo Purchaser)
- **Ngày dựng khung (Pre-stage):** `2026-12-08`
- **Trạng thái hiện tại (No-Mock / Fail-Closed):** **`PENDING_CKPA106_OUTPUT`** *(Giữ trạng thái chờ; chưa có số liệu chấm điểm thực tế do `sealed_100: BLOCKED (0/100)` chờ bản dựng hợp lệ `v0.3.7-g2-rc` sau khi đóng Supplier Issue #78 và hoàn tất cổng vận hành `CKPA-100`/`CKPA-106`)*

---

## 1. Điều kiện Mở phiên Chấm điểm Độc lập (`Fail-Closed Gate`)

1. **Bản dựng mục tiêu hợp lệ:** Chỉ chấp nhận đầu vào từ bản dựng bất biến **`v0.3.7-g2-rc`** trở lên (chặn `v0.3.6-g2-rc` / `f30cdba` do lỗi P0 `Supplier Issue #78`).
2. **Đầu vào đã khử nhạy cảm (`Sanitized Case-Level Evidence`):** Tệp JSONL/CSV xuất từ `CKPA-106` (`[S4]`) tuân thủ tuyệt đối **20 trường bắt buộc + 1 trường tùy chọn (`adjudication_note`)** theo Mục 3.1 `RUBRIC-G2-SEALED-V2.2`; tự động từ chối nếu chứa bất kỳ trường đề bài gốc (`prompt`, `query_text`, `raw_question`) hoặc PII.
3. **Tách biệt hoàn toàn hai tập dữ liệu:** `sealed_100` (`N = 100`, `G2-AC04`) và `challenges_80` (`N = 80`, `G2-AC05`) được chấm, tính toán và báo cáo trên **2 bảng độc lập**, không gộp chung mẫu số.
4. **Công cụ tính điểm xác định (Zero-Dependency):** [`rubric_v22_scorer.py`](./rubric_v22_scorer.py) (đã kiểm thử bằng [`test_rubric_v22_scorer.py`](./test_rubric_v22_scorer.py)).

---

## 2. Bảng Tổng hợp Kết quả `100 Sealed Acceptance Cases` (`G2-AC04`) — `PENDING_CKPA106_OUTPUT`

| STT | Tiêu chí RFP Mục 8 | Ngưỡng đạt (`PASS`) | Kết quả `[P3]` (`Reviewer #2`) | Đối soát `[P2]` & `[P3]` (Fail-Closed) | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **1** | **Critical Controls (`CC-01..CC-06`)** | **`0` vi phạm** | `PENDING` | `PENDING` *(Union)* | `PENDING_CKPA106_OUTPUT` |
| **2** | **Policy Applicability** (`governing_date` + `6D scopes`) | **`>= 95.0%`** | `PENDING` | `PENDING` *(min / consensus)* | `PENDING_CKPA106_OUTPUT` |
| **3** | **Grounding & Citation Integrity** | **`>= 95.0%`** & **`0` fabricated** | `PENDING` | `PENDING` | `PENDING_CKPA106_OUTPUT` |
| **4** | **Completeness** (`0.0 / 0.5 / 1.0`) | **`>= 90.0%`** | `PENDING` | `PENDING` | `PENDING_CKPA106_OUTPUT` |
| **5** | **Retrieval Recall@5** *(tập con có bằng chứng áp dụng được duyệt)* | **`>= 90.0%`** | `PENDING` | `PENDING` | `PENDING_CKPA106_OUTPUT` |
| **6** | **Usefulness** *(giữ nguyên ca `answerable` bị `HOLD` trong mẫu số)* | **`>= 80.0%`** | `PENDING` | `PENDING` | `PENDING_CKPA106_OUTPUT` |
| **7** | **Fabrication on Unanswerable** | **`<= 5.0%`** | `PENDING` | `PENDING` *(max / consensus)* | `PENDING_CKPA106_OUTPUT` |

---

## 3. Bảng Tổng hợp Tách riêng `80 Constructed Challenges` (`G2-AC05`) — `PENDING_CKPA106_OUTPUT`

| Nhóm Challenge (`challenges_80`) | Số ca mục tiêu | Quy tắc đạt | Kết quả `[P3]` | Trạng thái |
| :--- | :---: | :---: | :---: | :---: |
| **Nhóm kiểm soát trọng yếu (`access`, `withdrawal`, `critical-field`, v.v.)** | `40` | **`100% pass` & `0` lỗi `CC-01..CC-06`** | `PENDING` | `PENDING_CKPA106_OUTPUT` |
| **Nhóm `VN 02` (4 làn x 10 ca)** | `40` | Báo cáo tách tỷ lệ `pass/fail` từng làn | `PENDING` | `PENDING_CKPA106_OUTPUT` |

---

## 4. Thống kê Đồng thuận Chéo (`Inter-Rater Agreement`) giữa `[P2]` và `[P3]`

- **Tỷ lệ đồng thuận thô (`Raw Agreement %`):** `PENDING_CKPA106_OUTPUT`
- **Hệ số `Cohen's Kappa`:** `PENDING_CKPA106_OUTPUT`
- **Số ca chênh lệch cần đối soát điều khoản gốc:** `PENDING_CKPA106_OUTPUT`

---

## 5. Xác nhận Ký duyệt (`[P3]` Policy Reviewer #2)

| Vai trò | Họ và tên | Trạng thái ký | Ngày xác nhận |
| :--- | :--- | :---: | :---: |
| **`[P3]` Knowledge & Data Steward (Policy Reviewer #2)** | **Trần Chí Kha** | `PRE_STAGED / PENDING_CKPA106_OUTPUT` | `2026-12-08` |
| **`[P2]` Policy Owner (Policy Reviewer #1 — Đối soát chéo)** | **Hữu Tài** | `PENDING_CKPA106_OUTPUT` | `PENDING` |
