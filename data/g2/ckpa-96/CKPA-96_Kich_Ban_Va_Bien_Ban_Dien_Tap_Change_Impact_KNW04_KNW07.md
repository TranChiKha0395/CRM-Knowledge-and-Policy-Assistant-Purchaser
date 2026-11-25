# KỊCH BẢN & BIÊN BẢN DIỄN TẬP CHANGE IMPACT, ACTIVE VIEW REFRESH & 5 NHÃN PHẢN HỒI KNW 07 (`CKPA-96`)

> **Trạng thái văn kiện:** `DRAFT / READY_FOR_LIVE_DRILL` *(Chờ `[S2]` hoàn tất `CKPA-94` & cấp `CKPA_BASE_URL` Staging thật — Tuân thủ nghiêm ngặt nguyên tắc No-Mock)*  
> **Mã Jira:** `CKPA-96` | **Epic:** `CKPA-85` (Gate G2 — Supervised Use Workspace & Assurance)  
> **Mã Tiêu chí G2:** `G2-AC02` | **Truy vết RFP:** `WP 05`, `KNW 04`, `KNW 06`, `KNW 07`, `SEC 05`, `OPS 05`, `Annex A Fig. 3`, `Annex B (SC-08: Withdrawal mid answer)`  
> **Nhánh Git:** `data/CKPA-96-drill-withdrawal-change-impact`  
> **Assignee:** `[P3]` Knowledge & Data Steward (Purchaser)  
> **Collaborators:** `[P2]` Policy Owner, `[S2]` Integration Engineer  
> **Ước lượng:** `6h` | **Hạn hoàn thành:** `2026-12-01`  
> **Ràng buộc Phạm vi & SoD:** `O1 = OFF` (`OPTION_O1_ENABLED = False`), `0% PII`, chỉ diễn tập trên dữ liệu Corpus G1 mở (`DOC-001..DOC-011`) & không chạm `100 Sealed` / `80 Challenges`.

---

## 1. Mục tiêu & Điều kiện Chấp nhận (Acceptance Criteria — `G2-AC02`)

1. **Change Impact & Cache Invalidation (`KNW 04`, `SEC 05`, `Annex B SC-08`):**
   - Mỗi câu trả lời trước khi sửa/thu hồi phải ánh xạ tới đúng `document_id` / `policy_version_id` nguồn.
   - Khi `[P3]`/`[P2]` kích hoạt đính chính hoặc thu hồi (`POST /api/v1/admin/policies/{policy_version_id}/withdraw`), trạng thái authoritative (`withdrawn`) phải được **commit trước khi trả acknowledgement**.
   - **Change Impact Report** liệt kê đầy đủ các câu trả lời bị ảnh hưởng (`stale_answers_marked >= expected_affected_count`).
   - **100% cache cũ bị vô hiệu hóa** (`cache_purge_deadline_seconds <= 300`, kiểm tra riêng việc chặn tái sử dụng ngay lập tức vs dọn cache vật lý trong `<= 5` phút theo `OPS 05`).
   - Mọi truy vấn mới hoặc đang sinh dở (`withdrawal during generation`) sử dụng nguồn đã thu hồi phải **fail-closed** (chặn hiển thị, không phục vụ lại từ cache).
2. **Active View Refresh Limits (`KNW 04`, `OPS 05`):**
   - Màn hình Workspace đang mở có câu trả lời cũ phải gắn cờ **Stale / Withdrawn** khi làm mới (active view refresh) và yêu cầu truy vấn mới (`fresh query`).
   - Ghi nhận trung thực **giới hạn thiết kế**: văn bản người dùng đã xem hoặc copy ra ngoài Workspace không thể thu hồi kỹ thuật; nhân viên bắt buộc đối chiếu nguồn hiện hành trước khi hành động (`KNW 02`, `Annex A Fig. 3`).
3. **5 Nhãn Phản hồi `KNW 07` & Hàng đợi Ứng viên `KNW 06`:**
   - Ghi nhận tách bạch đủ 5 nhãn `FeedbackReason`: `missing_source`, `outdated_rule`, `wrong_scope`, `missing_exception`, `rejected` qua `POST /api/v1/feedback`.
   - Mọi bản ghi tại `GET /api/v1/feedback/candidates` phải giữ `auto_applied = false` (chỉ là ứng viên tri thức, không tự động sửa chính sách).
   - Báo cáo chủ đề lặp lại chưa trả lời được (`unanswered_topic`) phải ẩn danh, **0% rò rỉ ngữ cảnh không được phân quyền** (`KNW 07`, `SEC 01`, `SEC 02`).

---

## 2. Điều kiện Tiền đề Chạy Thật (Pre-Flight Checklist — No-Mock)

