# [G2][DEL 03] CKPA-117 — Nhật ký Steward, Đối soát Same Cleaned Corpus & Hồ sơ Nghiệm thu Cổng G2 (`G2-AC01..G2-AC08`)

- **Mã công việc (Jira):** `CKPA-117` (`RFP Mục 8` — Same Cleaned Corpus, `RFP Mục 9` — Gate G2, `DEL 02`, `DEL 03`)
- **Lịch sử GitHub:**
  - Bản khởi tạo Readiness Pack (`2026-12-06`): PR #86 (`data/CKPA-117-steward-g2-dossier-readiness`, merge `acd7c7b` vào `develop` & `e2c9505` vào `main`)
  - Bản cập nhật đồng bộ `v0.3.7-g2-rc` (`2026-12-09`): nhánh `data/CKPA-117-sync-v037-rc-readiness` (`base: develop` @ `88655ee`)
- **Người thực hiện (Assignee):** `[P3]` Trần Chí Kha (Jira: `Kha Trần Chí` — Knowledge & Data Steward, Policy Reviewer #2)
- **Đồng phối hợp (Collaborators):** `[S1]` Hoàng Tiến, `[S4]` Phạm Quý Hải, `[P1]` Vắn Mỹ Vân
- **Phạm vi:** Base Scope thuần túy (`O1 = OFF`, `0%` PII khách hàng thật, Chinese Wall tách biệt `sealed-eval-repo` khỏi `S1`/`S2`/`S3`/`S5`)
- **Ngày cập nhật gần nhất:** `2026-12-09`
- **Trạng thái hồ sơ (No-Mock / Fail-Closed):** **`PARTIAL_READY / PENDING_MAIN_TAG_AND_SEALED_EVAL`** *(Đã xác minh `14/14 MATCH` SHA-256 `same cleaned corpus` và kiểm chứng kỹ thuật bản dựng `v0.3.7-g2-rc` @ `3dd6052`; giữ trạng thái chờ chốt đối với chuỗi kiểm định độc lập `CKPA-106`/`107`/`108`/`110`/`111`/`115`, `CKPA-93`, `CKPA-95` và `CKPA-113`)*

---

## 1. Xác nhận Đồng bộ Corpus Đã Làm Sạch (`RFP Mục 8` — `Same Cleaned Corpus`)

- **Công cụ xác minh:** `g2_metrics_auditor.py verify-corpus-sync` & `scripts/ci_corpus_sync_check.py` (chạy đối soát trực tiếp ngày `2026-12-09`)
- **Kho đối chiếu:**
  - **Purchaser Baseline Repo:** `TranChiKha0395/CRM-Knowledge-and-Policy-Assistant-Purchaser` (`develop` @ `88655ee`)
  - **Supplier Assistant Repo:** `Song-Nhat/CRM-Knowledge-and-Policy-Assistant` (`v0.3.7-g2-rc` @ `3dd6052`, `0` thay đổi trong `data/` so với `v0.3.6-g2-rc`)
- **Kết quả tổng hợp:** **`14/14 MATCH` (`0` mismatches — `PASS`)** — xác nhận thư viện tìm kiếm cơ sở (Baseline) và Assistant sử dụng chính xác cùng một bộ dữ liệu chính sách đã làm sạch (`same cleaned corpus`) cho G2 và chuẩn bị đo Effort 20 ngày G3.

| STT | Tệp dữ liệu chuẩn (`data/g1/...`) | SHA-256 (Purchaser = Supplier) | Trạng thái |
| :---: | :--- | :--- | :---: |
| 1 | `data/g1/full/Policy_Corpus_G1_Full.csv` | `8a91c1d44aae7548bdb8b94e319afc0dbf7ad3bc72eb7fdca8de58661377fe16` | **MATCH** |
| 2 | `data/g1/full/Critical_Fields_G1_Full.csv` | `8d991a48d1c6a040d9b49e02cf973edb84b5737504f65b187ed20e51a5700ebc` | **MATCH** |
| 3 | `data/g1/full/Source_URI_And_Checksum_Manifest_G1_Full.csv` | `785d2bad35a7c0aa23188a67f09326a91c3a7670e8b3be4f67797ea179be30d4` | **MATCH** |
| 4 | `data/g1/sources/DOC-001_POL-CRM-01_Quotation_Commercial_Approval.md` | `a74a466a49ec9a0f39c95857379e9ddb3e80a7039e80c42c339efe4ca24dd640` | **MATCH** |
| 5 | `data/g1/sources/DOC-002_POL-CRM-03_Customer_Information_Handling.md` | `b840c8d787434e38dd521e2e3b08c62180c834fb1179b35a640fc725ab388696` | **MATCH** |
| 6 | `data/g1/sources/DOC-003_POL-CRM-02_Warranty_and_Service_Routing.md` | `78eaa68c78f14d6b3b5710bc55f6abb8e409ea8fb2fe78d356640609ed60fead` | **MATCH** |
| 7 | `data/g1/sources/DOC-004_SOP-CRM-QBG-01_Discount_GrossMargin.md` | `164485ee23bea4fd1fdb7f2ad5cf20400dd86ac2d7cb4b7c292e57688036ccba` | **MATCH** |
| 8 | `data/g1/sources/DOC-005_SOP-CRM-KH-01_Customer_Verification_Update.md` | `c6d21af8c12b30952348808c431cafc733e1d854e76ab6c12f57242c8f7a2ed6` | **MATCH** |
| 9 | `data/g1/sources/DOC-006_HDNT-B2B-SYN-2026_Framework_Contract.md` | `18b43a8e257663f1f63720addbe8b96c675dddaa29159a7bb39ae9ab2284fdf6` | **MATCH** |
| 10 | `data/g1/sources/DOC-007_CRM-STAFF-NOTES-SYN_Quotation_History.md` | `ab578a5fe42dc5d071d079987c17dedfde3f68ededbc2dd05a283b3c40a91edb` | **MATCH** |
| 11 | `data/g1/sources/DOC-008_DPA-B2B-SYN-2026_Customer_Data_Addendum.md` | `523de52feba0ff96a1cf5414b82e1113d2a2e1439f104e72b63cb9ae4b427fc6` | **MATCH** |
| 12 | `data/g1/sources/DOC-009_SOP-CRM-BH-01_Warranty_Intake_Routing.md` | `135fa8ed927d988a52c61e2755b1a805642d0e0ebce1a4fc94ba4caa98007e65` | **MATCH** |
| 13 | `data/g1/sources/DOC-010_OEM-TERMS-SYN-2026_Manufacturer_Warranty_Terms.md` | `1d8156d4483af30960b792544a0fedf324b65346e1785fb662d992382556be00` | **MATCH** |
| 14 | `data/g1/sources/DOC-011_CRM-STAFF-NOTES-BH_Warranty_History.md` | `c119e03032de08ac0d1c69e07f5efad11728390fc0bef5584fe686547b150eab` | **MATCH** |

---

## 2. Kiểm chứng Kỹ thuật Tiền-Sealed của Steward trên `v0.3.7-g2-rc` (`3dd6052`)

Chi tiết log kiểm chứng lưu tại [`v037_rc_steward_precheck.log`](./v037_rc_steward_precheck.log) (chạy độc lập ngày `2026-12-09`, chỉ dùng dữ liệu công khai `DEV_60` / `VAL_40` / `synthetic_18`, `0%` dữ liệu Sealed):

| Hạng mục kiểm chứng trên `v0.3.7-g2-rc` (`3dd6052`) | Kết quả thực đo (`2026-12-09`) | Kết luận |
| :--- | :--- | :---: |
| **Static Quality & Unit Tests (Backend + Worker)** | `ruff check`: `0` lỗi; `mypy src` (`96` files): `0` lỗi; Backend pytest: **`714 passed, 1 skipped`**; Worker pytest: **`35 passed, 3 skipped`**; GitHub CI (`48041853212`): `13/13 PASS` | **PASS** |
| **Production Router `POST /api/v1/answer` Layers 1–3 (`100` DEV+VAL)** | **`100/100`** vượt qua L1/L2/L3 tới L4 (`0/100` `DAT 05 Hold` — xác nhận đóng triệt để Supplier Issue #78; `0` false-positive out-of-scope / injection) | **PASS** |
| **Layer A Retrieval Recall@5 (`0` RBAC/lifecycle leaks)** | `real_dev` (`60` ca): **`98.33%`** (`MRR 0.8333`); `real_val` (`40` ca): **`100.0%`** (`MRR 0.8104`); `synthetic_18`: **`100.0%`** (`MRR 1.000`); `critical_control_errors = 0` | **PASS** |
| **Live HTTP Invariants & New PR #81 Endpoints** | `/health` & `/ready` `200 OK` (`nosniff`, `DENY`, `X-Request-ID`); `O1` import bị chặn **`403`**; G1 Full CSV import (`93` passages accepted / `3` quarantined, `40` CFs accepted); `withdraw PV-001` đủ `10` trường (`0.024s <= 300s`, steward bị chặn `403`); `5/5` nhãn `KNW 07` + `/feedback/curation-export` (`auto_applied=False`, `k=5`); `/audit/cost-meter` trả `total_estimated_cost_vnd` | **PASS** |
| **Quy trình phát hành Git (`CKPA-101` / `CKPA-100`)** | Tag `v0.3.7-g2-rc` mới là lightweight tag cắt trên **`develop`** (`target_commitish: "develop"`), **`origin/main` vẫn ở `f30cdba` (`v0.3.6-g2-rc`)** (lệch 23 commits) và PR #81 còn thiếu lượt chạy live PG16 + Redis 7 | **BLOCKER_PROCESS** |

---

## 3. Bảng Kiểm kê 8 Nhóm Bằng chứng Nghiệm thu Cổng G2 (`G2-AC01..G2-AC08`)

| Tiêu chí G2 | Thẻ Jira liên quan | Hồ sơ / Bằng chứng hiện có trên `develop` (`88655ee`) | Trạng thái kiểm duyệt (`2026-12-09`) |
| :---: | :--- | :--- | :---: |
| **G2-AC01** | `CKPA-91` (`Done`), `CKPA-92` (`Done`), `CKPA-93`, `CKPA-102` (`Done`), `CKPA-105` (`Done`) | `uat/g2/ckpa-93/ckpa-93-vn01-workspace-ux-validation-report.md`, `uat/g2/ckpa-93/40_val_workspace_ux_evaluation.csv` (mới dừng bản khung PR #66) | **PENDING_LIVE_VAL** *(`[P4]` chạy ngay `40/40` VAL trên `v0.3.7-g2-rc`)* |
| **G2-AC02** | `CKPA-94` (`Done`), `CKPA-95`, `CKPA-96` (`Done`) | `data/g2/ckpa-96/CKPA-96_Kich_Ban_Va_Bien_Ban_Dien_Tap_Change_Impact_KNW04_KNW07.md` (`Done`, PR #84); `policy/g2/CKPA-95_Bien_Ban_Nghiem_Thu_Policy_Owner_WP05.md` | **PARTIAL** *(`CKPA-96` Done; `CKPA-95` PR #85 `CHANGES_REQUESTED` 5 lỗi)* |
| **G2-AC03** | `CKPA-97` (`Done`), `CKPA-98` (`Done`), `CKPA-99` (`Done`), `CKPA-114` (`Done`) | Supplier PR #58, #60 (`OPS 02` p95 <= 25s), #63 (`OPS 06`/`08` cap 1k/2k), #79/#80/#81 đã merge; `OPS05-002` PASS (`1.039s`) trên `CKPA-100` | **VERIFIED_PRE_MAIN** *(4/4 thẻ Jira Done; xác nhận PG16/Redis7 khi promote `main`)* |
| **G2-AC04** | `CKPA-100`, `CKPA-101`, `CKPA-106`, `CKPA-107`, `CKPA-108` | `100 Sealed V2` (`33180db`) đã khóa; `RUBRIC-G2-SEALED-V2.2` đã đồng ký đủ `[P2]`/`[P3]`/`[P5]` (PR #87, #89); `[P3]` đã pre-stage khung chấm & scorer `CKPA-108` (`5/5` tests PASS, PR #90) | **BLOCKED_GATE_OPEN** *(chờ `v0.3.7` promote `main`, `[P1]` cập nhật Risk Acceptance & `[P5]`/`[S4]` no-egress probe)* |
| **G2-AC05** | `CKPA-106`, `CKPA-108`, `CKPA-115` | Bộ chấm xác định `data/g2/ckpa-108/rubric_v22_scorer.py` sẵn sàng đo `Retrieval Recall@5 >= 90%` & tách bảng `80 Challenges` | **BLOCKED_BY_CKPA106** *(chờ `sanitized output` từ `[S4]`)* |
| **G2-AC06** | `CKPA-109` (`Done`), `CKPA-110`, `CKPA-111` | `uat/g2/ckpa-109/` (`Done`); `uat/g2/ckpa-110/` (Readiness Pack); `data/g2/ckpa-111/CKPA-111_Bang_Mau_So_Va_Doi_Chieu_Raw_vs_StaffUsed_G2.md` (PR #90) | **PARTIAL** *(`CKPA-109` Done; `CKPA-110`/`111` chờ `CKPA-106` & Drill Fallback)* |
| **G2-AC07** | `CKPA-103` (`Done`), `CKPA-104` (`Done`), `CKPA-116` (`Done`), `CKPA-118` | `security/g2/CKPA-103_*`, `CKPA-104_*`, `CKPA-116_*` (`Done`, PR #82); `governance/g2/P1_CKPA118_Phieu_Tien_Tham_Dinh_PO_Gate_G2.md` (PR #81) | **VERIFIED_PRE_G2** *(`P5` chốt 3/3 `Done`; `CKPA-118` chờ `[P1]`/`[S1]` đóng)* |
| **G2-AC08** | `CKPA-112` (`Done`), `CKPA-113`, `CKPA-117`, `CKPA-119` | `policy/g2/CKPA-112_*` (`Done`, PR #83); `uat/g2/ckpa-113/` (PR #80, còn `19/20` chờ ký thực hành); `CKPA-117` Readiness Pack (PR #86 + bản cập nhật `09/12`) | **PARTIAL** *(`CKPA-112` Done; `CKPA-113` quá hạn chờ `[P4]` ký `20/20`)* |

---

## 4. Sổ Nợ Kiểm Duyệt & Điều kiện Chặn Cổng G2 (Steward Audit Log — `2026-12-09`)

1. **Blocker Phát hành #1 — Quy trình promote `develop -> main` (`CKPA-101` / `CKPA-100`):** Bản `v0.3.7-g2-rc` (`3dd6052`) đã đạt kiểm thử kỹ thuật (`714` backend / `35` worker tests, `100/100` Layers 1–3, `0` DAT 05 Hold, Recall@5 `98.33%` DEV / `100%` VAL), nhưng mới là lightweight tag trên `develop`, chưa promote lên `main` và chưa cập nhật `CKPA-101` kèm kiểm chứng PG16/Redis 7 & manifest SHA-256.
2. **Blocker Mở cổng `sealed_100` #2 (`CKPA-100` / `CKPA-106`):** Sau khi có tag bất biến trên `main`, cần `[P1]` cập nhật phạm vi **Written Risk Acceptance** (từ `v0.3.6-g2-rc` sang `v0.3.7-g2-rc`) + chốt quyền Runner, và `[P5]` phối hợp `[S4]` duyệt + lưu bằng chứng **probe no-egress** ngay trên evaluator host.
3. **Blocker Bên Purchaser #3 — Các thẻ quá hạn không bị chặn bởi `CKPA-106`:**
   - **`CKPA-93`** (`[P4]`, quá hạn `02/12`): Chưa có PR chạy live `40/40` ca VAL trên `v0.3.7-g2-rc`.
   - **`CKPA-113`** (`[P4]`, quá hạn `04/12`): Chưa tổ chức phiên thực hành & ký điểm danh `20/20` Named Users.
   - **`CKPA-95`** (`[P2]`, quá hạn `01/12`): **PR #85** đang `CHANGES_REQUESTED` (5 lỗi ở `3a62d0d`), cần chạy lại 1 lần dứt điểm trên bản chốt cuối.
   - **`CKPA-118`** (`[P1]`, quá hạn `03/12`): Cần chốt đóng với `[S1]` (Reporter) và cập nhật đối soát mốc `v0.3.7-g2-rc`.

---

## 5. Xác nhận Steward (Giai đoạn Readiness Pack)

- **Knowledge & Data Steward (`[P3]`):** Trần Chí Kha (Jira: `Kha Trần Chí`) — **`PARTIAL_READY / PENDING_MAIN_TAG_AND_SEALED_EVAL`** (`2026-12-09`)
- **Điều kiện chuyển sang `FINAL_SUBMITTED_FOR_G2`:** Sau khi `v0.3.7-g2-rc` được promote lên `main` và hoàn tất toàn bộ `CKPA-93`, `CKPA-95`, `CKPA-106`, `CKPA-107`, `CKPA-108`, `CKPA-110`, `CKPA-111`, `CKPA-113`, `CKPA-115`, `[P3]` sẽ chạy lại `verify-corpus-sync` lần cuối, điền số liệu nghiệm thu chính thức vào tài liệu này và bàn giao bộ hồ sơ G2 hoàn chỉnh cho `[P1]` (`CKPA-119`).
