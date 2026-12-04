# KỊCH BẢN & BIÊN BẢN DIỄN TẬP CHANGE IMPACT, ACTIVE VIEW REFRESH & 5 NHÃN PHẢN HỒI KNW 07 (`CKPA-96`)

> **Trạng thái văn kiện:** `PASS_VERIFIED_ON_V033_RC` *(Đã tái kiểm chứng HTTP live toàn trình trên Supplier `v0.3.3-g2-rc @ 3753108` ngày `2026-12-04` sau khi đóng Issue #48 & Issue #66 — `9/9 PASS_VERIFIED`, tuân thủ No-Mock; giữ trạng thái xác nhận phối hợp `[P2]`/`[S2]` trung thực)*  
> **Mã Jira:** `CKPA-96` | **Epic:** `CKPA-85` (Gate G2 — Supervised Use Workspace & Assurance)  
> **Mã Tiêu chí G2:** `G2-AC02` | **Truy vết RFP:** `WP 05`, `KNW 04`, `KNW 06`, `KNW 07`, `SEC 01`, `SEC 05`, `OPS 05`, `Annex A Fig. 3`, `Annex B (SC-08: Withdrawal mid answer)`  
> **Nhánh Git:** `data/CKPA-96-v033-rc-live-reverification` *(bổ sung từ `data/CKPA-96-drill-withdrawal-change-impact`)*  
> **Assignee:** `[P3]` Knowledge & Data Steward (Purchaser)  
> **Collaborators:** `[P2]` Policy Owner, `[S2]` Integration Engineer  
> **Ngày thực thi live:** Vòng 1 `2026-11-30` (`b190c41`) | **Vòng 2 tái kiểm RC:** `2026-12-04 11:58:14 UTC+7` (`2026-12-04T04:58:14Z`, `v0.3.3-g2-rc @ 3753108`)  
> **Bằng chứng log thực thi thật:** `data/g2/ckpa-96/ckpa96_drill_live.log` (Pre-RC) & `data/g2/ckpa-96/ckpa96_drill_v033_rc_live.log` (`v0.3.3-g2-rc`)  
> **Ràng buộc Phạm vi & SoD:** `O1 = OFF` (`OPTION_O1_ENABLED = False`), `0% PII`, chỉ diễn tập trên dữ liệu Corpus G1 mở (`DOC-001..DOC-011`), không chạm `100 Sealed` / `80 Challenges`.

---

## 1. Mục tiêu & Điều kiện Chấp nhận (Acceptance Criteria — `G2-AC02`)

1. **Change Impact & Cache Invalidation (`KNW 04`, `SEC 05`, `Annex B SC-08`):**
   - Mỗi câu trả lời trước khi sửa/thu hồi phải ánh xạ tới đúng `document_version_id` / `policy_version_id` nguồn.
   - Khi `[P2]` kích hoạt thu hồi (`POST /api/v1/admin/policies/{policy_version_id}/withdraw`), trạng thái authoritative (`withdrawn`) phải được **commit trước khi trả acknowledgement**, đồng thời ghi nhận **Change Impact Report** (`stale_answers_marked >= 1`) và `cache_purge_deadline_seconds <= 300`.
   - Vai trò `steward` không được tự ý gọi `/withdraw` hoặc `/transition` (`SEC 01` / `KNW 03`).
2. **Active View Refresh Limits (`KNW 04`, `OPS 05`):**
   - Màn hình Workspace đang mở có câu trả lời cũ phải gắn cờ **Stale / Withdrawn** khi xác thực lại (`POST /api/v1/validation/verify`, chu kỳ làm mới `60s`) và chặn rò rỉ chéo người dùng (`HTTP 403`).
   - Ghi nhận trung thực **giới hạn thiết kế**: văn bản người dùng đã xem hoặc copy ra ngoài Workspace không thể thu hồi kỹ thuật; nhân viên bắt buộc đối chiếu nguồn hiện hành trước khi hành động (`KNW 02`, `Annex A Fig. 3`).
3. **5 Nhãn Phản hồi `KNW 07` & Hàng đợi Ứng viên `KNW 06`:**
   - Ghi nhận tách bạch đủ 5 nhãn `FeedbackReason`: `missing_source`, `outdated_rule`, `wrong_scope`, `missing_exception`, `rejected` qua `POST /api/v1/feedback` với `auto_applied = false`.
   - Báo cáo chủ đề lặp lại chưa trả lời được (`GET /api/v1/feedback/unanswered-topics`) áp dụng `k-anonymity` (`k >= 5`), ẩn danh và che PII (`[redacted_email]`), **0% rò rỉ ngữ cảnh không được phân quyền**.

---

## 2. Xác minh Tiền đề Chạy Thật (Pre-Flight Verification — `2026-11-30`)

| # | Điều kiện bắt buộc | Trạng thái thực tế | Bằng chứng xác minh |
| :---: | :--- | :---: | :--- |
| 1 | `CKPA-94` (`[S2]`) & `CKPA-98` (`[S5]`) đã merge vào Supplier `develop` | `PASS` | PR #46 (`c1539fe`, `19:59`) & PR #47 (`b190c41`, `20:25`) đã merge trên `ho4ngTien/CRM-Knowledge-and-Policy-Assistant`. |
| 2 | Backend Supplier chạy live HTTP (`src.main:app` + SQLAlchemy ORM thật) | `PASS` | Khởi chạy `uvicorn` tại `http://127.0.0.1:18096` với 22 bảng ORM thật (`APP_ENV=test`, `O1=False`). |
| 3 | Token JWT `SEC 01` chuẩn cho 4 vai trò (`reader`, `steward`, `policy_owner`, `administrator`) | `PASS` | Cấp phát động từ `create_access_token` (`p4-tra-my`, `p3-chi-kha`, `p2-huu-tai`, `s5-ngoc-duy`); không lưu token vào repo. |
| 4 | Đối chiếu đồng bộ Corpus G1 Purchaser vs Supplier (`14` tệp) | `PASS` | `verify-corpus-sync`: **`14/14` MATCH (`0` mismatch)**; import `Policy_Corpus_G1_Full.csv`: `93` Accepted + `3` Quarantined (`DAT 08`). |

---

## 3. Kết quả Diễn tập Live Chi tiết (`data/g2/ckpa-96/ckpa96_drill_live.log`)

### 3.1. Nhóm A — Thu hồi Khẩn, Phân quyền RBAC, Change Impact & Fail-Closed (`KNW 04`, `SEC 05`, `OPS 05`, `SC-08`)

| Mã ca | Endpoint / Thao tác live | Kết quả thực thi thực tế | Trạng thái | Bằng chứng (HTTP / Hash) |
| :---: | :--- | :--- | :---: | :--- |
| **`DRILL-CI-01`** | `POST /api/v1/answer` (`reader` `p4-tra-my`, 6 chiều `DAT 04`, `2026-11-25`) | Tạo `answer_id=ANS-1735C9624E`, `o1_enabled=False`, đồng bộ lưu DB qua `AnswerOrchestratorService._persist_answer_package` | **`PASS_VERIFIED`** | `HTTP 200`, `sha256=a11e3d26469124d6` |
| **`DRILL-RBAC-01`** | `POST /api/v1/admin/policies/POL-001:VER-001/withdraw` & `/transition` (`steward` `p3-chi-kha`) | Bị chặn hoàn toàn cả 2 endpoint theo sửa lỗi RBAC của PR #46 (`CKPA-94`) | **`PASS_VERIFIED`** | `HTTP 403 / 403` |
| **`DRILL-CI-02`** | `POST /api/v1/admin/policies/POL-001:VER-001/withdraw` (`policy_owner` `p2-huu-tai`) | Commit `status=withdrawn`, `stale_answers_marked=1`, `cache_purge_deadline_seconds=300`, sinh `change_impact_report_id=IMP-5D8F05AD8B824AB2` | **`PASS_VERIFIED`** | `HTTP 200`, `sha256=578d8d40236f2462` |
| **`DRILL-CI-03`** | `GET /api/v1/admin/change-impacts?policy_version_id=POL-001:VER-001` (`steward`) | Trả về `1` báo cáo `event_type=immediate_withdrawal`, `stale_answers_marked=1`, `active_view_refresh_interval_seconds=60` | **`PASS_VERIFIED`** | `HTTP 200` |
| **`DRILL-CI-04`** | `POST /api/v1/validation/verify` (`reader` sở hữu + `steward` chéo user) | Chủ sở hữu nhận `is_valid=False`, `stale=True`, `refresh_s=60`; truy vấn chéo user bị chặn `AccessDenied` | **`PASS_VERIFIED`** | `HTTP 200 / 403` |
| **`DRILL-CI-05`** | `POST /api/v1/admin/emergency-disable` (`administrator` `s5-ngoc-duy`, `disabled=True`) → `POST /api/v1/answer` | Trả `status=hold`, `hold_reason="OPS 05 Emergency Disable active; fail-closed HOLD enforced."`; tắt cờ khi thiếu Redis fail-closed `HTTP 503` | **`PASS_VERIFIED`** | `HTTP 200 / 200 / 503` |

### 3.2. Nhóm B — Active View Refresh Limits (`KNW 04`, `OPS 05`)

| Mã ca | Hạng mục xác minh | Kết quả thực thi thực tế | Trạng thái | Ghi chú giới hạn thiết kế |
| :---: | :--- | :--- | :---: | :--- |
| **`DRILL-AV-01`** | Xác thực lại trạng thái câu trả lời đang mở qua `POST /api/v1/validation/verify` & polling `60s` (`frontend/src/app/chat/page.tsx`) | Server trả `stale=True`, `is_valid=False`, `active_view_refresh_interval_seconds=60`; buộc chạy fresh query | **`PASS_VERIFIED`** | Chu kỳ polling `60s` + khi `focus` tab |
| **`DRILL-AV-02`** | Giới hạn thiết kế với văn bản đã xem hoặc copy ra ngoài Workspace | Ghi nhận rõ giới hạn: nội dung đã nhìn thấy/sao chép ra ngoài không thể thu hồi kỹ thuật; giữ nguyên footer `INTERNAL_USE_WARNING_VI` yêu cầu kiểm tra nguồn hiện hành trước khi hành động (`KNW 02`, `OPS 05`) | **`PASS_VERIFIED`** | Bắt buộc duy trì trên UI G2/G3 |

### 3.3. Nhóm C — Kiểm thử 5 Nhãn Phản hồi `KNW 07` & Chủ đề Lặp lại Ẩn danh (`KNW 06`, `KNW 07`)

| Mã ca | Nhãn / Kiểm soát | Kết quả thực thi thực tế | Trạng thái | Bằng chứng |
| :---: | :--- | :--- | :---: | :--- |
| **`DRILL-FB-01..05`** | Đủ 5 nhãn `missing_source`, `outdated_rule`, `wrong_scope`, `missing_exception`, `rejected` | Cả `5/5` nhãn ghi nhận thành công qua `POST /api/v1/feedback`, `100%` mang `auto_applied=False` (`KNW 06`) | **`PASS_VERIFIED`** | `HTTP 201` (x5) |
| **`DRILL-FB-06`** | Hàng đợi ứng viên & tổng hợp chủ đề lặp lại ẩn danh (`k >= 5` + che PII) | `GET /api/v1/feedback/candidates`: `5` bản ghi (`auto_applied=False`). `GET /api/v1/feedback/unanswered-topics`: tại `k < 5` trả `[]` (ẩn); tại `k = 5` trả `count=5`, topic tự động che email thành `[redacted_email]`, `0%` lộ `reporter_id`/`task_id` | **`PASS_VERIFIED`** | `HTTP 200 / 200 / 200` |

---

## 4. Hai (02) Phát hiện Tích hợp Thực tế Cần `[S2]`/`[S1]` Vá Trước Khi Đóng Băng Tag `v0.3.0-g2-rc` (`CKPA-101`)

Tuân thủ nguyên tắc **No-Mock & trung thực kiểm định**, quá trình diễn tập live trên `develop @ b190c41` phát hiện 2 lỗi tích hợp thực tế phía Supplier cần vá trước `CKPA-101`:

1. **[Blocker Pre-RC] Lỗi `SourceConflict` khi nạp `Critical_Fields_G1_Full.csv` sau `Policy_Corpus_G1_Full.csv` (`backend/src/modules/ingestion/service.py:1126`):**
   - **Hiện tượng:** Khi nạp bộ CSV G1 đầy đủ, `Policy_Corpus_G1_Full.csv` tạo 11 bản `DOC-001:VER-001` .. `DOC-011:VER-001`. Sau đó nạp `Critical_Fields_G1_Full.csv` (có `document_version_id = "VER-001"`), hàm `_resolve_critical_field_document_version()` dò `version.id.endswith(":VER-001")` khớp nhiều tài liệu nên ném `SourceConflict` và chặn nạp 40 critical fields.
   - **Khuyến nghị `[S2]`:** Khớp theo cặp `(policy_id / source_ref / document_id, document_version_id)` thay vì chỉ dò hậu tố `:VER-001`.
2. **[Major Pre-RC] `POST /api/v1/answer` chưa tự động lưu `AnswerPackageRecord` xuống DB (`backend/src/modules/answer/router.py:21`):**
   - **Hiện tượng:** Router `POST /api/v1/answer` hiện gọi `service.build_guarded_response(...)` (chưa truyền `db: AsyncSession`), nên không tự gọi `_persist_answer_package(...)` như trong `execute_pipeline(db, ...)`. Hệ quả là nếu chỉ gọi HTTP `POST /api/v1/answer` rồi gọi `/withdraw`, DB chưa có dòng `AnswerPackageRecord` để tự đánh dấu `stale`.
   - **Khuyến nghị `[S2]`:** Đấu nối `POST /api/v1/answer` lưu `AnswerPackageRecord` + `AnswerCitationRecord` (gắn `policy_version_id`) qua `db: AsyncSession` trước khi đóng băng `v0.3.0-g2-rc`.

---

## 5. Tái kiểm chứng Live HTTP trên Release Candidate `v0.3.3-g2-rc` (`3753108` — `2026-12-04`)

Sau khi đội Supplier hoàn tất đóng **Issue #48** (PR #50/#51) và **Issue #66** (PR #69 -> `v0.3.2-g2-rc`, PR #70 -> `v0.3.3-g2-rc` trên `Song-Nhat/CRM-Knowledge-and-Policy-Assistant`), `[P3]` đã thực thi tái kiểm chứng toàn trình qua HTTP live (`uvicorn` + SQLAlchemy ORM thật + Redis thật + `OpenAICompatibleGateway` + 2 tệp CSV G1 `Policy_Corpus_G1_Full.csv` & `Critical_Fields_G1_Full.csv`):

- **Automated Test Suite (`v0.3.3-g2-rc @ 3753108`):** `mypy backend/src` (`0` lỗi trên `85` files), `pytest` backend **`466 passed, 1 skipped`**, `pytest` worker **`24 passed, 3 skipped`**, đối soát `verify-corpus-sync` **`14/14 MATCH`**.
- **Nạp Corpus G1 thực tế (xác nhận đóng Issue #48):** `Policy_Corpus_G1_Full.csv` (`93` accepted, `3` quarantined) & `Critical_Fields_G1_Full.csv` (**`40/40` accepted, `0` `SourceConflict`**), khởi tạo đủ `9` `PolicyVersion`.
- **Kết quả Live HTTP Drill (`data/g2/ckpa-96/ckpa96_drill_v033_rc_live.log` — `9/9 PASS_VERIFIED`):**

| Mã ca | Kết quả thực tế trên `v0.3.3-g2-rc` (`3753108`) | Trạng thái |
| :---: | :--- | :---: |
| **`DRILL-CI-01`** | `POST /api/v1/answer` qua `OpenAICompatibleGateway`: `HTTP 200`, `status=answered_with_conditions`, `answer_id=ANS-2B78E9B63E`, **`citations=1` (`PAS-004` / `DOC-001:VER-001`)**, `o1=False` — xác nhận **Issue #66 đã vá triệt để** | **`PASS_VERIFIED`** |
| **`DRILL-RBAC-01`** | `steward` bị chặn `HTTP 403` trên cả `/withdraw` và `/transition` (`SEC 01` / `KNW 03`) | **`PASS_VERIFIED`** |
| **`DRILL-CI-02`** | `policy_owner` gọi `POST /api/v1/admin/policies/PV-001/withdraw`: `HTTP 200`, `status=withdrawn`, **`stale_answers_marked=1`**, `cache_purge_deadline_seconds=300`, `impact_id=IMP-0ED9E9E942284D75` | **`PASS_VERIFIED`** |
| **`DRILL-CI-03`** | `GET /api/v1/admin/change-impacts?policy_version_id=PV-001`: `HTTP 200`, `reports=1`, `event=immediate_withdrawal`, `refresh_s=60` | **`PASS_VERIFIED`** |
| **`DRILL-CI-04`** | `POST /api/v1/validation/verify`: chủ sở hữu nhận `is_valid=False`, `stale=True`, `refresh_s=60`; chéo user bị chặn `HTTP 403` | **`PASS_VERIFIED`** |
| **`DRILL-CI-04B`** | Truy vấn lại sau khi thu hồi `PV-001`: `HTTP 200`, `status=hold`, `new_answer_id=ANS-7626A19572`, `leaked_withdrawn_ver=False` (không tái sử dụng cache cũ) | **`PASS_VERIFIED`** |
| **`DRILL-CI-05`** | `OPS 05` Emergency Disable (`disable=200`) chặn `POST /api/v1/answer` sang `status=hold` (`OPS 05 Emergency Disable active; fail-closed HOLD enforced.`); khôi phục (`restore=200`) | **`PASS_VERIFIED`** |
| **`DRILL-FB-01..05`** | Đủ `5/5` nhãn `KNW 07` (`missing_source`, `outdated_rule`, `wrong_scope`, `missing_exception`, `rejected`) trả `HTTP 201`, `auto_applied=False` | **`PASS_VERIFIED`** |
| **`DRILL-FB-06`** | Hàng đợi `candidates=5` (`auto_applied=False`); `unanswered-topics` ẩn khi `k < 5` (`[]`), tổng hợp khi `k = 5` và tự che PII (`[redacted_email]`) | **`PASS_VERIFIED`** |

---

## 6. Kết luận & Xác nhận Nghiệm thu (`CKPA-96` — `G2-AC02`)

- **Kết luận diễn tập:** **`9/9` nhóm kiểm thử HTTP live trên `v0.3.3-g2-rc` (`3753108`) đạt `PASS_VERIFIED`**. Cả 02 phát hiện tích hợp Pre-RC (Mục 4 — Issue #48) và lỗi chặn trích dẫn trên `v0.3.1-g2-rc` (Issue #66) đều đã được xác minh khắc phục hoàn toàn ở runtime.
- **Trạng thái đối soát SoD:** `[P3]` hoàn tất toàn bộ phần diễn tập & bằng chứng kỹ thuật của `CKPA-96`; giữ cột xác nhận của `[P2]` và `[S2]` đúng nguyên tắc No-Mock cho đến khi 2 vai trò xác nhận phối hợp trên Jira `CKPA-96`.

| Vai trò RFP | Trách nhiệm | Trạng thái xác nhận |
| :--- | :--- | :---: |
| **`[P3]` Knowledge & Data Steward** | Chủ trì diễn tập `SC-08` (Pre-RC `2026-11-30` & tái kiểm `v0.3.3-g2-rc` `2026-12-04`) | **`PASS_VERIFIED (2026-12-04)`** |
| **`[P2]` Policy Owner** | Phối hợp xác nhận quy trình thu hồi & hàng đợi ứng viên `KNW 06` | `PENDING` |
| **`[S2]` Integration Engineer** | Đã vá Issue #48 & hoàn thiện WP 05 (`PR #50/#51/#65/#67`); chờ xác nhận chốt trên Jira `CKPA-96` | `PENDING` |