| # | Điều kiện bắt buộc | Trạng thái hiện tại | Ghi chú xác minh |
| :---: | :--- | :---: | :--- |
| 1 | `CKPA-76` (Swarming G1) & `CKPA-94` (`[S2]` Code 7 trạng thái, Change Impact & 5 nhãn) đã merge vào `develop` | `PENDING` | Chờ `[S2]` chốt PR & deploy Staging |
| 2 | Môi trường Staging nội bộ hoạt động (`CKPA_BASE_URL` thật, PostgreSQL + Redis + Celery thật) | `PENDING` | Không dùng mock / in-memory giả |
| 3 | Cấp phát 3 token thật theo `SEC 01`: `steward` (`[P3]`), `policy_owner` (`[P2]`), `reader` (`[P4]` / kiểm thử) | `PENDING` | Không lưu token vào repo |
| 4 | Corpus nạp trên Staging khớp `data/g1/full/Policy_Corpus_G1_Full.csv` (`11` docs, `96` passages, `40` fields) | `PENDING` | Đối chiếu SHA-256 trước diễn tập |

---

## 3. Kịch bản Diễn tập Chi tiết & Bảng Ghi nhận Thực thi

### 3.1. Nhóm A — Diễn tập Đính chính, Thu hồi Khẩn & Change Impact (`KNW 04`, `SEC 05`, `SC-08`)

> **Tài liệu mục tiêu diễn tập (không ảnh hưởng dữ liệu khách hàng thật):**
> - **Mục tiêu 1 (Thu hồi khẩn — `SC-08`):** `DOC007-VER-001` (`DOC-007` — `POL-001`, Ghi chú CRM lịch sử báo giá) hoặc phiên bản thử nghiệm do `[S2]`/`[P2]` chỉ định trên Staging.
> - **Mục tiêu 2 (Đính chính phiên bản):** Phiên bản chính sách `POL-001` (`DOC001-VER-001` → bản đính chính mới trên môi trường Staging, giữ nguyên lịch sử phiên bản cũ theo `Annex C`).

| Mã ca | Kịch bản diễn tập | Endpoint / Thao tác thực tế | Kết quả kỳ vọng (RFP) | Kết quả thực thi | Bằng chứng (Log / Screenshot) |
| :---: | :--- | :--- | :--- | :---: | :--- |
| **`DRILL-CI-01`** | Tạo 2 câu trả lời trước khi thu hồi (từ `reader` & `steward`) để làm nóng cache và ghi nhận phụ thuộc nguồn | `POST /api/v1/answer` *(không dấu `/` cuối)* với `scope` đủ 6 chiều `DAT 04` | Trả `200 OK`, ghi nhận `answer_id`, `policy_version_id` nguồn và `snapshot_age_hours` | `PENDING_LIVE` | `TBD` |
| **`DRILL-CI-02`** | Kích hoạt thu hồi tức thì (`Immediate Withdrawal`) và đo thời điểm commit vs ack | `POST /api/v1/admin/policies/{policy_version_id}/withdraw` (`policy_owner` / `steward`) | Trả `200 OK` với `status = "withdrawn"`, `stale_answers_marked >= 2`, `cache_purge_deadline_seconds <= 300`; trạng thái DB đã commit trước ack | `PENDING_LIVE` | `TBD` |
| **`DRILL-CI-03`** | Kiểm tra **Change Impact Report** sau thu hồi / đính chính | Kiểm tra báo cáo Change Impact (API/UI `[S2]` từ `CKPA-94`) | Liệt kê đủ 100% `answer_id` đã tạo ở `DRILL-CI-01`, gắn cờ `stale = true`, bảo toàn phiên bản lịch sử | `PENDING_LIVE` | `TBD` |
| **`DRILL-CI-04`** | Truy vấn lại câu hỏi cũ ngay sau ack (kiểm tra chặn cache & fail-closed) | `POST /api/v1/answer` lặp lại đúng payload `DRILL-CI-01` + `POST /api/v1/validation/verify` | **0% tái sử dụng cache cũ**; chặn hiển thị điều khoản đã thu hồi (fail-closed / HOLD / không rò rỉ snippet/link) | `PENDING_LIVE` | `TBD` |
| **`DRILL-CI-05`** | Thu hồi giữa lúc đang sinh câu trả lời (`Annex B SC-08` — `OPS 05`) | Tạm dừng sinh câu trả lời → commit `withdraw` → tiếp tục hoàn tất kiểm tra cuối | Final server gate chặn xuất câu trả lời bị ảnh hưởng; xác nhận dọn cache vật lý Redis `<= 5 phút` là bước test tách biệt | `PENDING_LIVE` | `TBD` |
| **`DRILL-CI-06`** | Đính chính điều khoản (`correction` tạo phiên bản mới) | `POST /api/v1/admin/policies/{policy_version_id}/transition` + nạp bản sửa đổi | Phiên bản mới cần duyệt độc lập trước khi `effective`; câu trả lời cũ gắn cờ `stale`, **không âm thầm viết lại lịch sử** (`Annex A Fig. 3`, `Annex C`) | `PENDING_LIVE` | `TBD` |

### 3.2. Nhóm B — Diễn tập Active View Refresh Limits (`KNW 04`, `OPS 05`)

