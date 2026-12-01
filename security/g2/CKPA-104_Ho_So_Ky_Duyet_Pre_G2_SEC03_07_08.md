# HỒ SƠ KÝ DUYỆT PRE-G2 - CKPA-104

- **Jira:** `CKPA-104` - `[G2][SEC03] Ký duyệt Pháp lý, SEC07/08 & 0 Lộ data`
- **Parent Jira:** `CKPA-85` - `[G2][WP04-05] Hoàn thiện Workspace & Kiểm định Độc lập G2`
- **Cổng & Tiêu chí:** Pre-G2 (`G2-AC04`, `G2-AC07` | RFP: `SEC 01..08`, `Annex C`, `Annex F`, `R02..R05`)
- **Branch:** `sec/CKPA-104-sign-pre-g2-legal-sec03-08`
- **Ngày lập:** `28/11/2026` (Cập nhật xác nhận `[P1]`/`[P4]`/`[S4]`/`[S5]`: `30/11/2026`)
- **Lịch Jira:** `30/12/2026 -> 31/12/2026` (Hạn chót Pre-G2: `03/12/2026`)
- **Estimate:** `12h`
- **Chủ trì:** `[P5]` Nguyễn Anh Khoa
- **Phối hợp:** `[S5]` Nguyễn Ngọc Duy, `[S4]` Phạm Quý Hải
- **Nghiệm thu:** `[P1]` Vắn Mỹ Vân
- **Reviewer:** `[P3]` Trần Chí Kha
- **Hỗ trợ pháp lý/vận hành:** `[P4]` Ngô Thị Trà My
- **Bằng chứng G1/G2:** `CKPA-47`, `CKPA-48`, `CKPA-70`, `CKPA-79`, `CKPA-98`, `CKPA-103`, `CKPA-116`

## 1. Mục tiêu và ranh giới

Hồ sơ này tổng hợp bằng chứng và xác nhận ký duyệt pháp lý, bảo mật dữ liệu và vận hành trước Gate G2. Các mục kỹ thuật chưa có bằng chứng thực thi thực tế được giữ ở trạng thái `PENDING` theo nguyên tắc **No-Mock & Fail-Closed**.

Phạm vi bắt buộc:

- **SEC 03 & Khung pháp lý (R02–R05):** Tuân thủ Luật BVDLCN `91/2025/QH15` & NĐ `356/2025/NĐ-CP` (R02–R03), Luật An ninh mạng `116/2025/QH15` (R05), Thông báo minh bạch AI, quyền chủ thể và đánh giá chuyển dữ liệu ra nước ngoài.
- **Annex F (`G2-AC07`):** Phân loại hệ thống AI theo Luật AI `134/2025/QH15`, NĐ `162/2026/NĐ-CP` và QĐ `33/2026/QĐ-TTg`.
- **SEC 07:** Thông báo sự cố dữ liệu/sai lệch kiểm soát trọng yếu trong tối đa 4 giờ liên tục từ `T0` và SLA đối soát hậu kiểm trong tối đa 2 giờ làm việc.
- **SEC 08:** Quy trình 6 bước kiểm soát thay đổi provider/model/prompt/selector/scope, đánh giá rủi ro, test, rollback và emergency-disable.
- **0 Lộ data:** Lịch lưu giữ, data owner, retention, backup, hold, deletion và withdrawal.
- **Base Scope:** `O1 = OFF`; không nạp dữ liệu CRM sản xuất vào giai đoạn G1/G2 và không chuyển hồ sơ khách hàng ra ngoài.

## 2. Ma trận bằng chứng Pre-G2

