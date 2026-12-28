# BIÊN BẢN KIỂM TOÁN DIFF SAU G3 & XÁC ĐỊNH PHẠM VI RETEST BẮT BUỘC (`CKPA-153`)

> **Dự án:** Trợ lý Tri thức và Chính sách CRM (SongNhat CRM Knowledge and Policy Assistant — SCRM / CKPA)  
> **Mã công việc Jira:** `CKPA-153` (`[G4][S10][Mục9] Kiểm toán Diff sau G3 & Xác định phạm vi Retest`) | **Parent Epic:** `CKPA-152` | **Mở khóa trực tiếp:** `CKPA-154` (`[S2]` Build khắc phục & RCA sau G3) & `CKPA-155` (`[S4]` Retest độc lập `100 Sealed + 80 Challenges`)  
> **Hạn chốt:** `12:00 29/12/2026 (UTC+7)` | **Thời điểm kiểm toán:** `2026-12-28 13:35 (UTC+7)`  
> **Phụ trách kiểm toán độc lập (Assignee):** `[S4]` Phạm Quý Hải *(Independent Quality Lead — tuân thủ SoD `RULE-11-05`, `0%` chỉnh sửa mã nguồn, chỉ đọc `read-only`, báo cáo thẳng `[P1]`)*  
> **Cấp nhận báo cáo trực tiếp (SoD):** `[P1]` Vắn Mỹ Vân *(Purchaser Sponsor / Product Owner)*  
> **Tiêu chí Cổng G4:** `G4-AC01` *(Mandatory `M`, Base Scope `O1 = OFF`, No Metric Dilution, `SEC 08`, Chinese Wall)*  
> **Mốc Git kiểm toán (`Song-Nhat/CRM-Knowledge-and-Policy-Assistant`):**  
> - **Baseline G2 Freeze:** `v0.3.7.8-g2-rc` (`62619a9`)  
> - **Baseline G3 Pilot:** `v0.3.8-g3-rc` (`55b6c36`, bao gồm build Live Pilot `542f09b`)  
> - **Head `origin/develop` hậu G3:** **`40fe2b0`** (`40fe2b0f7b41243fa22fd57dfdbecc36f8241d19` — đã gộp `CKPA-191/202` + PR `#142` `5617098` + PR `#143` `1a17e3c` + PR `#144` `40fe2b0`)  
> **Phán quyết phạm vi Retest (`[S4]`):** **`FULL_RETEST_REQUIRED (100 Sealed + 80 Challenges + 5 G3 Audit Remediations)`**

---

## 1. Tổng Hợp Kiểm Toán Git Diff Toàn Chuỗi (`G2 → G3 → origin/develop @ 40fe2b0`)

| Cửa sổ kiểm toán Git | Số commits | Tổng tệp thay đổi | Số tệp chạm lõi `SEC 08` (`8` đường dẫn) | Mức độ ảnh hưởng `SEC 08` |
| :--- | :---: | :---: | :---: | :---: |
| **`G2 → G3`** (`v0.3.7.8-g2-rc..v0.3.8-g3-rc`) | `50` | `71` | **`9`** | **HIGH — Chạm `ai_gateway`, `retrieval`, `selection`, `validation`, `worker`** |
| **`G3 → origin/develop`** (`v0.3.8-g3-rc..40fe2b0`) | `52` | `158` | **`7`** | **HIGH — Chạm `ai_gateway`, `identity`, `retrieval/cache`, `selection`, `worker` + toàn bộ Frontend Option D v2 (`PR #143`)** |
| **Tổng lũy kế `G2 → origin/develop`** (`62619a9..40fe2b0`) | **`102`** | **`194`** | **`13` tệp lõi duy nhất** | **BẮT BUỘC `FULL_RETEST_REQUIRED` (`CKPA-155`)** |

### 1.1. Danh sách đủ `13` tệp lõi `SEC 08` bị thay đổi (`v0.3.7.8-g2-rc..40fe2b0`)

