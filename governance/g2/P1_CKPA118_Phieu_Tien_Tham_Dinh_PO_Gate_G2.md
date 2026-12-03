# PHIẾU TIỀN THẨM ĐỊNH HỒ SƠ CỔNG GATE G2 CỦA PRODUCT OWNER (`CKPA-118`)
## RÀ SOÁT SỚM TIÊU CHÍ `G2-AC01..G2-AC07` (VÀ `G2-AC08` LIÊN ĐỚI), `DEL 02/03` & HỒ SƠ PHÁP LÝ PRE-G2

> **Dự án:** Trợ lý Tri thức và Chính sách CRM (SongNhat CRM Knowledge and Policy Assistant — SCRM / CKPA)  
> **Chủ đầu tư / Bên mua (Purchaser):** Công ty Cổ phần Thiết bị Công nghiệp Song Nhật  
> **Mã công việc Jira:** `CKPA-118` (`[G2][Mục9] Tiền thẩm định DEL02/03 & Hồ sơ Pháp lý`) | **Parent Epic:** `CKPA-85`  
> **Quan hệ phụ thuộc:** `blocks CKPA-119` (`[G2][Mục12] Ký G2 (25%) & Mở 20 ngày Pilot G3`)  
> **Cổng nghiệm thu:** Gate G2 — Supervised Use Workspace & Assurance (`G2-AC01..G2-AC07`)  
> **Truy vết RFP:** Mục 9 (G2), Mục 14, Annex C, Annex D, Annex F  
> **Assignee (Người thực hiện):** `[P1]` Vắn Mỹ Vân *(Purchaser Sponsor / Product Owner — Bên mua)*  
> **Reporter (Người giao/giám sát):** `[S1]` Hoàng Tiến *(Named Lead / Scrum Master — `Assignee != Reporter`)*  
> **Collaborators:** `[P5]` Nguyễn Anh Khoa, `[S4]` Phạm Quý Hải  
> **Nhánh Git:** `gov/CKPA-118-g2-po-precheck`  
> **Ngày lập phiếu tiền thẩm định:** `03/12/2026` (Giờ Việt Nam — `UTC+7`)  
> **Trạng thái Tiền thẩm định (No-Mock):** **`PRE_CHECK_COMPLETED / PENDING_V0.3.2_RC_AND_CKPA106`** *(Giữ đúng nguyên tắc No-Mock: ghi nhận trung thực các hạng mục đã đạt trên `develop` và đánh dấu `PENDING` đối với các hạng mục đang chờ bản vá `v0.3.2-g2-rc` & kiểm định độc lập `CKPA-106`)*

---

## 1. MỤC TIÊU VÀ NGUYÊN TẮC TIỀN THẨM ĐỊNH (`CKPA-118`)

Product Owner `[P1]` Vắn Mỹ Vân thực hiện rà soát sớm toàn bộ bằng chứng kỹ thuật, benchmark, UAT và hồ sơ pháp lý hiện có trên nhánh `develop` (tính đến `03/12/2026`, `develop @ d506385`), thiết lập danh sách điểm kiểm tra chuẩn cho phiên Hội đồng G2 chính thức (`CKPA-119`):
- **Phạm vi Base Scope:** Duy trì `O1 = OFF` (`OPTION_O1_ENABLED = False`), tối đa `20` người dùng định danh, `5` phiên đồng thời, `0%` PII thật.
- **Kỷ luật No-Mock:** Tuyệt đối không ghi nhận `PASS` trước đối với các hạng mục chưa có bằng chứng chạy thực tế trên tag bản vá `v0.3.2-g2-rc` và kết quả kiểm định độc lập `CKPA-106`.

---

## 2. BẢNG TIỀN THẨM ĐỊNH CHI TIẾT CÁC TIÊU CHÍ `G2-AC01..G2-AC07` (VÀ `G2-AC08` LIÊN ĐỚI)

