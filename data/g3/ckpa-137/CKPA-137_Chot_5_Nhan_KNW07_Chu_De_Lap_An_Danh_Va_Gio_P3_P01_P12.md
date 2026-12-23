# [G3][S8][P12] CKPA-137 — Chốt 5 Nhãn `KNW 07`, Chủ đề Lặp Ẩn danh (`unanswered-topics`) & Giờ công Duy trì `[P3]` (`P01–P12`, `Annex E`)

- **Mã công việc (Jira):** `CKPA-137` (`Sprint 8` | Phiên **`P12`** — `12:00–24:00 23/12/2026`, hạn chốt `23:30 23/12/2026 UTC+7`)
- **Parent Epic & Gate:** `CKPA-121` | `G3-AC04`, `G3-AC06` (**Mandatory `M`**) | Tham chiếu **KNW 06–07**, **DAT 02 / DAT 08**, **SEC 02**, **VN 06**, **Mục 11–12 & Annex E**
- **Người thực hiện / Chủ trì (Assignee):** `[P3]` Trần Chí Kha (*Knowledge & Data Steward*, Nhóm `N3`)
- **Đồng phối hợp trực tiếp:** `[S2]` Trần Quốc Hưng (`CKPA-143`, Nhóm `N3`), `[S1]` Hoàng Tiến (`Annex E` / `CKPA-133`), `[P2]` Hữu Tài (*Policy Owner duyệt tay `KNW 06`*), `[S4]` Phạm Quý Hải (*QA Độc lập*)
- **Môi trường kiểm chứng live:** `https://ckpa.id.vn` (`APP_ENV=isolated-test`, `ENABLE_O1_CONTEXT_IMPORT=false`, `UTC+7`), phiên kiểm toán hoàn tất lúc `2026-12-23T10:37:20+07:00`, đăng xuất sạch `HTTP 200` (giữ trần `<= 5` CCU).
- **Kế thừa & Tuân thủ:** Kế thừa trực tiếp hồ sơ Đợt 1 [CKPA-129](../ckpa-129/CKPA-129_Doi_Soat_CSV_Dot1_Va_Khoi_Tao_5_Nhan_KNW07.md) (`Done`, PR `#117`) và lệnh điều phối `RETRO-P11-03` tại [CKPA-136](../../../governance/g3/P1_CKPA136_Bien_Ban_Mid_Pilot_Review_Va_Retro_P01_P10.md) (PR `#122`). Tuân thủ tuyệt đối `O1 = OFF`, `0%` PII khách hàng thật, `0%` Raw Sealed Data, Code Freeze và SoD.
- **Trạng thái bàn giao (No-Mock / Fail-Closed):** **`VERIFIED_LIVE_PASS_P12`** (`2026-12-23 UTC+7`)

---

## 1. Chốt Bảng Phân loại Đủ `5/5` Nhãn `KNW 07` trên Hệ thống Live (`P01–P12`)

Thực hiện lệnh điều phối `RETRO-P11-03` (tại mốc `P10` chiều `22/12`, `feedback_candidates = 0`), `[P3]` đã thực thi kịch bản phản hồi có kiểm soát (`0%` PII, không dữ liệu khách hàng thật) bao phủ đủ **`5/5` nhãn `KNW 07`** qua `POST /api/v1/feedback` và kiểm toán độc lập bằng `knw07_steward_audit.py --live` (`verdict = PASS`, chi tiết lưu tại [`ckpa-137-knw07-live-audit-2026-12-23.json`](./ckpa-137-knw07-live-audit-2026-12-23.json) và [`ckpa-137-knw07-5-labels-live-p01-p12.csv`](./ckpa-137-knw07-5-labels-live-p01-p12.csv)):

