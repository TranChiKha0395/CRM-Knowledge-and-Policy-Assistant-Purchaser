# [G2][DEL 03] CKPA-117 — Nhật ký Steward, Đối soát Same Cleaned Corpus & Hồ sơ Nghiệm thu Cổng G2 (`G2-AC01..G2-AC08`)

- **Mã công việc (Jira):** `CKPA-117` (`RFP Mục 8` — Same Cleaned Corpus, `RFP Mục 9` — Gate G2, `DEL 02`, `DEL 03`)
- **GitHub Branch:** `data/CKPA-117-steward-g2-dossier-readiness` (`base: develop` @ `99ee340`)
- **Người thực hiện (Assignee):** `[P3]` Trần Chí Kha (Jira: `Kha Trần Chí` — Knowledge & Data Steward, Policy Reviewer #2)
- **Đồng phối hợp (Collaborators):** `[S1]` Hoàng Tiến, `[S4]` Phạm Quý Hải, `[P1]` Vắn Mỹ Vân
- **Phạm vi:** Base Scope thuần túy (`O1 = OFF`, `0%` PII khách hàng thật, Chinese Wall tách biệt `sealed-eval-repo` khỏi `S2`/`S3`)
- **Ngày lập bản Readiness Pack:** `2026-12-06`
- **Trạng thái hồ sơ (No-Mock / Fail-Closed):** **`PARTIAL_READY / PENDING_V034_AND_SEALED_EVAL`** *(Đã hoàn tất đối soát `14/14` SHA-256 `same cleaned corpus` và kiểm kê các hồ sơ G2 đã chốt trên `develop`; giữ trạng thái chờ đối với các hạng mục kiểm định độc lập đang bị chặn bởi `Supplier Issue #73` -> tag `v0.3.4-g2-rc` -> `CKPA-106`/`108`/`110`/`111`)*

---

## 1. Xác nhận Đồng bộ Corpus Đã Làm Sạch (`RFP Mục 8` — `Same Cleaned Corpus`)

- **Công cụ xác minh:** `g2_metrics_auditor.py verify-corpus-sync` & `scripts/ci_corpus_sync_check.py` (chạy live ngày `2026-12-06`)
- **Kho đối chiếu:**
  - **Purchaser Baseline Repo:** `TranChiKha0395/CRM-Knowledge-and-Policy-Assistant-Purchaser` (`develop` @ `99ee340`)
  - **Supplier Assistant Repo:** `Song-Nhat/CRM-Knowledge-and-Policy-Assistant` (`v0.3.3-g2-rc` / `origin/develop` @ `7bb493c`)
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

## 2. Bảng Kiểm kê 8 Nhóm Bằng chứng Nghiệm thu Cổng G2 (`G2-AC01..G2-AC08`)

| Tiêu chí G2 | Thẻ Jira liên quan | Hồ sơ / Bằng chứng hiện có trên `develop` (`99ee340`) | Trạng thái kiểm duyệt (`2026-12-06`) |
| :---: | :--- | :--- | :---: |
| **G2-AC01** | `CKPA-91`, `CKPA-92`, `CKPA-93`, `CKPA-102`, `CKPA-105` | `uat/g2/ckpa-93/ckpa-93-vn01-workspace-ux-validation-report.md`, `uat/g2/ckpa-93/40_val_workspace_ux_evaluation.csv` | **PENDING_LIVE_VAL** *(chờ `v0.3.4-g2-rc` chạy 40/40 VAL)* |
| **G2-AC02** | `CKPA-94`, `CKPA-95`, `CKPA-96` | `data/g2/ckpa-96/CKPA-96_Kich_Ban_Va_Bien_Ban_Dien_Tap_Change_Impact_KNW04_KNW07.md` (`Done`, PR #84); `policy/g2/CKPA-95_Bien_Ban_Nghiem_Thu_Policy_Owner_WP05.md` | **PARTIAL** *(`CKPA-96` Done; `CKPA-95` PR #85 chờ `v0.3.4-g2-rc`)* |
| **G2-AC03** | `CKPA-97`, `CKPA-98`, `CKPA-99`, `CKPA-114` | Supplier PR #58, #60 (`OPS 02` p95 <= 25s), #63 (`OPS 06`/`08` cap 1k/2k) đã merge; `OPS05-002` PASS (`1.039s`) trên `CKPA-100` | **PARTIAL** *(cần xác nhận lại trên `v0.3.4-g2-rc` sau sửa Issue #73)* |
| **G2-AC04** | `CKPA-100`, `CKPA-101`, `CKPA-106`, `CKPA-107`, `CKPA-108` | `100 Sealed V2` (`33180db`) đã được `[P1]` authorize; `[P3]` đã bàn giao Rubric & Protocol trên `CKPA-100` | **BLOCKED_BY_ISSUE_73** *(chờ `v0.3.4-g2-rc` -> `CKPA-106`/`107`/`108`)* |
| **G2-AC05** | `CKPA-106`, `CKPA-108`, `CKPA-115` | Chờ kết quả `Retrieval Recall@5 >= 90%` trên `sealed subset with approved applicable evidence` | **BLOCKED_BY_ISSUE_73** *(chờ `CKPA-106`/`108`/`115`)* |
| **G2-AC06** | `CKPA-109`, `CKPA-110`, `CKPA-111` | `uat/g2/ckpa-109/ckpa-109-5-rep-users-and-uat-fallback-scenario.md` (`Done`); `uat/g2/ckpa-110/ckpa-110-5users-usefulness-and-fallback-drill-report.md` (Readiness Pack) | **PARTIAL** *(`CKPA-109` Done; `CKPA-110`/`111` chờ live `v0.3.4-g2-rc`)* |
| **G2-AC07** | `CKPA-103`, `CKPA-104`, `CKPA-116`, `CKPA-118` | `security/g2/CKPA-103_Lap_Luan_Phan_Loai_AI_Va_Ho_So_Annex_F_G2.md`, `security/g2/CKPA-104_Ho_So_Ky_Duyet_Pre_G2_SEC03_07_08.md`, `security/g2/CKPA-116_Bo_Van_Ban_Ky_Duyet_Phap_Ly_Pre_G2_Final.md`, `governance/g2/P1_CKPA118_Phieu_Tien_Tham_Dinh_PO_Gate_G2.md` | **VERIFIED_PRE_G2** *(`CKPA-103`/`104`/`116` Done; `CKPA-118` đã merge PR #81)* |
| **G2-AC08** | `CKPA-112`, `CKPA-113`, `CKPA-117`, `CKPA-119` | `policy/g2/CKPA-112_Bien_Ban_Hoan_Tat_Dao_Tao_Policy_Owner_G2-AC08.md` (`Done`, PR #83); `uat/g2/ckpa-113/ckpa-113-training-and-signoff-report.md` (PR #80) | **PARTIAL** *(`CKPA-112` Done; `CKPA-113` chờ ký thực hành 20/20; `CKPA-117`/`119` chờ chốt cuối G2)* |

---

## 3. Sổ Nợ Kiểm Duyệt & Điều kiện Chặn Cổng G2 (Steward Audit Log)

1. **Blocker Kỹ thuật #1 — `Supplier Issue #73` (`CKPA-101`):** Bản `v0.3.3-g2-rc` / `develop` (`7bb493c`) chưa vượt qua kiểm thử live pipeline `/answer` (`0/100` DEV+VAL) và Frontend Auth (`401`). Bắt buộc chờ Supplier khắc phục `P0-1..P0-4` và đóng tag **`v0.3.4-g2-rc`**.
2. **Blocker Quy trình #2 — `CKPA-93` & `CKPA-95`:** `CKPA-93` chưa có PR thực thi live `40/40` VAL (đã reopen `In Progress` theo Fail-Closed); `CKPA-95` PR #85 đang `CHANGES_REQUESTED` chờ chạy lại độc lập trên `v0.3.4-g2-rc`.
3. **Blocker Kiểm định Độc lập #3 — `CKPA-100` / `CKPA-106` -> `CKPA-107` / `CKPA-108` / `CKPA-111` / `CKPA-115`:** Chờ `[P2]` đồng ký Rubric trên `CKPA-100`, `[P4]`/`[P5]` hoàn tất bàn giao checklist cho `[S4]`, và có tag `v0.3.4-g2-rc` để thực thi lượt chạy độc lập `100 Sealed V2` + `80 Challenges`.

---

## 4. Xác nhận Steward (Giai đoạn Readiness Pack)

- **Knowledge & Data Steward (`[P3]`):** Trần Chí Kha (Jira: `Kha Trần Chí`) — **`PARTIAL_READY / PENDING_FINAL_G2_EVAL`** (`2026-12-06`)
- **Điều kiện chuyển sang `FINAL_SUBMITTED_FOR_G2`:** Sau khi `v0.3.4-g2-rc` được phát hành và hoàn tất các thẻ `CKPA-93`, `CKPA-95`, `CKPA-106`, `CKPA-107`, `CKPA-108`, `CKPA-110`, `CKPA-111`, `CKPA-113`, `CKPA-115`, `[P3]` sẽ chạy lại `verify-corpus-sync` lần cuối, cập nhật đủ số liệu chốt vào tài liệu này và nộp bộ hồ sơ G2 hoàn chỉnh cho `[P1]` (`CKPA-119`).
