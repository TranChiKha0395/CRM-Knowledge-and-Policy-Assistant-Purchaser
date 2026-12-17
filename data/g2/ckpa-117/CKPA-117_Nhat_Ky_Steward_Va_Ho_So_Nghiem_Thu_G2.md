# [G2][DEL 03] CKPA-117 — Nhật ký Steward, Đối soát Same Cleaned Corpus & Hồ sơ Nghiệm thu Cổng G2 (`G2-AC01..G2-AC08`)

- **Mã công việc (Jira):** `CKPA-117` (`RFP Mục 8` — Same Cleaned Corpus, `RFP Mục 9` — Gate G2, `DEL 02`, `DEL 03`)
- **Lịch sử GitHub:**
  - Bản khởi tạo Readiness Pack (`2026-12-06`): PR #86 (`data/CKPA-117-steward-g2-dossier-readiness`, merge `acd7c7b` vào `develop` & `e2c9505` vào `main`)
  - Bản cập nhật precheck `3dd6052` (`2026-12-09`): PR #91 (`data/CKPA-117-sync-v037-rc-readiness`, merge `c4b8417` vào `develop`)
  - Bản đồng bộ trạng thái Pre-Main & Re-tag `0a095672` (`2026-12-11`): PR #97 (`data/CKPA-117-sync-g2-status-v037-ea133c73`, merge `98ce1a5` vào `develop`)
  - Bản đồng bộ Layer A `NOT G2 PASS` & Target `51951488` (`2026-12-12`): PR #101 (`data/CKPA-117-sync-v0372-51951488-layer-a-status`, merge `72bdab3` vào `develop`)
  - Bản chốt đóng băng cuối **`v0.3.7.8-g2-rc` + `Errata v2.2` theo Hướng B (`2026-12-17`)**: nhánh `data/CKPA-108-111-117-g2-final-v0378-errata-v22` (`base: develop` @ `e5cc5d2`)
