# BIÊN BẢN XÁC NHẬN ĐỘC LẬP `0` CHẠM LÕI `SEC 08` & FULL QA PRE-G4 (`CKPA-195` / STORY `CKPA-191`)

> **Dự án:** Trợ lý Tri thức và Chính sách CRM (SongNhat CRM Knowledge and Policy Assistant — SCRM / CKPA)  
> **Mã công việc Jira:** `CKPA-195` (`[S4] Độc lập SoD: Đóng gói DEL 03 Deliverables, chạy Full QA (E2E 409/stale) & ký SEC 08`) | **Parent Story:** `CKPA-191` | **Sổ đối chiếu Diff G4:** `CKPA-153`  
> **Phụ trách kiểm toán & ký ban hành:** `[S4]` Phạm Quý Hải *(Independent Quality Lead — tuân thủ nghiêm SoD `RULE-11-05`, `0%` chỉnh sửa mã nguồn/test của `S2`/`S3`/`S5`, chỉ đọc `read-only`)*  
> **Báo cáo trực tiếp (SoD):** `[P1]` Vắn Mỹ Vân *(Purchaser Sponsor / Product Owner)*  
> **Nhánh tích hợp được kiểm chứng:** `Song-Nhat/CRM-Knowledge-and-Policy-Assistant` — `origin/chore/ckpa-191-g4-cleanup`  
> **Baseline G3 Freeze → Head tích hợp cuối:** `a2f7251e` → **`0f9738a`** (`0f9738ad1760c5707f77672b914ae1b66da21103`)  
> **Thời điểm xác nhận (`UTC+7`):** `2026-12-23 22:35 +07:00`  
> **Kết luận chính thức (`[S4]`):** **`PASS — SIGNED_BY_S4_ZERO_SEC08_TOUCH (GIỮ CỨNG G3 CODE FREEZE: CHỈ MERGE VÀO develop/main SAU KHI KÝ GATE G3 NGÀY 28/12/2026)`**

---

## 1. Xác Minh Trọn Bộ Hợp Nhất `S2 + S3 + S5` Trên `origin/chore/ckpa-191-g4-cleanup`

| Sub-task | Phụ trách | Pull Request (Build Repo) | Commit / Merge Head | Phạm vi thay đổi đã kiểm chứng | Trạng thái |
| :---: | :---: | :--- | :---: | :--- | :---: |
| **`CKPA-192`** | `[S2]` Trần Quốc Hưng | PR `#133` (`MERGED`) | `5f200ad` / `2fc8dbb` | Xóa scripts cũ/chết, move `5` tệp evidence vào `ops/evidence/pre-g3-benchmarks/`, gộp test quote & sửa `test_citation_ux_and_cache.py` | **VERIFIED** |
| **`CKPA-193`** | `[S3]` Phạm Lương Yến Nhi | PR `#134` (`MERGED`) | `3fcc1db` / `a5ae5c7` | Xóa mã chết Tier 0 (`backend/src/main.py` / FE) & gom hook `useActiveViewGuard.ts` (`60s` + `focus` + `visibilitychange`, giữ nguyên fail-closed `409`/stale) | **VERIFIED** |
| **`CKPA-194`** | `[S5]` Nguyễn Ngọc Duy | PR `#136` (`MERGED`) | `ed496c4..ae5d80e` / `0f9738a` | Thêm `.graphifyignore`, YAML anchors (`x-common-env`) cho `4` tệp `docker-compose*.yml`, thêm `ops/evidence/pre-g3-benchmarks/SHA256SUMS.txt` (`5/5` LF) | **VERIFIED** |
| **Ghi nhận chặn ngoài phạm vi** | `[S1]` / `[S3]` | PR `#132` (`HOLD / DO NOT MERGE`) | `3faca74` | `[S4]` đã phát hiện & yêu cầu `REQUEST CHANGES` do nhánh `feat/post-g3-arch-and-frontend-redesign` chạm `backend/src/modules/knowledge/retrieval/service.py` (`SEC 08`); đã chặn không merge vào `chore/ckpa-191-g4-cleanup` | **BLOCKED_AS_REQUIRED** |

---

## 2. Xác Nhận `0` Thay Đổi Trong Lõi Đóng Băng `SEC 08` (`git diff --name-only a2f7251e..0f9738a`)

