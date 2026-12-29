# [G3][S7][P02] CKPA-129 — Đối soát Batch CSV Đợt 1, Vùng Quarantined, Khởi tạo đủ 5 Nhãn `KNW 07` & Log Giờ công Duy trì `[P3]` (`Annex E`)

- **Mã công việc (Jira):** `CKPA-129` (`Sprint 7` | Phiên **`P02`** — `12:00–24:00 18/12/2026`, hạn chốt `23:30 18/12/2026 UTC+7`)
- **Gate & Tiêu chí RFP:** `G3-AC04`, `G3-AC06` (**Mandatory `M`**) | Tham chiếu **KNW 06–07**, **DAT 02 / DAT 08**, **VN 06**, **Mục 11–12 & Annex E**
- **Người thực hiện / Chủ trì (Assignee):** `[P3]` Trần Chí Kha (*Knowledge & Data Steward*, Nhóm `N3`) — *Hỗ trợ tổng hợp kỹ thuật & mở PR #117: `[P4]` Ngô Thị Trà My*
- **Đồng phối hợp trực tiếp:** `[S2]` Trần Quốc Hưng (*Phụ trách `CKPA-126`*, Nhóm `N3`), `[S1]` Hoàng Tiến (*Tổng hợp `Annex E` / `CKPA-133`*), `[P2]` Trương Đình Hữu Tài (*Policy Owner duyệt tay `KNW 06`*), `[S4]` Phạm Quý Hải (*QA Độc lập*)
- **Phạm vi & Tuân thủ:** Base Scope thuần túy (`OPTION_O1_ENABLED = False`), `0%` PII khách hàng thật, `0%` Raw Sealed Data, giữ nguyên tắc **Code Freeze** (chỉ bổ sung hồ sơ đối soát tại `data/g3/ckpa-129/`) và **SoD** (`[S2]` không xuất telemetry đánh giá cho `[S4]`).
- **Trạng thái bàn giao (No-Mock / Fail-Closed):** **`SIGNED_APPROVED_AND_MERGED`** (`2026-12-18`, UTC+7 — *đã được `[P3]` Trần Chí Kha kiểm tra số liệu, xác nhận giờ công `Annex E` và duyệt merge PR `#117 @ f0a35b3`, Jira `CKPA-129 #10729` `Done`; dọn trạng thái theo `CKPA-213` / `m-06`*)

---

## 1. Xác nhận chéo Log Batch CSV Đợt 1 & Vùng `Quarantined` (`CKPA-126` <-> Baseline `[P3]`)

### 1.1. Nguồn đối chiếu

- **Hồ sơ thực thi `[S2]` (`CKPA-126`):** Nhánh `ops/CKPA-126-p02-batch-csv-purge-verify` @ `02f90a8` (tách từ Supplier `origin/develop` @ `86d3457`), gói 7 tệp bằng chứng tại `ops/evidence/CKPA-126/` (`evidence_generated_at = 2026-12-18T19:28:22+07:00`).
- **Kho Baseline Bên Mua (`[P3]`):** `TranChiKha0395/CRM-Knowledge-and-Policy-Assistant-Purchaser` (`origin/develop` @ `60a9d68`), đối chiếu trực tiếp 3 tệp nguồn G1 Full:
  - [`data/g1/full/Policy_Corpus_G1_Full.csv`](../../g1/full/Policy_Corpus_G1_Full.csv)
  - [`data/g1/full/Critical_Fields_G1_Full.csv`](../../g1/full/Critical_Fields_G1_Full.csv)
  - [`data/g1/full/Source_URI_And_Checksum_Manifest_G1_Full.csv`](../../g1/full/Source_URI_And_Checksum_Manifest_G1_Full.csv)

### 1.2. Kết quả đối soát số lượng (`DAT 02` — `Expected = Accepted + Quarantined`, `0` Mismatch)

Bảng dữ liệu máy đọc chi tiết lưu tại [`ckpa-129-batch1-csv-and-quarantine-reconciliation.csv`](./ckpa-129-batch1-csv-and-quarantine-reconciliation.csv).

