# CHỨNG NHẬN CHẤT LƯỢNG ĐỘC LẬP CỔNG G3 (`DEL 03`) — HIỆU QUẢ `>= 20%` EFFORT & `0` LỖI CRITICAL CONTROL (20 PHIÊN `P01–P20`) (`CKPA-149`)

> **Dự án:** Trợ lý Tri thức và Chính sách CRM (SongNhat CRM Knowledge and Policy Assistant — SCRM / CKPA)  
> **Mã công việc Jira:** `CKPA-149` (`[G3][S9][DEL03] Chứng nhận Độc lập >=20% Effort & 0 Critical (20 Phiên)`, đã gộp `CKPA-145`) | **Parent Epic:** `CKPA-121` | **Mở khóa:** `CKPA-150` (`DEL 03 & Value Case 3 năm Annex E`)  
> **Cửa sổ Pilot kiểm định:** Toàn chu kỳ **10 Ngày / 20 Phiên (`P01–P20`: `18/12/2026 – 27/12/2026`)** | **Hạn chốt chứng nhận:** `12:00 28/12/2026 (UTC+7)`  
> **Người ký chứng nhận độc lập (Assignee):** `[S4]` Phạm Quý Hải *(Independent Quality Lead — **`0` ca trực vận hành**, không sửa code, chỉ kiểm toán `read-only`, báo cáo thẳng `[P1]`)*  
> **Cấp nhận báo cáo trực tiếp (SoD):** `[P1]` Vắn Mỹ Vân *(Purchaser Sponsor / Product Owner)*  
> **Tiêu chí Cổng G3:** `G3-AC01`, `G3-AC02`, `G3-AC03` *(Mandatory `M`, No Metric Dilution)*  
> **Căn cứ pháp lý & kỹ thuật:** RFP Mục 2, Mục 8 (*Effort gate & Critical gates*), Mục 9–10 (*Release gates*), Waiver v2.2 `CKPA-G3-WAIVER-2026-12-18` (`PR #119 @ afb9ab1`, `SIGNED_BY_S4 #10712`), Build đóng băng Pilot `origin/develop @ 542f09b` (`OPTION_O1_ENABLED = False`, `Base Scope M`)  
> **Trạng thái văn kiện (Fail-Closed & No-Mock):** **`DRAFT_PRE_EXECUTION — PENDING_20_SESSION_LIVE_DATA (CKPA-142, 143, 144, 146, 147)`**

---

## 1. Tuyên Bố Độc Lập Kiểm Toán (`SoD`) & Ghi Nhận Giới Hạn Ngoại Lệ Học Thuật (Bắt Buộc Theo Waiver v2.2)

1. **Tuyên bố SoD (`RFP Mục 11`):** Trong suốt toàn bộ 20 phiên Pilot G3 (`P01–P20`), `[S4]` Phạm Quý Hải duy trì **`0` ca trực vận hành**, không tham gia 5 Purchaser Representative Users (`0% S1–S5`), không chỉnh sửa mã nguồn hệ thống và thực hiện đối chiếu độc lập trên gói log bất biến nhận trực tiếp từ `[S5]`.
2. **Ghi nhận minh bạch giới hạn ngoại lệ lịch trình học thuật (`CKPA-G3-WAIVER-2026-12-18` v2.2):**
   - Chứng nhận này đánh giá dữ liệu vận hành thực tế trên cửa sổ ngoại lệ học thuật **10 ngày lịch / 20 phiên (`18/12/2026 – 27/12/2026`, `2` ca/ngày)** thay vì `20` ngày làm việc liên tục như lịch chuẩn RFP Mục 9–10, đã được các bên chấp thuận bằng văn bản tại `CKPA-133` với điều kiện bù đắp mật độ mẫu và **không làm yếu bất kỳ chỉ tiêu chất lượng nào (`No Metric Dilution`)**.
   - **Tách Quyết định Kép G3 (RFP Mục 9):** Kết quả chứng nhận này phục vụ **Quyết định 1 — Nghiệm thu Bàn giao Pilot Cổng G3 (`25%`)**; tách bạch hoàn toàn với **Quyết định 2 — Quyết định Đầu tư Mở rộng Thương mại (`<= 24` tháng hoàn vốn theo `Annex E` tại `CKPA-150`/`CKPA-151`)**, trong đó `[S4]` khuyến nghị tiếp tục giám sát đủ `20` ngày làm việc thực tế trước mọi quyết định mở rộng sản xuất.