| Mã nhãn | Nhãn RFP / Jira (`KNW 07`) | Enum Backend (`FeedbackReason`) | Hiển thị tiếng Việt | `auto_applied` | Số ca live `P01–P12` | Mã bản ghi thực đo (`FBK-*`) | Trạng thái duyệt tay `KNW 06` |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :---: |
| `KNW07-01` | **`missing source`** | `missing_source` | Thiếu nguồn chính sách | `false` | `2` | `FBK-B6C9520F76`, `FBK-6C34277208` | `feedback_candidate` (`0%` auto-train) |
| `KNW07-02` | **`obsolete rule`** | `outdated_rule` | Quy định đã lỗi thời | `false` | `1` | `FBK-72F2744229` | `feedback_candidate` (`0%` auto-train) |
| `KNW07-03` | **`wrong scope`** | `wrong_scope` | Áp dụng sai phạm vi | `false` | `1` | `FBK-7B7FFC16E4` | `feedback_candidate` (`0%` auto-train) |
| `KNW07-04` | **`omitted exception`** | `missing_exception` | Thiếu trường hợp ngoại lệ | `false` | `1` | `FBK-CA17948ABF` | `feedback_candidate` (`0%` auto-train) |
| `KNW07-05` | **`rejection`** | `rejected` | Nội dung chưa chính xác | `false` | `1` | `FBK-723C1B41F4` | `feedback_candidate` (`0%` auto-train) |
| **Tổng** | **`5 / 5` nhãn đầy đủ** | **`all_5_reasons_present = true`** | **Đủ 5 nhóm chuẩn** | **`false` (`6/6`)** | **`6`** | **`0` vi phạm `auto_applied` / PII** | **Chờ `[P2]` duyệt tay ở `CKPA-138`** |

---

## 2. Báo cáo Chủ đề Lặp Ẩn danh (`GET /api/v1/feedback/unanswered-topics` — `0%` Rò rỉ Ngữ cảnh)

Kết quả xuất trực tiếp từ `GET /api/v1/feedback/unanswered-topics` và `GET /api/v1/feedback/curation-export` lúc `2026-12-23T10:37:20+07:00` (bảng máy đọc tại [`ckpa-137-unanswered-topics-anonymous-p01-p12.csv`](./ckpa-137-unanswered-topics-anonymous-p01-p12.csv)):

| Chủ đề lặp chuẩn hóa (`topic`) | Tần suất (`count`) | Ngưỡng ẩn danh (`k`) | Chứa tên KH / `reporter_id` / `task_id` | Tỷ lệ lộ ngữ cảnh (`SEC 02`) | Xử lý `KNW 06` |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `chính sách bảo hành mở rộng thiết bị công nghiệp sau 24 tháng` | **`5`** | `>= 5` | **Không (`0` trường định danh)** | **`0%`** | Đề xuất `[P2]` xem xét bổ sung nguồn chính sách bảo hành mở rộng qua luồng duyệt tay |

- **Kiểm chứng cơ chế chặn ngưỡng `k-anonymity >= 5`:** Bản ghi `FBK-6C34277208` có chủ đề đơn lẻ (`count = 1 < 5`) đã bị endpoint `GET /api/v1/feedback/unanswered-topics` **tự động ẩn (`suppressed`)**, chứng minh hệ thống chỉ công bố chủ đề lặp khi đạt `count >= 5` và không làm lộ truy vấn đơn lẻ hay danh tính người hỏi.
- **Kiểm chứng `0%` rò rỉ PII / ngữ cảnh khách hàng (`SEC 02`):** Kết quả quét tự động `knw07_steward_audit.py` xác nhận `pii_violations = []`, `k_anonymity_violations = []`, `auto_applied_violations = []`.

---

## 3. Đối soát Chéo `[S2]` (`CKPA-143`) & Hiện trạng Kho Tri thức Live (`DAT 02` / `DAT 08`)

- **Đối soát `CKPA-143` của `[S2]` Trần Quốc Hưng:**
  - Mục (a) `P07` Batch CSV ngày 4 (`Song-Nhat/CKPA-Deliverables` PR `#6`, `DEL03_Evidence/G3_Pilot/CKPA-143_P07/`): đã được `[S1]` duyệt merge (`#10810`), khớp `5/5` tệp dữ liệu đính kèm trên `CKPA-137` (`passages.csv`, `critical_fields.csv`, `policy_versions.jsonl`, `manifest.json`, `SHA256SUMS.txt`).
  - Mục (b) `P12` Change Impact, Purge `<= 5` phút & Batch CSV Đợt 2 (`#10814` lúc `09:42 23/12`): Change Impact `IMP-70641A5C10054F92`, Purge Redis `0.044452s <= 300s` (Celery worker `0.019216s`), Batch CSV Đợt 2 `Expected (3) = Accepted (2) + Quarantined (1)` (`CKPA143-P12-PAS-QUAR`, `0` mismatch), DB khôi phục sạch về baseline `11` documents / `93` passages / `40` critical_fields.
