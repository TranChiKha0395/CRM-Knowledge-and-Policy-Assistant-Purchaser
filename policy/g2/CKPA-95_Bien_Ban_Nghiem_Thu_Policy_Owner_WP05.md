# [G2][Accepted for G2] CKPA-95 — Biên bản Nghiệm thu Policy Owner WP 05 (`G2-AC01`, `G2-AC02`)

- **Mã công việc (Jira):** `CKPA-95`
- **GitHub Branch:** `policy/CKPA-95-accept-publish-referral-flow`
- **Mã Tiêu chí G2:** `G2-AC01`, `G2-AC02`
- **Phạm vi RFP / SRS:** `WP 05`, `KNW 03`, `KNW 04`, `KNW 05`, `KNW 06`, `SEC 04`
- **Người thực hiện (Assignee):** `[P2] Hữu Tài` (Jira: `Huutai12`, `user_id: p2-huu-tai`)
- **Đồng phối hợp (Collaborators):** `[P3] Chí Kha` (Jira: `Kha Trần Chí`), `[S2] Quốc Hưng`, `[S1] Hoàng Tiến` (Jira: `Tiến Hoàng`)
- **Ngày thực hiện & nghiệm thu:** `2026-12-01` → `2026-12-04` | **Estimate:** `6h`
- **Baseline hệ thống nghiệm thu:**
  - Pre-RC Baseline: Supplier `CRM-Knowledge-and-Policy-Assistant` @ `b190c41` (118/118 Regression & Contract Tests PASSED)
  - RC Final Verification: Release Candidate **`v0.3.3-g2-rc`** (`CKPA-101` — Xác minh thực địa UI `/admin`, `/referrals` & `KNW 04` `stale_answers_marked >= 1`)
- **Hồ sơ bằng chứng kiểm thử đính kèm (`policy/g2/`):**
  - Log kiểm thử Pre-RC: `policy/g2/ckpa95_wp05_pre_rc_verification.log`
  - Log kiểm thử RC (`v0.3.3-g2-rc`): `policy/g2/ckpa95_wp05_rc_verification.log`
  - Bằng chứng API & UI RC (`v0.3.3-g2-rc`):
    - `policy/g2/CKPA-95_UI_admin_check.png`
    - `policy/g2/CKPA-95_UI_referrals_check.png`
    - `policy/g2/CKPA-95_R2_POST_withdraw_PV-001_stale1.json` & `policy/g2/CKPA-95_R2_POST_withdraw_PV-001_stale1.png`
    - `policy/g2/CKPA-95_R3_POST_validation_verify_stale_true.json` & `policy/g2/CKPA-95_R3_POST_validation_verify_stale_true.png`
- **Trạng thái nghiệm thu chính thức:** **`ACCEPTED FOR G2`** *(Đã hoàn tất kiểm thử cả API & UI trên bản RC `v0.3.3-g2-rc`, xác nhận `stale_answers_marked >= 1`)*

---

## 1. Phạm vi & Bảng Đối chiếu Tiêu chí Chấp nhận (`G2-AC01`, `G2-AC02`)

