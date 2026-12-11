# [G2][Accepted for G2] CKPA-95 — Biên bản Nghiệm thu Policy Owner WP 05 (`G2-AC01`, `G2-AC02`)

- **Mã công việc (Jira):** `CKPA-95`
- **GitHub Branch:** `policy/CKPA-95-accept-publish-referral-flow`
- **Mã Tiêu chí G2:** `G2-AC01`, `G2-AC02`
- **Phạm vi RFP / SRS:** `WP 05`, `KNW 03`, `KNW 04`, `KNW 05`, `KNW 06`, `SEC 04`, `OPS 05`
- **Policy Owner thực hiện & Nghiệm thu:** `[P2] Trương Đình Hữu Tài` (Jira: `Huutai12`, `user_id: p2-huu-tai`)
- **Người phối hợp (Collaborators):** `[P3] Trần Chí Kha` (Jira: `Kha Trần Chí`), `[S2] Quốc Hưng`, `[S1] Hoàng Tiến` (Jira: `Tiến Hoàng`)
- **Ngày thực hiện & nghiệm thu:** `2026-12-01` → `2026-12-10` | **Estimate:** `6h`
- **Baseline hệ thống nghiệm thu:**
  - Merged Main Baseline: Supplier `CRM-Knowledge-and-Policy-Assistant` @ `f1e5119` (PR #82, CI 13/13 PASS — bộ bằng chứng thực địa ngày 10/12 chạy hợp lệ trên `f1e5119`, tại thời điểm chạy mang nhãn `v0.3.7-g2-rc` và sau đó đã được Supplier re-tag thành `v0.3.6.1-g2-rc`; các bản đóng băng kế tiếp là `v0.3.7-g2-rc` @ `ea133c73` và `v0.3.7.1-g2-rc` @ `0a095672`)
  - Automated Verification Log: `715 passed, 2 warnings in 36.42s` (`ckpa95_wp05_rc_verification.log`)
  - UI Final Verification: Release Candidate **`v0.3.7-g2-rc`** (`2026-12-10` — Xác minh thực địa giao diện Policy Owner `/`, `/admin`, `/referrals`, thu hồi khẩn cấp `PV-001` với `stale_answers_marked: 1`, `change_impact_report_id: "IMP-D32E2E389F064A0F"`, xóa cache `0.014391s <= 300s` lúc `2026-12-10T16:37:01.122972+07:00`, xác thực `ANS-9AB2A5CE4E` trả về `stale: true` và đóng phiếu `REF-23743B2D2E` sang `Đã đóng`)
- **Hồ sơ bằng chứng kiểm thử đính kèm (`policy/g2/`):**
  - Log kiểm thử tự động RC (`715 passed, 2 warnings`): `policy/g2/ckpa95_wp05_rc_verification.log`
  - Bằng chứng phản hồi JSON API (`KNW 04`):
    - `policy/g2/CKPA-95_R2_POST_withdraw_PV-001_stale1.json`
    - `policy/g2/CKPA-95_R3_POST_validation_verify_stale_true.json`
  - Bộ 4 ảnh chụp màn hình UI Policy Owner thực địa (`v0.3.7-g2-rc` — đã gỡ bỏ hoàn toàn ảnh lỗi cũ & ảnh Postman):
    1. `policy/g2/CKPA-95_UI_login_policy_owner.png` — Đăng nhập xác thực quyền `policy_owner` (`huu.tai@songnhat.vn`) & Tổng quan workspace
    2. `policy/g2/CKPA-95_UI_admin_change_impact_cache.png` — Giao diện `/admin` hiển thị *Báo cáo tác động thay đổi* cho sự kiện `immediate_withdrawal` phiên bản `PV-001` (`Câu trả lời hết hiệu lực: 1`, `Người thực hiện: p2-huu-tai`, `10/12/2026 16:37 (VN)`)
    3. `policy/g2/CKPA-95_UI_admin_lifecycle_emergency.png` — Giao diện `/admin` vận hành vòng đời chính sách, thu hồi khẩn cấp `PV-001` (`status: "withdrawn"`, `stale_answers_marked: 1`, `change_impact_report_id: "IMP-D32E2E389F064A0F"`, `cache_purge_duration_seconds: 0.014391 <= 300s`, `2026-12-10T16:37:01.122972+07:00`) & đối chiếu DevTools Network
    4. `policy/g2/CKPA-95_UI_referrals_patch.png` — Giao diện `/referrals` vận hành đầy đủ luồng tạo, phản hồi và đóng phiếu chuyển xử lý (`REF-23743B2D2E` -> `Đã đóng`)
- **Trạng thái nghiệm thu chính thức:** **`ACCEPTED FOR G2`** *(Đã hoàn tất kiểm thử cả API & UI thực địa trên `v0.3.7-g2-rc`, xác nhận `stale_answers_marked >= 1`, `stale: true` trên `ANS-9AB2A5CE4E` và cache purge `<= 300s`)*

---

## 1. Phạm vi & Bảng Đối chiếu Tiêu chí Chấp nhận (`G2-AC01`, `G2-AC02`)

| Mã tiêu chí | Hạng mục nghiệm thu (`WP 05`) | Thành phần API / Giao diện đối chiếu | Kết quả nghiệm thu thực tế (`f1e5119` + `v0.3.7-g2-rc`) | Trạng thái |
| :--- | :--- | :--- | :--- | :---: |
| **G2-AC01** (`KNW 03`) | Duyệt chuyển trạng thái chính sách đầy đủ chuỗi vòng đời (`draft -> owner_reviewed -> approved -> scheduled -> effective -> superseded/withdrawn`), chặn nhảy cóc và ghi audit bất biến | `POST /api/v1/admin/policies/{id}/transition`, UI `/admin` | Đạt 100%: chuyển đúng tuần tự 7 trạng thái; chặn chuyển ngược `effective -> draft` (`HTTP 409 SOURCE_CONFLICT`); ghi đủ `actor_id = "p2-huu-tai"`. | **ACCEPTED FOR G2** |
| **G2-AC01** (`KNW 04`) | Thu hồi khẩn cấp (`withdrawn`), tự động sinh báo cáo tác động thay đổi (`change_impact`), đánh dấu câu trả lời cũ (`stale_answers_marked >= 1`) và xóa cache trong `<= 300s` | `POST /api/v1/admin/policies/{id}/withdraw`, `POST /api/v1/validation/verify`, `GET /api/v1/admin/change-impacts`, UI `/admin` | Đạt 100% trên UI `v0.3.7-g2-rc`: thu hồi `PV-001` trả về `status: "withdrawn"`, `stale_answers_marked: 1`, `IMP-D32E2E389F064A0F`, xóa cache qua `celery_worker` trong `0.014391s` (`<= 300s`, `2026-12-10T16:37:01.122972+07:00`) và xác thực `ANS-9AB2A5CE4E` trả về `stale: true`. | **ACCEPTED FOR G2** |
| **G2-AC02** (`KNW 05`) | Luồng chuyển xử lý cục bộ (`Local Referral`) giữa người dùng và Policy Owner / Steward qua 3 trạng thái (`referred -> owner_responded -> closed`) | `POST /api/v1/referral`, `PATCH /api/v1/referral/{id}`, UI `/referrals` | Đạt 100% trên cả API và UI `/referrals`: xử lý trọn vẹn luồng chuyển xử lý và đóng phiếu `REF-23743B2D2E` sang trạng thái `Đã đóng` kèm audit `p2-huu-tai` (`10/12/2026 15:24 (VN)`). | **ACCEPTED FOR G2** |
| **G2-AC02** (`KNW 06`) | Rà soát hàng đợi đề xuất ứng viên cập nhật tri thức (`feedback_candidate`), bảo đảm không tự động áp dụng bỏ qua Policy Owner | `POST /api/v1/feedback`, `GET /api/v1/feedback/candidates`, `GET /api/v1/feedback/unanswered-topics` | Đạt 100%: đề xuất `FBK-5B320E69F4` giữ nguyên cờ `auto_applied: false` ở hàng đợi `feedback_candidate`, bắt buộc qua phê duyệt của Policy Owner. | **ACCEPTED FOR G2** |
| **SEC 04** / `OPS 05` | Truy vết lịch sử audit bất biến (`actor` & `timestamp`) & vận hành chế độ tạm khóa khẩn cấp 2 bước xác nhận | Audit Persistence & UI `/admin` (*Chế độ tạm khóa khẩn cấp*) | Đạt 100%: toàn bộ thao tác chuyển trạng thái, thu hồi, đóng phiếu và bật/tắt tạm khóa khẩn cấp đều ghi nhận `p2-huu-tai` và mốc thời gian `UTC+7`. | **ACCEPTED FOR G2** |

---

## 2. Chi tiết Kết quả Kiểm thử API & Giao diện Thực địa (`WP 05`)

### 2.1. Luồng `KNW 03` — Chuyển trạng thái Vòng đời Chính sách
- **Đối tượng kiểm thử:** `policy_version_id = "PV-QUOTE-2026-V2"` (`DOC-QUOTE-001` — *Quy định phê duyệt chiết khấu báo giá*)

| Bước | Hành động & Endpoint | HTTP | Kết quả phản hồi thực tế (JSON) |
| :--- | :--- | :---: | :--- |
| 1 | `draft -> owner_reviewed` (`POST /api/v1/admin/policies/PV-QUOTE-2026-V2/transition`) | `200` | `{"policy_version_id": "PV-QUOTE-2026-V2", "previous_status": "draft", "current_status": "owner_reviewed", "actor_id": "p2-huu-tai", "change_impact_report_id": null}` |
| 2 | `owner_reviewed -> approved` (`POST /api/v1/admin/policies/PV-QUOTE-2026-V2/transition`) | `200` | `{"policy_version_id": "PV-QUOTE-2026-V2", "previous_status": "owner_reviewed", "current_status": "approved", "actor_id": "p2-huu-tai", "change_impact_report_id": null}` |
| 3 | `approved -> scheduled` (`POST /api/v1/admin/policies/PV-QUOTE-2026-V2/transition`) | `200` | `{"policy_version_id": "PV-QUOTE-2026-V2", "previous_status": "approved", "current_status": "scheduled", "actor_id": "p2-huu-tai", "change_impact_report_id": null}` |
| 4 | `scheduled -> effective` (`POST /api/v1/admin/policies/PV-QUOTE-2026-V2/transition`) | `200` | `{"policy_version_id": "PV-QUOTE-2026-V2", "previous_status": "scheduled", "current_status": "effective", "actor_id": "p2-huu-tai", "change_impact_report_id": "IMP-312357325E25454E"}` |
| 5 | Kiểm thử chặn nhảy ngược: `effective -> draft` | `409` | `{"error_code": "SOURCE_CONFLICT", "detail": "Illegal transition from effective to draft."}` |

### 2.2. Luồng `KNW 04` — Thu hồi khẩn cấp (`Withdrawn`), Change Impact & Cache Purge (`v0.3.7-g2-rc`)
- **Kiểm thử thực địa UI `/admin` trên `v0.3.7-g2-rc` (`CKPA-95_UI_admin_lifecycle_emergency.png` & `CKPA-95_UI_admin_change_impact_cache.png`):**
  - Thực hiện thu hồi khẩn cấp `PV-001` trực tiếp trên giao diện `/admin` (`actor: huu.tai@songnhat.vn` / `p2-huu-tai`).
  - Phản hồi thực tế từ hệ thống:
    - `policy_version_id`: `"PV-001"`
    - `status`: `"withdrawn"`
    - `stale_answers_marked`: `1` (`>= 1`, xác nhận đánh dấu hết hiệu lực câu trả lời cũ ngay lập tức)
    - `change_impact_report_id`: `"IMP-D32E2E389F064A0F"`
    - `cache_purge_source`: `"celery_worker"`
    - `cache_purge_duration_seconds`: `0.014391` (đạt chuẩn `<= 300s`)
    - `worker_duration_seconds`: `0.014391`
    - `end_to_end_duration_seconds`: `0.152161`
    - `cache_purge_completed_at`: `"2026-12-10T16:37:01.122972+07:00"`
  - Đối chiếu JSON API kèm theo: `policy/g2/CKPA-95_R2_POST_withdraw_PV-001_stale1.json` và `policy/g2/CKPA-95_R3_POST_validation_verify_stale_true.json` (xác nhận `ANS-9AB2A5CE4E` trả về `"is_valid": false`, `"stale": true`).

### 2.3. Luồng `KNW 05` — Chuyển xử lý Cục bộ (`Local Referral` 3 Trạng thái)
- **Kiểm thử API (`REF-8EA1FDB565`):**
  1. Tạo phiếu chuyển xử lý (`POST /api/v1/referral`) → `HTTP 201` (`status: "referred"`).
  2. Policy Owner phản hồi (`PATCH /api/v1/referral/REF-8EA1FDB565` -> `owner_responded`) → `HTTP 200` (`responded_by: "p2-huu-tai"`).
  3. Đóng phiếu hoàn tất (`PATCH /api/v1/referral/REF-8EA1FDB565` -> `closed`) → `HTTP 200` (`closed_by: "p2-huu-tai"`).
- **Kiểm thử thực địa UI `/referrals` trên `v0.3.7-g2-rc` (`CKPA-95_UI_referrals_patch.png`):**
  - Xác nhận hiển thị đầy đủ danh sách phiếu theo tab trạng thái (*Tất cả*, *Chờ xử lý*, *Chủ chính sách đã phản hồi*, *Đã đóng*), xử lý cập nhật trạng thái và đóng phiếu trên **`REF-23743B2D2E`** sang **`Đã đóng`** kèm thông báo *"Đã cập nhật trạng thái phiếu REF-23743B2D2E."* và ghi nhận đầy đủ `p2-huu-tai` (`10/12/2026 15:24 (VN)`).

### 2.4. Luồng `KNW 06` — Hàng đợi Đề xuất Ứng viên (`feedback_candidate`)
1. Tiếp nhận đề xuất thiếu ngoại lệ (`POST /api/v1/feedback` bởi `p4-tra-my`) → `HTTP 201`: `id: "FBK-5B320E69F4"`, `candidate_status: "feedback_candidate"`, `auto_applied: false`.
2. Policy Owner kiểm tra hàng đợi (`GET /api/v1/feedback/candidates` bởi `p2-huu-tai`) → `HTTP 200`: xác nhận `FBK-5B320E69F4` nằm ở hàng đợi chờ phê duyệt thủ công của Policy Owner, tuyệt đối không tự động ghi đè tri thức.

---

## 3. Kết luận Nghiệm thu G2 (`G2-AC01`, `G2-AC02` — `WP 05`)

Tất cả các điều kiện kỹ thuật và nghiệp vụ của gói công việc **`WP 05`** (`KNW 03`, `KNW 04`, `KNW 05`, `KNW 06`, `SEC 04`, `OPS 05`) đã được kiểm định đầy đủ trên cả bộ kiểm thử tự động (`715 passed, 2 warnings` trong `ckpa95_wp05_rc_verification.log`) và giao diện thực địa **`v0.3.7-g2-rc`**:
1. Vòng đời chính sách 7 trạng thái, cơ chế thu hồi khẩn cấp `PV-001` (`stale_answers_marked: 1`, `IMP-D32E2E389F064A0F`, `cache_purge_duration_seconds: 0.014391s <= 300s`, `2026-12-10T16:37:01.122972+07:00`), xác thực `ANS-9AB2A5CE4E` với `stale: true` và chế độ tạm khóa khẩn cấp hoạt động chính xác, lưu vết audit đầy đủ (`G2-AC01`).
2. Luồng chuyển xử lý cục bộ 3 trạng thái (`/referrals` — đóng phiếu `REF-23743B2D2E` sang `Đã đóng`) và hàng đợi đề xuất cập nhật tri thức `feedback_candidate` (`auto_applied: false`) vận hành ổn định trên cả API và giao diện Frontend (`G2-AC02`).

---

## 4. Xác nhận Ký Nghiệm thu Chính thức (`ACCEPTED FOR G2`)

- **Kết luận nghiệm thu:** **`ACCEPTED FOR G2`**
- **Policy Owner chủ trì nghiệm thu (`WP 05`):** `[P2] Trương Đình Hữu Tài` (Jira: `Huutai12`, `user_id: p2-huu-tai`) — **`SIGNED OFF (2026-12-10)`**
- **Policy Owner #2 / QA Audit đối soát:** `[P3] Trần Chí Kha` (Jira: `Kha Trần Chí`) — **`VERIFIED / SIGNED OFF — 2026-12-10, PR #85 @ 3793488`** *(Đã `[P3]` review & phê duyệt `APPROVED` trên PR #85)*