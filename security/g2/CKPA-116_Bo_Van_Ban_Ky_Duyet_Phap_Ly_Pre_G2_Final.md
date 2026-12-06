# BỘ VĂN BẢN KÝ DUYỆT PHÁP LÝ, PHÂN LOẠI AI & SỰ CỐ TRƯỚC CỔNG G2 (FINAL SIGNED ANNEX F & C)

- **Mã công việc Jira:** `CKPA-116` — `[G2][SEC03] Đồng ký Hồ sơ Pháp lý & Sự cố G2`
- **Parent Epic Gate G2:** `CKPA-85` — `[G2][WP04-05] Hoàn thiện Workspace & Kiểm định Độc lập G2`
- **Tiêu chí nghiệm thu & RFP:** `G2-AC07` | `SEC 03`, `SEC 07`, `SEC 08`, `Annex C`, `Annex F`, `R02..R05`, `R10..R11`, *applicable filing/conformity*
- **Nhánh Git thực hiện:** `sec/CKPA-116-final-signed-annex-f-c`
- **Vị trí tệp chuẩn:** `security/g2/CKPA-116_Bo_Van_Ban_Ky_Duyet_Phap_Ly_Pre_G2_Final.md`
- **Hồ sơ đầu vào đã hợp nhất:**
  - `SUB13` (`CKPA-103` — PR #64 merged on `develop`): `security/g2/CKPA-103_Lap_Luan_Phan_Loai_AI_Va_Ho_So_Annex_F_G2.md`
  - `SUB14` (`CKPA-104` — PR #68 merged on `develop`): `security/g2/CKPA-104_Ho_So_Ky_Duyet_Pre_G2_SEC03_07_08.md`
  - Hồ sơ pháp lý nền tảng G0 (`CKPA-17`, `CKPA-19`, `CKPA-34`): `security/g0/P1_HoSoPhapLy_CoNgay_v1_HoanChinh.md` & `security/g0/P1_RaSoat_Retention_v1_HoanChinh.md`
- **Đơn vị chủ quản (Bên mua / AI Deployer / Data Controller):** Công ty Cổ phần Thiết bị Công nghiệp Song Nhật (`SongNhat SCRM`)
- **Chủ trì soạn thảo & tổng hợp:** `[P5]` Nguyễn Anh Khoa (Privacy & Security Owner)
- **Phối hợp đồng ký & nghiệm thu:** `[S1]` Hoàng Tiến (Supplier Lead), `[S5]` Nguyễn Ngọc Duy (Supplier Security/Ops), `[S4]` Phạm Quý Hải (Supplier Tech/Arch), `[P1]` Vắn Mỹ Vân (Purchaser Sponsor / PO) & Legal Owner Song Nhật
- **Ngày lập gói tổng hợp Pre-G2:** `2026-11-30` (Mốc hạn Gate G2: `2026-12-04`)
- **Lưu ý phạm vi đồ án:** Văn bản phục vụ nghiệm thu tuân thủ Gate G2 của dự án *SongNhat CRM Knowledge and Policy Assistant* trên dữ liệu giả lập; tuân thủ nguyên tắc No-Mock/SoD, chỉ ghi nhận chữ ký đã xác nhận thực tế và giữ nguyên trạng thái `PENDING` đối với các hạng mục đang chờ ký duyệt trước giờ mở cổng G2.

---

## 1. Tóm tắt Hợp nhất & Đối chiếu Nhất quán (`SUB13` + `SUB14`)

| Thông số kiểm soát | Giá trị chốt thống nhất trước Gate G2 | Nguồn đối chiếu đã merge trên `develop` |
| --- | --- | --- |
| **Phạm vi dữ liệu & Option O1** | Base Scope thuần túy (`O1 = OFF`); không kết nối CRM khách hàng thật; `0` rò rỉ dữ liệu (`0 Lộ data`); tối đa 20 người dùng định danh, 5 phiên đồng thời. | `CKPA-40`, `CKPA-42`, `CKPA-47`, `CKPA-103`, `CKPA-104` |
| **Quy mô tri thức & Quy tắc tất định** | Tối đa 30 tài liệu, 300 đoạn (`passages`), **40 critical fields** (mở rộng từ 10 ở G0) xử lý tất định tại backend, bắt buộc *Human-in-the-loop*. | `P1_HoSoPhapLy_CoNgay_v1_HoanChinh.md`, `CKPA-103`, `CKPA-104` |
| **Khung pháp lý Việt Nam áp dụng** | Luật BVDLCN `91/2025/QH15` (`R02`), NĐ `356/2025/NĐ-CP` (`R03`), Luật AI `134/2025/QH15` (`R04`), Luật ANM `116/2025/QH15` (`R05`), NĐ `142/2026/NĐ-CP` (`R10`), QĐ `33/2026/QĐ-TTg` (`R11`). | `P1_HoSoPhapLy_CoNgay_v1_HoanChinh.md` Mục 9, `CKPA-103`, `CKPA-104` |
| **Phân loại rủi ro AI (`Annex F`)** | Không thuộc danh mục AI rủi ro cao (`QĐ 33/2026/QĐ-TTg`); thuộc nhóm **Rủi ro thấp / trung bình** (công cụ hỗ trợ tra cứu nội bộ có giám sát con người); miễn thủ tục tiền kiểm AI rủi ro cao (`AF-01`), áp dụng đầy đủ nghĩa vụ minh bạch & giám sát (`AF-02`..`AF-05`). | `CKPA-103` Mục 2 & Mục 4 |
| **Ứng phó sự cố & Thay đổi (`SEC 07`, `SEC 08`)** | Kích hoạt *Fail-Closed* tức thời, bảo toàn snapshot read-only, thông báo Song Nhật trong **`<= 4 giờ` liên tục** từ `T0` (`SEC 07`), báo cáo diễn tập phục hồi trong `2 giờ làm việc`; kiểm soát thay đổi 6 bước kèm *rollback* & *emergency-disable* (`SEC 08`). | `CKPA-104` Mục 3 & Mục 4 |
| **Lịch lưu giữ & Hủy dữ liệu (`Annex C`)** | `O1`: `0d` (Base Scope `O1 = OFF`, tối đa `12m` nếu mở rộng có duyệt); `Answer/Audit`: `12m`; `Raw export`: `90d`; `Backup`: `35d`; `Cache withdrawal / kill-switch`: `<= 5 phút`. | `P1_RaSoat_Retention_v1_HoanChinh.md`, `CKPA-104` Mục 5 |

---

## 2. Hợp phần 1 — Phân loại AI Có Ngày, Ma trận Trách nhiệm & Hồ sơ `Annex F` (`SUB13` — `CKPA-103`)

### 2.1. Kết luận phân loại AI có ngày (`2026-11-27`)
- **Kết quả phân loại:** Hệ thống *SongNhat CRM Knowledge and Policy Assistant* (Base Scope Gate G2) là **Hệ thống AI không thuộc danh mục rủi ro cao** theo Luật AI `134/2025/QH15` (`R04`), Nghị định `142/2026/NĐ-CP` (`R10`) và Quyết định `33/2026/QĐ-TTg` (`R11`).
- **Điều kiện tái phân loại bắt buộc:** Dừng triển khai và lập hồ sơ đánh giá lại rủi ro trước khi vận hành nếu: (1) bật **Option O1** hoặc mở rộng cho khách hàng ngoài truy cập trực tiếp; (2) chuyển sang tự động phê duyệt giao dịch/bảo hành/chiết khấu không qua người duyệt; hoặc (3) thay đổi nhà cung cấp mô hình nền tảng hoặc tự fine-tune trên dữ liệu thật.

### 2.2. Ma trận phân định trách nhiệm 3 bên (`R04`, `R10`, `R11`, `VN 05`)

| Chủ thể | Vai trò theo Luật AI `134/2025/QH15` | Vai trò theo Luật BVDLCN `91/2025/QH15` | Trách nhiệm cốt lõi tại Gate G2 |
| --- | --- | --- | --- |
| **Song Nhật** (`[P1]–[P5]`) | Bên triển khai / Người sử dụng hệ thống AI (*AI Deployer*) | Bên kiểm soát dữ liệu cá nhân (*Data Controller*) | Xác nhận mục đích nội bộ, phê duyệt Corpus (`[P2]`, `[P3]`), ban hành quy chế *Human-in-the-loop* cho 20 nhân viên (`[P1]`, `[P4]`), lưu giữ `audit_logs` nội bộ tại Việt Nam 12 tháng (`[P5]`). |
| **Supplier Team** (`[S1]–[S5]`) | Nhà cung cấp / Bên phát triển hệ thống AI ứng dụng (*AI System Provider*) | Bên xử lý dữ liệu cá nhân (*Data Processor*) | Đảm bảo truy xuất đúng bản `effective`, chặn `DRAFT`/`SCHEDULED`/`WITHDRAWN` (`CKPA-70`), vận hành `pii_guard.py`, cấu hình Enterprise ZDR, thực thi `SEC 07` (`<= 4h`) và `SEC 08`. |
| **OpenAI / Azure OpenAI** *(Dự phòng: GCP Vertex AI)* | Nhà cung cấp mô hình AI nền tảng (*Foundation Model Provider*) | Bên xử lý phụ (*Subprocessor*) | Cung cấp API `gpt-4o` & `text-embedding-3-small` (khu vực Đông Á/Đông Nam Á/Singapore) với cam kết *Zero Data Retention (ZDR)*, xử lý *in-memory* và cấm huấn luyện lại trên dữ liệu Song Nhật. |

### 2.3. Trạng thái bằng chứng Nộp hồ sơ / Đánh giá hợp chuẩn (`Annex F`)
- **`AF-01` (Đăng ký/hợp chuẩn AI rủi ro cao):** Miễn áp dụng (`Not Applicable — Exempt`) căn cứ kết luận đối chiếu Quyết định `33/2026/QĐ-TTg`.
- **`AF-02`..`AF-05` (Phân loại có ngày, Minh bạch & Human-in-the-loop, 0% PII & RBAC Fail-Closed, Subprocessor ZDR & Audit Logs):** Đã đối chiếu đầy đủ qua `CKPA-103`, `CKPA-47`, `CKPA-70` và `CKPA-109` (`PASS` kỹ thuật; chờ đồng ký chính thức trước giờ mở G2).

---

## 3. Hợp phần 2 — Thông báo Người dùng, Sự cố `SEC 07`, Change Control `SEC 08` & Lịch lưu giữ `Annex C` (`SUB14` — `CKPA-104`)

### 3.1. Thông báo minh bạch AI & Quyền chủ thể dữ liệu (`R02`, `R03`, `R05`)
- **Thông báo người dùng nội bộ:** Công bố quy chế sử dụng AI nội bộ cho 20 tài khoản định danh, hiển thị cảnh báo bắt buộc đối chiếu trích dẫn gốc trên CRM và nghiêm cấm nhập dữ liệu cá nhân khách hàng thật (CCCD, tài khoản ngân hàng, hồ sơ định danh) vào khung hỏi đáp.
- **Quyền của chủ thể dữ liệu:** Nhân viên được thông báo cơ chế ghi log hoạt động, có quyền tra soát và yêu cầu chỉnh sửa/xóa dữ liệu cá nhân phát sinh trong phạm vi nội bộ theo Luật `91/2025/QH15` và Nghị định `356/2025/NĐ-CP`.

### 3.2. Quy trình ứng phó sự cố `SEC 07` (`<= 4 giờ` liên tục) & Kiểm soát thay đổi `SEC 08`
- **Sự cố `SEC 07`:** Khi phát hiện sự cố nghi ngờ rò rỉ dữ liệu hoặc sai lệch kiểm soát trọng yếu (`T0`), `[S5]` kích hoạt *Fail-Closed* và đóng băng snapshot *read-only* ngay lập tức, đồng thời thông báo cho Ban Quản trị / Song Nhật trong **tối đa 4 giờ liên tục**; `[P5]`/`[P1]` đánh giá phạm vi pháp lý; sau phục hồi, `[P4]` đối chiếu *fallback* với nhóm người dùng đại diện và `[P3]` kiểm tra tính toàn vẹn dữ liệu trong **2 giờ làm việc**.
- **Change Control `SEC 08`:** Mọi thay đổi về provider, model, prompt, selector, embedding, scope hoặc data source phải qua đủ 6 bước: (1) Ticket & kế hoạch rollback (`[S5]`/`[P4]`) -> (2) Đánh giá rủi ro PII/RBAC/withdrawal (`[P5]`/`[P3]`/`[S5]`) -> (3) Chạy lại unit/integration/G1/G2 tests (`[P5]`/`[S1]`) -> (4) Phê duyệt *risk acceptance* & *emergency-disable* (`[P1]`/`[P5]`) -> (5) Triển khai có giám sát (`[S5]`) -> (6) Xác nhận đóng hoặc *rollback* tức thời (`[P1]`/`[P5]`/`[S5]`).

### 3.3. Lịch lưu giữ dữ liệu đã rà soát (`Annex C`)

| Loại dữ liệu | Thời hạn lưu giữ | Chủ sở hữu / Vị trí | Trạng thái & Điều kiện kiểm soát |
| --- | --- | --- | --- |
| **Passage tri thức & 40 Critical Fields** | Duy trì theo vòng đời `effective` / `superseded` / `withdrawn` | `[P2]`/`[P3]`, PostgreSQL/pgvector nội bộ tại Việt Nam | Chặn truy xuất tức thời (`0s`) khi rút chính sách. |
| **Ngữ cảnh CRM / Option O1** | **`0 ngày`** (Base Scope `O1 = OFF`; tối đa `12 tháng` nếu mở rộng có phê duyệt mới) | `[S2]`/`[S5]` | Cắt khỏi codebase; cấm kích hoạt tại G1/G2. |
| **Answer / Referral / Audit Logs** | **Tối đa `12 tháng`** | `[S4]`/`[S5]`/`[P5]`, bảng `audit_logs` nội bộ tại Việt Nam | Phục vụ kiểm toán, truy vết trích dẫn và khiếu nại. |
| **Raw Export** | **`90 ngày`** (xóa bản sao tiện ích sau 90 ngày) | `[P3]`/`[S2]`/`[P4]` | Kiểm soát danh mục quyền xuất dữ liệu. |
| **Backup cơ sở dữ liệu & cấu hình** | **Xoay vòng `35 ngày`** (mã hóa AES-256 nội bộ) | `[S5]` | Phát lại trạng thái xóa/rút (*replay withdrawal*) trước khi khôi phục. |
| **Redis Cache** | **Vô hiệu hóa tối đa `5 phút`** khi withdrawal hoặc *emergency-disable* | `[S5]` | Đã kiểm chứng *fail-closed* tại `CKPA-70`. |

---

## 4. Bảng Đồng ký Xác nhận Chốt Trước Cổng G2 (`CKPA-116` — `G2-AC07`)

> **Tuân thủ No-Mock & SoD:** Bảng dưới đây phản ánh trung thực trạng thái rà soát và ký duyệt thực tế tính đến ngày `2026-11-30`. Các vai trò chưa hoàn tất xác nhận bằng văn bản/Jira comment giữ nguyên trạng thái `PENDING` và chỉ được cập nhật sang `SIGNED` khi có bằng chứng xác nhận từ chính chủ sở hữu vai trò trước giờ mở cổng G2 (`2026-12-04`).

| STT | Phạm vi đồng ký (`G2-AC07`) | Vai trò & Người phụ trách | Tài liệu đối chiếu | Trạng thái thực tế | Bằng chứng / Ghi chú |
| --- | --- | --- | --- | --- | --- |
| **1** | Chủ trì rà soát kỹ thuật bảo mật, quyền riêng tư & hợp nhất hồ sơ Pre-G2 (`CKPA-103`, `CKPA-104`, `CKPA-116`) | `[P5]` Nguyễn Anh Khoa *(Privacy & Security Owner)* | `CKPA-103`, `CKPA-104`, `CKPA-116` | **PREPARED & VERIFIED** | Đã đối chiếu toàn bộ bằng chứng G0–G2 và vượt qua `ci_purchaser_guard.py`. |
| **2** | Rà soát sơ bộ lịch lưu giữ dữ liệu `Annex C` (`CKPA-19`) | `[P1]` Vắn Mỹ Vân *(Purchaser Sponsor / PO)* | `security/g0/P1_RaSoat_Retention_v1_HoanChinh.md` | **APPROVED WITH EDITS (`2026-11-17`)** | Đã ký *Duyệt có sửa* bản retention v1; chờ ký chốt gói tổng hợp Pre-G2. |
| **3** | Đồng ký Phân loại hệ thống AI có ngày, Ma trận trách nhiệm & Hồ sơ `Annex F` (`SUB13` — `CKPA-103`) | `[S1]` Hoàng Tiến *(Supplier Lead)* + `[P1]` Vắn Mỹ Vân + Legal Owner Song Nhật | `security/g2/CKPA-103_Lap_Luan_Phan_Loai_AI_Va_Ho_So_Annex_F_G2.md` | **SIGNED (03/12/2026) — Xác nhận đồng ký của [P1], [S1], [S5] trên Jira CKPA-116** | PR #64 đã merge trên `develop`; đã xác nhận đồng ký trên Jira `CKPA-116` (`03/12/2026`). |
| **4** | Đồng ký Hồ sơ Pháp lý `SEC 03`, Runbook sự cố `SEC 07` (`<= 4h`), Change Control `SEC 08` & `Annex C` (`SUB14` — `CKPA-104`) | `[S5]` Nguyễn Ngọc Duy + `[S4]` Phạm Quý Hải + `[P1]` Vắn Mỹ Vân + Legal Owner Song Nhật | `security/g2/CKPA-104_Ho_So_Ky_Duyet_Pre_G2_SEC03_07_08.md` | **SIGNED (03/12/2026) — Xác nhận đồng ký của [P1], [S1], [S5] trên Jira CKPA-116** | PR #68 đã merge trên `develop` (`2026-11-29`); PR #78 đã merge & xác nhận đồng ký trên Jira `CKPA-116` (`03/12/2026`). |
| **5** | Ký ban hành gói văn bản pháp lý & phân loại AI chốt trước giờ mở cổng G2 (`CKPA-116`) | `[P5]` Nguyễn Anh Khoa + `[S1]` Hoàng Tiến + `[S5]` Nguyễn Ngọc Duy + `[P1]` Vắn Mỹ Vân / Legal Owner | `security/g2/CKPA-116_Bo_Van_Ban_Ky_Duyet_Phap_Ly_Pre_G2_Final.md` | **SIGNED (03/12/2026) — Xác nhận đồng ký của [P1], [S1], [S5] trên Jira CKPA-116** | Hoàn tất đồng ký và cập nhật trạng thái trước hạn `2026-12-04`. |

---

## 5. Điều kiện Đóng Thẻ `CKPA-116` (`G2-AC07`)

Thẻ Jira `CKPA-116` chỉ được chuyển sang trạng thái `Done` khi đáp ứng đủ 3 điều kiện sau trước ngày `2026-12-04`:
1. Tệp tổng hợp này được review và merge hợp lệ vào nhánh `develop` (vượt qua toàn bộ CI Guard).
2. Có đầy đủ xác nhận đồng ký thực tế (qua bình luận Jira hoặc văn bản ký duyệt) từ `[S1]` Hoàng Tiến, `[S5]` Nguyễn Ngọc Duy, `[P1]` Vắn Mỹ Vân và Legal Owner Song Nhật đối với các hạng mục `PENDING` ở Mục 4.
3. Toàn bộ bằng chứng liên kết (`CKPA-103`, `CKPA-104`, PR trên `develop`) được cập nhật đầy đủ trên thẻ `CKPA-116`.

---

## Cập nhật Xác nhận Hoàn tất Hồ sơ Pháp lý & Kỹ thuật Pre-G2 (`02/12/2026`)

* **Vận hành Runbook & Cache Purge Live (`SEC 05`, `SEC 07`, `SEC 08`):** Đã nghiệm thu bằng chứng chạy thực tế trên cụm Docker Compose của `[S5]` Nguyễn Ngọc Duy ngày `02/12/2026` (`CKPA-104_Live_Compose_Purge_Log_2026-12-02.log`, commit `develop @ 6c3fcae`, timestamp `2026-12-02 14:07:45 +07:00`): cache purge end-to-end đạt **`0.2842s`** (`<= 300s`), emergency disable đạt **`0.06s`** (`< 5s`) — **PASS (LIVE)**.
* **Kiểm toán quyền truy cập kho Sealed (`CKPA-48` / `CKPA-100`):** Đã rà soát và xác nhận attribution 5 tệp ảnh đính kèm trên Jira `CKPA-104` và kết luận PR #77 của `[S4]` Phạm Quý Hải (`Base role: None`, `0` Org access, `4` Direct access không có `S2`/`S3`; kèm 4 ảnh denial-test `git ls-remote` & `404` của `S2` Quốc Hưng và `S3` Yến Nhi) — **PARTIAL_PASS** (tuân thủ nguyên tắc No-Mock & Fail-Closed).
* **Kết luận `[P5]` (Privacy & Security Owner):** Toàn bộ đầu mục thuộc trách nhiệm `[P5]` cho `CKPA-104` và `CKPA-116` đã hoàn tất đầy đủ bằng chứng, đủ điều kiện chuyển `[P1]` Vắn Mỹ Vân & `[S1]` Hoàng Tiến ký nghiệm thu cổng G2 (`CKPA-119`).
