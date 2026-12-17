# VĂN BẢN CHẤP NHẬN RỦI RO & MIỄN TRỪ PHẠM VI HƯỚNG B (`WRITTEN RISK ACCEPTANCE v2.5 — FINAL G2 ADDENDUM`, `QEI-01`)
## CHỐT MỐC ĐÓNG BĂNG GATE G2 (`CKPA-100` / `CKPA-106` / `CKPA-183` — `v0.3.7.8-g2-rc` + `Errata v2.2`)

> **Dự án:** Trợ lý Tri thức và Chính sách CRM (SongNhat CRM Knowledge and Policy Assistant — SCRM / CKPA)  
> **Chủ đầu tư / Bên mua (Purchaser):** Công ty Cổ phần Thiết bị Công nghiệp Song Nhật  
> **Mã công việc Jira:** `CKPA-100`, `CKPA-106`, `CKPA-183` *(liên kết `CKPA-107`, `CKPA-108`, `CKPA-110`, `CKPA-111`, `CKPA-115`, `CKPA-117`, `CKPA-119`)* | **Parent Epic:** `CKPA-85` (`G2-AC04..G2-AC08`)  
> **Người ban hành (Approver):** `[P1]` Vắn Mỹ Vân *(Purchaser Sponsor / Product Owner — Bên mua)*  
> **Đồng thẩm định Bảo mật & SoD:** `[P5]` Nguyễn Anh Khoa *(Privacy & Security Owner)* · `[P3]` Trần Chí Kha *(Knowledge & Data Steward)*  
> **Ngày ban hành:** `17/12/2026` *(Giờ Việt Nam — `UTC+7`)*  
> **Văn bản được cập nhật / thay thế:** Written Risk Acceptance v2.4 (Purchaser PR #105 `e5cc5d2`, `v0.3.7.5-g2-rc`), v2.3 (PR #104, `v0.3.7.4-g2-rc`), v2.2 (PR #103, `v0.3.7.3-g2-rc`), v2.1 (PR #99, `v0.3.7.1-g2-rc`), v2.0 (PR #96, `v0.3.7-g2-rc`) và v1.0 (`CKPA-100 #10449`, `v0.3.6-g2-rc`)  
> **Trạng thái tổng hợp (Fail-Closed & No-Mock):** **`FINALIZED — OPTION B (v0.3.7.8-g2-rc + Errata v2.2 @ 3d9f7066 | Layer A PASS & QEI-02 VERIFIED | Layer B: HOLD / DEFERRED TO G3 | BUG-01..08 DEFERRED TO POST-G2 / PRE-G3)`**

---

## 1. CHỐT MỐC ĐÓNG BĂNG CUỐI GATE G2 (`v0.3.7.8-g2-rc`) & BỘ DỮ LIỆU `Errata v2.2`

Thực hiện thủ tục **`QEI-01`** theo kế hoạch chốt đóng Gate G2 tại `CKPA-183` (`#10664`), Product Owner `[P1]` chính thức hợp thức hóa bằng văn bản việc nâng phạm vi *Written Risk Acceptance* từ `v2.4` (`v0.3.7.5-g2-rc @ 08067865`) lên mốc đóng băng cuối cùng của Gate G2 (**`v0.3.7.8-g2-rc`**) kết hợp bộ dữ liệu kiểm định độc lập **`Errata v2.2`**:

| Thông số Đóng băng Gate G2 | Giá trị Chính thức Được Xác nhận & Phê duyệt |
| :--- | :--- |
| **Tag đóng băng cuối (Final G2 Freeze)** | **`v0.3.7.8-g2-rc`** *(tag bất biến trên nhánh `main`; chính thức dừng phát hành `v0.3.7.9-g2-rc` theo `#10655`)* |
| **Full Commit SHA (`main`)** | **`05afd7cad0f635489ba3ebe3cfbc69566db5567a`** *(PR #105 & PR #106 trên repo Supplier, CI `ALL CHECKS PASS`)* |
| **GitHub Release URL & Assets** | https://github.com/Song-Nhat/CRM-Knowledge-and-Policy-Assistant/releases/tag/v0.3.7.8-g2-rc *(`9/9` assets `uploaded`; `SHA256SUMS.txt` `762 B`: `1761fb5c69bea25cfc112774bb59f6901efb1f44c23063e942d404f0ceb8893e`)* |
| **Kiến trúc Runtime (Spec 021 + HAI Hardening)** | Phương án A CPU-Only mặc định: Bi-Encoder ONNX `AITeamVN/Vietnamese_Embedding` INT8 (`model_int8.onnx`, SHA-256 `bdaca4ffe4f42fece6c86a675476aa605e935d091b11757ca9215123d7efc666`, `CPUExecutionProvider`, `LOCAL_RERANKER_ENABLED=false`, `checksum_verified=true`), **Zero Model Baking** (`ckpa-v0.3.7.8-g2-rc-images.tar` `413,190,144 B` SHA-256 `b0332372cebd9b3addcfc75d3aec9d2f27e6384ee010eccfaaf5f5d9a0d94ff3`; `ckpa-v0.3.7.8-g2-rc-models-cpu.tar.gz` `1,343,360,802 B` SHA-256 `096b34abec0496fc92815fd6d3fed61e1356faeebeba41b39facd1dc578199d9` mount `/opt/ckpa/models:ro`), mạng cô lập `--network none`, `0` Egress, `0` Ollama, `0` `sealed_100`. |
| **Same Cleaned Corpus (`RFP Mục 8`)** | **`14/14 MATCH` (`0` mismatches — `PASS`)**; `git diff 51951488..05afd7ca -- data/` = **`0` tệp thay đổi** xuyên suốt từ `v0.3.7.2-g2-rc` đến `v0.3.7.8-g2-rc` (đã đối soát & chốt `Done` tại [CKPA-117](../../data/g2/ckpa-117/CKPA-117_Nhat_Ky_Steward_Va_Ho_So_Nghiem_Thu_G2.md), Purchaser PR #106 `b214d6a`). |
| **Bộ dữ liệu Niêm phong (`Errata v2.2`)** | `ckpa-dev-val-eval/sealed-eval-repo` (`main` @ **`3d9f70666cb3bedce55076be75473d83c8dc8c85`**, PR #3 `MERGED`, đã đồng bộ local & gỡ `RECORDED_ONLY -> VERIFIED` tại `QEI-02` / `CKPA-183 #10665`). |
| **03 Mã `SHA-256` Canonical (`Errata v2.2`)** | • `sealed_100.csv`: `88e1e953da39cbaee27af71dc3e7fcef1d865c820e6cfb77be4937e48c44e9fc`<br>• `80_constructed_challenges_standardized.json`: `6b80d4ca4c8c4d299690780252ba4bc9b200f120de1eedce9836607977c233a6`<br>• `80_constructed_challenges_standardized.csv`: `d692a7a9d1ce41ee938c556dd4f0ec0fc2c7a256946cde3cad0a5800c6db5089` |
| **Lịch sử Tag cũ (giữ nguyên bất biến)** | Các tag trung gian `v0.3.7.7-g2-rc` (`7ba65829`), `v0.3.7.6-g2-rc` (`9f8c64b8`), `v0.3.7.5-g2-rc` (`08067865`), `v0.3.7.4-g2-rc` (`b35e6009`), `v0.3.7.3-g2-rc` (`12b80aa7`), `v0.3.7.2-g2-rc` (`51951488`), `v0.3.7.1-g2-rc` (`0a095672`), `v0.3.7-g2-rc` (`ea133c73`), `v0.3.6.1-g2-rc` (`f1e51191` — baseline thực địa `CKPA-93`/`95`/`110B`/`113`) và `v0.3.6-g2-rc` (`f30cdba4`) giữ nguyên lịch sử bất biến và được thay thế bởi `v0.3.7.8-g2-rc` cho đánh giá độc lập cuối cùng. |

---

## 2. CHẤP NHẬN RỦI RO PHƯƠNG ÁN KIỂM SOÁT `$0` (`DETECTIVE CONTROL`) & XÁC NHẬN ACL

Tôi là **Vắn Mỹ Vân (`[P1]` Product Owner / Purchaser Sponsor)** xác nhận tiếp tục áp dụng và đóng sổ biện pháp chấp nhận rủi ro `$0` cho toàn bộ kỳ kiểm định độc lập Gate G2 trên **`v0.3.7.8-g2-rc` + `Errata v2.2` (`3d9f7066`)**:

1. **Biện pháp kiểm soát phát hiện (*detective control*) đã thực thi đạt `100%`:**
   - Thay thế cho cơ chế *server-side branch protection* trên `sealed-eval-repo`, `[S4]` đã thực hiện đối chiếu checksum **`SHA-256` pre-run == post-run** (`UTF-8` không BOM, `LF`) đạt **`100% MATCH`** trên cả 03 tệp canonical của `Errata v2.2` (`CKPA-106 #10645`, `CKPA-183 #10665`).
2. **Xác nhận Ma trận ACL & Chinese Wall thực tế (`CKPA-106 #10645`, `#10651` của `[P5]`):**
   - `[S4]` Phạm Quý Hải (`quyhai-icloud`): `admin` (độc quyền vận hành `sealed-eval-repo` & máy cô lập `HAI`).
   - `[P4]` Ngô Thị Trà My (`MYMY-278`): đã hoàn tất PR #3 (`Errata v2.2`) và đã được `[S4]` thu hồi quyền `Write` tạm về **`read` (`push: false`)**.
   - `[P3]` Trần Chí Kha (`TranChiKha0395`): `read`.
   - `[P5]` Nguyễn Anh Khoa: duy trì **`0%` truy cập trực tiếp** vào kho niêm phong (chỉ thẩm định trên gói sanitized & mã băm theo `#10651`).
   - Đội Build (`[S2]`, `[S3]`, `[S5]`): **`DENY` (`0%` truy cập)**; `O1 = OFF`, `0%` PII khách hàng thật, `0%` dữ liệu thô / mã định danh niêm phong trong kho Purchaser & Jira.

---

## 3. VĂN BẢN MIỄN TRỪ PHẠM VI HƯỚNG B (`WRITTEN SCOPE WAIVER — OPTION B`) & BẰNG CHỨNG ĐÃ CHỐT

Hệ thống hóa chính thức quyết định đồng thuận bằng văn bản giữa `[P5]` Nguyễn Anh Khoa (`#10650` / `#10651`), `[P1]` Vắn Mỹ Vân (`#10652` / `#10653`) và `[S1]` Hoàng Tiến (`#10655`) đối với phạm vi nghiệm thu **Hướng B**:

1. **Nội dung Miễn trừ & Bảo toàn An toàn Dữ liệu (`Fail-Closed` & `No-Mock`):**
   - Tiếp tục giữ **`Layer B = HOLD`** (không chạy Cloud LLM E2E trên `sealed_100` / `challenges_80`) nhằm bảo toàn tuyệt đối kỷ luật `--network none` / `0` Egress do `v0.3.7.8-g2-rc` không đóng gói local LLM generator trong giới hạn RAM của máy `HAI`.
   - Chấp nhận bằng văn bản nghiệm thu Gate G2 trên phạm vi **Layer A (`retrieval_only`) + `OPS05-002` (đã `PASS`, không chạy lại) + bằng chứng E2E non-sealed thực địa** ([CKPA-93](../../uat/g2/ckpa-93/ckpa-93-vn01-workspace-ux-validation-report.md) `33/40 = 82.5% >= 80%`, `p95 = 3.15s`, `0` bịa trích dẫn; và [CKPA-110](../../uat/g2/ckpa-110/ckpa-110-5users-usefulness-and-fallback-drill-report.md) Phần B Manual Fallback Drill `APPROVED 100%` bởi `[P1]` `#10508`).
   - Giữ minh bạch `05` chỉ số E2E trên `sealed_100` (`Policy Applicability`, `Grounding`, `Completeness`, `Usefulness`, `Fabrication on Unanswerable`) và `Inter-Rater Agreement` ở trạng thái **`null / deferred`** (tuyệt đối không giả lập) và chuyển theo dõi đánh giá E2E thực tế trong **20 ngày Pilot G3**.
2. **Tổng hợp Bằng chứng Độc lập & Chuỗi Thẻ Gate G2 đã Chốt (`100% MATCH`):**

| Hạng mục Kiểm định / Bằng chứng | Kết quả & Mã băm `SHA-256` / Merge Commit | Trạng thái (`17/12/2026`) |
| :--- | :--- | :---: |
| **Batch 1 — `sealed_100` (`G2-AC04`)** | `100/100` usable, mẫu số `100` (`0` excluded, giữ `10` ca `HOLD`), **`Recall@5 = 95.00%` (`>= 90%`)**, `Hit@8 = 97.00%`, `MRR = 0.8768`, **`CC = 0`**, `p95 = 391.25 ms` | **PASS (Layer A)** |
| **Batch 2 — `challenges_80` (`G2-AC05`, tách bảng)** | `80/80` usable, mẫu số `64` (tách `16` ca phi-chính sách `no_effective_gold_ids`), **`Recall@5 = 95.31%` (`61/64 >= 90%`)**, `Hit@8 = 100.00%`, `MRR = 0.8612`, **`CC = 0`**, `p95 = 368.75 ms` | **PASS (Layer A)** |
| **Gói Sanitized `CKPA-106` (`#10647`)** | • `CKPA-106_LayerA_sanitized_evidence_v0.3.7.8_errata_v2.2_2026-12-17.zip` (`14,869 B`): `7ef5a61e6e1069027dd0f9b335dc8a3fd7fcf8638cf4bd4122b55bd6065d4816`<br>• `CKPA-100_106_LayerA_RFP_Report_v0.3.7.8_Errata_v2.2_2026-12-17.md` (`11,186 B`): `b7eaa25aed565e9557e43cc3244c5c87f3d8d6f1c3251446c549c0bce2b418eb` | **VERIFIED** |
| **Gói `QEI-02` (`CKPA-183 #10665`)** | • `CKPA_QEI02_Errata_v2_2_Aggregate_Sanitized_20261217.zip` (`13,523 B`): `8c2faea26ffde1b3969e0e791c04e5bd95f3742e0584c450522929b627771c5a`<br>• `BAO_CAO_QEI02_DONG_BO_ERRATA_V2_2_20261217.md`: `fe8dd311cfbabaaa90808deaad5c150d873f388fb611f8b09af6360e753de4b0`<br>• `runtime_attestation.json`: `7d4791350b127d2914874cf081977a30be5e4bede246dc046ddcbbfe0f3324ec` | **VERIFIED** *(gỡ `RECORDED_ONLY`)* |
| **Chuỗi hồ sơ Bên Mua đã đóng (`CKPA-85`)** | `CKPA-100`/`106` (`Done`, `#10655`); `CKPA-108` & `CKPA-117` (`Done`, PR #106 `b214d6a`); `CKPA-110` (`Done`, PR #107 `b9015c0`); `CKPA-107` (`Done`, PR #108 `cda67a6`); `CKPA-111` (`Done`, PR #109 `5d470b8`); đồng bộ `develop -> main` (PR #110 `73dcac2`). | **DONE (`7/7` thẻ)** |
| **Chứng nhận Độc lập `DEL 03` (`CKPA-115`)** | `[S4]` đã nộp & ký `ckpa-115-del03-g2-independent-quality-certificate.md` (`17,840 B`, `SHA-256: 1d00d59d0f7891621bf87d84bcfbb9c10c0149dd6925afd873c6412a4a8c3681`, `CKPA-115 #10679`, Supplier PR #109 `d8a4c51`). | **SUBMITTED (chờ `[S1]` duyệt `Done`)** |

---

## 4. CHẤP NHẬN CÓ ĐIỀU KIỆN DANH SÁCH LỖI DEFER SAU G2 / PRE-G3 (`CKPA-183` / SUPPLIER ISSUE `#108`)

Căn cứ báo cáo kiểm thử toàn diện của `[S4]` tại `CKPA-183` và kế hoạch phân công khắc phục tại `#10664`, `[P1]` chấp nhận có điều kiện việc **hoãn (defer)** các lỗi kỹ thuật không vi phạm `Critical Controls` sang giai đoạn **Sau G2 / Pre-G3** (và G4 đối với `BUG-09`), với **điều kiện tách bạch ranh giới bảo mật bắt buộc trước khi ký đóng Gate G2 (`CKPA-119`)**:

| Mã lỗi | Mức độ | Tóm tắt kỹ thuật (`CKPA-183` / Supplier Issue `#108`) | Đầu mối khắc phục | Thời hạn / Điều kiện ràng buộc |
| :---: | :---: | :--- | :---: | :--- |
| **`BUG-08` (Chinese Wall)** | **Bắt buộc trước G2** | Di dời/xóa toàn bộ `27` tệp/thư mục untracked `eval-out-*` khỏi máy build local (`REPO-BUILD`) để bảo toàn `0` nguy cơ rò rỉ dữ liệu đánh giá. | `[S1]` & `[S4]` | **BẮT BUỘC XONG TRƯỚC `CKPA-119` (KHÔNG DEFER)** |
| **`BUG-01`** | High | Ghim cận trên `"tokenizers>=0.20,<0.24"` trong `backend/pyproject.toml` tránh gãy `tokenizers==1.0.0` (`3` backend tests FAIL khi cài mới). | `[S5]` / `[S3]` | **Defer Pre-G3** *(hoàn tất trước khi mở Pilot G3 chính thức; `0` FAIL)* |
| **`BUG-04`** | High | Vá `4` lỗi parser trong `eval harness` (`DEV-BUG-01..04`: ưu tiên `expected_action`, nhãn làm rõ tiếng Việt `ANS 03`, alias `gold_critical_fields` mở lại `CC-03`, fallback `role` trong `6_scopes`). | `[S3]` / `[S1]` | **Defer Pre-G3** *(có unit test hợp đồng PASS trước chạy G3)* |
| **`BUG-05`** | High | Chạy lại benchmark `OPS 02` (`CKPA-99`, `5 CCU x 100 request`) kết nối LLM thật (`answered > 0`, `layer4_llm_ms > 0`, chứng minh `p95 <= 25s`). | `[S5]` (chạy) & `[S4]` (chứng kiến) | **Defer Pre-G3** *(bắt buộc xác minh trước khi vận hành chính thức Pilot G3)* |
| **`BUG-06`** | High | Phần đồng bộ `sealed-eval-repo` lên `Errata v2.2 @ 3d9f7066` đã đóng qua `QEI-02 VERIFIED`; phần tối ưu bổ sung câu ngắn/không dấu tiếp tục theo dõi ở G3. | `[S4]` (`QEI-02` xong) / `[S1]` | **QEI-02 đã `VERIFIED`**; tối ưu retrieval theo dõi trong Pilot G3 |
| **`BUG-02`** | Medium | Cô lập dữ liệu bảng `import_batches` trong `worker/tests/test_worker_pipeline_postgres.py` khi chạy nối tiếp Backend pytest trên cùng PostgreSQL (`45/45` PASS). | `[S2]` | **Defer Pre-G3** |
| **`BUG-03`** | Medium | Chuẩn hóa đường dẫn fixture `models_cache/` cho `2` test ONNX thật (`test_retrieval_hybrid_upgrade.py`) để loại bỏ `SKIP` giả khi chạy `pytest -q`. | `[S5]` / `[S3]` | **Defer Pre-G3** |
| **`BUG-07`** | Medium | Xử lý `5/5` tinh chỉnh UX/Validation Pre-G3 từ `CKPA-93` (`UX-BUG-01`, `UX-FIX-01/02`, `UX-POLISH-01/02`). | `[S3]` | **Defer Pre-G3** |
| **`BUG-08` (Docs & 8 GB RAM)** | Medium | Đồng bộ tài liệu kiến trúc (`docs/02`, `03`, `rfp-compliance-matrix.md`, `eval-runner-rubric-v2-2.md`) sang `Spec 021` & bổ sung cấu hình/env cho máy `8 GB` RAM. | `[S1]` / `[S5]` | **Defer Pre-G3** |
| **`BUG-09`** | Low | `OPS 07` (restore/replay) và `OPS 08` (full open export payload). | Đội Build | **Defer G4** *(theo đúng lộ trình RFP)* |

> **Điều kiện ràng buộc của `[P1]` đối với danh sách defer:** Việc chấp thuận defer `BUG-01..08` cho phép chốt thủ tục Gate G2 (cùng `CKPA-115` `DEL 03` của `[S4]`), nhưng **không miễn trừ trách nhiệm khắc phục**: toàn bộ lỗi mức `High` (`BUG-01`, `BUG-04`, `BUG-05`) phải được khắc phục, kiểm chứng độc lập và báo cáo lại trước khi vận hành chính thức 20 ngày Pilot G3; riêng phần vệ sinh Chinese Wall (`eval-out-*` trong `BUG-08`) bắt buộc xác nhận hoàn tất trước khi ký đóng `CKPA-119`.

---

## 5. KẾ THỪA NGOẠI LỆ PR #82 (`RESOLVED`) & XÁC NHẬN HIỆU LỰC (`QEI-01`)

1. **Ngoại lệ review lịch sử PR #82 (`Blocker #4`):** Kế thừa nguyên vẹn quyết định đã chốt từ `v2.0`–`v2.4`; trạng thái **`RESOLVED`** (đánh giá Gate G2 áp dụng trên bản đóng băng cuối `v0.3.7.8-g2-rc @ 05afd7ca`).
2. **Thẩm quyền Final Gate G2 (`CKPA-119`):** Văn bản `v2.5 — FINAL G2 ADDENDUM` hoàn tất điều kiện thủ tục **`QEI-01`** tại `CKPA-183`; quyết định phê duyệt nghiệm thu chính thức Gate G2 (`25%` thanh toán & lệnh mở 20 ngày Pilot G3) được ban hành riêng tại **`CKPA-119`** sau khi `[S4]` hoàn tất **`CKPA-115`** (`DEL 03`) và `[S1]`/`[S4]` xác nhận dọn sạch `eval-out-*` (`BUG-08`).
3. **Bảng Ký duyệt & Xác nhận Đồng thuận (`SoD` & `No-Mock`):**

| Vai trò | Họ và tên | Nội dung xác nhận (`QEI-01`) | Trạng thái ký |
| :--- | :--- | :--- | :---: |
| **`[P1]` Product Owner / Purchaser Sponsor** | **Vắn Mỹ Vân** | Ban hành `Written Risk Acceptance v2.5 — FINAL G2 ADDENDUM` (`v0.3.7.8-g2-rc` + `Errata v2.2` + Hướng B + chấp thuận có điều kiện defer `BUG-01..08`) | **`SIGNED`** (`2026-12-17`) |
| **`[P5]` Privacy & Security Owner** | **Nguyễn Anh Khoa** | Đồng thẩm định bảo mật đối với `v2.5` Addendum, ACL `sealed-eval-repo`, `0` Egress Hướng B và ranh giới defer `BUG-01..08` (xác nhận hiệu lực qua comment trên `CKPA-183` / PR) | `PENDING_P5_ADDENDUM_CONFIRMATION` |
| **`[P3]` Knowledge & Data Steward** | **Trần Chí Kha** | Đối soát `Same Cleaned Corpus 14/14 MATCH`, toàn vẹn SHA-256 & hồ sơ `CKPA-108`/`111`/`117` (xác nhận qua Approve & Merge PR vào `develop` → `main`) | `PENDING_P3_REVIEW_MERGE` |

---

*Ký xác nhận điện tử: **`[P1]` Vắn Mỹ Vân** — Product Owner / Purchaser Sponsor (Công ty Cổ phần Thiết bị Công nghiệp Song Nhật) — Ngày `17/12/2026`.*
