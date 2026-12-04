# [G2][G2-AC08] CKPA-112 — Biên bản Hoàn tất Đào tạo Policy Owner & Substitutes (`RFP Mục 9 & Mục 11`)

- **Mã công việc (Jira):** `CKPA-112`
- **GitHub Branch:** `policy/CKPA-112-policy-owner-training`
- **Mã Tiêu chí G2:** `G2-AC08` (Policy Owners & Substitutes Trained and Certified)
- **Phạm vi RFP / SRS:** `RFP Mục 9` (G2 policy owners trained), `RFP Mục 11` (Phân tách nhiệm vụ SoD & Vận hành), `WP 05`, `KNW 03`, `KNW 04`, `KNW 05`, `KNW 06`, `OPS 05`, `SEC 02`
- **Người thực hiện (Assignee):** `[P2] Hữu Tài` (`user_id: p2-huu-tai`, Jira: `tai.huu` — Policy Owner chính)
- **Đồng phối hợp (Collaborators):**
  - `[P3] Chí Kha` (Jira: `kha.chi` — Knowledge & Data Steward / QA Audit đối soát)
  - `[S1] Hoàng Tiến` (Jira: `tien.hoang` — Supplier Tech Lead hỗ trợ môi trường thực hành G2)
- **Nhân sự thay thế dự phòng (Substitutes):** `[P1] Mỹ Vân` (Jira: `van.my` — Purchaser Sponsor / Backup Approver) & `[P3] Chí Kha` (Jira: `kha.chi` — Backup Steward & Policy Substitute theo Ma trận thẩm quyền 5 lớp `CKPA-8`)
- **Ngày thực hiện đào tạo & sát hạch:** `2026-12-04` | **Estimate:** `4h`
- **Tài liệu & Môi trường thực hành tham chiếu:**
  - Hồ sơ quy tắc thẩm quyền & hiệu lực G0: `policy/g0/CKPA-8_Ma_Tran_Tham_Quyen_5_Lop_Va_Quy_Tac_Ngay_Hieu_Luc_G0.md`, `policy/g0/CKPA-9_Bien_Ban_Xac_Nhan_Pham_Vi_G0_Va_3_Nhom_Chinh_Sach.md`
  - Hồ sơ tiêu chí sẵn sàng G0/G2: `policy/g0/CKPA-41_SUB28_Section13_Evaluation_Rubric_And_Section14_Readiness_Audit.md`
  - Tài liệu hướng dẫn thao tác tiếng Việt G2: `uat/g2/ckpa-113/tai-lieu-huong-dan-su-dung-tieng-viet-g2.md`
  - Môi trường thực hành G2 (`SongNhat CKPA` Backend & UI `/admin`, `/referrals`) & Bằng chứng thực thi lưu vết `WP 05` (`policy/g2/ckpa95_wp05_rc_verification.log`)
- **Trạng thái hoàn tất:** **`TRAINED & CERTIFIED FOR G3 PILOT`** *(Sẵn sàng vận hành 20 ngày thí điểm G3)*

---

## 1. Phạm vi & Bảng Đối chiếu Tiêu chí Chấp nhận (`G2-AC08` / `RFP Mục 9 & 11`)