| Mã ca | Kịch bản diễn tập trên màn hình đang mở | Kết quả kỳ vọng (RFP) | Kết quả thực thi | Ghi chú giới hạn thiết kế |
| :---: | :--- | :--- | :---: | :--- |
| **`DRILL-AV-01`** | Tab Workspace đang mở câu trả lời từ `DRILL-CI-01`; sau `DRILL-CI-02`, thực hiện làm mới/tương tác trên tab đó | Giao diện hiển thị cảnh báo **Stale / Withdrawn** rõ ràng và yêu cầu chạy **fresh query** | `PENDING_LIVE` | Ghi thời gian trễ thực tế (`s`) |
| **`DRILL-AV-02`** | Ghi nhận giới hạn thiết kế với nội dung đã hiển thị hoặc đã sao chép ra ngoài tab | Văn bản đã nhìn thấy hoặc copy ra ngoài không thể xóa kỹ thuật; footer cảnh báo nội bộ (`KNW 02`) hiển thị rõ ngày nguồn & yêu cầu kiểm tra hiện hành trước khi hành động | `PENDING_LIVE` | Bắt buộc có trong biên bản (`OPS 05`) |

### 3.3. Nhóm C — Kiểm thử 5 Nhãn Phản hồi `KNW 07` & Chủ đề Lặp lại Ẩn danh (`KNW 06`, `KNW 07`)

| Mã ca | Nhãn `FeedbackReason` (`KNW 07`) | Kịch bản phản hồi mẫu (0% PII) | Kiểm tra `KNW 06` (`auto_applied = false`) | Kết quả thực thi |
| :---: | :--- | :--- | :---: | :---: |
| **`DRILL-FB-01`** | `missing_source` | Thiếu phụ lục bảng định mức chiết khấu đại lý mới (`unanswered_topic = "dai_ly_moi_chiet_khau_dac_biet"`) | Đưa vào hàng đợi `feedback_candidate`, không tự tạo quy tắc | `PENDING_LIVE` |
| **`DRILL-FB-02`** | `outdated_rule` | Phản ánh mức trần cũ trước `2026-11-06` cần rà soát cập nhật | Không tự sửa `Policy_Corpus` hay `Critical_Fields` | `PENDING_LIVE` |
| **`DRILL-FB-03`** | `wrong_scope` | Phản ánh phạm vi `branch` / `customer_group` khớp chưa sát điều kiện đại lý miền Trung | Ghi nhận đúng nhãn `wrong_scope`, `auto_applied = false` | `PENDING_LIVE` |
| **`DRILL-FB-04`** | `missing_exception` | Phản ánh thiếu ngoại lệ bảo hành linh kiện đặc thù OEM | Ghi nhận đúng nhãn `missing_exception`, chờ `[P2]` duyệt | `PENDING_LIVE` |
| **`DRILL-FB-05`** | `rejected` | Nhân viên từ chối sử dụng hướng dẫn do cần xác minh thực địa | Ghi nhận tách biệt `rejected`, tính vào mẫu số theo dõi | `PENDING_LIVE` |
| **`DRILL-FB-06`** | Báo cáo chủ đề lặp lại ẩn danh (`KNW 07`) | Gửi lặp lại cùng `unanswered_topic` từ nhiều `task_id`; kiểm tra tổng hợp | Báo cáo nhóm đúng chủ đề lặp lại, **0% lộ tên/ID khách hàng, 0% lộ nội dung tài liệu mật ngoài quyền** | `PENDING_LIVE` |

---

## 4. Lệnh Chạy Script Kiểm định Tự động (No-Mock)

Khi Staging sẵn sàng (`CKPA-94` đã deploy), chạy kiểm định thật và xuất log lưu cùng thư mục:

```powershell
$env:CKPA_BASE_URL = "https://<staging-internal-host>"
$env:CKPA_TOKEN_READER = "<real-reader-token>"
$env:CKPA_TOKEN_STEWARD = "<real-steward-token>"
$env:CKPA_TOKEN_POLICY_OWNER = "<real-policy-owner-token>"
$env:CKPA_DRILL_POLICY_VERSION_ID = "DOC007-VER-001"

uv run python data/g2/ckpa-96/ckpa96_drill_verifier.py --strict-live --log-out data/g2/ckpa-96/ckpa96_drill_live.log
```

---

## 5. Kết luận & Xác nhận Nghiệm thu (Chờ hoàn tất diễn tập thật)

- **Trạng thái tổng thể:** `PENDING_LIVE_EXECUTION` *(Chưa mở PR cho tới khi có log chạy thật trên Staging sau `CKPA-94`)*.

| Vai trò RFP | Trách nhiệm | Trạng thái xác nhận |
| :--- | :--- | :---: |
| **`[P3]` Knowledge & Data Steward** | Chủ trì diễn tập `SC-08`, đối chiếu Change Impact, Active View & 5 nhãn `KNW 07` | `PENDING` |
| **`[P2]` Policy Owner** | Phối hợp phê duyệt lệnh thu hồi/đính chính & xác nhận quy trình ứng viên `KNW 06` | `PENDING` |
| **`[S2]` Integration Engineer** | Xác nhận cơ chế Change Impact Report, vô hiệu hóa cache & Active View Refresh trên Staging | `PENDING` |
