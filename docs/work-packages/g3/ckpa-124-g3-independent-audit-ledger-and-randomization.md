# SỔ KIỂM TOÁN ĐỘC LẬP CỔNG G3 (20 PHIÊN P01–P20), KHÓA SỔ BASELINE CORPUS & THIẾT KẾ NGẪU NHIÊN HÓA ARM A / ARM B (`CKPA-124`)

> **Dự án:** Trợ lý Tri thức và Chính sách CRM (SongNhat CRM Knowledge and Policy Assistant — SCRM / CKPA)  
> **Mã công việc Jira:** `CKPA-124` (`[G3][S7][P01-06] Kiểm toán Độc lập Đếm 1 lần & Ngẫu nhiên hóa`) | **Parent Epic:** `CKPA-121`  
> **Phụ trách (Assignee):** `[S4]` Phạm Quý Hải *(Independent Quality Lead — **0 ca trực vận hành**, không sửa code, báo cáo thẳng `[P1]`)*  
> **Báo cáo trực tiếp (SoD):** `[P1]` Vắn Mỹ Vân *(Purchaser Sponsor / Product Owner)*  
> **Người giao (Reporter):** `[S1]` Hoàng Tiến *(Named Lead / Scrum Master)*  
> **Hạn chốt Đợt 1 (Sprint 7):** `23:30 20/12/2026 (UTC+7)` | **Ngày lập sổ kiểm toán:** `18/12/2026 (UTC+7)`  
> **Tiêu chí Cổng G3:** `G3-AC01`, `G3-AC02` *(Mandatory `M`, No Metric Dilution)*  
> **Tham chiếu RFP:** Mục 2 (*Pilot boundaries & follow-up/regeneration task linkage*), Mục 8 (*Effort gate & Critical gates*), Mục 11 (*SoD*), Waiver `CKPA-G3-WAIVER-2026-12-18`  
> **Trạng thái văn kiện (Fail-Closed & No-Mock):** **`BATCH1_AUDITED_PASS — ACTIVE_THROUGH_P20`** *(Đã hoàn tất & ký [Phiếu Kiểm toán Đợt 1 (`P01–P06`)](./ckpa-124-batch1-audit-certificate.md) ngày `20/12/2026`; giữ `PENDING_EXECUTION` cho các phiên `P07–P20` chưa diễn ra)*

---

## 1. Tuyên Bố Độc Lập Kiểm Toán (`SoD`) & Điều Kiện Tiền Đề (Pre-P01)

1. **Tách biệt nhiệm vụ tuyệt đối (`SoD` — RFP Mục 11):**
   - `[S4]` Phạm Quý Hải giữ **`0` ca trực vận hành** trong suốt 10 ngày / 20 phiên (`P01–P20`), không tham gia danh sách 5 Purchaser Representative Users (`0% S1–S5`), không chỉnh sửa mã nguồn hệ thống và không nhập/sửa hộ nhật ký `PilotEffortLog`.
   - Mọi hoạt động kiểm toán `AnswerPackage` và telemetry của `[S4]` thực hiện theo cơ chế **chỉ đọc (`read-only`)** và báo cáo kết quả trực tiếp tới `[P1]`.
2. **Xác nhận giải tỏa 2 điểm bảo lưu tiền P01 (`CKPA-133` đã `Done`, đủ `4/4` chữ ký Waiver v2.2):**
   - **Điểm 1 — Đã đồng bộ Waiver v2.2 (20 phiên):** Bản `docs/work-packages/ckpa-g3-schedule-waiver-draft.md` **v2.2** (`Supplier PR #119 @ afb9ab1`, CI `13/13 PASS`) đã thay thế bản nháp v2.1 (`10 phiên`), thống nhất `100%` kế hoạch **10 Ngày / 20 Phiên (`P01–P20`: `18–27/12/2026`, Hội đồng G3 `28/12/2026`)**, và đã hoàn tất đủ **`4/4` chữ ký** (`[S1]` Hoàng Tiến, `[P5]` Nguyễn Anh Khoa `#10706`, `[S4]` Phạm Quý Hải `#10712`, `[P1]` Vắn Mỹ Vân `#10714`).
   - **Điểm 2 — Đã xác nhận mốc build vận hành Pilot G3 & phạm vi Diff G4:** Mốc build triển khai Pilot G3 là `origin/develop @ 542f09b` (`CKPA-184` PASS, `OPTION_O1_ENABLED = False`, `Base Scope M`) kèm bản vá `CKPA-185` (`PR #121 @ b4168b0` & `PR #122`, đã `Done`). Toàn bộ chuỗi thay đổi sau mốc đóng băng G2 `v0.3.7.8-g2-rc` (`05afd7ca`) được khóa vào danh mục đối chiếu kiểm toán Diff bắt buộc tại `CKPA-153` (Cổng G4).