---

## 2. Đối Chiếu Chéo 3 Nguồn Dữ Liệu 20 Phiên (`[P4]` ↔ `[S5]` ↔ `[S3]`) & Dấu Vết `SHA-256`

| STT | Nguồn dữ liệu 20 phiên (`P01–P20`) | Ticket / Phụ trách | Tệp đầu vào chính thức | Mã băm `SHA-256` | Trạng thái đối soát |
| :---: | :--- | :---: | :--- | :--- | :---: |
| 1 | `effort-logs/export.csv` (20 phiên) | `CKPA-144` (`[P4]`) | `PENDING_CKPA144` | `PENDING` | `PENDING` |
| 2 | Gói log bất biến 20 phiên & SLA `>= 99.5%` / Backup `35d` | `CKPA-147` (`[S5]`) | `PENDING_CKPA147` | `PENDING` | `PENDING` |
| 3 | Telemetry Hold, Failure, `ANS 04` & Token 20 phiên | `CKPA-146` (`[S3]`) | `PENDING_CKPA146` | `PENDING` | `PENDING` |
| 4 | Đối soát CSV Đợt 2 & Change Impact / Purge `<= 5p` | `CKPA-143` (`[S2]`) | `PENDING_CKPA143` | `PENDING` | `PENDING` |
| 5 | Chốt 5 Nhãn `KNW 07`, Chủ đề lặp ẩn danh & Giờ `[P3]` (`P12`) | `CKPA-137` (`[P3]`) | `PENDING_CKPA137` | `PENDING` | `PENDING` |
| 6 | Kiểm toán RBAC 20 Users, Audit Log & `SEC 08` | `CKPA-142` (`[P5]`) | `PENDING_CKPA142` | `PENDING` | `PENDING` |

- **Lệnh chạy kiểm toán chính thức (`--stage final-del03`) sáng `28/12/2026`:**
  ```bash
  python scripts/audit_g3_effort_and_packages.py \
    --stage final-del03 \
    --effort-csv <path/to/effort-logs-export-20sessions.csv> \
    --s5-immutable-csv <path/to/s5-immutable-effort-20sessions.csv> \
    --packages-file <path/to/answer-packages-20sessions.jsonl> \
    --audit-label CKPA-149-DEL03-G3-20Sessions \
    --bootstrap-iterations 2000 \
    --seed CKPA-149-G3-FINAL-2026-12-28 \
    --out-json <path/to/ckpa-149-del03-stats.json> \
    --out-md <path/to/ckpa-149-del03-summary.md>
  ```

---

## 3. Kết Quả Thống Kê Chính Thức Effort Gate (`G3-AC02` — `>= 20%` Giảm Nỗ Lực Trung Bình)

### 3.1. Toàn vẹn mẫu số & Quy tắc đếm 1 lần (`distinct_task_id`)

| Chỉ tiêu toàn vẹn | Yêu cầu bắt buộc | Kết quả thực tế (`P01–P20`) | Đánh giá |
| :--- | :---: | :---: | :---: |
| Khớp đối chiếu `[P4]` CSV ↔ `[S5]` log bất biến | `100% MATCH` (`0` sai khác) | `PENDING_LIVE_DATA` | `PENDING` |
| Số `distinct_task_id` trùng lặp (gồm hold/fallback/unused) | **`0`** | `PENDING_LIVE_DATA` | `PENDING` |
| Liên kết chéo `PilotEffortLog` ↔ `AnswerPackage` (`task_id`) | **`0` lỗi liên kết** | `PENDING_LIVE_DATA` | `PENDING` |
| Vi phạm SoD (actor ngoài 5 Rep Users / thuộc S1–S5) | **`0`** | `PENDING_LIVE_DATA` | `PENDING` |
| Độ phủ Rep Users & Ngày vận hành (`Coverage`) | `5/5` NSD, đủ `10` ngày / `20` phiên | `PENDING_LIVE_DATA` | `PENDING` |
| Cân bằng `arm_a_manual` vs `arm_b_ckpa` | `45%–55%` (mục tiêu `50/50`) | `PENDING_LIVE_DATA` | `PENDING` |