| Mã học phần | Nội dung đào tạo & Năng lực vận hành bắt buộc | Quy trình / Hệ thống thực hành | Kết quả sát hạch thực tế (`[P2]` & Substitutes) | Trạng thái |
| :--- | :--- | :--- | :--- | :---: |
| **HP-01** (`KNW 05`, `KNW 06`) | **Quy trình xử lý phiếu `Local Referral` & Rà soát hàng đợi đề xuất:** Tiếp nhận phiếu chuyển tuyến (`referred`), thẩm định nghiệp vụ, phản hồi (`owner_responded`) và đóng phiếu (`closed`); kiểm soát hàng đợi `feedback_candidate` (`auto_applied: false`). | UI `/referrals` (`Chuyển xử lý & Hàng đợi Steward`) & API `POST/GET/PATCH /api/v1/referral`, `GET /api/v1/feedback/candidates` | Nắm vững quy tắc SoD (không ghi ngược dữ liệu vào CRM); thực hành thành thạo 3 trạng thái trên phiếu `REF-8EA1FDB565` và kiểm soát đề xuất `FBK-5B320E69F4` với `auto_applied: false`. | **CERTIFIED** |
| **HP-02** (`KNW 03`, `KNW 04`) | **Cập nhật vòng đời & Thu hồi chính sách khẩn cấp (`SLA ≤ 5 phút`):** Duyệt chuyển trạng thái 5 bước (`Draft` → `Effective`), chống nhảy ngược; kích hoạt thu hồi khẩn cấp (`Withdrawn`) và xóa cache Redis trong vòng `≤ 300s`. | UI `/admin` (`Danger Zone · Thu hồi khẩn cấp`) & API `POST /api/v1/admin/policies/{id}/transition`, `POST /api/v1/admin/policies/{id}/withdraw` | Thực hành thành thạo chu trình duyệt `PV-QUOTE-2026-V2` (chặn nhảy ngược `HTTP 409`) và lệnh thu hồi khẩn cấp `PV-001` (`HTTP 200`, `status: "withdrawn"`, `cache_purge_deadline_seconds: 300`). | **CERTIFIED** |
| **HP-03** (`OPS 05`) | **Kích hoạt nút tắt khẩn cấp AI (`Emergency Disable` / Kill-Switch):** Nhận diện sự cố nghiêm trọng, ngắt luồng sinh câu trả lời AI (`OPS 05 · Dự phòng`) và chuyển sang quy trình tra cứu thủ công qua bộ CSV chuẩn trong khung giờ `08:00–17:00 VN`. | Cơ chế vận hành dự phòng `OPS 05` & Quy trình ứng phó sự cố Fail-Closed | Nắm vững điều kiện kích hoạt Kill-Switch, kiểm tra hiển thị trạng thái `OPS 05 · Dự phòng` và quy trình điều phối nhân sự tra cứu thủ công, bảo đảm không trả lời sai lệch cho khách hàng. | **CERTIFIED** |
| **HP-04** (`KNW 04`, `SEC 04`) | **Đọc hiểu & Xử lý `Change Impact Report` trong 20 ngày Pilot:** Đọc báo cáo tác động thay đổi (`IMP-...`), đối chiếu số lượng câu trả lời cũ bị đánh dấu vô hiệu (`stale_answers_marked`) và giám sát cơ chế chặn sử dụng câu trả lời hết hiệu lực. | API `GET /api/v1/admin/change-impacts`, `POST /api/v1/validation/verify` | Đọc hiểu chính xác cấu trúc báo cáo tác động (`IMP-949A6B8C6F554098`), xác minh cơ chế gắn cờ `stale_answers_marked: 1` và chặn xác thực câu trả lời cũ (`is_valid: false`, `stale: true`, `active_view_refresh_interval_seconds: 60`). | **CERTIFIED** |

---

## 2. Danh sách Nhân sự Đào tạo & Chứng nhận Năng lực Vận hành

| STT | Thành viên | Mã Role | Jira Username | Vai trò vận hành trong 20 ngày Pilot G3 | Kết quả đánh giá (4/4 Học phần) | Trạng thái |
| :--- | :--- | :---: | :---: | :--- | :---: | :---: |
| 1 | **Hữu Tài** | `[P2]` | `tai.huu` | **Policy Owner chính (Primary)** — Trực tiếp phê duyệt vòng đời chính sách (`KNW 03`), xử lý `Local Referral` (`KNW 05`), thực thi thu hồi khẩn cấp (`KNW 04`) và rà soát `Change Impact Report` hàng ngày. | **Đạt 100% (4/4)** | **CERTIFIED** |
| 2 | **Chí Kha** | `[P3]` | `kha.chi` | **Người thay thế dự phòng 1 (Substitute — Steward & Policy Backup)** — Hỗ trợ giám sát hàng đợi `KNW 01 / KNW 06`, đối soát nguồn dữ liệu và thay thế vận hành xử lý phiếu/thu hồi khi `[P2]` vắng mặt (tuân thủ giới hạn SoD). | **Đạt 100% (4/4)** | **CERTIFIED** |
| 3 | **Mỹ Vân** | `[P1]` | `van.my` | **Người thay thế dự phòng 2 (Substitute — Escalation & Emergency Approver)** — Phê duyệt ngoại lệ cấp cao (Lớp thẩm quyền cấp 1 theo `CKPA-8`) và đồng xác nhận kích hoạt/khôi phục chế độ tắt khẩn cấp AI (`OPS 05`). | **Đạt 100% (4/4)** | **CERTIFIED** |