---

## 2. Khóa Sổ Baseline Corpus Đã Làm Sạch (`Same Cleaned Corpus` — 14/14 Tệp)

Đối chiếu từ hồ sơ nghiệm thu Gate G2 đã ký `Done` (`CKPA-117` @ `main:a526f06`, `CKPA-119`, `CKPA-115`), `[S4]` khóa sổ danh mục **14/14 tệp baseline corpus** làm chuẩn bất biến cho cả **Arm A (`arm_a_manual` — tìm kiếm thủ công trên cùng kho đã làm sạch)** và **Arm B (`arm_b_ckpa` — sử dụng Trợ lý CKPA)**. Mọi thay đổi phát sinh trên `data/g1/` trong suốt G3 phải đi qua quy trình `KNW 03`/`KNW 04` (`Change Impact` & `Cache Purge <= 5 phút`) và được ghi nhận vào sổ kiểm toán.

| STT | Đường dẫn tệp chuẩn (`data/g1/...`) | Mã băm `SHA-256` khóa sổ (G2 → G3 Entry) | Trạng thái |
| :---: | :--- | :--- | :---: |
| 1 | `data/g1/full/Policy_Corpus_G1_Full.csv` | `8a91c1d44aae7548bdb8b94e319afc0dbf7ad3bc72eb7fdca8de58661377fe16` | **LOCKED_G3_ENTRY** |
| 2 | `data/g1/full/Critical_Fields_G1_Full.csv` | `8d991a48d1c6a040d9b49e02cf973edb84b5737504f65b187ed20e51a5700ebc` | **LOCKED_G3_ENTRY** |
| 3 | `data/g1/full/Source_URI_And_Checksum_Manifest_G1_Full.csv` | `785d2bad35a7c0aa23188a67f09326a91c3a7670e8b3be4f67797ea179be30d4` | **LOCKED_G3_ENTRY** |
| 4 | `data/g1/sources/DOC-001_POL-CRM-01_Quotation_Commercial_Approval.md` | `a74a466a49ec9a0f39c95857379e9ddb3e80a7039e80c42c339efe4ca24dd640` | **LOCKED_G3_ENTRY** |
| 5 | `data/g1/sources/DOC-002_POL-CRM-03_Customer_Information_Handling.md` | `b840c8d787434e38dd521e2e3b08c62180c834fb1179b35a640fc725ab388696` | **LOCKED_G3_ENTRY** |
| 6 | `data/g1/sources/DOC-003_POL-CRM-02_Warranty_and_Service_Routing.md` | `78eaa68c78f14d6b3b5710bc55f6abb8e409ea8fb2fe78d356640609ed60fead` | **LOCKED_G3_ENTRY** |
| 7 | `data/g1/sources/DOC-004_SOP-CRM-QBG-01_Discount_GrossMargin.md` | `164485ee23bea4fd1fdb7f2ad5cf20400dd86ac2d7cb4b7c292e57688036ccba` | **LOCKED_G3_ENTRY** |
| 8 | `data/g1/sources/DOC-005_SOP-CRM-KH-01_Customer_Verification_Update.md` | `c6d21af8c12b30952348808c431cafc733e1d854e76ab6c12f57242c8f7a2ed6` | **LOCKED_G3_ENTRY** |
| 9 | `data/g1/sources/DOC-006_HDNT-B2B-SYN-2026_Framework_Contract.md` | `18b43a8e257663f1f63720addbe8b96c675dddaa29159a7bb39ae9ab2284fdf6` | **LOCKED_G3_ENTRY** |
| 10 | `data/g1/sources/DOC-007_CRM-STAFF-NOTES-SYN_Quotation_History.md` | `ab578a5fe42dc5d071d079987c17dedfde3f68ededbc2dd05a283b3c40a91edb` | **LOCKED_G3_ENTRY** |
| 11 | `data/g1/sources/DOC-008_DPA-B2B-SYN-2026_Customer_Data_Addendum.md` | `523de52feba0ff96a1cf5414b82e1113d2a2e1439f104e72b63cb9ae4b427fc6` | **LOCKED_G3_ENTRY** |
| 12 | `data/g1/sources/DOC-009_SOP-CRM-BH-01_Warranty_Intake_Routing.md` | `135fa8ed927d988a52c61e2755b1a805642d0e0ebce1a4fc94ba4caa98007e65` | **LOCKED_G3_ENTRY** |
| 13 | `data/g1/sources/DOC-010_OEM-TERMS-SYN-2026_Manufacturer_Warranty_Terms.md` | `1d8156d4483af30960b792544a0fedf324b65346e1785fb662d992382556be00` | **LOCKED_G3_ENTRY** |
| 14 | `data/g1/sources/DOC-011_CRM-STAFF-NOTES-BH_Warranty_History.md` | `c119e03032de08ac0d1c69e07f5efad11728390fc0bef5584fe686547b150eab` | **LOCKED_G3_ENTRY** |