| Mã tiêu chí | Hạng mục nghiệm thu (`WP 05`) | Thành phần API / Giao diện đối chiếu | Kết quả nghiệm thu thực tế (`Pre-RC` + `v0.3.3-g2-rc`) | Trạng thái |
| :--- | :--- | :--- | :--- | :---: |
| **G2-AC01** (`KNW 03`) | Duyệt chuyển trạng thái chính sách đầy đủ chuỗi vòng đời (`Draft` → `Owner reviewed` → `Approved` → `Scheduled` → `Effective`) và chặn nhảy cóc/chuyển ngược trái quy trình | API `POST /api/v1/admin/policies/{id}/transition` & UI `/admin` (`Policy Governance`) | Chuyển tuần tự 4 bước thành công (`HTTP 200`), gắn `actor_id = "p2-huu-tai"`; thử chuyển ngược `effective -> draft` bị chặn với `HTTP 409 SOURCE_CONFLICT`; đã xác minh thực địa trên giao diện `/admin` (`CKPA-95_UI_admin_check.png`). | **ACCEPTED FOR G2** |
| **G2-AC01** (`KNW 04`) | Thu hồi khẩn cấp (`Withdrawn`), đánh dấu `stale_answers_marked >= 1` và ghi nhận báo cáo tác động thay đổi (`Change Impact`) | API `POST /api/v1/admin/policies/{id}/withdraw`, `GET /api/v1/admin/change-impacts`, `POST /api/v1/validation/verify` & UI `/admin` (`Danger Zone`) | Trạng thái chuyển sang `withdrawn` (`HTTP 200`), `cache_purge_deadline_seconds = 300` (`<= 5m`). Trên bản RC `v0.3.3-g2-rc`, xác nhận **`stale_answers_marked = 1` (`>= 1`)** và endpoint `/api/v1/validation/verify` chặn sử dụng gói câu trả lời cũ (`is_valid: false`, `stale: true`) (`CKPA-95_R2_...png`, `CKPA-95_R3_...png`). | **ACCEPTED FOR G2** |
| **G2-AC02** (`KNW 05`) | Xử lý phiếu Local Referral theo đúng 3 trạng thái (`referred` → `owner_responded` → `closed`), bảo đảm không ghi ngược dữ liệu vào CRM | API `POST/GET/PATCH /api/v1/referral` & UI `/referrals` (`Referrals View`) | Phiếu `REF-8EA1FDB565` đi qua đủ 3 trạng thái (`HTTP 201` / `HTTP 200`), lưu đầy đủ `responded_by`, `owner_responded_at`, `closed_by`, `closed_at` cho `p2-huu-tai`; không phát sinh write-back sang CRM; đã xác minh thực địa UI `/referrals` (`CKPA-95_UI_referrals_check.png`). | **ACCEPTED FOR G2** |
| **G2-AC02** (`KNW 06`) | Kiểm soát & rà soát hàng đợi đề xuất ứng viên cập nhật tri thức (`feedback_candidate`), bảo đảm không tự động áp dụng bỏ qua Policy Owner | API `POST /api/v1/feedback`, `GET /api/v1/feedback/candidates`, `GET /api/v1/feedback/unanswered-topics` | Đề xuất `FBK-5B320E69F4` nằm ở hàng đợi chờ `feedback_candidate` với `auto_applied: false`; mọi cập nhật nội dung chính thức đều phải đi qua luồng phê duyệt `KNW 03` của Policy Owner. | **ACCEPTED FOR G2** |
| **SEC 04** / `KNW 03` | Truy vết lịch sử & audit bất biến (`actor` & `timestamp`) trên toàn bộ thao tác phê duyệt, thu hồi và đóng phiếu | Audit & Lifecycle Persistence (`policy_version`, `change_impact`, `referral`) | 100% thao tác API và UI ghi nhận chính xác `actor_id = "p2-huu-tai"` (`responded_by`, `closed_by`) và dấu thời gian chuẩn ISO-8601 (`ckpa95_wp05_pre_rc_verification.log` & `ckpa95_wp05_rc_verification.log`). | **ACCEPTED FOR G2** |

---

## 2. Bằng chứng Kiểm thử Thực tế (Pre-RC & RC `v0.3.3-g2-rc` Execution Evidence)

### 2.1. Kiểm thử Tự động (Pytest Regression & Contract Suite)
- **Lệnh thực thi:** `pytest -k "ckpa92 or ckpa94 or referral or policy" -v` (log chi tiết tại `policy/g2/ckpa95_wp05_pre_rc_verification.log`)
- **Kết quả:** **118 / 118 PASSED (100%)** — bao phủ ma trận vòng đời 7×7 (49 cặp chuyển đổi `KNW 03`), cơ chế thu hồi khẩn cấp `KNW 04`, và 9 kịch bản Local Referral 3 trạng thái (`KNW 05`).