---

## 3. Chi tiết Thực hành & Kiểm tra Năng lực trên Môi trường G2

### 3.1. Thực hành Xử lý `Local Referral` & Hàng đợi Đề xuất (`HP-01` — `KNW 05` & `KNW 06`)
- **Kịch bản thực hành:** Tiếp nhận phiếu chuyển xử lý `REF-8EA1FDB565` (lý do `CONFLICT_HOLD` thuộc nhóm chính sách `commercial_quoting_approval`), tra cứu điều khoản gốc tại **Kho nguồn** (`/evidence`), soạn nội dung phản hồi chuẩn và chuyển trạng thái `referred` → `owner_responded` → `closed`.
- **Kiểm soát hàng đợi đề xuất (`KNW 06`):** Kiểm tra bản ghi đề xuất `FBK-5B320E69F4` trên hàng đợi `feedback_candidate`, xác nhận hệ thống khóa cờ `auto_applied: false`, bảo đảm mọi đề xuất bổ sung tri thức đều phải đi qua quy trình thẩm định chính thức của Policy Owner.
- **Lưu ý thực địa UI:** Đã thực hành kiểm tra trực tiếp trên giao diện `/referrals` (`Chuyển xử lý & Hàng đợi Steward`), ghi nhận cơ chế chặn truy cập trái phép (`HTTP 401` khi chưa xác thực vai trò Steward/Owner) và thực hiện đối soát nghiệp vụ qua API với định danh `p2-huu-tai`.

### 3.2. Thực hành Phê duyệt Vòng đời & Thu hồi Khẩn cấp (`HP-02` — `KNW 03` & `KNW 04`)
- **Kịch bản duyệt vòng đời (`KNW 03`):** Thực hành đầy đủ 4 bước chuyển đổi trạng thái hợp lệ (`draft` → `owner_reviewed` → `approved` → `scheduled` → `effective`) và kiểm tra quy tắc Fail-Closed chặn chuyển ngược trạng thái (`effective` → `draft` trả về `HTTP 409 SOURCE_CONFLICT`).
- **Kịch bản thu hồi khẩn cấp (`KNW 04`):** Thao tác trên khu vực **Danger Zone · Thu hồi khẩn cấp (`SLA ≤ 5 phút`)** tại `/admin` và thực thi lệnh thu hồi phiên bản `PV-001` kèm lý do bắt buộc:
  - Kết quả hệ thống phản hồi `HTTP 200`: `status = "withdrawn"`, `stale_answers_marked = 1`, `cache_purge_deadline_seconds = 300`, `change_impact_report_id = "IMP-949A6B8C6F554098"`.
  - Xác nhận quy trình phối hợp với `[S5] Ngọc Duy` (Operations specialist) để bảo đảm xóa cache Redis hoàn tất trong thời hạn `≤ 5 phút`.