| Mã Tiêu chí | Hạng mục Kiểm soát Cổng G2 | Bằng chứng Thực tế Đã có trên `develop` (`03/12/2026`) | Điểm Còn Chờ (`PENDING`) trước Hội đồng `CKPA-119` | Trạng thái Tiền thẩm định |
| :---: | :--- | :--- | :--- | :---: |
| **`G2-AC01`** | **Workspace Tiếng Việt có Trích dẫn & Luồng `WP 04/05`** | • `CKPA-91`, `CKPA-92` (Done bên Supplier).<br>• `CKPA-93` (PR #66 merged): Sẵn sàng khung kiểm thử UX 40 ca Validation (`uat/g2/ckpa-93/`).<br>• `CKPA-95` (PR #76 merged): Policy Owner `[P2]` hoàn tất kiểm thử API `PRE-RC PASS` (`policy/g2/CKPA-95_Bien_Ban_Nghiem_Thu_Policy_Owner_WP05.md`). | • Chờ bản vá **`v0.3.2-g2-rc`** và kiểm thử live UI Frontend `WP 04/05` (`CKPA-93` live execution & `[P2]` ký `ACCEPTED FOR G2` trên bản RC). | **CHƯA CHỐT CUỐI<br>(`PENDING_V0.3.2_RC`)** |
| **`G2-AC02`** | **Change Impact, Cache Purge `<= 5 phút` & 5 Nhãn `KNW 07`** | • `CKPA-96` (PR #74 merged): Diễn tập HTTP live đạt `8/8` nhóm `PASS_VERIFIED` (`data/g2/ckpa-96/ckpa96_drill_live.log`), ghi nhận trung thực 2 phát hiện Pre-RC (`ingestion/service.py:1126`, `answer/router.py:21`).<br>• PR #78 (`02/12/2026`): Chứng minh chạy thực tế Docker Compose cache purge đạt **`0.2842s`** (`<= 300s`), emergency disable **`0.06s`** (`< 5s`) — `PASS (LIVE)`. | • Chờ xác nhận đã vá 2 lỗi Pre-RC của `CKPA-96` trên tag **`v0.3.2-g2-rc`** và tái kiểm chứng trên bản RC. | **ĐẠT PHẦN LỚN<br>(`PENDING_V0.3.2_RC_REVERIFY`)** |
| **`G2-AC03`** | **Hiệu năng `OPS 02` (`p95 <= 25s` @ 5 Concurrent Users) & `OPS 08` Cap `1k/2k`** | • `CKPA-98` (PR #47 bên Supplier) đã hoàn thiện cấu hình `OPS 05/06/08`. | • Chờ chạy benchmark live `OPS 02` (`CKPA-99`) và báo cáo kiểm tra Cap `1k/2k` + Probe `99.5%` (`CKPA-114`) trên **`v0.3.2-g2-rc`**. | **CHỜ ĐO THỰC TẾ<br>(`PENDING_CKPA99_AND_V0.3.2_RC`)** |
| **`G2-AC04`** | **0 Lỗi Tiết lộ Trái phép, RBAC & Kiểm toán Kho Sealed (`SEC 01..08`)** | • **`CKPA-104` ĐÃ HOÀN TẤT (`Done`)** sau PR #68, PR #75 và **PR #78 (`3828ea6`)** (`security/g2/CKPA-104_Ho_So_Ky_Duyet_Pre_G2_SEC03_07_08.md`): Chốt toàn bộ ma trận `SEC 03/07/08`, `Annex C`, Data Owner, bằng chứng Docker Compose live (`02/12/2026`) và đối chiếu PR #77 (`CKPA-100` `sealed-eval-repo` + 4 denial-test `S2/S3` ở mức `PARTIAL_PASS` trung thực). | • Chờ kết quả chạy thực tế `100 Sealed + 80 Challenges` (`CKPA-106`) xác nhận `0` lỗi tiết lộ trái phép trên môi trường G2. | **ĐẠT PHẦN PRE-G2 (`CKPA-104` Done)<br>(`PENDING_CKPA106_0_LEAK`)** |
| **`G2-AC05`** | **Đánh giá Độc lập `100 Sealed + 80 Challenges` (`Applicability >= 95%`, `Grounding >= 95%`, `Completeness >= 90%`, `Recall@5 >= 90%`)** | • Đã khóa bộ `100 Sealed V2` + `80 Challenges` tại `sealed-eval-repo @ 33180db` (`CKPA-67/68` Done). | • Chờ **`CKPA-106`** (`[S4]` chạy độc lập trên **`v0.3.2-g2-rc`**), đồng chấm điểm của 2 Policy Reviewers (`CKPA-107` `[P2]`, `CKPA-108` `[P3]`), ký bảng mẫu số (`CKPA-111`) & Báo cáo `DEL 03` (`CKPA-115`). | **CHỜ KIỂM ĐỊNH ĐỘC LẬP<br>(`PENDING_CKPA106_TO_115`)** |
| **`G2-AC06`** | **Usefulness `>= 80%`, `Unanswerable <= 5%` & `Critical Failure = 0%`** | • **`CKPA-109` ĐÃ HOÀN TẤT (`Done`)**: `[P3]` & `[P1]` đã ký `APPROVED` (`03/12/2026`) cho 5 Purchaser Rep Users (`0% S1–S5`), 20 Named Users, thang chấm Usefulness (giữ ca `Hold` trong mẫu số) & Effort 6 thành phần.<br>• **`CKPA-110`** (PR #67 merged): Đã sẵn sàng khung giao thức chấm điểm (`READY_FOR_EXECUTION`). | • Chờ đầu ra hệ thống từ **`CKPA-106`** trên **`v0.3.2-g2-rc`** để 5 Purchaser Rep Users chấm điểm Usefulness thực tế (`CKPA-110`). | **ĐẠT KHUNG & NHÂN SỰ<br>(`PENDING_CKPA106_OUTPUT`)** |
| **`G2-AC07`** | **Pháp lý Pre-G2: `SEC 03`, `Annex F`, `SEC 07/08` & `Annex C`** | • **`CKPA-103` ĐÃ HOÀN TẤT (`Done`)** (PR #64 merged): Lập luận phân loại AI có ngày (`2026-11-27`, nhóm Rủi ro thấp/trung bình, `AF-01` miễn tiền kiểm).<br>• **`CKPA-104` ĐÃ HOÀN TẤT (`Done`)** (PR #78 merged).<br>• **`CKPA-116`** (PR #73 merged): `[P1]` & `[P4]` đã xác nhận đồng ký trên Jira (`03/12/2026`). | • Chờ `[S1]` & `[S5]` comment đồng ký trên `CKPA-116` và `[P5]` mở PR cập nhật Mục 4 (dòng 84–86) từ `PENDING` → `SIGNED` chốt `CKPA-116` sang `Done`. | **ĐẠT CỐT LÕI (`CKPA-103/104` Done)<br>(`PENDING_CKPA116_FINAL_PR`)** |
| **`G2-AC08`** *(Liên đới)* | **5 Rep Users (`0% S1–S5`), 20 Named Users & Đào tạo / Fallback Ready** | • **`CKPA-109`** (`Done`, PR #60 merged).<br>• **`CKPA-113`** (PR #80 merged): Hoàn tất 6 học phần hướng dẫn tiếng Việt & ma trận điểm danh (`uat/g2/ckpa-113/`). | • Chờ tổ chức buổi đào tạo thực hành live & ký xác nhận điểm danh 20 Named Users (`CKPA-113`), cùng diễn tập Fallback thực tế (`CKPA-110`). | **ĐẠT HỒ SƠ CHUẨN BỊ<br>(`PENDING_LIVE_TRAINING`)** |

---

## 3. DANH SÁCH ĐIỂM KIỂM TRA (CHECKLIST) CHO PHIÊN HỘI ĐỒNG G2 CHÍNH THỨC (`CKPA-119`)

Product Owner `[P1]` chỉ tiến hành ký Biên bản Nghiệm thu Cổng G2, mở 20 ngày sử dụng có giám sát (Pilot G3) và phê duyệt Lệnh giải ngân Mốc 3 (25%) tại `CKPA-119` khi **toàn bộ 6 điểm kiểm tra sau được hoàn tất bằng chứng thực tế**:

1. **[ ] Chốt Gói Pháp lý `CKPA-116` (`G2-AC07`):** `[S1]` & `[S5]` hoàn tất đồng ký trên Jira và PR cập nhật `CKPA-116` (`SIGNED`) được merge vào `develop` (`Done`).
2. **[ ] Đóng băng Bản vá `DEL 02` (`v0.3.2-g2-rc`):** Xác nhận đã khắc phục triệt để các phát hiện Pre-RC (gồm 2 lỗi `CKPA-96`) và hoàn tất kiểm thử `WP 04/05` (`CKPA-93`, `CKPA-95`).
3. **[ ] Hoàn tất Benchmark Hiệu năng & Mở Pilot (`G2-AC03`):** Có log benchmark `OPS 02` (`p95 <= 25s` @ 5 concurrent users, `CKPA-99`) và xác nhận `Cap 1k/2k` + `Probe 99.5%` (`CKPA-114`).
4. **[ ] Hoàn tất Đánh giá Độc lập 180 Ca (`G2-AC04`, `G2-AC05`):** `[S4]` chạy độc lập `100 Sealed + 80 Challenges` (`CKPA-106`), `[P2]` & `[P3]` chấm độc lập (`CKPA-107`, `CKPA-108`), ký bảng mẫu số (`CKPA-111`) và nộp `DEL 03` (`CKPA-115`) đạt các ngưỡng đề xuất RFP với **`0` lỗi Critical Control**.
5. **[ ] Hoàn tất UAT 5 Rep Users & Đào tạo (`G2-AC06`, `G2-AC08`):** 5 Purchaser Rep Users chấm `Usefulness >= 80%`, `Unanswerable <= 5%`, `Critical Failure = 0%`, diễn tập Fallback (`CKPA-110`) và ký hoàn tất đào tạo 20 Named Users (`CKPA-113`).
6. **[ ] Bảo vệ Thương mại (`DEL 05` / `CKPA-39`):** Duy trì đối soát bảng giá thương mại thực tế 14 dòng VND + thuế VAT cho các lệnh giải ngân theo hợp đồng.

---

## 4. XÁC NHẬN CỦA PRODUCT OWNER (`[P1]`)

| Vai trò RFP | Họ và tên | Nội dung xác nhận | Trạng thái (`03/12/2026`) |
| :--- | :--- | :--- | :---: |
| **`[P1]` Purchaser Sponsor / PO** | **Vắn Mỹ Vân** | Hoàn tất Tiền thẩm định Cổng G2 (`CKPA-118`) theo đúng nguyên tắc No-Mock | **COMPLETED (`03/12/2026`)** |
| **`[S1]` Named Lead / Reporter** | **Hoàng Tiến** | Tiếp nhận Checklist điểm kiểm tra để điều phối chốt trước `CKPA-119` | `PENDING_REVIEW` |
| **`[P3]` Knowledge & Data Steward** | **Trần Chí Kha** | Rà soát tuân thủ No-Mock & merge PR `gov/CKPA-118-g2-po-precheck` | `PENDING_REVIEW` |