- **Xác minh trực tiếp trên Live Server `https://ckpa.id.vn` (`2026-12-23T10:37:20+07:00`):**
  - `GET /api/v1/knowledge/snapshot-age`: `last_successful_import_at = 2026-12-22T11:40:26+07:00`, `snapshot_age_hours = 22.95h <= 25h` (`is_stale = false`).
  - `GET /api/v1/ingestion/quarantine`: nguyên vẹn **`3/3`** bản ghi cách ly chuẩn `DAT 08` (`PAS-040`, `PAS-066`, `PAS-082`, batch `f6dd63700d6d46a792121a82abeb2790`, `resolved = false`).
  - Đối soát `Same Cleaned Corpus` 2 kho Purchaser ↔ Supplier: **`14/14` SHA-256 MATCH (`PASS`)**.

---

## 4. Nhật ký Giờ công Duy trì Thực tế Lũy kế `[P3]` (`P01–P12`, `18/12 – 23/12/2026`) cho `Annex E`

Bảng dữ liệu máy đọc bàn giao `[S1]` lưu tại [`ckpa-137-p3-steward-maintenance-hours-p01-p12-annex-e.csv`](./ckpa-137-p3-steward-maintenance-hours-p01-p12-annex-e.csv) (đơn giá tham chiếu **RFP Annex E = `150.000 VND/giờ`**):

| Mã log | Ngày (`UTC+7`) | Phiên | Jira | Hạng mục duy trì / curation thực tế `[P3]` | Giờ thực tế (h) | Quy đổi chi phí (VND) |
| :--- | :---: | :---: | :---: | :--- | :---: | :---: |
| `P3-G3-LOG-001..004` | `2026-12-18` | `P01–P02` | `CKPA-129` | Khóa sổ G1 Full CSV, đối soát Batch Đợt 1 (`136=133+3`), kiểm kê `3/3` Quarantine, khởi tạo 5 nhãn `KNW 07` & chốt PR `#117` | `2.50` | `375.000` |
| `P3-G3-LOG-005` | `2026-12-20` | `P03–P06` | `CKPA-122` | Giám sát độ tươi dữ liệu Đợt 1, đối soát `14/14` SHA-256 2 repo & review PR `#116/#118/#119/#120` | `1.50` | `225.000` |
| `P3-G3-LOG-006` | `2026-12-22` | `P07–P10` | `CKPA-136` | Đối soát P07 Batch CSV ngày 4 (`CKPA-143` PR `#6`), rà soát kiểm toán giữa kỳ `CKPA-135` & duyệt merge `CKPA-136` (PR `#122`) | `1.50` | `225.000` |
| `P3-G3-LOG-007` | `2026-12-23` | `P11–P12` | `CKPA-137` | Chạy kiểm chứng live đủ 5 nhãn `KNW 07` (`6` candidates), xuất `unanswered-topics` (`k>=5`, `0%` PII), đối soát `CKPA-143` Đợt 2 & chốt hồ sơ `CKPA-137` | `2.00` | `300.000` |
| **Tổng lũy kế `P01–P12`** | **`18–23/12`** | **`P01–P12`** | **`CKPA-137`** | **Tổng giờ công duy trì thực tế `[P3]` bàn giao `[S1]` (`Annex E`)** | **`7.50`** | **`1.125.000`** |

---

## 5. Xác nhận Hoàn tất DoD & Chữ ký `[P3]`

- [x] Chốt đủ **5/5 nhãn `KNW 07`** trên hệ thống live (`missing_source`, `outdated_rule`, `wrong_scope`, `missing_exception`, `rejected`), `auto_applied = false` (`0%` tự động huấn luyện/cập nhật).
- [x] Xuất `GET /api/v1/feedback/unanswered-topics` xác minh **`0%` rò rỉ ngữ cảnh/tên khách hàng** và cơ chế ẩn danh **`k-anonymity >= 5`** (hiện chủ đề lặp `count = 5`, ẩn chủ đề đơn lẻ `count = 1`).
- [x] Chốt bảng giờ công duy trì thực tế lũy kế `[P3]` qua `P01–P12` (`7.50` giờ = `1.125.000 VND`) chuyển `[S1]` tổng hợp vào `Annex E`.
- [x] Đối soát khớp `CKPA-143` (`[S2]`) và trạng thái DB live (`snapshot_age = 22.95h <= 25h`, `3/3` Quarantine `DAT 08`, `14/14` SHA-256 Corpus Sync).

*Ký xác nhận điện tử: **`[P3]` Trần Chí Kha** — Knowledge & Data Steward (`TranChiKha0395`, Jira: `Kha Trần Chí`) — Ngày `23/12/2026` (`UTC+7`).*