- **Người thực hiện (Assignee):** `[P3]` Trần Chí Kha (Jira: `Kha Trần Chí` — Knowledge & Data Steward, Policy Reviewer #2)
- **Đồng phối hợp (Collaborators):** `[S1]` Hoàng Tiến, `[S4]` Phạm Quý Hải, `[P1]` Vắn Mỹ Vân, `[P5]` Nguyễn Anh Khoa
- **Phạm vi:** Base Scope thuần túy (`O1 = OFF`, `0%` PII khách hàng thật, Chinese Wall tách biệt `sealed-eval-repo` khỏi `S2`/`S3`/`S5`)
- **Ngày chốt hồ sơ:** `2026-12-17`
- **Trạng thái hồ sơ (No-Mock / Fail-Closed):** **`FINAL_SUBMITTED_FOR_G2_OPTION_B`** *(Đã xác minh `14/14 MATCH` SHA-256 `same cleaned corpus` trên mốc đóng băng cuối **`v0.3.7.8-g2-rc`** @ `05afd7cad0f635489ba3ebe3cfbc69566db5567a` với `git diff 51951488..05afd7ca -- data/` = `0` thay đổi; đã ghi nhận đủ 03 mã SHA-256 canonical của **`Errata v2.2`** (`sealed-eval-repo @ 3d9f70666cb3bedce55076be75473d83c8dc8c85`), kết quả `CKPA-100`/`CKPA-106` **`Done`** theo **Hướng B** (`#10650–#10655`, Written Scope Waiver `#10652`), đối soát độc lập `CKPA-108` (`PASS_LAYER_A_ONLY`) và đóng gói `QEI-02 VERIFIED` tại `CKPA-183`)*

---

## 1. Xác nhận Đồng bộ Corpus Đã Làm Sạch (`RFP Mục 8` — `Same Cleaned Corpus`)

- **Công cụ xác minh:** `g2_metrics_auditor.py verify-corpus-sync` & `scripts/ci_corpus_sync_check.py` (chạy đối soát trực tiếp ngày `2026-12-17` trên mốc đóng băng cuối Gate G2)
- **Kho đối chiếu:**
  - **Purchaser Baseline Repo:** `TranChiKha0395/CRM-Knowledge-and-Policy-Assistant-Purchaser` (`develop` @ `e5cc5d2`)
  - **Supplier Assistant Repo:** `Song-Nhat/CRM-Knowledge-and-Policy-Assistant` (**`v0.3.7.8-g2-rc`** trên `main` @ `05afd7cad0f635489ba3ebe3cfbc69566db5567a`; `git diff 51951488..05afd7ca -- data/` = **`0` tệp thay đổi** xuyên suốt từ `v0.3.7.2-g2-rc` đến `v0.3.7.8-g2-rc`)
- **Kết quả tổng hợp:** **`14/14 MATCH` (`0` mismatches — `PASS`)** — xác nhận thư viện tìm kiếm cơ sở (Baseline) và Assistant sử dụng chính xác cùng một bộ dữ liệu chính sách đã làm sạch (`same cleaned corpus`) cho nghiệm thu Gate G2 và sẵn sàng bước sang 20 ngày giám sát Pilot G3.

| STT | Tệp dữ liệu chuẩn (`data/g1/...`) | SHA-256 (Purchaser = Supplier `05afd7ca`) | Trạng thái |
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

## 2. Mốc Đóng băng Chính thức Gate G2 (`v0.3.7.8-g2-rc` + `Errata v2.2` — Hướng B)

### 2.1. Ánh xạ Target Build & Bộ dữ liệu Kiểm định Độc lập

| Thành phần đóng băng | Định danh / Commit SHA | Mã băm `SHA-256` Canonical / Chứng thực | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Supplier Target Build (Chính thức)** | `v0.3.7.8-g2-rc` (`main` @ `05afd7cad0f635489ba3ebe3cfbc69566db5567a`) | Bi-Encoder ONNX `vietnamese-embedding` (`model_int8.onnx`, SHA-256 `bdaca4ffe4f42fece6c86a675476aa605e935d091b11757ca9215123d7efc666`, `CPUExecutionProvider`, `--network none`, `0` Egress) | **FROZEN_FINAL_G2** |
| **Sealed Eval Repo (`Errata v2.2`)** | `ckpa-dev-val-eval/sealed-eval-repo` (`main` @ `3d9f70666cb3bedce55076be75473d83c8dc8c85`, PR #3 `MERGED`) | ACL: `MYMY-278 = read`, `TranChiKha0395 = read`, `quyhai-icloud = admin`, `S2/S3/S5 = DENY` | **VERIFIED** |
| **`sealed_100.csv` (`Errata v2.2`)** | `100` ca (`100/100` usable, mẫu số `100`) | `88e1e953da39cbaee27af71dc3e7fcef1d865c820e6cfb77be4937e48c44e9fc` | **100% MATCH** |
| **`80_constructed_challenges_standardized.json`** | `80` ca (`40` System-Wide + `4x10` VN 02) | `6b80d4ca4c8c4d299690780252ba4bc9b200f120de1eedce9836607977c233a6` | **100% MATCH** |
| **`80_constructed_challenges_standardized.csv`** | `80` ca (mẫu số `64` + `16` control) | `d692a7a9d1ce41ee938c556dd4f0ec0fc2c7a256946cde3cad0a5800c6db5089` | **100% MATCH** |
| **Gói bằng chứng Sanitized (`CKPA-106`)** | `CKPA-106_LayerA_sanitized_evidence_v0.3.7.8_errata_v2.2_2026-12-17.zip` | `7ef5a61e6e1069027dd0f9b335dc8a3fd7fcf8638cf4bd4122b55bd6065d4816` (`14,869` B, `0%` Raw/PII) | **VERIFIED** |
| **Báo cáo RFP Layer A (`CKPA-100`/`106`)** | `CKPA-100_106_LayerA_RFP_Report_v0.3.7.8_Errata_v2.2_2026-12-17.md` | `b7eaa25aed565e9557e43cc3244c5c87f3d8d6f1c3251446c549c0bce2b418eb` (`11,186` B) | **VERIFIED** |
| **Gói Aggregate QEI-02 (`CKPA-183`)** | `CKPA_QEI02_Errata_v2_2_Aggregate_Sanitized_20261217.zip` (`[S4]` chốt `17/12 11:46`) | `8c2faea26ffde1b3969e0e791c04e5bd95f3742e0584c450522929b627771c5a` (gỡ `RECORDED_ONLY -> VERIFIED`) | **VERIFIED** |

### 2.2. Chuỗi Tiến hóa Tag Supplier (`2026-12-09` -> `2026-12-17`)

| Mốc Tag (Supplier) | Full Commit SHA | Vai trò trong Hồ sơ Gate G2 | Trạng thái |
| :--- | :--- | :--- | :---: |
| **`v0.3.7.8-g2-rc`** *(Final G2 Freeze)* | `05afd7cad0f635489ba3ebe3cfbc69566db5567a` | **Mốc chốt chính thức Gate G2 theo Hướng B (`#10650–#10655`)**: `Spec 021` Vietnamese ONNX INT8 offline (`--network none`, `0` Egress), `sealed_100` Recall@5 = **`95.00%`** (`MRR = 0.8768`, `CC = 0`), `challenges_80` Recall@5 = **`95.31%`** (`61/64`, `Hit@8 = 100.00%`, `CC = 0`), Corpus Sync **`14/14 MATCH`**. Dừng phát hành `v0.3.7.9-g2-rc`. | **FINAL_G2_PASS_OPTION_B** |
| **`v0.3.7.3`..`v0.3.7.7-g2-rc`** | Các tag trung gian (`12/13`–`12/15`) | Chuỗi cải tiến retrieval & Written Risk Acceptance trung gian (`PR #103/#104/#105` trên Purchaser); giữ nguyên lịch sử bất biến. | **SUPERSEDED_IMMUTABLE** |
| **`v0.3.7.2-g2-rc`** | `51951488dd9dbbb8e78a328bdee1d9f0e713a140` | Mốc đối soát Corpus Sync PR #101 (`14/14 MATCH`); giữ `HOLD` trước đó do giới hạn RAM host `HAI` cho local LLM generator. | **SUPERSEDED_IMMUTABLE** |
| **`v0.3.7.1-g2-rc`** / **`v0.3.7-g2-rc`** | `0a095672...` / `ea133c73...` | Mốc chạy Layer A đầu (`NOT G2 PASS`) & bản trung gian trước PR #86/#87. | **SUPERSEDED_IMMUTABLE** |
| **`v0.3.6.1-g2-rc`** | `f1e51191203e9142bf54148af5a2fb0da2d241b1` | Baseline thực thi live ngày `10/12` của `CKPA-93` (40 ca Val), `CKPA-95` (WP05), `CKPA-110` Phần B (`[P1]` duyệt `#10508`), `CKPA-113` Blocker #2. | **HISTORICAL_VERIFIED** |
| *(Precheck `develop` `09/12`)* | `3dd60521f796f4cf648d83ab5012b077d3c3554f` | Mốc chạy precheck tiền-Sealed độc lập của `[P3]` lưu tại [`v037_rc_steward_precheck.log`](./v037_rc_steward_precheck.log) (`714` backend / `35` worker tests PASS). | **SUPERSEDED_BY_MAIN** |

---

## 3. Bảng Kiểm kê 8 Nhóm Bằng chứng Nghiệm thu Cổng G2 (`G2-AC01..G2-AC08` — Chốt `2026-12-17`)

- **Quyết định Phạm vi Hướng B (Written Scope Waiver `#10652` của `[P1]` & `#10650/#10651` của `[P5]`, chốt `#10655` của `[S1]`):** Bảo toàn tuyệt đối `--network none` / `0` Egress trên `sealed_100` (`Layer B = HOLD`, `O1 = OFF`, không chạy lại `OPS05-002` đã PASS); nghiệm thu Gate G2 theo **Layer A (`retrieval_only`) + `OPS05-002` + bằng chứng E2E non-sealed (`CKPA-93` & `CKPA-110` Phần B)**; giữ minh bạch `05` chỉ số E2E trên `sealed_100` ở trạng thái **`null / deferred`** (No-Mock) và theo dõi E2E thực tế trong 20 ngày Pilot G3.

| Tiêu chí G2 | Thẻ Jira liên quan | Hồ sơ / Bằng chứng chốt trên `develop` | Trạng thái (`2026-12-17`) |
| :---: | :--- | :--- | :---: |
| **G2-AC01** | `CKPA-91`..`93`, `102`, `105` (đều `Done`) | `uat/g2/ckpa-93/` (PR #93 `647fcf7`: `40/40` Val live, `33/40 = 82.5% >= 80%`, `p95 = 3.15s`, `O1 = OFF`; `5` tinh chỉnh UX defer sang Pre-G3 theo `CKPA-183`). | **DONE (`5/5` Done)** |
| **G2-AC02** | `CKPA-94`, `CKPA-95`, `CKPA-96` (đều `Done`) | `data/g2/ckpa-96/` (PR #84); `policy/g2/CKPA-95_*` (`715 passed`, PR #85 & PR #100 `a9055b2f`). | **DONE (`3/3` Done)** |
| **G2-AC03** | `CKPA-97`, `CKPA-98`, `CKPA-99`, `CKPA-114` (đều `Done`) | Supplier `v0.3.7.8-g2-rc` (`05afd7ca`); `OPS05-002` PASS (`1.039s`); benchmark `OPS 02` với LLM thật được ghi nhận defer sang Pre-G3 (`BUG-05` trong `CKPA-183`). | **DONE (`4/4` Done)** |
| **G2-AC04** | `CKPA-101` (`Done`), `CKPA-100` (`Done`), `CKPA-106` (`Done`), `CKPA-107`, `CKPA-108` | `sealed_100` (`Errata v2.2 @ 3d9f7066`): **`Recall@5 = 95.00%`** (`95/100`), `Hit@8 = 97.00%`, `MRR = 0.8768`, **`CC = 0`**; `[P3]` chạy `rubric_v22_scorer.py --layer-a-only` đối soát khớp `100%` tại [`data/g2/ckpa-108/CKPA-108_Bien_Ban_Cham_Diem_Reviewer2_Applicability_Recall5.md`](../ckpa-108/CKPA-108_Bien_Ban_Cham_Diem_Reviewer2_Applicability_Recall5.md). | **PASS_OPTION_B** *(`CKPA-100`/`106` Done, `CKPA-108` chốt `17/12`; chờ `[P2]` chốt `CKPA-107`)* |
| **G2-AC05** | `CKPA-106` (`Done`), `CKPA-108`, `CKPA-115` | `challenges_80` (tách bảng độc lập): **`Recall@5 = 95.31%`** (`61/64`, tách `16` ca phi-chính sách), `Hit@8 = 100.00%`, `MRR = 0.8612`, **`CC = 0`**; đối soát độc lập khớp `100%` tại `CKPA-108`. | **PASS_OPTION_B** *(`CKPA-106` Done, `CKPA-108` chốt `17/12`; mở khóa `CKPA-115`)* |
| **G2-AC06** | `CKPA-109` (`Done`), `CKPA-110`, `CKPA-111` | `CKPA-109` (`Done`); `CKPA-110` Phần B Manual Fallback Drill **PASS 100%** (`[P1]` ký `#10508`), Phần A `null / deferred` theo Hướng B (đang chờ `[P4]` merge PR chốt `CKPA-110 -> Done`); [`CKPA-111`](../ckpa-111/CKPA-111_Bang_Mau_So_Va_Doi_Chieu_Raw_vs_StaffUsed_G2.md) đã điền đủ số liệu `CKPA-106` & `CKPA-93`/`110B`. | **READY_PENDING_CKPA110** *(chờ `[P4]` chuyển `CKPA-110 -> Done` để đóng `CKPA-111`)* |
| **G2-AC07** | `CKPA-103`, `CKPA-104`, `CKPA-116`, `CKPA-118` (đều `Done`) | `security/g2/CKPA-103_*`, `CKPA-104_*`, `CKPA-116_*` (`Done`); `governance/g2/P1_CKPA118_*` (`Done`); Addendum `Written Risk Acceptance` cho `v0.3.7.8-g2-rc` (`QEI-01` trong `CKPA-183`) do `[S1]` soạn, `[P1]`/`[P5]` duyệt. | **DONE (`4/4` Done)** *(kèm Addendum `QEI-01`)* |
| **G2-AC08** | `CKPA-112` (`Done`), `CKPA-113` (`Done`), `CKPA-117`, `CKPA-119` | `CKPA-112` (`Done`, PR #83); `CKPA-113` (`Done`, PR #102 `c05863c`, `5/5` Rep Users ký thật + lộ trình `15` Named Users tiền-G3); **`CKPA-117`** chốt đầy đủ ngày `2026-12-17` -> mở khóa `CKPA-119`. | **READY_FOR_G2_SIGNOFF** |

---

## 4. Sổ Nợ Kiểm Duyệt & Lộ trình Defer Sau G2 / Pre-G3 (`CKPA-183` — `2026-12-17`)

1. **Thủ tục chốt đóng Gate G2 (`CKPA-183` Mục 1–4):**
   - `QEI-01`: `[S1]` soạn Addendum `Written Risk Acceptance` cho `v0.3.7.8-g2-rc` + `Errata v2.2 @ 3d9f7066` + danh sách defer `BUG-01..08`, trình `[P1]`/`[P5]` duyệt.
   - `QEI-02`: **HOÀN TẤT (`VERIFIED`)** bởi `[S4]` lúc `11:46 17/12` (khớp `100%` 03 SHA-256 canonical, gói `CKPA_QEI02_Errata_v2_2_Aggregate_Sanitized_20261217.zip`).
   - `BUG-08` (Vệ sinh Chinese Wall tại Build repo): `[S1]`/`[S4]` di dời/xóa toàn bộ thư mục untracked `eval-out-*` khỏi máy build local để bảo toàn `0` nguy cơ rò rỉ.
   - Đồng bộ thẻ cuối trước `CKPA-119`: `[P3]` chốt `CKPA-117` & `CKPA-108` (`17/12`), chờ `[P4]` chốt `CKPA-110 -> Done` để đóng `CKPA-111`, `[P2]` chốt `CKPA-107`, `[S4]` chốt `CKPA-115`.
2. **Danh sách lỗi kỹ thuật được thống nhất Defer sang Sau G2 / Pre-G3 (`CKPA-183` / Supplier Issue `#108`, `BUG-01..08`):**
   - `BUG-04` (`DEV-BUG-01..04`): `[S3]` vá 4 lỗi parser trong `eval harness` (ưu tiên `expected_action`, nhãn làm rõ tiếng Việt `ANS 03`, alias `gold_critical_fields` mở lại `CC-03`, fallback `role` trong `6_scopes`).
   - `BUG-01` & `BUG-03`: `[S5]`/`[S3]` ghim trần `tokenizers>=0.20,<0.24` và chuẩn hóa đường dẫn fixture test ONNX `models_cache/`.
   - `BUG-05` (`CKPA-99`): `[S5]` chạy lại benchmark `OPS 02` (`5 CCU x 100 request`) với LLM thật (`answered > 0`, `layer4_llm_ms > 0`), `[S4]` chứng kiến.
   - `BUG-07` (`CKPA-93`) & `BUG-02`: `[S3]` xử lý `5/5` tinh chỉnh UX Pre-G3; `[S2]` cô lập bảng `import_batches` trong Worker PostgreSQL tests.
   - `BUG-08` (Docs): `[S1]` đồng bộ tài liệu kiến trúc sang `Spec 021` (`Vietnamese_Embedding INT8`).

---

## 5. Xác nhận Chốt Hồ sơ Steward (`CKPA-117`)

- **Knowledge & Data Steward (`[P3]`):** **Trần Chí Kha** (Jira: `Kha Trần Chí`)
- **Trạng thái ký duyệt:** **`FINAL_SUBMITTED_FOR_G2_OPTION_B`** — Ngày **`2026-12-17`**
- **Cam kết Steward:** Xác nhận `Same Cleaned Corpus 14/14 MATCH` giữa Baseline và Assistant trên mốc đóng băng cuối `v0.3.7.8-g2-rc` (`05afd7ca`), `0%` PII, `0%` Raw Sealed Data trên repo Bên Mua, `O1 = OFF`, và đầy đủ truy vết SHA-256 cho `Errata v2.2` (`3d9f7066`) cùng các hạng mục defer Pre-G3 tại `CKPA-183`. Hồ sơ `CKPA-117` đủ điều kiện chuyển **`Done`** để phục vụ phiên ký Gate G2 (`CKPA-119`).
