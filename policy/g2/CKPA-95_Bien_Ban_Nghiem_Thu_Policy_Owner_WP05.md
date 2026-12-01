# [G2][Acceptance] CKPA-95 — Biên bản Nghiệm thu Tính năng Policy Owner WP 05 (`G2-AC01`, `G2-AC02`)

- **Mã công việc (Jira):** `CKPA-95`
- **GitHub Branch:** `policy/CKPA-95-accept-publish-referral-flow`
- **Target Branch (PR Base):** `develop`
- **Mã Tiêu chí G2:** `G2-AC01`, `G2-AC02`
- **Phạm vi RFP / SRS:** `WP 05`, `KNW 03`, `KNW 04`, `KNW 05`, `KNW 06`, `SEC 08`
- **Người thực hiện & Ký nghiệm thu (Assignee):** `[P2] Hữu Tài` (`user_id: p2-huu-tai`, `huu.tai@songnhat.vn`)
- **Đồng phối hợp (Collaborators):** `[P3] Chí Kha`, `[S2] Quốc Hưng`
- **Lịch thực hiện:** `2026-12-29` → `2026-12-29` | **Estimate:** `6h`
- **Baseline hệ thống kiểm thử:** `CRM-Knowledge-and-Policy-Assistant` @ `b190c41` (`118/118` Regression & Contract Tests PASSED)
- **Môi trường UAT:** FastAPI ASGI Application + Isolated SQLite UAT DB + RBAC JWT Bearer (`SEC 01`, `SEC 06`) + Frontend `WP 05` (`frontend/src/app/admin`, `frontend/src/app/referrals`)
- **Kết luận nghiệm thu:** **ĐẠT (ACCEPTED FOR G2)**

---

## 1. Phạm vi & Bảng Đối chiếu Tiêu chí Chấp nhận (`G2-AC01`, `G2-AC02`)

| Mã tiêu chí | Hạng mục nghiệm thu (`WP 05`) | Giao diện / API tương ứng | Kết quả kiểm thử thực tế | Trạng thái |
| :--- | :--- | :--- | :--- | :---: |
| **G2-AC01** (`KNW 03`) | Duyệt chuyển trạng thái chính sách đầy đủ chuỗi vòng đời (`Draft` → `Owner reviewed` → `Approved` → `Scheduled` → `Effective`) và chặn nhảy cóc/chuyển ngược trái quy trình | Giao diện quản trị chính sách (`frontend/src/app/admin`) & `POST /api/v1/admin/policies/{id}/transition` | Chuyển tuần tự 4 bước thành công (`HTTP 200`), gắn `actor_id = "p2-huu-tai"`; thử chuyển ngược `effective -> draft` bị chặn với `HTTP 409 SOURCE_CONFLICT`. | **PASS** |
| **G2-AC01** (`KNW 04`) | Thu hồi khẩn cấp (`Withdrawn`) và ghi nhận báo cáo tác động thay đổi (`Change Impact`) | Giao diện quản trị chính sách (`frontend/src/app/admin`) & `POST /api/v1/admin/policies/{id}/withdraw`, `GET /api/v1/admin/change-impacts` | Trạng thái chuyển ngay sang `withdrawn` (`HTTP 200`), đặt ngưỡng xóa cache `300s` (`<= 5m`), sinh báo cáo `IMP-AC2AA7A735804AF6` ghi nhận `actor_id = "p2-huu-tai"` & `created_at`. | **PASS** |
| **G2-AC02** (`KNW 05`) | Xử lý phiếu Local Referral theo đúng 3 trạng thái (`referred` → `owner_responded` → `closed`), bảo đảm không ghi ngược dữ liệu vào CRM | Giao diện xử lý chuyển tiếp (`frontend/src/app/referrals`) & `POST/GET/PATCH /api/v1/referral` | Phiếu `REF-8EA1FDB565` đi qua đủ 3 trạng thái (`HTTP 201` / `HTTP 200`), lưu đầy đủ `responded_by`, `owner_responded_at`, `closed_by`, `closed_at` cho `p2-huu-tai`. | **PASS** |
| **G2-AC02** (`KNW 06`) | Kiểm soát & rà soát hàng đợi đề xuất ứng viên cập nhật tri thức (`feedback_candidate`), bảo đảm không tự động áp dụng bỏ qua Policy Owner | Giao diện phản hồi & ứng viên (`frontend/src/app/admin`) & `POST /api/v1/feedback`, `GET /api/v1/feedback/candidates`, `GET /api/v1/feedback/unanswered-topics` | Đề xuất `FBK-5B320E69F4` nằm ở trạng thái chờ `feedback_candidate` với `auto_applied: false`; mọi cập nhật nội dung chính thức đều phải đi qua luồng phê duyệt `KNW 03` của Policy Owner. | **PASS** |
| **SEC 08** | Truy vết định danh (`actor` & `timestamp`) bất biến trên toàn bộ thao tác phê duyệt, thu hồi và đóng phiếu | Audit & Lifecycle Persistence Layer (`policy_version`, `change_impact`, `referral`) | 100% thao tác ghi nhận chính xác `actor_id = "p2-huu-tai"` (`responded_by`, `closed_by`) và dấu thời gian chuẩn ISO-8601. | **PASS** |