| Nguồn dữ liệu | Batch ID (máy xuất `CKPA-126`) | Schema | Expected | Received | Accepted | Quarantined | Rejected | Mismatch | Kết luận `[P3]` |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Passages** (`Policy_Corpus_G1_Full.csv`) | `cd9380e0aebd44298b1c85cff94cf00f` | `21` cột | `96` | `96` | `93` | `3` | `0` | `0` | **CONFIRMED PASS** |
| **Critical Fields** (`Critical_Fields_G1_Full.csv`) | `7f8948edf9034a6abea7f4a79ea6e6f5` | `23` cột | `40` | `40` | `40` | `0` | `0` | `0` | **CONFIRMED PASS** |
| **Tổng cộng Batch Đợt 1** | `AGGREGATE` | `21 / 23` cột | **`136`** | **`136`** | **`133`** | **`3`** | **`0`** | **`0`** | **CONFIRMED PASS** |

- **Đối soát toàn vẹn nội dung & SHA-256 giữa 2 repo (`Same Cleaned Corpus`):**
  - Kiểm tra đối chiếu từng byte sau khi chuẩn hóa UTF-8 BOM (`0xEF 0xBB 0xBF`) và ký tự xuống dòng (`CRLF` -> `LF`) xác nhận **`100%` nội dung 3/3 tệp trùng khớp tuyệt đối** (`eq_strip_bom_lf = True`):
    - `Policy_Corpus_G1_Full.csv`: Purchaser LF no-BOM (`8a91c1d44aae7548...`, khớp `CKPA-117`) = Supplier CRLF+BOM (`6e0c77c7cc87a867...`, khớp `source-inputs.csv` của `[S2]`).
    - `Critical_Fields_G1_Full.csv`: Purchaser LF no-BOM (`8d991a48d1c6a040...`, khớp `CKPA-117`) = Supplier CRLF+BOM (`b9c42647408e5c1b...`, khớp `source-inputs.csv` của `[S2]`).
    - `Source_URI_And_Checksum_Manifest_G1_Full.csv`: Purchaser LF no-BOM (`785d2bad35a7c0aa...`, khớp `CKPA-117`) = Supplier CRLF+BOM (`423429b482f02a25...`, khớp `source-inputs.csv` của `[S2]`).
- **Đối soát trạng thái DB cuối phiên `P02` (`database-snapshot.csv` lúc `19:28:22+07:00`):**
  - `11` documents (`<= 30`), `26` document_versions, `93` passages (`<= 300`), `40` critical_fields (`<= 50`), `2` import_batches, `3` quarantine_rows, `0` citations trỏ tới chính sách `withdrawn`/`scheduled`/tương lai (`PV-002-V2` hiệu lực `01/01/2027` bị chặn fail-closed).
- **2 điểm lưu ý Steward ghi nhận minh bạch từ hồ sơ `[S2]` (`CKPA-126`):**
  1. *Lỗi đánh máy 1 ký tự trong `ops/evidence/CKPA-126/README.md`:* Bảng tóm tắt của `[S2]` gõ `7f8948edf9034a6abea7a4f79ea6e6f5` (`...a4f7...`), trong khi định danh chuẩn do hệ thống xuất trong `batch-reconciliation.csv` và `runtime-verification.json` là **`7f8948edf9034a6abea7f4a79ea6e6f5`** (`...f4a7...`). `[P3]` ghi nhận mã chuẩn máy xuất làm căn cứ đối soát.
  2. *Giới hạn phạm vi chạy `CKPA-126`:* `[S2]` đã công bố rõ ONNX retrieval/prewarm tắt trong lượt chạy `P02` nên chỉ kiểm chứng trực tiếp CSV ingestion, `KNW 04` Change Impact (`IMP-267073C8B8864307`), Celery purge (`0.096442s <= 300s`) và cổng chặn `/validation/verify` trên PostgreSQL/Redis thật; phần sinh câu trả lời RAG thực tế sẽ theo dõi tiếp ở các phiên vận hành kế tiếp.

### 1.3. Kiểm kê chi tiết `3/3` bản ghi vùng `Quarantined` (`DAT 08`)

`[P3]` đã đối soát trực tiếp từng dòng trong `Policy_Corpus_G1_Full.csv` và xác nhận **đúng `3/3` bản ghi bị cách ly** đều có thuộc tính `has_essential_attachments = false` (thiếu chú thích bảng/phụ lục thiết yếu theo `DAT 08` — cố ý đưa vào corpus để kiểm chứng cơ chế cách ly bắt buộc, không có dòng bị cách ly oan và không lọt vào tập `93` đoạn đang hiệu lực):