| STT | Tệp lõi `SEC 08` | Cửa sổ thay đổi | Tác động & Lý do bắt buộc Retest |
| :---: | :--- | :---: | :--- |
| 1 | `backend/src/ai_gateway/embeddings.py` | `G2 → G3` | Embedding pipeline (`pgvector`) — kiểm chứng Recall@5 & retrieval parity |
| 2 | `backend/src/ai_gateway/gateway.py` | `G2 → G3` & `G3 → dev` | LLM gateway, error/timeout handling, leak redaction — kiểm chứng `CC-05`/`SEC 04` |
| 3 | `backend/src/ai_gateway/local_onnx.py` | `G2 → G3` | Stage-1 ONNX bi-encoder/reranker — kiểm chứng Recall@5 với ONNX bật |
| 4 | `backend/src/ai_gateway/token_budget.py` | `G2 → G3` | Token cap `<= 6,000` in / `<= 900` out — kiểm chứng `OPS 08` & zero silent truncation |
| 5 | `backend/src/modules/answer/validation/service.py` | `G2 → G3` | Quote/citation & deterministic critical field validation (`ANS 04`, `CC-03`/`CC-04`) |
| 6 | `backend/src/modules/identity/baseline_users.py` | `G3 → dev` | Baseline IAM users & RBAC (`SEC 01`) — kiểm chứng `20` named users & `HTTP 403` |
| 7 | `backend/src/modules/knowledge/retrieval/cache.py` | `G3 → dev` (PR `#142`) | Permission-scoped retrieval cache & epoch purge (`KNW 04`, `INV-06`) |
| 8 | `backend/src/modules/knowledge/retrieval/service.py` | `G2 → G3` | Hybrid retrieval, RBAC/lifecycle prefiltering, 6D scope (`CC-01`/`CC-02`) |
| 9 | `backend/src/modules/policy/selection/service.py` | `G2 → G3` & `G3 → dev` | Deterministic policy selection, governing date VN TZ, 6D scope (`CC-01`/`CC-02`) |
| 10 | `worker/src/celery_app.py` | `G3 → dev` (PR `#142`) | Celery worker routing & task lifecycle |
| 11 | `worker/src/tasks/index_task.py` | `G2 → G3` & `G3 → dev` | Delta indexing, tombstones & cache epoch invalidation (`KNW 04`) |
| 12 | `worker/tests/test_cache_epoch_and_tombstone_order.py` | `G3 → dev` (PR `#142`) | Kiểm thử thứ tự tombstone & cache epoch purge |
| 13 | `worker/tests/test_worker_pipeline_postgres.py` | `G2 → G3` | Kiểm thử pipeline worker PostgreSQL |

- **Ghi nhận lưu vết Pre-G4 Cleanup (`CKPA-191` / `CKPA-195` / `CKPA-202`):** Đợt tinh gọn `chore/ckpa-191-g4-cleanup @ d95478e` (`42` tệp + PR `#130` `.github/CODEOWNERS`) đã được `[S4]` xác nhận `0/8` chạm lõi `SEC 08` (đã gộp vào `origin/develop` qua đáy PR `#142`). Toàn bộ `7` tệp lõi `SEC 08` trong cửa sổ `G3 → develop` đến từ phần hardening bảo mật & infra của PR `#142` (`release/g4-pr4-v1.0.0-rc`).

---

## 2. Đối Chiếu Trực Tiếp `5` Tồn Đọng Từ Kiểm Toán Gate G3 (`#10903`) Trên `origin/develop @ 40fe2b0`

`[S4]` đã đọc kiểm tra trực tiếp mã nguồn `origin/develop @ 40fe2b0` đối với toàn bộ `4` tồn đọng mức `Major` và `1` mức `Minor` từ kiểm toán RFP G3 (`audit-20261227-085040`):

| Mã Audit | Mức | Nội dung tồn đọng từ G3 (`#10903`) | Hiện trạng xác minh trực tiếp trên `origin/develop @ 40fe2b0` | Chuyển giao hành động (`CKPA-154` / `CKPA-155`) |
| :---: | :---: | :--- | :--- | :--- |
| **`[M-08]`** | **Major** | `KNW 07` `k-anonymity >= 5`: `GET /api/v1/feedback/unanswered-topics` hiển thị chủ đề `count = 5` dù cả `5` lượt do `1` tài khoản gửi (`distinct_reporters = 1`) | **CHƯA VÁ TRÊN `origin/develop`:** `backend/src/modules/collaboration/feedback/service.py:86-98` vẫn dùng `Counter(normalized)` đếm số dòng thô (`count >= _ANONYMOUS_TOPIC_MIN_COUNT`), chưa kiểm đếm `COUNT(DISTINCT reporter_id) >= 5`. | **YÊU CẦU RCA & FIX BẮT BUỘC sang `[S2]` (`CKPA-154`):** Sửa `unanswered_topic_counts()` lọc theo `distinct(reporter_id) >= 5` + unit test chứng minh `1` user gửi `5` lần bị ẩn. |
| **`[M-07]`** | **Major** | `KNW 01` 7-State Lifecycle trên `/admin`: `policy_versions` chỉ có `4/7` trạng thái nên `/admin` không chuyển được `draft`/`owner_reviewed`/`approved` (`PAS-046/047`) | **CẦN RCA & FIX:** `transition_policy_status` (`backend/src/modules/policy/admin/service.py:135`) thao tác trên `PolicyVersion`, cần rà soát seed/mapping `policy_versions` cho `PAS-046/047` (đủ `7` trạng thái hợp lệ). | **CHUYỂN `[S2]` (`CKPA-154`):** Bổ sung RCA + fix đồng bộ `PolicyVersion` / kiểm thử chuyển đủ vòng đời hợp lệ trên `/admin` (không chạm lõi `SEC 08`). |
| **`[M-06]`** | **Major** | `KNW 04` Change Impact & Cache Purge Live có ONNX bật (`G3` ghi nhận `policy_lifecycle_events = 0` trên Live VM, diễn tập P12 chạy local tắt ONNX) | Code `ChangeImpactService` & Redis `ckpa:retrieval_cache:epoch` đã có và vừa cập nhật trong PR `#142` (`retrieval/cache.py`, `worker/src/tasks/index_task.py`). | **CHUYỂN `[S2]`/`[S5]` (`CKPA-154`) & RETEST (`CKPA-155`):** Chạy diễn tập/test tích hợp `KNW 04` Change Impact + purge `<= 5p` **có ONNX bật** và lưu log chứng minh. |
| **`[m-03]`** | **Minor** | `DAT 05` `TC-04` Conflict Detector: đảm bảo `HOLD` kích hoạt trực tiếp từ bộ phát hiện xung đột chính sách thay vì lỗi phụ trường tỷ giá FX + skip repair | Layer 2 deterministic conflict hold tại `backend/src/modules/answer/service.py:898` cần kiểm chứng trực tiếp ca `TC-04`. | **CHUYỂN `[S2]` (`CKPA-154`):** Xác minh/RCA ca `TC-04` bằng test tự động khẳng định `hold_reason` đến từ conflict detector; `[S4]` xác nhận lại ở `CKPA-155`. |
| **`[M-03]`** | **Major** | Mẫu ngẫu nhiên tái lập `>= 20%` `AnswerPackage` theo giao thức `CKPA-124` | Yêu cầu quy trình kiểm định độc lập của `[S4]` ở G4. | **KHÓA VÀO PHẠM VI `[S4]` (`CKPA-155`):** Đính kèm đầy đủ bảng bốc mẫu ngẫu nhiên tái lập `>= 20%` (`seed` công khai) trong báo cáo Retest G4 `CKPA-155`. |

