# [G2][Pre-RC Verification] CKPA-95 — Biên bản Kiểm thử Tiền nghiệm thu Policy Owner WP 05 (`G2-AC01`, `G2-AC02`)

- **Mã công việc (Jira):** `CKPA-95`
- **GitHub Branch:** `policy/CKPA-95-accept-publish-referral-flow`
- **Mã Tiêu chí G2:** `G2-AC01`, `G2-AC02`
- **Phạm vi RFP / SRS:** `WP 05`, `KNW 03`, `KNW 04`, `KNW 05`, `KNW 06`, `SEC 04`
- **Người thực hiện (Assignee):** `[P2] Hữu Tài` (`user_id: p2-huu-tai`, `huu.tai@songnhat.vn`)
- **Đồng phối hợp (Collaborators):** `[P3] Chí Kha`, `[S2] Quốc Hưng`
- **Ngày thực hiện thực tế:** `2026-12-01` → `2026-12-01` | **Estimate:** `6h`
- **Baseline hệ thống kiểm thử:** Supplier `CRM-Knowledge-and-Policy-Assistant` @ `b190c41` (118/118 Regression & Contract Tests PASSED)
- **File log kiểm thử đính kèm:** `policy/g2/ckpa95_wp05_pre_rc_verification.log`
- **Trạng thái nghiệm thu (Fail-Closed):** **`PRE_RC_VERIFIED / PENDING_RC_SIGNOFF`** *(Chờ chạy tái kiểm thử trên tag `v0.3.0-g2-rc` sau bản vá PR #50 `@109fc11` để xác minh `stale_answers_marked >= 1` và kiểm thử UI Frontend `WP 05` trước khi ký `ACCEPTED FOR G2`)*

---

## 1. Phạm vi & Bảng Đối chiếu Tiêu chí Chấp nhận (`G2-AC01`, `G2-AC02`)

| Mã tiêu chí | Hạng mục nghiệm thu (`WP 05`) | Thành phần API / Giao diện đối chiếu | Kết quả kiểm thử thực tế (Pre-RC @ `b190c41`) | Trạng thái |
| :--- | :--- | :--- | :--- | :---: |
| **G2-AC01** (`KNW 03`) | Duyệt chuyển trạng thái chính sách đầy đủ chuỗi vòng đời (`Draft` → `Owner reviewed` → `Approved` → `Scheduled` → `Effective`) và chặn nhảy cóc/chuyển ngược trái quy trình | API `POST /api/v1/admin/policies/{id}/transition` *(UI `frontend/src/app/admin` chờ xác minh trên `v0.3.0-g2-rc`)* | Chuyển tuần tự 4 bước thành công (`HTTP 200`), gắn `actor_id = "p2-huu-tai"`; thử chuyển ngược `effective -> draft` bị chặn với `HTTP 409 SOURCE_CONFLICT`. | **PRE-RC PASS** |
| **G2-AC01** (`KNW 04`) | Thu hồi khẩn cấp (`Withdrawn`), đánh dấu `stale_answers_marked >= 1` và ghi nhận báo cáo tác động thay đổi (`Change Impact`) | API `POST /api/v1/admin/policies/{id}/withdraw`, `GET /api/v1/admin/change-impacts` | Trạng thái chuyển sang `withdrawn` (`HTTP 200`), `cache_purge_deadline_seconds = 300` (`<= 5m`), sinh báo cáo `IMP-AC2AA7A735804AF6`. Tuy nhiên trên `b190c41` trả về `stale_answers_marked: 0` (chưa có bản vá persist `/api/v1/answer` của PR #50 `@109fc11`). | **PENDING RC (`v0.3.0-g2-rc`)** |
| **G2-AC02** (`KNW 05`) | Xử lý phiếu Local Referral theo đúng 3 trạng thái (`referred` → `owner_responded` → `closed`), bảo đảm không ghi ngược dữ liệu vào CRM | API `POST/GET/PATCH /api/v1/referral` *(UI `frontend/src/app/referrals` chờ xác minh trên `v0.3.0-g2-rc`)* | Phiếu `REF-8EA1FDB565` đi qua đủ 3 trạng thái (`HTTP 201` / `HTTP 200`), lưu đầy đủ `responded_by`, `owner_responded_at`, `closed_by`, `closed_at` cho `p2-huu-tai`; không phát sinh write-back sang CRM. | **PRE-RC PASS** |
| **G2-AC02** (`KNW 06`) | Kiểm soát & rà soát hàng đợi đề xuất ứng viên cập nhật tri thức (`feedback_candidate`), bảo đảm không tự động áp dụng bỏ qua Policy Owner | API `POST /api/v1/feedback`, `GET /api/v1/feedback/candidates`, `GET /api/v1/feedback/unanswered-topics` | Đề xuất `FBK-5B320E69F4` nằm ở hàng đợi chờ `feedback_candidate` với `auto_applied: false`; mọi cập nhật nội dung chính thức đều phải đi qua luồng phê duyệt `KNW 03` của Policy Owner. | **PRE-RC PASS** |
| **SEC 04** / `KNW 03` | Truy vết lịch sử & audit bất biến (`actor` & `timestamp`) trên toàn bộ thao tác phê duyệt, thu hồi và đóng phiếu | Audit & Lifecycle Persistence (`policy_version`, `change_impact`, `referral`) | 100% thao tác API ghi nhận chính xác `actor_id = "p2-huu-tai"` (`responded_by`, `closed_by`) và dấu thời gian chuẩn ISO-8601. | **PRE-RC PASS** |

---

## 2. Bằng chứng Kiểm thử Thực tế (Pre-RC Execution Evidence)

### 2.1. Kiểm thử Tự động (Pytest Regression & Contract Suite)
- **Lệnh thực thi:** `pytest -k "ckpa92 or ckpa94 or referral or policy" -v` (log chi tiết tại `policy/g2/ckpa95_wp05_pre_rc_verification.log`)
- **Kết quả:** **118 / 118 PASSED (100%)** — bao phủ ma trận vòng đời 7×7 (49 cặp chuyển đổi `KNW 03`), cơ chế thu hồi khẩn cấp `KNW 04`, và 9 kịch bản Local Referral 3 trạng thái (`KNW 05`).

---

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

---

### 2.3. Luồng `KNW 04` — Thu hồi khẩn cấp (`Withdrawn`) & Change Impact
1. **Thu hồi khẩn cấp (`POST /api/v1/admin/policies/PV-QUOTE-2026-V2/withdraw`) → `HTTP 200`:**
   ```json
   {
     "policy_version_id": "PV-QUOTE-2026-V2",
     "status": "withdrawn",
     "stale_answers_marked": 0,
     "cache_purge_deadline_seconds": 300,
     "change_impact_report_id": "IMP-AC2AA7A735804AF6"
   }