- **Tổng số tệp thay đổi trên toàn nhánh tích hợp (`a2f7251e..0f9738a`):** **`31` tệp**.
- **Delta sau khi merge PR `#136` (`a5ae5c7..0f9738a`):** **`6` tệp thuần infra/checksum** (`.graphifyignore`, `4` tệp `docker-compose*.yml`, `ops/evidence/pre-g3-benchmarks/SHA256SUMS.txt`) — **`0` thay đổi trong `backend/src/`, `frontend/src/`, `worker/src/`**.
- **Đối soát vùng lõi đóng băng `SEC 08`** (`prompts/`, `ai_gateway/`, `selection/`, `retrieval/`, `validation/`, `stale.py`): **`0` tệp chạm (`SEC08_HITS = 0` — PASS)**.

### Danh sách kiểm kê trọn bộ `31` tệp (`a2f7251e..0f9738a` — đầu vào trực tiếp cho sổ diff `CKPA-153`)
1. `.graphifyignore` *(PR #136)*
2. `backend/scripts/benchmark_ops01_500.py` *(PR #133)*
3. `backend/scripts/benchmark_ops02.py` *(PR #133)*
4. `backend/scripts/benchmark_ops02_p95_5users.py` *(PR #133)*
5. `backend/scripts/import_family1.py` *(PR #133)*
6. `backend/scripts/verify_ckpa114_ops06_ops08_readiness.py` *(PR #133)*
7. `backend/src/main.py` *(PR #134 — chỉ xóa dead code Tier 0, ngoài lõi `SEC 08`)*
8. `backend/tests/answer/test_citation_ux_and_cache.py` *(PR #133)*
9. `backend/tests/answer/test_validation_quote_normalization.py` *(PR #133)*
10. `backend/tests/test_validation_quote_normalization.py` *(PR #133)*
11. `docker-compose.eval.yml` *(PR #136)*
12. `docker-compose.gpu.yml` *(PR #136)*
13. `docker-compose.prod.yml` *(PR #136)*
14. `docker-compose.yml` *(PR #136)*
15. `docs/archive/sprint-logs/ckpa-105-swarming-log.md` *(PR #133)*
16. `docs/archive/sprint-logs/ckpa-120-sprint6-review-retro-w4-hours.md` *(PR #133)*
17. `docs/archive/sprint-logs/ckpa-56-sprint3-review-retro.md` *(PR #133)*
18. `docs/archive/sprint-logs/ckpa-71-sprint4-review-retro.md` *(PR #133)*
19. `docs/work-packages/ckpa-133-g3-p01-activation-and-annex-e-framework.md` *(PR #133)*
20. `frontend/src/app/chat/page.tsx` *(PR #134)*
21. `frontend/src/app/evidence/page.tsx` *(PR #134)*
22. `frontend/src/components/EvidenceDrawer.tsx` *(PR #134)*
23. `frontend/src/hooks/useActiveViewGuard.ts` *(PR #134)*
24. `frontend/src/lib/api.ts` *(PR #134)*
25. `frontend/src/types/answer.ts` *(PR #134)*
26. `ops/evidence/pre-g3-benchmarks/CKPA-114_OPS06_OPS08_Pre_G3_Readiness_Report.md` *(PR #133)*
27. `ops/evidence/pre-g3-benchmarks/CKPA-114_OPS06_OPS08_Readiness_Log.json` *(PR #133)*
28. `ops/evidence/pre-g3-benchmarks/CKPA-60_OPS01_Benchmark_500_Rows_LKG_Report.md` *(PR #133)*
29. `ops/evidence/pre-g3-benchmarks/CKPA-99_OPS02_Benchmark_Log.json` *(PR #133)*
30. `ops/evidence/pre-g3-benchmarks/CKPA-99_OPS02_Benchmark_p95_5Users_Report.md` *(PR #133)*
31. `ops/evidence/pre-g3-benchmarks/SHA256SUMS.txt` *(PR #136)*

---

## 3. Bằng Chứng Full QA Độc Lập & Đóng Gói `DEL 03` (`CKPA-195`)

| Hạng mục DoD (`CKPA-195`) | Mốc commit kiểm chứng | Kết quả kiểm chứng độc lập | Trạng thái |
| :--- | :---: | :--- | :---: |
| **Đóng gói `DEL 03` (`G1/G2/G3`) sang `Song-Nhat/CKPA-Deliverables`** | `78b6cb8` (**PR `#2` MERGED**) | `DEL03_Evidence/{G1_Offline,G2_Evaluation,G3_Pilot}` đủ `README.md` + `SHA256SUMS.txt`, CI `2/2 PASS`, `0%` PII, Chinese Wall OK *(bổ sung `CKPA-135` qua PR `#4` MERGED)* | **PASS (MERGED)** |
| **Backend `pytest -q` (`APP_ENV=test`)** | `a5ae5c7` (`0` app-code delta tới `0f9738a`) + contract test trực tiếp trên `0f9738a` | **`888 passed, 3 skipped, 0 failed`** *(Python `3.12.10`, `tokenizers>=0.20,<0.24` đúng `pyproject.toml`; `>=` baseline `a2f7251e`)* + `tests/core/test_srs_scaffold_contracts.py` **PASS trực tiếp trên `0f9738a`** | **PASS** |
| **Worker `pytest worker/tests -q`** | `a5ae5c7` (`0` worker delta tới `0f9738a`) | **`41 passed, 5 skipped, 0 failed`** (`67.80s`) | **PASS** |
| **Frontend `tsc` / `lint` / `unit` / `next build`** | `a5ae5c7` (`0` FE delta tới `0f9738a`) | `tsc` exit `0` · `lint` `0` warnings · `unit` **`6/6 PASS`** · `Next.js 15.5.29` build exit `0` | **PASS** |
| **Playwright E2E (`npm run test:e2e`, gồm `409`/stale)** | `a5ae5c7` (`0` FE delta tới `0f9738a`) | **`20 / 20 PASS`** (`45.4s`, `0` failed), gồm kịch bản bắt buộc `INV-06 active-view containment: EvidenceDrawer 409 & stale close, and /evidence 409 searchResults redaction + polling stop` (`15.6s` PASS) & `Hold/Stale states on /chat` (`26.1s` PASS) cho hook `useActiveViewGuard.ts` | **PASS** |
| **Toàn vẹn `ops/evidence/pre-g3-benchmarks/SHA256SUMS.txt`** | `0f9738a` (PR `#136`) | Đối soát độc lập **`5/5` tệp khớp `SHA-256`** chuẩn LF no-BOM (`0` lệch) | **PASS** |
| **Tuân thủ SoD (`RULE-11-05`)** | Toàn bộ quá trình | `[S4]` chỉ đọc `read-only` (`0%` chỉnh sửa code/test của `S2`/`S3`/`S5`) | **PASS** |

---

## 4. Ràng Buộc G3 Code Freeze & Chuyển Giao Sang `CKPA-153`

1. **Giữ cứng G3 Code Freeze (Điều kiện #1 của `[P1]`):** Biên bản này xác nhận chất lượng & `0` chạm lõi `SEC 08` trên nhánh tích hợp `origin/chore/ckpa-191-g4-cleanup @ 0f9738a`. **Tuyệt đối KHÔNG merge `chore/ckpa-191-g4-cleanup` vào `develop`/`main` và KHÔNG deploy lên Live Pilot VM trước khi ký xong Gate G3 (`28/12/2026`).**
2. **Truy vết sang G4 (`CKPA-153`):** Danh sách đủ `31` tệp ở Mục 2 và commit `0f9738a` được ghi nhận sẵn làm đầu vào đối chiếu cho sổ kiểm toán Post-G3 Diff (`CKPA-153`).

---

- **Ký ban hành xác nhận độc lập (`[S4]` Independent Quality Lead):** **`SIGNED_BY_S4_SEC08_ZERO_TOUCH`** (`2026-12-23 22:35 UTC+7`) — Phạm Quý Hải *(Independent Quality Lead, `0` ca trực vận hành)*.
- **Tiếp nhận phê duyệt đóng `CKPA-195` & lưu giữ mở khóa sau G3 (`[P1]` Purchaser Sponsor / PO):** `PENDING_RECEIPT` — Vắn Mỹ Vân.