| Mã | Nội dung cần ký duyệt | Tài liệu/bằng chứng | Trạng thái (`30/11/2026`) |
|---|---|---|---|
| SEC 03 | Vai trò Controller/Processor/Subprocessor và xử lý dữ liệu | `security/g0/P1_HoSoPhapLy_CoNgay_v1_HoanChinh.md`; `security/g0/legal-privacy-review.md`; Xác nhận `[P1]` trên `CKPA-104` | **SIGNED BY P1 (30/11/2026)** — Song Nhật: Data Controller/AI Deployer; Dự án (`[S1]`–`[S5]`): Data Processor/AI System Provider; OpenAI/Azure OpenAI: Subprocessor |
| SEC 03 | Cơ sở pháp lý, thông báo và quyền chủ thể | `security/g0/P1_HoSoPhapLy_CoNgay_v1_HoanChinh.md`; Xác nhận `[P1]` & `[P4]` trên `CKPA-104` | **SIGNED BY P1 (30/11/2026)** — Áp dụng minh bạch & Human-in-the-loop (tối đa 20 người dùng định danh nội bộ) |
| SEC 03 | Đánh giá chuyển dữ liệu ra nước ngoài | `security/g0/legal-privacy-review.md` mục 2.1; Xác nhận `[P1]` trên `CKPA-104` | **SIGNED BY P1 (30/11/2026)** — Base Scope `O1 = OFF`, `0%` PII thật; API Đông Á/Đông Nam Á/Singapore cấu hình bắt buộc **Enterprise ZDR** (in-memory, cấm huấn luyện lại); `audit_logs` lưu tại Việt Nam |
| Annex F | Lập luận phân loại AI có ngày & hồ sơ filing/conformity (`G2-AC07`) | `security/g2/CKPA-103_Lap_Luan_Phan_Loai_AI_Va_Ho_So_Annex_F_G2.md` (PR #64); `CKPA-116` (PR #73); Xác nhận `[P1]` & `[P4]` | **P1 & P4 CONFIRMED (30/11/2026)** — Nhóm *Rủi ro thấp / trung bình* (`AF-01`, miễn tiền kiểm) + 3 điều kiện kích hoạt phân loại bắt buộc; chờ PR #73 (`CKPA-116`) merge |
| SEC 06/07 | 4-hour incident notification, evidence freeze, fail-closed & SLA hậu kiểm 2h | `security/g0/legal-privacy-review.md` mục 1.6; Runbook mục 3; Xác nhận `[P1]`, `[P4]`, `[S5]` trên `CKPA-104` | **APPROVED BY P1, P4 & S5 (30/11/2026)** — Chốt đầu mối `[P1]` & `[P5]` (đồng thông báo `[S1]` & Legal Owner), mẫu thông báo 6 mục & SLA hậu kiểm 2h |
| SEC 05/07 | Withdrawal fail-closed & Cache purge `<= 300s` | `security/g1/CKPA-70_Bao_Cao_Kiem_Toan_Lo_Lot_RBAC_Cache_FailClosed_G1.md` (PR #65); PR #47 (`CKPA-98`, merged `30/11/2026`) | **PR #47 MERGED; CI PASS. PENDING live end-to-end Docker Compose purge log (`[S5]`) to verify the `<= 300s` runtime SLA.** |
| SEC 08 | Change control, test and rollback (6 bước) | Runbook change-control trong mục 4; Xác nhận `[P1]`, `[P4]`, `[S5]` trên `CKPA-104` | **APPROVED BY P1, P4 & S5 (30/11/2026)** — Bắt buộc qua 5 cổng CI & SoD (`[S4]` không review PR code/ops) |
| DAT/QL | Retention đề xuất 12 tháng / 90 ngày / 35 ngày & Data Owner | `security/g0/P1_RaSoat_Retention_v1_HoanChinh.md`; Xác nhận `[P1]` & `[P4]` trên `CKPA-104` | **APPROVED BY P1 & P4 (30/11/2026)** — Đã chốt mục đích lưu 12 tháng (`Answer/referral/audit`) & đầy đủ Data Owner từng hạng mục |
| PII | Không PII trong kho chung/corpus/CI | `security/g1/CKPA-47_Chung_Nhan_Du_Lieu_Kiem_Thu_0_PII_G1.md` | **G1 EVIDENCE PASS** |
| O1 | `O1 = OFF`; không kết nối CRM thật | `security/g1/CKPA-47_Chung_Nhan_Du_Lieu_Kiem_Thu_0_PII_G1.md`; `policy/g0/CKPA-9_Bien_Ban_Xac_Nhan_Pham_Vi_G0_Va_3_Nhom_Chinh_Sach.md` | **G1 BASE-SCOPE PASS** |
| ACL | Kho Sealed và ranh giới collaborator | `security/g1/CKPA-79_Bien_Ban_Kiem_Toan_ACL_Sealed_Va_Chot_Bao_Mat_G1.md`; `CKPA-48`; `CKPA-100` (PR #1 `sealed-eval-repo`) | **PARTIAL_PASS (`[S4]` 01/12/2026)** — Manage access snapshot and four supplementary S2/S3 denial screenshots attached to Jira on 01/12/2026. Snapshot confirms Base role `None`, Organization access `0 users / 0 teams`, and S2/S3 absent from the 4 direct-access entries. Screenshots show `git ls-remote` returning `Repository not found`/no refs and GitHub 404. S4 attributes the evidence to S2/S3 and confirms the S3 image is Yến Nhi's; terminal screenshots do not independently show authenticated GitHub identity, and one 404 image does not show the repository URL. P5/S1 review remains pending. No fork test was performed on the sealed repository. |

## 3. Quy trình sự cố SEC 07

1. **T0:** Ghi nhận thời điểm phát hiện nghi ngờ sự cố dữ liệu sản xuất hoặc sai lệch chính sách trọng yếu (múi giờ `UTC+7`).
2. **Cô lập (`< 5s`):** `[S5]` kích hoạt Fail-Closed (`Emergency Disable` hoặc `Withdraw policy`), khoanh vùng dịch vụ, ngăn truy cập mở rộng và ngừng thay đổi có rủi ro.
3. **Bảo toàn bằng chứng:** `[S5]` bảo toàn snapshot read-only: `audit_logs`, `policy_lifecycle_events`, log truy cập có cấu trúc SEC 08 (đã khử PII/secret kèm commit SHA + timestamp `Asia/Ho_Chi_Minh`), container, network, config và cache.
4. **Thông báo sự cố (`<= 4 giờ` liên tục từ T0):** `[S5]` thông báo tới đầu mối tiếp nhận chính phía Bên Mua là **`[P1]` Vắn Mỹ Vân & `[P5]` Nguyễn Anh Khoa** (đồng thông báo **`[S1]` Hoàng Tiến** và **Legal Owner SongNhat**).
   - **Mẫu thông báo sự cố chuẩn (6 nội dung bắt buộc đã được `[P1]` phê duyệt ngày `30/11/2026`):**
     1. Thời điểm `T0` (`UTC+7`);
     2. Mức độ & phạm vi ảnh hưởng;
     3. Trạng thái `Fail-Closed` / `Emergency Disable`;
     4. Commit SHA & danh mục snapshot read-only đã bảo toàn;
     5. Đánh giá sơ bộ rủi ro DLCN / chính sách;
     6. Phương án khắc phục, owner & hạn hậu kiểm.
5. **Đánh giá pháp lý:** `[P5]`/`[P1]` đánh giá phạm vi dữ liệu cá nhân, pháp lý, chính sách và trách nhiệm thông báo cơ quan nhà nước/chủ thể dữ liệu theo Luật BVDLCN `91/2025/QH15` & NĐ `356/2025/NĐ-CP`.
6. **Nhật ký đóng sự cố:** Ghi nhật ký quyết định, recovery, owner, deadline và bằng chứng đóng cửa.
7. **Xác nhận mở lại:** Sau recovery, `[P1]`/`[P5]`/`[S5]` thực hiện hậu kiểm, replay trạng thái `withdrawn`/`tombstone`/`RBAC` và xác nhận không tái diễn trước khi tắt `Emergency Disable`.
8. **Đối soát phục hồi (`SLA <= 2 giờ làm việc`):** Khi phục hồi, **`[P4]` Ngô Thị Trà My** cùng 5 Rep Users chủ trì đối chiếu toàn bộ nhật ký xử lý thủ công (`Manual Fallback Log`) phát sinh ngoài luồng với các ticket thực tế trên CRM; **`[P3]` Trần Chí Kha** kiểm tra tính toàn vẹn dữ liệu và `audit trail`; hoàn tất báo cáo kết thúc phục hồi trong **tối đa 2 giờ làm việc**.

## 4. Quy trình thay đổi SEC 08

Mọi thay đổi provider, model, prompt, selector, embedding, scope hoặc data source phải đi qua PR vào `develop`, bắt buộc qua đủ 5 cổng CI tự động, tuân thủ tách biệt nhiệm vụ SoD (cấm `[S4]` review PR code/ops) và thực hiện đủ 6 bước:

| Bước | Yêu cầu bắt buộc | Chủ trách nhiệm |
|---|---|---|
| 1 | Ticket thay đổi, lý do, phạm vi, thẩm định tác động trải nghiệm người dùng, owner và kế hoạch rollback | `[S5]` / `[P4]` |
| 2 | Đánh giá bảo mật, PII, RBAC, `source_ref`, withdrawal, SLA | `[P5]` / `[P3]` / `[S5]` |
| 3 | Chạy unit/integration/G1/G2 test và nghiệm thu UAT có liên quan | `[P5]` / `[S1]` / `[P4]` |
| 4 | Duyệt risk acceptance và phương án `emergency-disable` | `[P1]` / `[P5]` |
| 5 | Triển khai có kiểm soát, quan sát và ghi log cấu trúc | `[S5]` |
| 6 | Xác nhận đóng ticket hoặc rollback ngay (`git revert` vào `develop`, không `force-push`, replay trạng thái `withdrawn`/`tombstone`/`RBAC`) | `[P1]` / `[P5]` / `[S5]` |

Không kích hoạt thay đổi mới khi chưa có approval; không xóa/ghi đè bằng chứng; mọi thay đổi rollback phải giữ traceability đến tài liệu và chính sách cũ.

## 5. Lịch lưu giữ và Data Owner (Đã chốt ngày `30/11/2026`)

| Dữ liệu | Thời hạn đã phê duyệt | Data Owner / Vị trí | Trạng thái & Điều kiện áp dụng |
|---|---:|---|---|
| Passage tri thức | Duy trì `current` / `superseded` / `withdrawn` khi cần lịch sử | **`[P2]` Trương Đình Hữu Tài & `[P3]` Trần Chí Kha** (kho nội bộ) | **CONFIRMED (30/11/2026)** |
| Critical field | Đồng bộ vòng đời passage và vô hiệu hóa khi hết hiệu lực | **`[P2]` Trương Đình Hữu Tài & `[P3]` Trần Chí Kha** | **CONFIRMED (30/11/2026)** |
| CRM context / O1 | Base Scope: `0 ngày` (`O1 = OFF`); Mở rộng có duyệt: tối đa `12 tháng`, xóa sớm hơn khi hết mục đích cần thiết | **`[S2]` Trần Quốc Hưng & `[S5]` Nguyễn Ngọc Duy** | **CONFIRMED (30/11/2026)** — `O1 = OFF` trong G1/G2; chỉ kích hoạt sau phê duyệt mở rộng |
| Answer / referral / audit | Tối đa `12 tháng` | **`[S4]` Phạm Quý Hải, `[S5]` Nguyễn Ngọc Duy & `[P5]` Nguyễn Anh Khoa** | **APPROVED BY P1 (30/11/2026)** — Phục vụ kiểm toán tuân thủ, đối soát lịch sử tra cứu nội bộ, giải quyết khiếu nại và hậu kiểm sau sự cố/thu hồi (`Withdrawal != Deletion` và `Legal Hold`) |
| Raw export | Xóa sạch hoàn toàn sau tối đa `90 ngày` (hoặc ngay sau khi kết thúc đợt nghiệm thu Cổng tương ứng) | **`[P3]` Trần Chí Kha, `[S2]` Trần Quốc Hưng & `[P4]` Ngô Thị Trà My (Co-Owner)** | **CONFIRMED (30/11/2026)** — Cấm sao chép ra thiết bị cá nhân ngoài tầm kiểm soát; lưu vết trong sổ đối soát & RBAC |
| Backup | Xoay vòng `35 ngày` | **`[S5]` Nguyễn Ngọc Duy** | **CONFIRMED (30/11/2026)** — Xác nhận replay withdrawal/deletion trước G4 |
| Cache | Withdrawal tối đa `5 phút` (`<= 300s`); emergency-disable tối đa `5 phút` | **`[S5]` Nguyễn Ngọc Duy** | **PR #47 MERGED; CI PASS** — Còn chờ log đo live end-to-end trên Docker Compose |

Chặn truy cập tức thời khác với xóa vật lý (`Withdrawal != Deletion`). Tài liệu/answer withdrawal phải ngăn truy cập hiện tại ngay lập tức trong khi giữ bằng chứng kiểm toán và hồ sơ theo thời hạn được phê duyệt.

## 6. Danh sách ký duyệt (`30/11/2026`)

| Hạng mục | Người ký/xác nhận | Trạng thái (`30/11/2026`) |
|---|---|---|
| Phân loại hệ thống AI (`Annex F` / `CKPA-103`) | `[P1]` Vắn Mỹ Vân & `[P4]` Ngô Thị Trà My | **CONFIRMED (30/11/2026)** — Nhóm Rủi ro thấp/trung bình (`AF-01`); chờ PR #73 (`CKPA-116`) merge |
| Xử lý DLCN và chuyển dữ liệu ra nước ngoài (`SEC 03`) | `[P1]` Vắn Mỹ Vân & `[P5]` Nguyễn Anh Khoa | **SIGNED / APPROVED (30/11/2026)** — Đã chốt ma trận 3 bên & yêu cầu Enterprise ZDR |
| Incident `SEC 07` và manual fallback | `[P1]` Vắn Mỹ Vân, `[P5]` Nguyễn Anh Khoa, `[P4]` Ngô Thị Trà My & `[S5]` Nguyễn Ngọc Duy | **APPROVED (30/11/2026)** — Chốt đầu mối 4h, mẫu 6 mục & SLA hậu kiểm 2h |
| Change control `SEC 08` | `[P1]` Vắn Mỹ Vân, `[P5]` Nguyễn Anh Khoa, `[P4]` Ngô Thị Trà My & `[S5]` Nguyễn Ngọc Duy | **APPROVED (30/11/2026)** — Quy trình 6 bước & 5 cổng CI |
| Retention và Data Owner | `[P1]` Vắn Mỹ Vân, `[P5]` Nguyễn Anh Khoa & `[P4]` Ngô Thị Trà My | **APPROVED (30/11/2026)** — Đã duyệt mục đích lưu 12 tháng & chốt đủ Data Owner |
| Technical live purge proof (`SEC 05/07` — `<= 300s`) | `[S5]` Nguyễn Ngọc Duy & `[P3]`/`[S1]` (PR #47) | **PENDING** — PR #47 (`CKPA-98`) merged into `develop` on `30/11/2026`; awaiting a live end-to-end Docker Compose purge log to verify `<= 300s`. CI/test timings alone are not runtime evidence. |
| Sealed / ACL external evidence (`CKPA-48` / `CKPA-79` / `CKPA-100`) | `[S4]` Phạm Quý Hải & `[P5]` Nguyễn Anh Khoa | **PARTIAL_PASS (`[S4]` 01/12/2026)** — Manage access snapshot and four supplementary denial screenshots attached to Jira: Base role `None`, Organization access `0 users / 0 teams`; S2/S3 absent from 4 direct-access entries. S4 attributes the terminal/browser evidence to S2/S3 and confirms the S3 image is Yến Nhi's. The images show `git ls-remote` returning `Repository not found` / no refs and GitHub 404, but do not independently establish the authenticated identity for terminal runs; one 404 image omits the repository URL. This is not a direct `git clone` test; fork is untested and must not be tested on the real sealed repository. **PENDING:** P5/S1 review and validation of evidence attribution. |

## 7. Điều kiện đóng CKPA-104 (Fail-Closed)

`CKPA-104` chỉ được chuyển `Done` khi hoàn tất đầy đủ cả 5 điều kiện sau:

- [x] Biên bản hoặc văn bản xác nhận Legal/Privacy/Security từ `[P1]` Vắn Mỹ Vân & `[P4]` Ngô Thị Trà My (Hoàn tất `30/11/2026`).
- [x] Runbook `SEC 07`/`08` đã được `[P1]`, `[P5]`, `[P4]`, `[S5]` xác nhận (Hoàn tất `30/11/2026`).
- [x] Ma trận Data Owner và lịch lưu giữ đã hoàn tất (Hoàn tất `30/11/2026`).
- [ ] **Remaining evidence #1 (`[P3]`/`[S1]` & `[S5]`):** Bổ sung log đo cache purge live end-to-end trên cụm Docker Compose đầy đủ (Celery worker + Redis + PostgreSQL), xác nhận trong `<= 300s`. PR #47 (`CKPA-98`) đã merge vào `develop` ngày `30/11/2026`; CI/test pass không thay thế bằng chứng runtime live.
- [ ] **Remaining evidence #2 (`[S4]` & `[P5]`):** `[S4]` đã đính kèm snapshot Manage access và 4 ảnh denial bổ sung lên Jira ngày `01/12/2026`. Cần `[P5]`/`[S1]` review và xác nhận attribution; ảnh terminal không tự hiển thị danh tính Git đã xác thực, một ảnh 404 không hiển thị URL repo. Không thử Fork trên kho Sealed thật.