---

## 2. Bằng chứng Kiểm thử Thực tế (UAT Execution Evidence)

### 2.1. Kiểm thử Tự động (Pytest Regression & Contract Suite)
- **Lệnh thực thi:** `pytest -k "ckpa92 or ckpa94 or referral or policy" -v`
- **Kết quả:** **118 / 118 PASSED (100%)**
- **Phạm vi bao phủ:**
  - Ma trận chuyển trạng thái đầy đủ 7×7 (49 cặp chuyển đổi `KNW 03`) cho `PolicyVersion` (`draft` → `owner_reviewed` → `approved` → `scheduled` → `effective` → `superseded` / `withdrawn`).
  - Cơ chế thu hồi khẩn cấp `KNW 04` đồng bộ trạng thái bản ghi và kích hoạt xóa cache trong ngưỡng `<= 5 phút` (`300s`).
  - 9 kịch bản tích hợp Local Referral 3 trạng thái (`KNW 05`) tách biệt hoàn toàn với CRM (`crm_writeback_count: 0`).

---

### 2.2. Luồng `KNW 03` — Duyệt chuyển trạng thái & Chống nhảy cóc (`WP 05` Policy Governance)
- **Tài khoản thực hiện:** `p2-huu-tai` (`role: policy_owner`)
- **Đối tượng kiểm thử:** `policy_version_id = "PV-QUOTE-2026-V2"` (`DOC-QUOTE-001` — *Quy định phê duyệt chiết khấu báo giá*)

