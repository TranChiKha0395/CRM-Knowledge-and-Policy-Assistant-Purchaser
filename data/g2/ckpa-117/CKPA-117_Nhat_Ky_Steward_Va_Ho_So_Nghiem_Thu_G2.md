# [G2][DEL 03] CKPA-117 — Nhật ký Steward, Đối soát Same Cleaned Corpus & Hồ sơ Nghiệm thu Cổng G2 (`G2-AC01..G2-AC08`)

- **Mã công việc (Jira):** `CKPA-117` (`RFP Mục 8` — Same Cleaned Corpus, `RFP Mục 9` — Gate G2, `DEL 02`, `DEL 03`)
- **Lịch sử GitHub:**
  - Bản khởi tạo Readiness Pack (`2026-12-06`): PR #86 (`data/CKPA-117-steward-g2-dossier-readiness`, merge `acd7c7b` vào `develop` & `e2c9505` vào `main`)
  - Bản cập nhật precheck `3dd6052` (`2026-12-09`): PR #91 (`data/CKPA-117-sync-v037-rc-readiness`, merge `c4b8417` vào `develop`)
  - Bản đồng bộ trạng thái Pre-Main & Re-tag `ea133c73` (`2026-12-11`): nhánh `data/CKPA-117-sync-g2-status-v037-ea133c73` (`base: develop` @ `0880e85`)