### 3.3. Thực hành Kích hoạt Nút tắt Khẩn cấp AI (`HP-03` — `Emergency Disable` / `OPS 05`)
- **Kịch bản ứng phó sự cố:** Khi phát hiện lỗi hệ thống gây sai lệch trích dẫn nguồn diện rộng hoặc vi phạm nguyên tắc Fail-Closed (tương tự tình huống phát hiện lỗi thực tế trong giai đoạn kiểm thử RC), Policy Owner thực hiện quy trình:
  1. Thông báo khẩn cấp tới `[P1] Mỹ Vân`, `[P3] Chí Kha`, `[P5] Anh Khoa` và `[S1] Hoàng Tiến` / `[S5] Ngọc Duy`.
  2. Kích hoạt trạng thái tạm ngắt luồng AI (`OPS 05 · Dự phòng` / Kill-Switch) để ngăn hệ thống trả lời tự động thiếu căn cứ.
  3. Kích hoạt phương án vận hành thủ công trong khung giờ `08:00–17:00 VN` dựa trên 02 tệp CSV đã được kiểm duyệt tại kho lưu trữ nội bộ cho đến khi có bản vá được kiểm định đạt chuẩn.

### 3.4. Thực hành Đọc hiểu & Giám sát `Change Impact Report` (`HP-04`)
- **Kịch bản giám sát 20 ngày Pilot:** Policy Owner và Substitutes thực hành truy xuất báo cáo tác động thay đổi (`IMP-949A6B8C6F554098`), kiểm tra các thông số trọng yếu:
  - `policy_version_id`: Xác định đúng phiên bản văn bản vừa sửa đổi hoặc thu hồi.
  - `stale_answers_marked`: Kiểm tra số lượng gói câu trả lời đã lưu vết bị vô hiệu hóa (`>= 1`).
  - `active_view_refresh_interval_seconds: 60`: Xác nhận cơ chế làm mới cảnh báo trên màn hình nhân viên tư vấn.
  - Kiểm tra đối chiếu qua endpoint `/api/v1/validation/verify` trên gói câu trả lời `ANS-F68594DFA4`, xác nhận hệ thống trả về `is_valid: false`, `stale: true` kèm thông báo `"Answer package was marked stale by a KNW 04 source change."`.

---

## 4. Cam kết Vận hành Giai đoạn Pilot G3 (20 Ngày)

1. **Tuân thủ phân tách nhiệm vụ (SoD — RFP Mục 11):** Đội ngũ Policy Owner & Substitutes chỉ thực hiện phê duyệt nghiệp vụ, phản hồi phiếu chuyển tuyến, thu hồi khẩn cấp và kiểm soát hàng đợi ứng viên; không tự ý can thiệp mã nguồn, cấu hình hạ tầng hoặc bỏ qua bước kiểm định độc lập.
2. **Tuân thủ SLA & Bảo mật (`SEC 02`):** Cam kết thực thi thu hồi khẩn cấp trong **≤ 5 phút**; tuyệt đối không đưa thông tin định danh cá nhân (PII) của khách hàng vào nội dung phiếu chuyển xử lý hoặc đề xuất tri thức.
3. **Chế độ trực ca liên tục:** Bảo đảm duy trì tối thiểu 01 Policy Owner (`[P2] Hữu Tài`) hoặc Substitute (`[P3] Chí Kha` / `[P1] Mỹ Vân`) trực vận hành xuyên suốt 20 ngày Pilot G3 (`08:00–17:00 VN`).

---

## 5. Xác nhận Ký Hoàn tất Đào tạo (G2-AC08 Sign-off)

- **Trạng thái nghiệm thu tiêu chí `G2-AC08`:** **`TRAINED & CERTIFIED FOR G3 PILOT`**
- **Policy Owner chính (Assignee):** `[P2] Hữu Tài` (`tai.huu` / `p2-huu-tai`) — *Đã hoàn tất đào tạo & ký xác nhận*
- **Nhân sự thay thế dự phòng (Substitutes):** `[P3] Chí Kha` (`kha.chi`) & `[P1] Mỹ Vân` (`van.my`) — *Đã hoàn tất đào tạo dự phòng & ký xác nhận*
- **Đồng phối hợp & Xác nhận môi trường thực hành G2:** `[S1] Hoàng Tiến` (`tien.hoang` — Supplier Lead)
- **Kiểm soát tuân thủ & Đối soát Audit:** `[P3] Chí Kha` (`kha.chi` — QA / Audit)
- **Ngày ký xác nhận:** `2026-12-04`