---

## 3. Khóa Phạm Vi Retest Bắt Buộc Cho `CKPA-155` (`G4-AC01` — `0` Hạ Chuẩn)

Sau khi `[S2]` hoàn tất bản build khắc phục & báo cáo RCA tại **`CKPA-154`** (và mở tag/commit G4 RC ổn định trên `develop`), `[S4]` sẽ thực thi trọn bộ phạm vi Retest độc lập **`CKPA-155`** gồm `4` khối bắt buộc:

1. **Khối 1 — Full Sealed & Challenges Independent Retest (`180` ca — KHÔNG chạy rút gọn):**
   - `100 Sealed Acceptance Cases` + `80 Constructed Challenges` (`40 VN 02`) trên kho niêm phong `Errata v2.2 @ 3d9f7066` trong môi trường cô lập mạng (`--network none`, `0` Egress, giữ cứng Chinese Wall `0%` raw data/ID niêm phong).
   - **Ngưỡng bắt buộc (No Metric Dilution):** `Recall@5 >= 90%`, `0` lỗi Critical Control (`CC-01..CC-06`), `0` fabricated citations, giữ tách bảng `100 Sealed` vs `80 Challenges`, kèm phụ lục bốc mẫu tái lập `>= 20%` (`[M-03]`).
2. **Khối 2 — Kiểm chứng đóng dứt điểm `4` mục kỹ thuật G3 (`[M-08]`, `[M-07]`, `[M-06]`, `[m-03]`):**
   - Xác nhận unit/integration test xanh `100%` cho `k-anonymity >= 5` theo `distinct_reporters`, vòng đời `7` trạng thái `KNW 01`, `KNW 04` Change Impact + cache purge có ONNX bật, và `DAT 05` `TC-04` conflict hold.
3. **Khối 3 — Full Regression Suite (`Backend + Worker + Frontend Option D v2`):**
   - Backend `ruff` / `mypy` / `pytest` (`0` failed), Worker `pytest` (`0` failed), Frontend Option D v2 (`PR #143`) `tsc` / `lint` / `unit` / `build` / **Playwright E2E (`0` failed, gồm `INV-06` `409`/stale & RBAC)**.
4. **Khối 4 — Khóa toàn vẹn `SEC 04` / `O1 = OFF` / `OPS 08`:**
   - Xác nhận `ENABLE_O1_CONTEXT_IMPORT = false`, `LLM_ALLOW_TRAINING = false`, `LLM_ZERO_DATA_RETENTION = true`, `0%` PII, `0` secrets.

---

- **Ký ban hành Biên bản Kiểm toán Diff & Phạm vi Retest (`[S4]` Independent Quality Lead):** **`SIGNED_BY_S4_CKPA153_UNLOCK_CKPA154`** (`2026-12-28 13:35 UTC+7`) — Phạm Quý Hải *(`0` ca trực vận hành, chỉ đọc `read-only`)*.
- **Bàn giao mở khóa `CKPA-154`:** Chuyển trực tiếp `[S2]` Trần Quốc Hưng triển khai RCA & bản build khắc phục (`[M-08]`, `[M-07]`, `[M-06]`, `[m-03]`), đồng báo cáo `[P1]` Vắn Mỹ Vân & `[S1]` Hoàng Tiến.
