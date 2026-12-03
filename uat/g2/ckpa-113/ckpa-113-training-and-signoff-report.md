# BIÊN BẢN ĐÀO TẠO THỰC HÀNH & KHUNG ĐIỂM DANH KÝ XÁC NHẬN 5 REP USERS / 20 NAMED USERS (UAT READINESS PACK)
## NHIỆM VỤ CKPA-113 (TIÊU CHÍ GATE G2: G2-AC08 | RFP MỤC 8, 9, 11, KNW 01, KNW 02)

---

### THÔNG TIN TRUY VẾT & QUẢN TRỊ
* **Mã công việc Jira:** `CKPA-113` — `[G2][Mục9] Ký Hoàn tất Đào tạo 5 NSD & 20 Users`
* **Parent Epic Gate G2:** `CKPA-85` — `[G2][WP04-05] Hoàn thiện Workspace & Kiểm định Độc lập G2`
* **Mã Tiêu chí G2:** `G2-AC08` | **Quan hệ phụ thuộc:** `blocks CKPA-119` (`[G2][Mục12] Ký G2 (25%) & Mở 20 ngày Pilot G3`)
* **Căn cứ RFP:** Mục 8 (Observed effort 20 ngày & Usefulness), Mục 9 (G2 staff users trained & Fallback ready), Mục 11 (5 Purchaser Rep Users ngoài S1–S5), KNW 01, KNW 02, KNW 05, KNW 07, OPS 05, SEC 01.
* **Nhánh Git (GitHub):** `uat/CKPA-113-training-5rep-20users-signoff`
* **Người chủ trì (Assignee / Lead Trainer):** `[P4] Ngô Thị Trà My` (Staff Users Representative / SongNhat Purchaser — quyền `SYS-01 reader`)
* **Collaborators:** `[P2] Trương Đình Hữu Tài` (Policy Owner), `[S1] Hoàng Tiến` (hỗ trợ kỹ thuật/môi trường Workspace — **ZERO S1–S5** trong danh sách 5 Rep Users và 20 Named Users)
* **Ngày lập hồ sơ:** `2026-12-03` (Hạn chuẩn bị trước mở Cổng G2: `2026-12-04`)
* **Trạng thái thực thi (Execution Status):** **SẴN SÀNG TÀI LIỆU & KHUNG ĐIỂM DANH (`READY_FOR_TRAINING_SESSION` / `PENDING_LIVE_TRAINING`)**
* **Tệp đính kèm trong thư mục `uat/g2/ckpa-113/`:**
  1. `tai-lieu-huong-dan-su-dung-tieng-viet-g2.md`: Tài liệu hướng dẫn sử dụng & thực hành tiếng Việt 6 học phần (Workspace G2).
  2. `20_named_users_training_attendance_and_signoff_matrix.csv`: Danh sách điểm danh & ký xác nhận 5 Purchaser Rep Users và 20 Named Users đồng bộ 100% từ `CKPA-109`.
  3. `ckpa-113-training-and-signoff-report.md`: Biên bản tổng hợp & khung ký xác nhận tuân thủ No-Mock.

---

## 1. NGUYÊN TẮC NO-MOCK & PHẠM VI NHÂN SỰ (ZERO S1–S5)

1. **Tuân thủ tuyệt đối No-Mock:**
   - Theo nguyên tắc kiểm định của Hội đồng G2, hồ sơ `CKPA-113` tách bạch rõ phần đã hoàn thành hôm nay (`2026-12-03`: ban hành **Tài liệu hướng dẫn tiếng Việt** chuẩn hóa 6 học phần & **Ma trận điểm danh 20 nhân sự**) với phần **Điểm danh & Chữ ký thực tế của từng học viên** đang ở trạng thái `PENDING_LIVE_TRAINING` / `PENDING_SIGNOFF`.
   - Tuyệt đối không điền sẵn `PASS (10/10)` đồng loạt hay đóng dấu chữ ký trước ngày diễn ra buổi thực hành trực tiếp trên Workspace `v0.3.1-g2-rc`.