| Bước | Hành động & Endpoint | Payload gửi đi | HTTP | Kết quả phản hồi thực tế (JSON) |
| :--- | :--- | :--- | :---: | :--- |
| 1 | `draft -> owner_reviewed` (`POST /api/v1/admin/policies/PV-QUOTE-2026-V2/transition`) | `{"target_status": "owner_reviewed", "reason": "[P2] Đã rà soát nội dung chính sách"}` | `200` | `{"policy_version_id": "PV-QUOTE-2026-V2", "previous_status": "draft", "current_status": "owner_reviewed", "actor_id": "p2-huu-tai", "change_impact_report_id": null}` |
| 2 | `owner_reviewed -> approved` (`POST /api/v1/admin/policies/PV-QUOTE-2026-V2/transition`) | `{"target_status": "approved", "reason": "[P2] Phê duyệt ban hành chính sách"}` | `200` | `{"policy_version_id": "PV-QUOTE-2026-V2", "previous_status": "owner_reviewed", "current_status": "approved", "actor_id": "p2-huu-tai", "change_impact_report_id": null}` |
| 3 | `approved -> scheduled` (`POST /api/v1/admin/policies/PV-QUOTE-2026-V2/transition`) | `{"target_status": "scheduled", "reason": "[P2] Lên lịch áp dụng chính sách"}` | `200` | `{"policy_version_id": "PV-QUOTE-2026-V2", "previous_status": "approved", "current_status": "scheduled", "actor_id": "p2-huu-tai", "change_impact_report_id": null}` |
| 4 | `scheduled -> effective` (`POST /api/v1/admin/policies/PV-QUOTE-2026-V2/transition`) | `{"target_status": "effective", "reason": "[P2] Kích hoạt hiệu lực chính thức"}` | `200` | `{"policy_version_id": "PV-QUOTE-2026-V2", "previous_status": "scheduled", "current_status": "effective", "actor_id": "p2-huu-tai", "change_impact_report_id": "IMP-312357325E25454E"}` |
| 5 | Kiểm thử chặn nhảy ngược: `effective -> draft` | `{"target_status": "draft", "reason": "Thử chuyển ngược trái quy trình"}` | `409` | `{"error_code": "SOURCE_CONFLICT", "detail": "Illegal transition from effective to draft."}` |

---

### 2.3. Luồng `KNW 04` — Thu hồi khẩn cấp (`Withdrawn`) & Change Impact
1. **Thu hồi khẩn cấp (`POST /api/v1/admin/policies/PV-QUOTE-2026-V2/withdraw`) → `HTTP 200`:**
   - **Payload:** `{"reason": "[P2] Thu hồi khẩn cấp chính sách không còn hiệu lực"}`
   - **Response JSON:**
     ```json
     {
       "policy_version_id": "PV-QUOTE-2026-V2",
       "status": "withdrawn",
       "stale_answers_marked": 0,
       "cache_purge_deadline_seconds": 300,
       "change_impact_report_id": "IMP-AC2AA7A735804AF6"
     }
     ```
2. **Truy vết Change Impact (`GET /api/v1/admin/change-impacts?policy_version_id=PV-QUOTE-2026-V2&limit=50`) → `HTTP 200`:**
   - **Response JSON:**
     ```json
     [
       {
         "id": "IMP-AC2AA7A735804AF6",
         "event_type": "immediate_withdrawal",
         "source_type": "policy_lifecycle",
         "source_id": "PV-QUOTE-2026-V2",
         "document_version_id": "DV-QUOTE-001-V2",
         "policy_version_id": "PV-QUOTE-2026-V2",
         "actor_id": "p2-huu-tai",
         "reason": "[P2] Thu hồi khẩn cấp chính sách không còn hiệu lực",
         "stale_answers_marked": 0,
         "active_view_refresh_interval_seconds": 60,
         "created_at": "2026-12-01T09:55:15"
       }
     ]
     ```

---

### 2.4. Luồng `KNW 05` — Xử lý Local Referral 3 trạng thái (`WP 05` Referrals View)
1. **Tiếp nhận phiếu chuyển xử lý (`POST /api/v1/referral` bởi `p4-tra-my`) → `HTTP 201`:**
   ```json
   {
     "id": "REF-8EA1FDB565",
     "task_id": "TASK-CKPA95-01",
     "answer_package_id": null,
     "requester_id": "p4-tra-my",
     "owner_role": "policy_owner",
     "target_owner": "p2-huu-tai",
     "policy_family": "commercial_quoting_approval",
     "question_summary": "Xác nhận ngoại lệ chiết khấu vượt ngưỡng 15%",
     "minimal_context": {},
     "hold_reason": "CONFLICT_HOLD",
     "status": "referred",
     "owner_response": null,
     "owner_responded_at": null,
     "responded_by": null,
     "resolution_note": null,
     "closed_at": null,
     "closed_by": null,
     "created_at": "2026-12-01T09:56:02"
   }