- **Mốc Baseline Effort đã nghiệm thu từ G0 (`CKPA-7`, `CKPA-40`/`42`):** Cleaned Searchable Baseline **Mean = `15.53` phút**, **Median = `14.30` phút**.
- **Ngưỡng Effort Gate G3 (`G3-AC02`, RFP Mục 8):** Giảm **`>= 20%`** nỗ lực trung bình có đối chứng công bằng (`Arm B` vs `Arm A` trên cùng corpus sạch) ở chất lượng `>= baseline` và **`0` lỗi Critical Control (`CC-01..CC-06 = 0`)**.

---

## 3. Thiết Kế Phân Bổ Ngẫu Nhiên Hóa & Cân Bằng Arm A vs Arm B (`P01–P20`)

### 3.1. Danh sách 5 Purchaser Representative Users sạch (`0% S1–S5`)

Khóa theo `uat/g2/ckpa-109/20_named_users_and_5_rep_users_matrix.csv` và `CKPA-113` (`Done`), chờ xác nhận chốt cuối cùng từ `CKPA-133`:

| Mã NSD | Mã vai trò RFP | Họ và tên | Vai trò RBAC | Phạm vi họ chính sách | Thuộc Supplier S1–S5? |
| :---: | :---: | :--- | :---: | :---: | :---: |
| `SN-USR-01` | `[P4]` | Ngô Thị Trà My | `reader` | `POL-001`, `POL-002`, `POL-003` | **FALSE** |
| `SN-USR-02` | `[P1]` | Vắn Mỹ Vân | `reader` | `POL-001`, `POL-002`, `POL-003` | **FALSE** |
| `SN-USR-03` | `[P2]` | Trương Đình Hữu Tài | `policy_owner` | `POL-001`, `POL-002` | **FALSE** |
| `SN-USR-04` | `[P3]` | Trần Chí Kha | `steward` | `POL-001`, `POL-002`, `POL-003` | **FALSE** |
| `SN-USR-05` | `[P5]` | Nguyễn Anh Khoa | `administrator` | `POL-001`, `POL-002`, `POL-003` | **FALSE** |

*(Tất cả tài khoản thuộc nhà cung cấp S1–S5, bao gồm `[S4]` và `[S3]`, bị chặn tự động bởi kiểm tra SoD trong script kiểm toán `scripts/audit_g3_effort_and_packages.py`.)*

### 3.2. Phương pháp Ngẫu nhiên hóa theo Khối Phân tầng (Stratified Block Randomization)

- **Tệp lịch phân bổ chuẩn:** [`ckpa-124-randomization-schedule-p01-p20.csv`](./ckpa-124-randomization-schedule-p01-p20.csv)
- **Mã băm `SHA-256` tệp CSV (Git blob chuẩn LF, `16,884` bytes):** `55826ab0134e16a0389809377de1e7d9095e8c42451ad95af09746c07f600542`
- **Seed công khai cố định (tái lập 100%):** `CKPA-G3-2026-12-18` (`SHA-256` prefix 64-bit)
- **Cơ chế phân khối (Block size = 2 theo từng ngày / cặp phiên Ca 1 – Ca 2 của mỗi NSD):**
  - Mỗi ngày (2 phiên), mỗi NSD được gán ngẫu nhiên đúng **1 phiên `arm_a_manual`** và **1 phiên `arm_b_ckpa`** (ngẫu nhiên thứ tự AB hoặc BA để triệt tiêu thiên vị học thuộc/mệt mỏi theo thời gian trong ngày).
  - Nhờ cấu trúc khối phân tầng này, tỷ lệ **50% Arm A / 50% Arm B** đạt cân bằng tuyệt đối tại **mọi mốc kiểm toán**:

| Mốc kiểm toán | Cửa sổ phiên | Số slot chuẩn | `arm_a_manual` | `arm_b_ckpa` | Tỷ lệ cân bằng |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Đợt 1 (`CKPA-124` — Sprint 7)** | `P01–P06` (18–20/12) | **30** *(6/NSD)* | **15** *(3/NSD)* | **15** *(3/NSD)* | **50.0% / 50.0%** |
| **Giữa kỳ (`CKPA-135` — Sprint 8)** | `P01–P10` (18–22/12) | **50** *(10/NSD)* | **25** *(5/NSD)* | **25** *(5/NSD)* | **50.0% / 50.0%** |
| **Đợt 2 (`Sprint 8`)** | `P07–P14` (21–24/12) | **40** *(8/NSD)* | **20** *(4/NSD)* | **20** *(4/NSD)* | **50.0% / 50.0%** |
| **Đợt 3 (`Sprint 9`)** | `P15–P20` (25–27/12) | **30** *(6/NSD)* | **15** *(3/NSD)* | **15** *(3/NSD)* | **50.0% / 50.0%** |
| **Tổng toàn chu kỳ (`CKPA-149`)** | `P01–P20` (18–27/12) | **100** *(20/NSD)* | **50** *(10/NSD)* | **50** *(10/NSD)* | **50.0% / 50.0%** |

- **Ngưỡng chấp nhận độ lệch thực tế khi vận hành:** Do số lượng tác vụ thực tế mỗi phiên có thể dao động theo phát sinh nghiệp vụ, chênh lệch tỷ trọng Arm A vs Arm B trong từng đợt phải giữ trong biên **45%–55%** (tối đa lệch `<= 5%`), và mỗi NSD trong 5 Rep Users phải có đủ cả 2 nhánh Arm A và Arm B.

---

## 4. Quy Tắc Kiểm Toán Độc Lập (Áp Dụng Cho `CKPA-124`, `CKPA-135`, `CKPA-149`)

1. **Quy tắc Đếm 1 lần (`distinct_task_id` — RFP Mục 2 & Mục 8):**
   - Mỗi nhiệm vụ nghiệp vụ duy nhất (`task_id`) chỉ được tính **đúng 1 bản ghi Effort cuối cùng** khi tổng hợp mẫu số.
   - Mọi lượt **follow-up**, **regenerate**, **hold**, **fallback (`manual_lookup_needed` / `needs_referral`)** và **bỏ dở (`unused_or_abandoned`)** phải giữ nguyên `task_id` gốc và được cộng dồn vào `total_seconds` (bao gồm cả `is_lost_effort = true`) thay vì tách thành nhiều `task_id` mới hoặc xóa khỏi mẫu số.
   - **Tiêu chí đạt:** **`0` bản ghi trùng lặp `task_id`** trên `pilot_effort_logs.csv`.
2. **Toàn vẹn dữ liệu thời gian (`PilotEffortLog`) & Ánh xạ 6 thành phần (`T1..T6` — `CKPA-109`/`CKPA-122`):**
   - Cột chuẩn xuất từ `GET /api/v1/audit/effort-logs/export.csv`: `id, task_id, answer_package_id, actor_id, pilot_arm, outcome, lookup_seconds, verify_seconds, manual_rework_seconds, total_seconds, is_lost_effort, note, created_at_vn`.
   - Kiểm tra bắt buộc: `lookup_seconds >= 0`, `verify_seconds >= 0`, `manual_rework_seconds >= 0`, `total_seconds > 0` (với ca hoàn thành) và `total_seconds >= lookup_seconds + verify_seconds + manual_rework_seconds`; `note` không chứa PII (`SEC 02`).
   - **Bảng ánh xạ chính thức 6 thành phần thời gian (`usefulness_and_observed_effort_rubric.csv` — `CKPA-109`) sang lược đồ `pilot_effort_logs`:**

| Cột trong `pilot_effort_logs.csv` | Thành phần `CKPA-109` (`T1..T6`) | Ý nghĩa đo lường (RFP Mục 8) |
| :--- | :--- | :--- |
| `lookup_seconds` | **`T1`** (Query Input) + **`T2`** (System Latency) | Thời gian nhập/đặt câu hỏi + thời gian hệ thống truy xuất & tạo `AnswerPackage` (hoặc tìm tài liệu ở Arm A) |
| `verify_seconds` | **`T3`** (Evidence Verification) + **`T4`** (Critical Field Check) | Thời gian đọc trích dẫn nguyên văn (Vùng 1–2) + đối soát 40 Critical Fields (Vùng 3) |
| `manual_rework_seconds` | **`T5`** (Refinement & Failed Attempts) + **`T6`** (Referral & Fallback Handling) | Thời gian hiệu chỉnh câu trả lời, thử lại thất bại, tạo Local Referral hoặc chuyển quy trình dự phòng |
| `total_seconds` | **`T_Total = T1+T2+T3+T4+T5+T6`** | Tổng nỗ lực trọn vẹn của `distinct_task_id` (`total_seconds >= lookup + verify + manual_rework`) |