### 2.2. Luồng `KNW 03` — Duyệt chuyển trạng thái & Chống nhảy cóc (`WP 05` Policy Governance)
- **Tài khoản thực hiện:** `p2-huu-tai` (`role: policy_owner`)
- **Đối tượng kiểm thử:** `policy_version_id = "PV-QUOTE-2026-V2"` (`DOC-QUOTE-001` — *Quy định phê duyệt chiết khấu báo giá*)

| Bước | Hành động & Endpoint | HTTP | Kết quả phản hồi thực tế (JSON) |
| :--- | :--- | :---: | :--- |
| 1 | `draft -> owner_reviewed` (`POST /api/v1/admin/policies/PV-QUOTE-2026-V2/transition`) | `200` | `{"policy_version_id": "PV-QUOTE-2026-V2", "previous_status": "draft", "current_status": "owner_reviewed", "actor_id": "p2-huu-tai", "change_impact_report_id": null}` |
| 2 | `owner_reviewed -> approved` (`POST /api/v1/admin/policies/PV-QUOTE-2026-V2/transition`) | `200` | `{"policy_version_id": "PV-QUOTE-2026-V2", "previous_status": "owner_reviewed", "current_status": "approved", "actor_id": "p2-huu-tai", "change_impact_report_id": null}` |
| 3 | `approved -> scheduled` (`POST /api/v1/admin/policies/PV-QUOTE-2026-V2/transition`) | `200` | `{"policy_version_id": "PV-QUOTE-2026-V2", "previous_status": "approved", "current_status": "scheduled", "actor_id": "p2-huu-tai", "change_impact_report_id": null}` |
| 4 | `scheduled -> effective` (`POST /api/v1/admin/policies/PV-QUOTE-2026-V2/transition`) | `200` | `{"policy_version_id": "PV-QUOTE-2026-V2", "previous_status": "scheduled", "current_status": "effective", "actor_id": "p2-huu-tai", "change_impact_report_id": "IMP-312357325E25454E"}` |
| 5 | Kiểm thử chặn nhảy ngược: `effective -> draft` | `409` | `{"error_code": "SOURCE_CONFLICT", "detail": "Illegal transition from effective to draft."}` |