2. **Tuân thủ SoD & RBAC `SEC 01` (Đồng bộ `CKPA-109` PR #60):**
   - Danh sách 5 Purchaser Representative Users (`SN-USR-01..SN-USR-05`) gồm `[P4]` Ngô Thị Trà My, `[P1]` Vắn Mỹ Vân, `[P2]` Trương Đình Hữu Tài, `[P3]` Trần Chí Kha, `[P5]` Nguyễn Anh Khoa — **100% nhân sự Bên Mua Song Nhật, ZERO S1–S5**.
   - Tổng cộng 20 Named Users (`SN-USR-01..SN-USR-20`) phân bổ đúng 4 vai chuẩn `SEC 01`: `17 reader`, `1 policy_owner`, `1 steward`, `2 administrator` (`[P5]` và IT nội bộ `SN-USR-20`).

---

## 2. NỘI DUNG CHƯƠNG TRÌNH ĐÀO TẠO THỰC HÀNH (6 HỌC PHẦN CỐT LÕI)

Toàn bộ hướng dẫn chi tiết từng bước được đóng gói trong `tai-lieu-huong-dan-su-dung-tieng-viet-g2.md`, bảo đảm đủ 6 yêu cầu của `CKPA-113` (`G2-AC08`):

| Học phần | Nội dung thực hành bắt buộc | Tiêu chí kiểm tra thực hành trên Workspace G2 |
|:---:|---|---|
| **HP-01** | **Nhập Ngày chi phối (`Governing Date — UTC+7`)** | Nhập đúng ngày `Asia/Ho_Chi_Minh`; phân biệt được văn bản `effective`, `superseded`, `scheduled` (2027) và `withdrawn` (bị chặn 100%). |
| **HP-02** | **Quy tắc `Citation-First` (`KNW 01`, `KNW 02`, `ANS 03`)** | Đọc tách bạch 3 vùng; đối chiếu nguyên văn tại **Hộp trích dẫn (`Citation Box`)** & **Trường định sẵn (`CF-001..CF-040`)** trước khi thao tác CRM; giữ `O1=OFF` & nhận biết cảnh báo `Active View Refresh 60s`. |
| **HP-03** | **Gắn cờ 5 nhãn phản hồi `KNW 07`** | Thực hành bấm nút Cờ đỏ (`Flag`) gửi đủ 5 nhãn `missing_source`, `outdated_rule`, `wrong_scope`, `missing_exception`, `rejected` (`auto_applied = false`). |
| **HP-04** | **Tạo Chuyển tuyến Nội bộ (`Local Referral — KNW 05`)** | Thực hành tạo phiếu & theo dõi đủ **3 trạng thái** (`referral` -> `owner response recorded` -> `closure`) cho ca `HOLD` / `Conflict Hold` / ngoại lệ. |
| **HP-05** | **Chuyển Manual Fallback khi AI tắt (`OPS 05`)** | Giả lập khi AI báo `OPS 05 Fail-Closed`: mở bộ `DOC-001..011` ngoại tuyến + bảng ma trận 1 trang theo Từ điển `VN01`, ghi `Manual_Fallback_Operational_Log` và đối soát trong `2 giờ` khi phục hồi. |
| **HP-06** | **Quy trình ghi nhận Observed Effort 20 ngày (Pilot G3)** | Nắm vững cách ghi nhận đủ **6 thành phần `T1..T6`** (bao gồm `failed attempts` và `fallback`, chuẩn `OPS 02 p95 <= 25s`), đối chứng **Cleaned Searchable Baseline = 15,53 phút** (`Median = 14,30 phút`). |

---

## 3. DANH SÁCH 5 PURCHASER REP USERS & TỔNG HỢP 20 NAMED USERS

### 3.1. Nhóm 5 Purchaser Representative Users (0% S1–S5)

| Mã User | Họ và tên | Vai trò RFP | RBAC (`SEC 01`) | Trạng thái đào tạo & ký xác nhận (`2026-12-03`) |
|:---:|---|---|:---:|:---|
| `SN-USR-01` | **Ngô Thị Trà My** | `[P4]` Staff users / Lead Trainer | `reader` | **`TRAINER_READY`** — Đã hoàn tất giáo trình & cam kết điều phối (`2026-12-03`) |
| `SN-USR-02` | **Vắn Mỹ Vân** | `[P1]` Purchaser Sponsor | `reader` | `PENDING_LIVE_TRAINING` / `PENDING_SIGNOFF` |
| `SN-USR-03` | **Trương Đình Hữu Tài** | `[P2]` Policy Owner | `policy_owner` | `PENDING_LIVE_TRAINING` / `PENDING_SIGNOFF` |
| `SN-USR-04` | **Trần Chí Kha** | `[P3]` Data Steward | `steward` | `PENDING_LIVE_TRAINING` / `PENDING_SIGNOFF` |
| `SN-USR-05` | **Nguyễn Anh Khoa** | `[P5]` Privacy & Security Owner | `administrator` | `PENDING_LIVE_TRAINING` / `PENDING_SIGNOFF` |

### 3.2. Nhóm 15 Named Users Vận hành (`SN-USR-06..SN-USR-20`)
* Chi tiết từng cá nhân (`Đỗ Thu Thảo`, `Lê Hoàng Nam`, `Nguyễn Thanh Tùng`, `Phạm Minh Tuấn`, `Hoàng Văn Bách`, `Trần Thị Kim Oanh`, `Vũ Đình Trọng`, `Bùi Mai Phương`, `Đặng Quốc Việt`, `Dương Thùy Linh`, `Nguyễn Hải Đăng`, `Phan Thị Ngọc Ánh`, `Lê Văn Hùng`, `Tạ Thanh Hương`, `Trần Đình Khang`) được quản lý tại tệp `uat/g2/ckpa-113/20_named_users_training_attendance_and_signoff_matrix.csv`.
* Toàn bộ 15 học viên giữ trạng thái trung thực `PENDING_LIVE_TRAINING` / `PENDING_SIGNOFF` và sẽ được `[P4]` cập nhật điểm thực hành cùng timestamp ký thật ngay khi hoàn tất buổi thực hành trực tiếp trên Workspace G2 (`v0.3.1-g2-rc`).

---

## 4. CAM KẾT & BƯỚC HOÀN TẤT ĐỂ ĐÓNG THẺ `CKPA-113` (`G2-AC08`)

1. **Hoàn tất Giai đoạn Chuẩn bị (Hôm nay `2026-12-03`):** Mở PR trên nhánh `uat/CKPA-113-training-5rep-20users-signoff` chứa trọn bộ tài liệu hướng dẫn tiếng Việt (`tai-lieu-huong-dan-su-dung-tieng-viet-g2.md`), khung điểm danh ký xác nhận 20 người (`20_named_users_training_attendance_and_signoff_matrix.csv`) và biên bản này; vượt qua `scripts/ci_purchaser_guard.py`.
2. **Hoàn tất Ký Xác nhận Thực hành (Trước khi mở Pilot G3 / `CKPA-119`):** Khi `[S1]`/`[S3]` cung cấp môi trường live Workspace `v0.3.1-g2-rc`, `[P4]` Trà My tổ chức hướng dẫn 5 Rep Users & 20 Named Users thực hành đủ ca mẫu 6 học phần, ghi nhận 100% chữ ký xác nhận quy tắc **Citation-First** & **quy trình ghi Effort 20 ngày** và cập nhật bảng ký để chuyển thẻ `CKPA-113` sang `Done`.

---
*(Dữ liệu ma trận chi tiết 20 người lưu trữ tại `uat/g2/ckpa-113/20_named_users_training_attendance_and_signoff_matrix.csv`)*
