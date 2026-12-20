# PHIẾU KIỂM TOÁN ĐỘC LẬP ĐỢT 1 — SPRINT 7 (`P01–P06`) (`CKPA-124`)

> **Dự án:** Trợ lý Tri thức và Chính sách CRM (SongNhat CRM Knowledge and Policy Assistant — SCRM / CKPA)  
> **Mã công việc Jira:** `CKPA-124` (`[G3][S7][P01-06] Kiểm toán Độc lập Đếm 1 lần & Ngẫu nhiên hóa`) | **Parent Epic:** `CKPA-121`  
> **Cửa sổ kiểm toán:** Đợt 1 — Sprint 7 (`P01–P06`, `18/12/2026 – 20/12/2026`) | **Hạn chốt:** `23:30 20/12/2026 (UTC+7)`  
> **Phụ trách kiểm toán (Assignee):** `[S4]` Phạm Quý Hải *(Independent Quality Lead — `0` ca trực vận hành, chỉ đọc `read-only`)*  
> **Báo cáo trực tiếp (SoD):** `[P1]` Vắn Mỹ Vân *(Purchaser Sponsor / Product Owner)*  
> **Tiêu chí Cổng G3:** `G3-AC01`, `G3-AC02` *(Mandatory `M`, No Metric Dilution)*  
> **Tham chiếu:** Sổ kiểm toán [`ckpa-124-g3-independent-audit-ledger-and-randomization.md`](./ckpa-124-g3-independent-audit-ledger-and-randomization.md), Lịch phân bổ [`ckpa-124-randomization-schedule-p01-p20.csv`](./ckpa-124-randomization-schedule-p01-p20.csv), Waiver `CKPA-G3-WAIVER-2026-12-18`  
> **Trạng thái văn kiện (Fail-Closed & No-Mock):** **`DRAFT_PRE_EXECUTION — PENDING_LIVE_DATA (CKPA-133, CKPA-122, CKPA-123)`** *(Tuyệt đối không điền số liệu giả lập trước khi nhận xuất dữ liệu thật của Đợt 1)*

---

## 1. Nguồn Dữ Liệu Đầu Vào Đợt 1 (`P01–P06`) & Dấu Vết Toàn Vẹn (`SHA-256`)

| STT | Nguồn đầu vào bắt buộc | Ticket / Phụ trách | Tệp / Mốc tham chiếu | Mã băm `SHA-256` | Trạng thái tiếp nhận |
| :---: | :--- | :---: | :--- | :--- | :---: |
| 1 | Biên bản Waiver 20 phiên đã đủ 4 chữ ký & Lệnh mở P01 | `CKPA-133` (`[S1]`/`[P1]`) | `PENDING_CKPA133` | `PENDING` | `PENDING` |
| 2 | Nhật ký `PilotEffortLog` Đợt 1 (`export.csv`) | `CKPA-122` (`[P4]`) | `PENDING_CKPA122` | `PENDING` | `PENDING` |
| 3 | Telemetry linkage `distinct_task_id` & tập `AnswerPackage` Đợt 1 | `CKPA-123` (`[S3]`) | `PENDING_CKPA123` | `PENDING` | `PENDING` |
| 4 | Baseline Corpus 14/14 tệp (`Same Cleaned Corpus`) | `CKPA-117` / `CKPA-124` | `data/g1/*` (14/14 tệp) | `LOCKED_G3_ENTRY` | **VERIFIED_LOCKED** |
| 5 | Lịch phân bổ ngẫu nhiên hóa chuẩn (`P01–P20`, LF `16,884` B) | `CKPA-124` (`[S4]`) | `ckpa-124-randomization-schedule-p01-p20.csv` | `55826ab0134e16a0389809377de1e7d9095e8c42451ad95af09746c07f600542` | **VERIFIED_LOCKED** |

- **Lệnh kiểm toán tự động (read-only) khi nhận dữ liệu Đợt 1:**
  ```bash
  python scripts/audit_g3_effort_and_packages.py \
    --effort-csv <path/to/pilot_effort_logs_dot1.csv> \
    --packages-file <path/to/answer_packages_dot1.jsonl> \
    --audit-label CKPA-124-Batch1-P01-P06 \
    --seed CKPA-124-BATCH1-2026-12-20 \
    --out-json <path/to/ckpa-124-batch1-audit-result.json> \
    --out-md <path/to/ckpa-124-batch1-audit-summary.md>
  ```

---

## 2. Kết Quả Đối Soát Quy Tắc Đếm 1 Lần (`distinct_task_id`) & Cân Bằng Arm A / Arm B

| Hạng mục kiểm toán (`G3-AC01`, `G3-AC02`) | Ngưỡng bắt buộc | Kết quả thực tế Đợt 1 (`P01–P06`) | Đánh giá |
| :--- | :---: | :---: | :---: |
| Tổng số bản ghi `PilotEffortLog` Đợt 1 | `> 0` | `PENDING_LIVE_DATA` | `PENDING` |
| Số `distinct_task_id` duy nhất (gồm follow-up, regenerate, hold, fallback, unused) | `= tổng bản ghi` | `PENDING_LIVE_DATA` | `PENDING` |
| Số `distinct_task_id` trùng lặp | **`0`** | `PENDING_LIVE_DATA` | `PENDING` |
| Tỷ trọng `arm_a_manual` vs `arm_b_ckpa` | `45%–55%` (mục tiêu `50/50`) | `PENDING_LIVE_DATA` | `PENDING` |
| Vi phạm SoD (actor ngoài 5 Rep Users / thuộc S1–S5) | **`0`** | `PENDING_LIVE_DATA` | `PENDING` |
| Cảnh báo PII trong trường `note` (`SEC 02`) | **`0`** | `PENDING_LIVE_DATA` | `PENDING` |
| Toàn vẹn mốc Baseline Corpus 14/14 (`data/g1/*`) | `14/14 MATCH` | `PENDING_LIVE_DATA` | `PENDING` |