### 2.3. Luồng `KNW 04` — Thu hồi khẩn cấp (`Withdrawn`) & Change Impact (`Pre-RC` & `v0.3.3-g2-rc`)
- **Kiểm thử Pre-RC (`b190c41`) — Thu hồi `PV-QUOTE-2026-V2` (`POST /api/v1/admin/policies/PV-QUOTE-2026-V2/withdraw`) → `HTTP 200`:**
  - Phản hồi JSON: `{"policy_version_id": "PV-QUOTE-2026-V2", "status": "withdrawn", "stale_answers_marked": 0, "cache_purge_deadline_seconds": 300, "change_impact_report_id": "IMP-AC2AA7A735804AF6"}`
  - Truy vết Change Impact (`GET /api/v1/admin/change-impacts?policy_version_id=PV-QUOTE-2026-V2`): ghi nhận `id: "IMP-AC2AA7A735804AF6"`, `event_type: "immediate_withdrawal"`, `document_version_id: "DV-QUOTE-001-V2"`, `actor_id: "p2-huu-tai"`, `active_view_refresh_interval_seconds: 60`, `created_at: "2026-12-01T09:55:15"`.
  - *(Ghi nhận trên `b190c41` trước bản vá PR #50 `@109fc11`; đã được tái kiểm thử xác nhận đạt `stale_answers_marked >= 1` ở mục bên dưới trên RC `v0.3.3-g2-rc`).*
- **Tái kiểm thử Nghiệm thu trên RC `v0.3.3-g2-rc` (`CKPA-101`) — Thu hồi khẩn cấp `PV-001` & Chặn câu trả lời Stale:**
  - **Bước R1 — Tạo gói câu trả lời tham chiếu `PV-001` (`POST /api/v1/answer`) → `HTTP 200`:** Hệ thống lưu vết gói câu trả lời xuống cơ sở dữ liệu với trạng thái hợp lệ (`is_valid: true`, `stale: false`).
  - **Bước R2 — Thu hồi khẩn cấp `PV-001` (`POST /api/v1/admin/policies/PV-001/withdraw`) → `HTTP 200`** *(Bằng chứng: `policy/g2/CKPA-95_R2_POST_withdraw_PV-001_stale1.json`, `policy/g2/CKPA-95_R2_POST_withdraw_PV-001_stale1.png`, log `policy/g2/ckpa95_wp05_rc_verification.log`)*: Xác nhận **`status: "withdrawn"`**, **`stale_answers_marked: 1`** (`>= 1` đạt chuẩn `G2-AC01`), `cache_purge_deadline_seconds: 300` (`SLA <= 5 phút`) và sinh báo cáo tác động thay đổi `IMP-...`.
  - **Bước R3 — Xác thực lại gói câu trả lời đã lưu (`POST /api/v1/validation/verify`) → `HTTP 200`** *(Bằng chứng: `policy/g2/CKPA-95_R3_POST_validation_verify_stale_true.json`, `policy/g2/CKPA-95_R3_POST_validation_verify_stale_true.png`)*: Hệ thống chặn sử dụng câu trả lời cũ với **`is_valid: false`**, **`stale: true`**, bảo đảm tuyệt đối không phục vụ nội dung chính sách đã thu hồi cho khách hàng.

### 2.4. Luồng `KNW 05` — Xử lý Local Referral 3 trạng thái (`WP 05` Referrals View)
1. **Tiếp nhận phiếu chuyển xử lý (`POST /api/v1/referral` bởi `p4-tra-my`) → `HTTP 201`:** `{"id": "REF-8EA1FDB565", "task_id": "TASK-CKPA95-01", "requester_id": "p4-tra-my", "owner_role": "policy_owner", "target_owner": "p2-huu-tai", "policy_family": "commercial_quoting_approval", "question_summary": "Xác nhận ngoại lệ chiết khấu vượt ngưỡng 15%", "hold_reason": "CONFLICT_HOLD", "status": "referred", "created_at": "2026-12-01T09:56:02"}`
2. **Policy Owner nhận danh sách phiếu chờ (`GET /api/v1/referral?status=referred` bởi `p2-huu-tai`) → `HTTP 200`:** Hiển thị chính xác phiếu `REF-8EA1FDB565` ở hàng đợi `referred`.
3. **Ghi nhận phản hồi Policy Owner (`PATCH /api/v1/referral/REF-8EA1FDB565` -> `owner_responded`) → `HTTP 200`:** `{"id": "REF-8EA1FDB565", "status": "owner_responded", "owner_response": "[P2] Áp dụng Điều 2.3 trình Giám đốc Kinh doanh phê duyệt trong 48h.", "owner_responded_at": "2026-12-01T09:56:02.269273", "responded_by": "p2-huu-tai"}`
4. **Đóng phiếu hoàn tất (`PATCH /api/v1/referral/REF-8EA1FDB565` -> `closed`) → `HTTP 200`:** `{"id": "REF-8EA1FDB565", "status": "closed", "resolution_note": "[P2] Đã chốt phương án hướng dẫn nhân viên.", "closed_at": "2026-12-01T09:56:02.273352", "closed_by": "p2-huu-tai"}`

### 2.5. Luồng `KNW 06` — Rà soát Hàng đợi Đề xuất Ứng viên (Không tự động áp dụng)
1. **Tiếp nhận đề xuất thiếu ngoại lệ (`POST /api/v1/feedback` bởi `p4-tra-my`) → `HTTP 201`:** `{"id": "FBK-5B320E69F4", "task_id": "TASK-CKPA95-01", "reporter_id": "p4-tra-my", "reason": "missing_exception", "unanswered_topic": "Ngoại lệ chiết khấu đại lý cấp 1", "comment": "Cần bổ sung phụ lục ngoại lệ vào bản chính sách mới.", "candidate_status": "feedback_candidate", "auto_applied": false, "created_at": "2026-12-01T09:56:02"}`
2. **Policy Owner kiểm tra hàng đợi đề xuất (`GET /api/v1/feedback/candidates` bởi `p2-huu-tai`) → `HTTP 200`:** Xác nhận đề xuất `FBK-5B320E69F4` nằm ở hàng đợi `feedback_candidate` với cờ bảo vệ `auto_applied: false`, bảo đảm không có bất kỳ thay đổi tri thức tự động nào bỏ qua bước phê duyệt của Policy Owner.

### 2.6. Kiểm thử Giao diện Thực địa Frontend `WP 05` (`v0.3.3-g2-rc`)
- **Giao diện Quản trị Chính sách (`/admin`):** Đã kiểm tra trực tiếp màn hình duyệt vòng đời, hàng đợi đề xuất và khu vực **Danger Zone · Thu hồi khẩn cấp (`SLA <= 5 phút`)** — lưu vết tại `policy/g2/CKPA-95_UI_admin_check.png`.
- **Giao diện Chuyển xử lý & Hàng đợi Steward (`/referrals`):** Đã kiểm tra trực tiếp luồng tiếp nhận, phản hồi và đóng phiếu `Local Referral` — lưu vết tại `policy/g2/CKPA-95_UI_referrals_check.png`.

---

## 3. Kết luận Nghiệm thu G2 (`G2-AC01`, `G2-AC02` — `WP 05`)

Tất cả các điều kiện kỹ thuật và nghiệp vụ của gói công việc **`WP 05`** (`KNW 03`, `KNW 04`, `KNW 05`, `KNW 06`, `SEC 04`) đã được kiểm định đầy đủ trên bản Release Candidate **`v0.3.3-g2-rc`**:
1. Chuỗi phê duyệt vòng đời chính sách 5 bước và cơ chế chặn chuyển ngược trái phép (`HTTP 409`) hoạt động chính xác (`G2-AC01`).
2. Thu hồi khẩn cấp (`SLA <= 5 phút`) đánh dấu vô hiệu câu trả lời cũ (`stale_answers_marked >= 1`) và chặn xác thực gói câu trả lời hết hiệu lực (`is_valid: false`, `stale: true`) hoạt động đạt chuẩn Fail-Closed (`G2-AC01`).
3. Quy trình `Local Referral` 3 trạng thái (không write-back CRM) và hàng đợi đề xuất `feedback_candidate` (`auto_applied: false`) vận hành ổn định trên cả API và giao diện Frontend (`G2-AC02`).

---

## 4. Xác nhận Ký Nghiệm thu Chính thức (`ACCEPTED FOR G2`)

- **Kết luận nghiệm thu:** **`ACCEPTED FOR G2`**
- **Policy Owner chính — Người thực hiện & Ký nghiệm thu (Assignee):** `[P2] Hữu Tài` (Jira: `Huutai12`, `user_id: p2-huu-tai`) — **`SIGNED / ACCEPTED FOR G2`** (`2026-12-04`)
- **Kiểm soát tuân thủ & Đối soát Audit:** `[P3] Chí Kha` (Jira: `Kha Trần Chí` — QA / Audit) — **`PENDING_SIGNOFF`** *(Chờ đối soát & duyệt merge PR nhánh `policy/CKPA-95-accept-publish-referral-flow`)*
- **Ngày hoàn tất nghiệm thu G2:** `2026-12-04`