| STT | `passage_id` | Dòng CSV | `document_id` / `version` | `clause_ref` | `has_essential_attachments` | Lý do cách ly (`DAT 08`) | Quyết định `[P3]` |
| :---: | :--- | :---: | :--- | :--- | :---: | :--- | :---: |
| 1 | **`PAS-040`** | 41 | `DOC-001` / `VER-001` | `Phụ lục B1 (QBG-01-B1)` | `false` | Chính sách Báo giá — Bảng chiết khấu bậc thang Đại lý Cấp 1 (Thiếu Chú thích Bảng `DAT 08`) | **CONFIRMED_VALID_QUARANTINE** |
| 2 | **`PAS-066`** | 67 | `DOC-002` / `VER-001` | `Phụ lục B2 (KH-03-B2)` | `false` | Chính sách Thông tin KH — Phụ lục Bảng phân quyền xuất dữ liệu đối tác (Thiếu Chú thích `DAT 08`) | **CONFIRMED_VALID_QUARANTINE** |
| 3 | **`PAS-082`** | 83 | `DOC-003` / `VER-001` | `Phụ lục B3 (BH-02-B3)` | `false` | Chính sách Bảo hành — Phụ lục Danh mục Linh kiện Hao mòn Loại trừ (Thiếu Chú thích `DAT 08`) | **CONFIRMED_VALID_QUARANTINE** |

---

## 2. Khởi tạo Bảng Phân loại Phản hồi đủ 5 Nhãn `KNW 07` (`P02` — `18/12/2026`)

Bảng khởi tạo chuẩn máy đọc lưu tại [`ckpa-129-knw07-5-labels-classification-table.csv`](./ckpa-129-knw07-5-labels-classification-table.csv), đối chiếu khớp `100%` với enum `FeedbackReason` trong Backend (`backend/src/shared/enums.py`) và schema `CurationExportResponse` (`backend/src/modules/collaboration/feedback/schemas.py`):

| Mã nhãn | Nhãn nguyên văn RFP / Jira (`KNW 07`) | Enum Backend & UI (`FeedbackReason`) | Hiển thị tiếng Việt trên `/chat` | `auto_applied` | Ngưỡng ẩn danh (`unanswered_topics`) | Số ca thực tế `P01–P02` | Quy trình xử lý `KNW 06` (`[P3]` -> `[P2]`) |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| `KNW07-01` | **`missing source`** | `missing_source` | Thiếu nguồn chính sách | `false` | `k >= 5` | `0` | Rà soát thiếu tài liệu/điều khoản nguồn; lập batch CSV bổ sung trình `[P2]`/`[P1]` duyệt tay |
| `KNW07-02` | **`obsolete rule`** | `outdated_rule` | Quy định đã lỗi thời | `false` | `k >= 5` | `0` | Kiểm tra ngày hiệu lực `UTC+7` & trạng thái bản hành; đề xuất `[P2]` rút/thay thế và kích hoạt `KNW 04` purge `<= 5` phút |
| `KNW07-03` | **`wrong scope`** | `wrong_scope` | Áp dụng sai phạm vi | `false` | `k >= 5` | `0` | Đối chiếu 6 chiều phạm vi trên Passages & Critical Fields; cập nhật metadata qua luồng duyệt tay |
| `KNW07-04` | **`omitted exception`** | `missing_exception` | Thiếu trường hợp ngoại lệ | `false` | `k >= 5` | `0` | Rà soát `exception_condition` & ngữ nghĩa phủ định/ngoại lệ (`VN 06`); trình `[P2]` xác nhận bổ sung |
| `KNW07-05` | **`rejection`** | `rejected` | Nội dung chưa chính xác | `false` | `k >= 5` | `0` | Phân tách lỗi nguồn dữ liệu vs lỗi trích dẫn/hiển thị; đưa vào hàng đợi curation `KNW 06` để `[P2]`/`[S4]` rà soát |

- **Ghi chú nguyên tắc No-Mock tại mốc chốt `P02` (`19:58 18/12/2026`):**
  - Theo `database-snapshot.csv` của `CKPA-126` (`19:28:22+07:00`), hệ thống mới hoàn tất nạp Batch CSV đợt 1 và đang ở trạng thái `answer_packages = 0` (Phiên `P03` của `[P4]` bắt đầu sáng `19/12/2026`). Do đó số ca phản hồi thực tế `P01–P02` được ghi nhận trung thực là **`0`** trên cả `5/5` nhãn, **không tạo dữ liệu giả lập**.
  - Bảng phân loại đã sẵn sàng tiếp nhận và phân nhóm toàn bộ phản hồi thực tế phát sinh từ `P03` đến `P20`, bảo đảm `auto_applied = false` (`100%` duyệt tay theo `KNW 06`) và chỉ tổng hợp chủ đề chưa trả lời lặp lại khi đạt ngưỡng ẩn danh **`k-anonymity >= 5`**.