- **Người thực hiện (Assignee):** `[P3]` Trần Chí Kha (Jira: `Kha Trần Chí` — Knowledge & Data Steward, Policy Reviewer #2)
- **Đồng phối hợp (Collaborators):** `[S1]` Hoàng Tiến, `[S4]` Phạm Quý Hải, `[P1]` Vắn Mỹ Vân
- **Phạm vi:** Base Scope thuần túy (`O1 = OFF`, `0%` PII khách hàng thật, Chinese Wall tách biệt `sealed-eval-repo` khỏi `S1`/`S2`/`S3`/`S5`)
- **Ngày cập nhật gần nhất:** `2026-12-11`
- **Trạng thái hồ sơ (No-Mock / Fail-Closed):** **`PARTIAL_READY / PENDING_SEALED_EVAL_AND_FINAL_SIGNOFFS`** *(Đã xác minh `14/14 MATCH` SHA-256 `same cleaned corpus` trên đúng target build đóng băng mới `v0.3.7-g2-rc` @ `ea133c73` và đồng bộ toàn bộ tiến độ `19/30 Done` của Gate G2; tiếp tục giữ `In Progress` chờ Lệnh `GO` -> `CKPA-106`/`107`/`108`/`110A`/`111`/`115` và `15/20` chữ ký vận hành còn lại của `CKPA-113`)*

---

## 1. Xác nhận Đồng bộ Corpus Đã Làm Sạch (`RFP Mục 8` — `Same Cleaned Corpus`)

- **Công cụ xác minh:** `g2_metrics_auditor.py verify-corpus-sync` & `scripts/ci_corpus_sync_check.py` (chạy đối soát trực tiếp ngày `2026-12-11` trên bản đóng băng mới nhất)
- **Kho đối chiếu:**
  - **Purchaser Baseline Repo:** `TranChiKha0395/CRM-Knowledge-and-Policy-Assistant-Purchaser` (`develop` @ `0880e85`)
  - **Supplier Assistant Repo:** `Song-Nhat/CRM-Knowledge-and-Policy-Assistant` (**`v0.3.7-g2-rc`** trên `main` @ `ea133c73e796d31b566f33ac320c7f21388188c8`, PR #83/#84/#85, `25/25 CI PASS`; `git diff v0.3.6.1-g2-rc..v0.3.7-g2-rc -- data/` = `0` thay đổi)
- **Kết quả tổng hợp:** **`14/14 MATCH` (`0` mismatches — `PASS`)** — xác nhận thư viện tìm kiếm cơ sở (Baseline) và Assistant sử dụng chính xác cùng một bộ dữ liệu chính sách đã làm sạch (`same cleaned corpus`) cho G2 và chuẩn bị đo Effort 20 ngày G3.

| STT | Tệp dữ liệu chuẩn (`data/g1/...`) | SHA-256 (Purchaser = Supplier `ea133c73`) | Trạng thái |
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

## 2. Bảng Ánh xạ Re-tag Supplier & Truy vết Kiểm chứng Kỹ thuật (`2026-12-09` → `2026-12-11`)

Do Supplier cập nhật chuỗi PR #83/#84/#85 lên `main` và thực hiện re-tag vào `2026-12-10T20:10Z` (`2026-12-11 03:10 UTC+7`), bảng sau chốt **nguồn sự thật duy nhất về ánh xạ Tag / Commit SHA** cho toàn bộ hồ sơ Gate G2 trong repo Bên Mua (tránh hiểu nhầm khi đối chiếu các log lịch sử ngày `09/12` và `10/12`):

| Mốc Tag hiện hành (Supplier) | Full Commit SHA | Nhánh / PR | Vai trò trong Hồ sơ Nghiệm thu Gate G2 | Trạng thái |
| :--- | :--- | :--- | :--- | :---: |
| **`v0.3.7-g2-rc`** *(Latest)* | `ea133c73e796d31b566f33ac320c7f21388188c8` | `main` (PR #83/#84/#85, `25/25 CI PASS`) | **Target build chính thức cho `CKPA-100` / `CKPA-106`** (`100 Sealed` + `80 Challenges`) theo Written Risk Acceptance v2.0 (PR #96); `[S2]` đã bàn giao đủ 6 artifact + SHA-256 + log runner `8/8 PASSED` (`#10515`); Corpus Sync `14/14 MATCH`. | **ACTIVE_G2_TARGET** |
| **`v0.3.6.1-g2-rc`** *(re-tag từ `v0.3.7-g2-rc` cũ)* | `f1e51191203e9142bf54148af5a2fb0da2d241b1` | `main` (PR #81/#82) | **Baseline thực thi live ngày `10/12`** của `CKPA-95` (PR #85), `CKPA-93` (PR #93), `CKPA-110` Phần B (PR #94 — đã được `[P1]` ghi nhận hợp lệ tại `#10508`), và `CKPA-113` Blocker #2 (PR #95). **KHÔNG** dùng chạy `sealed_100`. | **HISTORICAL_VERIFIED** |
| *(Precheck trên `develop` ngày `09/12`)* | `3dd60521f796f4cf648d83ab5012b077d3c3554f` | `develop` (PR #81) | Mốc chạy precheck tiền-Sealed độc lập của `[P3]` lưu tại [`v037_rc_steward_precheck.log`](./v037_rc_steward_precheck.log) (`714` backend / `35` worker tests, `100/100` Layers 1–3, `0` DAT 05 Hold, Recall@5 `98.33%` DEV / `100%` VAL). | **SUPERSEDED_BY_MAIN** |
| **`v0.3.6-g2-rc`** *(cũ)* | `f30cdba45d79d9db5123395f6b4921112fcc39bb` | `main` (cũ) | Bị loại khỏi phạm vi G2 do lỗi P0 `Issue #78` (`80/100` DAT 05 Hold — đã khắc phục từ PR #81). | **DEPRECATED** |

### Tóm tắt kiểm chứng kỹ thuật Steward (`v037_rc_steward_precheck.log` + đối soát `ea133c73`)
- **Kiểm chứng tiền-Sealed (`2026-12-09`, [`v037_rc_steward_precheck.log`](./v037_rc_steward_precheck.log), `0%` dữ liệu Sealed):** `ruff check` (`0` lỗi), `mypy src` (`96` files, `0` lỗi), `714` backend / `35` worker tests PASS; `100/100` ca DEV+VAL vượt L1–L3 (`0` DAT 05 Hold); Layer A Recall@5 `98.33%` (`real_dev`), `100.0%` (`real_val`), `100.0%` (`synthetic_18`), `0` critical errors; xác minh live `/health`, `/ready`, `O1 -> HTTP 403`, `withdraw PV-001` `0.024s <= 300s`, `5/5` nhãn `KNW 07` (`auto_applied=False`), `/audit/cost-meter`.
- **Cập nhật đối soát trên `ea133c73` (`2026-12-11`):** Đã giải quyết hoàn toàn Blocker phát hành `develop -> main` (PR #85 đã hợp nhất lên `main` với `25/25 CI PASS`), xác minh lại `verify-corpus-sync` đạt **`14/14 MATCH` (`0` mismatches)**, và kiểm chứng 4 lớp + merge Written Risk Acceptance v2.0 (PR #96, `0880e85`).

---

## 3. Bảng Kiểm kê 8 Nhóm Bằng chứng Nghiệm thu Cổng G2 (`G2-AC01..G2-AC08` — Cập nhật `2026-12-11`)

Tổng tiến độ Jira `CKPA-85`: **`19/30 Done`**, còn **`11` thẻ mở** (`8 In Progress`: `CKPA-100`, `106`, `107`, `108`, `110`, `111`, `113`, `117`; `3 To Do`: `CKPA-115`, `119`, `120`).

| Tiêu chí G2 | Thẻ Jira liên quan | Hồ sơ / Bằng chứng hiện có trên `develop` (`0880e85`) | Trạng thái kiểm duyệt (`2026-12-11`) |
| :---: | :--- | :--- | :---: |
| **G2-AC01** | `CKPA-91` (`Done`), `CKPA-92` (`Done`), `CKPA-93` (`Done`), `CKPA-102` (`Done`), `CKPA-105` (`Done`) | `uat/g2/ckpa-93/ckpa-93-vn01-workspace-ux-validation-report.md`, `uat/g2/ckpa-93/40_val_workspace_ux_evaluation.csv`, `ckpa93_live_40_val_execution.log` + 3 JSON + 8 ảnh UI (PR #93, `647fcf7`, `40/40` Val live, `33/40 = 82.5%`, `p95 = 3.15s`) | **DONE (`5/5` thẻ Done)** *(chạy trên `f1e5119`; UX-BUG-01..02 theo dõi vào G3)* |
| **G2-AC02** | `CKPA-94` (`Done`), `CKPA-95` (`Done`), `CKPA-96` (`Done`) | `data/g2/ckpa-96/CKPA-96_Kich_Ban_Va_Bien_Ban_Dien_Tap_Change_Impact_KNW04_KNW07.md` (`Done`, PR #84); `policy/g2/CKPA-95_Bien_Ban_Nghiem_Thu_Policy_Owner_WP05.md` + `ckpa95_wp05_rc_verification.log` (`715 passed`) + 2 JSON + 4 ảnh UI (`Done`, PR #85 `3793488`) | **DONE (`3/3` thẻ Done)** *(nhờ `[P2]` dọn dòng 94 `PENDING_SIGNOFF` trước khi lên `main`, `#10517`)* |
| **G2-AC03** | `CKPA-97` (`Done`), `CKPA-98` (`Done`), `CKPA-99` (`Done`), `CKPA-114` (`Done`) | Supplier PR #58, #60 (`OPS 02` p95 <= 25s), #63 (`OPS 06`/`08` cap 1k/2k), #79..#85 (`25/25 CI PASS` trên `main @ ea133c73`); `OPS05-002` PASS (`1.039s`) | **DONE (`4/4` thẻ Done)** |
| **G2-AC04** | `CKPA-101` (`Done`), `CKPA-100`, `CKPA-106`, `CKPA-107`, `CKPA-108` | `100 Sealed V2` (`33180db`) đã khóa; `RUBRIC-G2-SEALED-V2.2` đồng ký `[P2]`/`[P3]`/`[P5]` (PR #87, #89); `[P3]` pre-stage scorer `CKPA-108` (`5/5` tests PASS, PR #90); `governance/g2/P1_CKPA100_106_Written_Risk_Acceptance_G2_v037.md` (PR #96 `0880e85`, `Lệnh GO: PENDING`); `[S2]` bàn giao 6 artifact + SHA-256 + runner `8/8 PASSED` (`#10515`) | **PENDING_GO_ORDER** *(chờ `[S4]`/`[P5]` xác nhận runner + probe no-egress trên evaluator host → `[P1]` phát Lệnh `GO`)* |
| **G2-AC05** | `CKPA-106`, `CKPA-108`, `CKPA-115` | Bộ chấm xác định `data/g2/ckpa-108/rubric_v22_scorer.py` (`5/5` tests PASS) sẵn sàng đo `Retrieval Recall@5 >= 90%` & tách bảng `80 Challenges` | **BLOCKED_BY_CKPA106** *(chờ `sanitized output` từ `[S4]` trên `ea133c73`)* |
| **G2-AC06** | `CKPA-109` (`Done`), `CKPA-110`, `CKPA-111` | `uat/g2/ckpa-109/` (`Done`); `uat/g2/ckpa-110/` Phần B Manual Fallback Drill **PASS 100%** (PR #94 `74c972b`, `[P1]` ký duyệt `#10508`), Phần A (`100/100` dòng `PENDING_S4_OUTPUT`); `data/g2/ckpa-111/CKPA-111_Bang_Mau_So_Va_Doi_Chieu_Raw_vs_StaffUsed_G2.md` (PR #90) | **PARTIAL** *(`CKPA-109` Done & `CKPA-110B` PASS; `CKPA-110A`/`111` chờ `CKPA-106`)* |
| **G2-AC07** | `CKPA-103` (`Done`), `CKPA-104` (`Done`), `CKPA-116` (`Done`), `CKPA-118` (`Done`) | `security/g2/CKPA-103_*`, `CKPA-104_*`, `CKPA-116_*` (`Done`, PR #82); `governance/g2/P1_CKPA118_Phieu_Tien_Tham_Dinh_PO_Gate_G2.md` (`Done`) | **DONE (`4/4` thẻ Done)** |
| **G2-AC08** | `CKPA-112` (`Done`), `CKPA-113`, `CKPA-117`, `CKPA-119` | `policy/g2/CKPA-112_*` (`Done`, PR #83); `uat/g2/ckpa-113/` Blocker #2 (`6/6` học phần + `20/20` IAM live) **APPROVED** (PR #95 `5c4bcf9`, `[P1]` `#10509`) + đã đủ **`5/5` Rep Users** ký trên Jira (`P4`, `P3`, `P1`, `P2`, `P5`); `CKPA-117` đang đồng bộ Pre-Main | **PARTIAL** *(`CKPA-112` Done; `CKPA-113` còn `15/20` chữ ký `SN-USR-06..20` & dọn 4 điểm `#10518`)* |

---

## 4. Sổ Nợ Kiểm Duyệt & Điều kiện Chặn Cổng G2 (Steward Audit Log — `2026-12-11`)

1. **Blocker Mở cổng `sealed_100` (`CKPA-100` → `CKPA-106` — Đường găng chính):**
   - Đã hoàn tất: Written Risk Acceptance v2.0 (PR #96 `0880e85`), Blocker #4 PR #82 (`RESOLVED`), bộ 6 artifact + SHA-256 + log runner `8/8 PASSED` trên `ea133c73` (`[S2]` `#10515`).
   - Còn thiếu để `[P1]` ban hành Lệnh `GO` tách biệt: `[S4]` & `[P5]` xác nhận đối chiếu runner `RUBRIC-G2-SEALED-V2.2` (fixture không sealed) và hoàn tất bằng chứng **xác minh evaluator host + probe chặn egress/telemetry thực tế trên chính evaluator host**.
2. **Chuỗi chấm điểm & đối chiếu sau `CKPA-106`:**
   - Ngay khi `[S4]` bàn giao `sanitized output` (tách riêng `100 Sealed` vs `80 Challenges`), kích hoạt song song `CKPA-107` (`[P2]`), `CKPA-108` (`[P3]`), `CKPA-110` Phần A (`[P4]` + 5 Rep Users), tiếp theo `CKPA-111` (`[P3]`), `CKPA-115` (`[S4]`), chốt `CKPA-117` (`[P3]`) và trình `[P1]` ký Gate G2 (`CKPA-119`).
3. **Blocker không phụ thuộc `CKPA-106` (`CKPA-113` — `G2-AC08`):**
   - Thu đủ `15/20` chữ ký thật còn lại của nhóm Named Users vận hành (`SN-USR-06..20`) và mở PR cập nhật ma trận `20/20` (đã đủ `5/5` Rep Users ký trên Jira).
4. **Hạng mục dọn gọn Pre-Main trên `develop` (đã ghi nhận Jira ngày `2026-12-11`):**
   - `CKPA-95` (`#10517`, `[P2]`): Cập nhật dòng 94 `CKPA-95_Bien_Ban_Nghiem_Thu_Policy_Owner_WP05.md` từ `PENDING_SIGNOFF` sang đã đối soát (`PR #85 @ 3793488`) + chú thích re-tag `f1e5119` (`v0.3.6.1-g2-rc`).
   - `CKPA-113` (`#10518`, `[P4]`): Đồng bộ `RBAC_Role` của `p1-my-van` (`policy_owner`/`reader`), sửa `5 học phần` → `6 học phần` trên 19 dòng CSV, bổ sung giải trình tách bạch 20 tài khoản seed `G1_NAMED_USERS_DIRECTORY` vs 20 học viên `SN-USR-01..20` (`0% S1–S5`), cập nhật 5/20 chữ ký Rep Users đã có và chú thích `f1e5119` (`v0.3.6.1-g2-rc`).

---

## 5. Xác nhận Steward (Giai đoạn Readiness & Pre-Main Sync)

- **Knowledge & Data Steward (`[P3]`):** Trần Chí Kha (Jira: `Kha Trần Chí`) — **`PARTIAL_READY / PENDING_SEALED_EVAL_AND_FINAL_SIGNOFFS`** (`2026-12-11`)
- **Điều kiện chuyển sang `FINAL_SUBMITTED_FOR_G2`:** Sau khi hoàn tất `CKPA-106`, `CKPA-107`, `CKPA-108`, `CKPA-110` Phần A, `CKPA-111`, `CKPA-113` (`20/20` chữ ký thật) và `CKPA-115`, `[P3]` sẽ chạy lại `verify-corpus-sync` lần cuối, điền số liệu nghiệm thu chính thức vào tài liệu này và bàn giao bộ hồ sơ G2 hoàn chỉnh cho `[P1]` (`CKPA-119`).