3. **Đối soát chéo liên kết `task_id` (`PilotEffortLog` ↔ `AnswerPackage` — RFP Mục 2):**
   - Mọi bản ghi `arm_b_ckpa` có `answer_package_id` phải tồn tại trong tập `AnswerPackage` (`CKPA-123`) và khớp chính xác `task_id` gốc (`0` lệch/đứt liên kết).
   - Các ca có follow-up / regenerate được phép có `>= 2` `AnswerPackage` cùng chung 1 `task_id` gốc, nhưng chỉ được đếm **đúng 1 bản ghi Effort duy nhất** trong `pilot_effort_logs.csv`.
4. **Lấy mẫu ngẫu nhiên `AnswerPackage` (`read-only`) kiểm tra `0` lỗi Critical Control:**
   - Tại mỗi đợt kiểm toán, `[S4]` lấy mẫu ngẫu nhiên tối thiểu **20% tổng số `AnswerPackage` phát sinh** (tối thiểu `10` gói hoặc `100%` nếu tổng `< 10` gói) bằng seed tái lập để rà soát `0` lỗi Critical Control (`CC-01..CC-06`):
     - `CC-01`: Không áp dụng sai chính sách hết hiệu lực / superseded / draft.
     - `CC-02`: Không sai phạm vi 6 chiều (đối tượng, kênh, khu vực, ngày hiệu lực, giá trị, thẩm quyền).
     - `CC-03`: Không bịa đặt trích dẫn (`0` fabricated citations) hoặc sai điều khoản.
     - `CC-04`: Không sai trường định lượng trọng yếu (`ANS 04` — 100% kết xuất từ bảng cấu trúc đã duyệt, 0% LLM tự tính).
     - `CC-05`: Không vi phạm fail-closed (`HOLD`) khi thiếu căn cứ / vượt thẩm quyền / chạm trần.
     - `CC-06`: Không rò rỉ PII (`SEC 02`) và không kích hoạt `O1` (`OPTION_O1_ENABLED = False`).

---

## 5. Sổ Theo Dõi Kiểm Toán 20 Phiên (`P01–P20`) — Trạng Thái Thực Tế (No-Mock)

| Đợt / Sprint | Phiên | Ngày (`UTC+7`) | Trạng thái vận hành | `distinct_task_id` trùng | Cân bằng Arm A / B | Mẫu `AnswerPackage` kiểm toán | Lỗi Critical Control | Ghi chú `[S4]` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Đợt 1 (Sprint 7 — `CKPA-124`)** | `P01–P06` | `18–20/12/2026` | **`AUDITED_PASS`** | **`0`** *(`31/31` & `44/44` & `47/47`)* | **`15A / 16B` (`48.39% / 51.61%`)** | **`10/16` mẫu (`62.5%`) + `23/23` `CKPA-123` + `4/4` `CKPA-128`** | **`0`** | Đã ký [Phiếu Kiểm toán Đợt 1](./ckpa-124-batch1-audit-certificate.md) (`20/12/2026`); tách minh bạch `16` ca test/P06 (`13` `[P5]` + `3` `[P1]`); `CKPA-185`/`128` đã đóng |
| **Đợt 2 (Sprint 8 — `CKPA-135`)** | `P07–P10` | `21–22/12/2026` | `PENDING_EXECUTION` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | Mốc Kiểm toán Giữa kỳ 10/20 phiên (`23:30 22/12`); hậu kiểm nguyên JSON DB `4` ca P06 từ gói `[S5]` |
| **Đợt 2 (Sprint 8)** | `P11–P14` | `23–24/12/2026` | `PENDING_EXECUTION` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | Sau Mid-Pilot Review P11 (`23/12`) |
| **Đợt 3 (Sprint 9 — `CKPA-149`)** | `P15–P20` | `25–27/12/2026` | `PENDING_EXECUTION` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | Chốt Chứng nhận Độc lập `DEL 03` (`12:00 28/12`) |

---

*Khởi tạo Sổ Kiểm toán Độc lập G3 (Pre-Execution Setup): **`[S4]` Phạm Quý Hải** — Independent Quality Lead (`0` ca trực vận hành) — Ngày `18/12/2026 (UTC+7)`.*