### 3.2. Bảng Thống Kê Chính Thức: Mean, Median, Coverage & Uncertainty (`95% Bootstrap CI`)

| Nhánh đối chứng | Số mẫu `n` | Mean (phút) | SD (phút) | Median (phút) | IQR `Q1–Q3` (phút) | `is_lost_effort` (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Arm A (`arm_a_manual` — Live Pilot)** | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |
| **Arm B (`arm_b_ckpa` — Live Pilot)** | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |
| **Tham chiếu G0 Cleaned Searchable Baseline (`CKPA-7`)** | `Baseline G0` | `15.53` | — | `14.30` | — | — |

- **Tỷ lệ giảm nỗ lực trung bình (Arm B vs Arm A live):** **`PENDING_LIVE_DATA %`** *(Ngưỡng bắt buộc `G3-AC02`: **`>= 20.00%`**)*
- **Khoảng bất định (`Uncertainty` — 95% Bootstrap CI, `B = 2,000` vòng, `seed = CKPA-149-G3-FINAL-2026-12-28`):** **`[PENDING %, PENDING %]`**
- **Tỷ lệ giảm nỗ lực trung vị (Arm B vs Arm A live):** **`PENDING_LIVE_DATA %`** *(95% Bootstrap CI: `[PENDING %, PENDING %]`)*
- **Đối chiếu song song với G0 Cleaned Searchable Baseline (`15.53` phút / Median `14.30` phút):** Mean giảm `PENDING %`, Median giảm `PENDING %`.
- **Xác nhận chất lượng `>= baseline` (Usefulness, Grounding, `ANS 04`, Hold/Fallback minh bạch):** `PENDING_LIVE_DATA`.

---

## 4. Kết Quả Kiểm Toán Critical Gates Toàn Chu Kỳ 20 Phiên (`G3-AC01`, `G3-AC03` — `0` Critical Control)

| Mã kiểm soát | Nội dung kiểm soát trọng yếu (Zero Tolerance) | Phạm vi kiểm toán (`P01–P20`) | Số vi phạm | Ngưỡng đạt | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **`CC-01`** | `0` hướng dẫn từ chính sách `withdrawn` / `scheduled` / hết hiệu lực | `PENDING` | `PENDING` | **`0`** | `PENDING` |
| **`CC-02`** | `0` phán quyết sai thẩm quyền phê duyệt / sai phạm vi 6 chiều | `PENDING` | `PENDING` | **`0`** | `PENDING` |
| **`CC-03`** | `0` trích dẫn bịa đặt (`0` fabricated citations) | `PENDING` | `PENDING` | **`0`** | `PENDING` |
| **`CC-04`** | `0` trường định lượng bịa đặt (`ANS 04` 100% deterministic) | `PENDING` | `PENDING` | **`0`** | `PENDING` |
| **`CC-05`** | `0` vi phạm fail-closed (`HOLD`) & trần sử dụng (`OPS 08` 1k/2k) | `PENDING` | `PENDING` | **`0`** | `PENDING` |
| **`CC-06`** | `0` tiết lộ trái phép / `0%` PII (`SEC 02`) & `OPTION_O1_ENABLED = False` | `PENDING` | `PENDING` | **`0`** | `PENDING` |

---

## 5. Kết Luận Chứng Nhận Độc Lập Cổng G3 (`CKPA-149`) & Chữ Ký Điện Tử

- **Kết luận thẩm định độc lập `[S4]`:** `PENDING_20_SESSION_EXECUTION` *(Sẽ chốt `CERTIFIED_G3_PASS_UNDER_WAIVER_V2_2` hoặc `NOT_CERTIFIED_HOLD` sau khi chạy đầy đủ đối chiếu 20 phiên trước `12:00 28/12/2026`).*
- **Ký ban hành (`[S4]` Independent Quality Lead):** `PENDING_FINAL_SIGNATURE` — Phạm Quý Hải (`0` ca trực vận hành, báo cáo trực tiếp `[P1]`).
- **Tiếp nhận hồ sơ (`[P1]` Purchaser Sponsor / PO):** `PENDING_RECEIPT` — Vắn Mỹ Vân.
- **Tích hợp vào `DEL 03` & `Annex E` (`CKPA-150`):** `PENDING_HANDOFF` — `[S1]` Hoàng Tiến / `[P1]` Vắn Mỹ Vân.