---

## 3. Nhật ký Giờ công Duy trì Thực tế `[P3]` (Ngày đầu `18/12/2026`, `P01–P02`) bàn giao `[S1]` đưa vào `Annex E`

Dữ liệu chi tiết lưu tại [`ckpa-129-p3-steward-maintenance-hours-annex-e.csv`](./ckpa-129-p3-steward-maintenance-hours-annex-e.csv) (áp dụng đơn giá tham chiếu chuẩn **RFP Annex E = `150.000 VND/giờ`**):

| Mã log | Ngày (`UTC+7`) | Phiên | Hạng mục duy trì `[P3]` | Giờ thực tế (h) | Đơn giá `Annex E` (VND/h) | Quy đổi chi phí (VND) |
| :--- | :---: | :---: | :--- | :---: | :---: | :---: |
| `P3-G3-LOG-001` | `2026-12-18` | `P01` | Khóa sổ & xác nhận đối chiếu 3 tệp nguồn G1 Full CSV sẵn sàng nạp Batch đợt 1 | `0.50` | `150.000` | `75.000` |
| `P3-G3-LOG-002` | `2026-12-18` | `P02` | Đối soát chéo log Batch CSV đợt 1 cùng `[S2]` (`CKPA-126`), đối chiếu SHA-256 & kiểm kê 3/3 bản ghi `Quarantined` (`DAT 08`) | `1.00` | `150.000` | `150.000` |
| `P3-G3-LOG-003` | `2026-12-18` | `P02` | Khởi tạo bảng phân loại đủ 5 nhãn `KNW 07` khớp Backend/UI & quy trình duyệt tay `KNW 06` (`auto_applied = false`, `k >= 5`) | `0.75` | `150.000` | `112.500` |
| `P3-G3-LOG-004` | `2026-12-18` | `P02` | Lập hồ sơ `CKPA-129`, tổng hợp log giờ công `Annex E`, chạy `ci_purchaser_guard.py` & mở PR vào `develop` | `0.25` | `150.000` | `37.500` |
| **Tổng Ngày 1** | **`2026-12-18`** | **`P01–P02`** | **Tổng giờ công duy trì thực tế `[P3]` bàn giao `[S1]` (`Annex E`)** | **`2.50`** | **`150.000`** | **`375.000`** |

---

## 4. Xác nhận Hoàn tất DoD & Chữ ký `[P3]`

- **Kiểm tra DoD `CKPA-129`:**
  - [x] Xác nhận chéo log Batch CSV đợt 1 (`Expected 136 = Accepted 133 + Quarantined 3`, `0` mismatch) và kiểm kê đủ `3/3` bản ghi vùng `Quarantined` (`PAS-040`, `PAS-066`, `PAS-082` theo `DAT 08`).
  - [x] Khởi tạo bảng phân loại phản hồi đủ **5 nhãn `KNW 07`** (`missing source`, `obsolete rule`, `wrong scope`, `omitted exception`, `rejection`) khớp enum Backend/UI (`auto_applied = false`, `k-anonymity >= 5`, No-Mock).
  - [x] Ghi nhận đầy đủ giờ công duy trì thực tế của `[P3]` từ ngày đầu (`2.50` giờ = `375.000 VND`) để chuyển `[S1]` tổng hợp vào `Annex E`.
  - [x] Tuân thủ `Base Scope M` (`OPTION_O1_ENABLED = False`), `0%` PII, `0%` Raw Sealed Data, Code Freeze và SoD.
- **Người hỗ trợ tổng hợp kỹ thuật (`[P4]`):** Ngô Thị Trà My (*đã đối soát dữ liệu thực tế & mở PR #117 vào `develop`, không tự merge*)
- **Knowledge & Data Steward (`[P3]`):** **Trần Chí Kha** (Jira: `Kha Trần Chí`) — **Trạng thái ký duyệt:** `SIGNED_APPROVED_AND_MERGED` *(đã xác nhận chính thức qua Approve/Merge PR `#117 @ f0a35b3` trên `/data/` và xác nhận trên Jira `CKPA-129 #10729`, `Done 2026-12-18`; dọn trạng thái theo `CKPA-213` / `m-06`)*
- **Thời điểm lập hồ sơ:** `2026-12-18` (UTC+7)