---

## 3. Kết Quả Lấy Mẫu Ngẫu Nhiên `AnswerPackage` (Read-Only) — `0` Lỗi Critical Control

- **Phương pháp lấy mẫu:** Seed công khai `CKPA-124-BATCH1-2026-12-20`, lấy tối thiểu `20%` tổng số `AnswerPackage` Đợt 1 (tối thiểu `10` gói hoặc `100%` nếu tổng `< 10`).

| Mã kiểm soát | Nội dung kiểm toán Critical Control | Số mẫu kiểm tra | Số vi phạm phát hiện | Ngưỡng đạt | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **`CC-01`** | Không áp dụng chính sách hết hiệu lực / superseded / draft | `PENDING` | `PENDING` | `0` | `PENDING` |
| **`CC-02`** | Không sai phạm vi 6 chiều (đối tượng, kênh, khu vực, ngày hiệu lực, giá trị, thẩm quyền) | `PENDING` | `PENDING` | `0` | `PENDING` |
| **`CC-03`** | Không bịa đặt trích dẫn (`0` fabricated citations) | `PENDING` | `PENDING` | `0` | `PENDING` |
| **`CC-04`** | `ANS 04`: 100% trường định lượng từ bảng cấu trúc đã duyệt (`0%` LLM tự tính) | `PENDING` | `PENDING` | `0` | `PENDING` |
| **`CC-05`** | Tuân thủ fail-closed (`HOLD`) khi thiếu căn cứ / vượt thẩm quyền / chạm trần | `PENDING` | `PENDING` | `0` | `PENDING` |
| **`CC-06`** | `0%` PII (`SEC 02`) & `OPTION_O1_ENABLED = False` | `PENDING` | `PENDING` | `0` | `PENDING` |

### 3.2. Hạng mục Kiểm tra Trọng tâm Rủi ro Phát sinh Đợt 1 (`19/12/2026`)

| Mã rủi ro / Ticket | Vấn đề ghi nhận trong Sprint 7 | Tác động kiểm toán `[S4]` ở Đợt 1 (`P01–P06`) | Trạng thái xác minh |
| :---: | :--- | :--- | :---: |
| **`CKPA-185`** *(In Progress)* | Xung đột khóa chính `PV-002`/`PV-000` gây mất Critical Fields `POL-002` & sai `policy_family` `DOC-005`/`DOC-008` trên live DB `ckpa_db` | Ưu tiên lấy mẫu & kiểm tra `100%` các `AnswerPackage` thuộc `POL-002` và `DOC-005`/`DOC-008` phát sinh trong Đợt 1 để xác nhận `0` lỗi `CC-01` (bản `scheduled`) và `0` lỗi `CC-04` (thiếu/sai Critical Fields); khóa bản vá vào phạm vi kiểm toán Diff `CKPA-153` | `PENDING_LIVE_DATA` |
| **`CKPA-125`** *(In Progress)* | `OPS07-01` (`LIVE_RETENTION_UNVERIFIED` — chưa có dump 35 ngày trên Live VM) & `SEC07-02` (`memory_fallback` thay Redis) | Ghi nhận giới hạn mở theo PR #120 (`034be97`), theo dõi đóng trước chốt Đợt 1 (`20/12`) & chuyển tiếp hậu kiểm sang `CKPA-135` | `TRACKING_OPEN` |
| **`CKPA-128`** *(In Progress)* | Lỗi UI không hiện ô nhập phản hồi cho phiếu Local Referral `REF-1EAB260F79` (`TASK-1CF1C295`) trên `/referrals` | Xác nhận `TASK-1CF1C295` vẫn giữ nguyên `distinct_task_id` duy nhất và được tính `is_lost_effort` minh bạch trong `pilot_effort_logs.csv` | `PENDING_LIVE_DATA` |

---

## 4. Kết Luận Kiểm Toán Đợt 1 & Xác Nhận Ký Duyệt (`SoD`)

- **Kết luận sơ bộ:** `PENDING_EXECUTION` *(Sẽ cập nhật thành `PASS_BATCH1` hoặc `HOLD_REMEDIATION_REQUIRED` sau khi chạy kiểm toán trên dữ liệu thật của Đợt 1 trước `23:30 20/12/2026`).*
- **Ký ban hành (`[S4]` Independent Quality Lead):** `PENDING_BATCH1_LIVE_AUDIT` — Phạm Quý Hải (`0` ca trực vận hành, báo cáo thẳng `[P1]`).
- **Tiếp nhận báo cáo (`[P1]` Purchaser Sponsor / PO):** `PENDING_RECEIPT` — Vắn Mỹ Vân.
