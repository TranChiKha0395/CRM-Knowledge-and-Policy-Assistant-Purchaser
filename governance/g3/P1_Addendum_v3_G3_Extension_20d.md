# PHỤ LỤC ĐIỀU CHỈNH V3.0 — GIA HẠN VẬN HÀNH GATE G3 NỐI TIẾP (`W10–W12`, ĐỦ `>= 20` NGÀY LÀM VIỆC), TẠM DỪNG HIỆU LỰC QUYẾT ĐỊNH 1 (`25%`) & KHÓA LIVE VM (`CKPA-206` / `ADD02`)

> **Dự án:** Trợ lý Tri thức và Chính sách CRM (SongNhat CRM Knowledge and Policy Assistant — SCRM / CKPA)
> **Chủ đầu tư / Bên mua (Purchaser):** Công ty Cổ phần Thiết bị Công nghiệp Song Nhật
> **Văn kiện gốc được bổ sung / nối tiếp:** Văn bản Miễn trừ Lịch trình Học thuật `CKPA-G3-WAIVER-2026-12-18` (v2.2 — `CKPA-133`) & Biên bản Quyết định Kép Cổng Gate G3 Giai đoạn 1 (`CKPA-151`, `SHA-256: 5c549a84195e56543fd6a69f67f9f3355b622f9f3e1a1e36259755f40f02361b`)
> **Mã văn kiện & Hiệu lực:** **`CKPA-G3-ADDENDUM-V3.0-2026-12-29`** | **Múi giờ chuẩn:** `Asia/Ho_Chi_Minh (UTC+7)`
> **Mã công việc Jira:** `CKPA-206` (`[G3][ADD02] Ký Phụ lục v3.0 (Tạm dừng 25%) & Khóa VM`) | **Parent Story:** `CKPA-204` (`ADD-G3`) | **Parent Epic:** `CKPA-121` (`[G3]`)
> **Người ban hành (Assignee):** `[P1]` Vắn Mỹ Vân *(Purchaser Sponsor / Product Owner — Chủ tịch Hội đồng)*
> **Người kiểm toán & Review (SoD Reviewer):** `[P3]` Trần Chí Kha *(Knowledge & Data Steward — `Assignee != Reviewer`)*
> **Đồng ký xác nhận bắt buộc (`4/4` vai trò):** `[P1]` Vắn Mỹ Vân, `[P5]` Nguyễn Anh Khoa, `[S1]` Hoàng Tiến, `[S4]` Phạm Quý Hải
> **Đường dẫn lưu trữ chuẩn (Byte-Identical SSOT):**
> - Bản gốc Purchaser (`PURCH: gov/`): `governance/g3/P1_Addendum_v3_G3_Extension_20d.md` *(kèm `governance/g3/SHA256SUMS.txt` UTF-8 no-BOM LF)*
> - Bản đồng bộ Deliverables (`DELIV: gate/`): `Gates_G0_G4/G3/P1_Addendum_v3_G3_Extension_20d.md` *(đồng bộ byte-identical sau khi PR Purchaser được duyệt & merge)*
> **Hạn chốt ban hành:** `17:00 29/12/2026 (UTC+7)` | **Sprint:** `Sprint 10` (`29/12/2026 – 03/01/2027`)
> **Phạm vi & Ràng buộc RFP:** `G3-AC07`, `Mandatory M`, Base Scope thuần túy (`O1 = OFF`, `ENABLE_O1_CONTEXT_IMPORT=false`), `0%` PII, `0` IPv4 công khai, `SEC 08`, Mục `9`, Mục `10`, Mục `12`
> **Trạng thái văn kiện (Fail-Closed & No-Mock):** **`SIGNED_BY_P1_PO_PENDING_3_COUNTERSIGNATURES`** *(Đã ký ban hành bởi `[P1]` Vắn Mỹ Vân ngày `29/12/2026`; chờ xác nhận đồng ký `3/3` còn lại của `[P5]`, `[S1]`, `[S4]` trên Jira `CKPA-206` và review PR #1 của `[P3]`)*

---

## MỤC LỤC PHỤ LỤC V3.0 (`CKPA-206`)

- **ĐIỀU 1:** CĂN CỨ BAN HÀNH, PHẠM VI ÁP DỤNG & PHÂN LOẠI LẠI MỐC `CKPA-151` (`PHASE-1 INTERIM CHECKPOINT`)
- **ĐIỀU 2:** LỆNH TẠM DỪNG HIỆU LỰC QUYẾT ĐỊNH 1 (`25%`) & TẠM HOÃN MỞ KHÓA CỔNG G4 (`CKPA-152`) ĐẾN `17/01/2027`
- **ĐIỀU 3:** LỊCH TRÌNH VẬN HÀNH NỐI TIẾP (`W10–W12`), ỦY QUYỀN NGÀY LÀM VIỆC `T7 02/01/2027` & ĐỊNH DANH MỐC CHỐT `ADDENDUM V3.0 FULL 20+ WORKDAYS`
- **ĐIỀU 4:** KHÓA ĐÓNG BĂNG LIVE PILOT VM (`@ origin/main 3d344ab`), CỔNG ĐIỀU KIỆN `SEC 08` (`CKPA-239`) & BIÊN ĐỘ `ADD01` / `ADD12`
- **ĐIỀU 5:** BẢO TOÀN DỮ LIỆU BẤT BIẾN (`0` DELETE/UPDATE), ĐỐI SOÁT NGÀY `28/12/2026` (`CKPA-238`) & QUY TẮC VẬN HÀNH `W10–W12`
- **ĐIỀU 6:** BẢNG KÝ XÁC NHẬN BẮT BUỘC `4/4` VAI TRÒ (`[P1]`, `[P5]`, `[S1]`, `[S4]`) & ĐIỀU KIỆN HIỆU LỰC

---

## ĐIỀU 1: CĂN CỨ BAN HÀNH & PHÂN LOẠI LẠI VAI TRÒ HỒ SƠ `CKPA-151`

1. **Căn cứ quản trị & kỹ thuật:**
   - Căn cứ RFP SongNhat (Mục `8`, Mục `9`, Mục `10`, Mục `11` SoD `RULE-11-05`, Mục `12`, `SEC 08`) về yêu cầu quan sát đủ **`20` ngày làm việc** cho chu kỳ Pilot Cổng G3 và kỷ luật kiểm soát thay đổi mã nguồn.
   - Căn cứ Văn bản Miễn trừ Lịch trình Học thuật **`CKPA-G3-WAIVER-2026-12-18` (v2.2)** đã được `4/4` vai trò xác nhận tại `CKPA-133`, theo đó giai đoạn `W1-G3` (`18/12 – 27/12/2026`) đã hoàn tất `10` ngày lịch / `20` phiên (`P01–P20`, `144/144` tác vụ duy nhất `72A/72B`, giảm Effort trung bình `59,72%`, `0` Critical Controls).
   - Căn cứ kết quả rà soát đa góc ngày `28/12/2026`, kế hoạch tái cấu trúc Sprint `10–14` (`CKPA-204..236`), biên bản kiểm soát quy trình `CKPA-216` (`ADD12`, `Done` tại Purchaser `PR #132 @ ff7f19d`), hồ sơ đối soát `CKPA-238` và đề xuất `SEC 08` `CKPA-239`.
2. **Phân loại lại vai trò hồ sơ `CKPA-151` (Điều khoản bắt buộc #2):**
   - Toàn bộ Biên bản [P1_CKPA151_Bien_Ban_Quyet_Dinh_Kep_Gate_G3_Va_Retro_Sprint9.md](./P1_CKPA151_Bien_Ban_Quyet_Dinh_Kep_Gate_G3_Va_Retro_Sprint9.md) (`SHA-256: 5c549a84195e56543fd6a69f67f9f3355b622f9f3e1a1e36259755f40f02361b`, đã ký trong Sprint 9) và [P1_CKPA136_Bien_Ban_Mid_Pilot_Review_Va_Retro_P01_P10.md](./P1_CKPA136_Bien_Ban_Mid_Pilot_Review_Va_Retro_P01_P10.md) (`SHA-256: d20ffa303128bc2715316f96a82669f1ef1748011e554723cee7c5e650ef606a`) được **giữ nguyên trạng bất biến (`0` sửa đổi nội dung, `0` revert Git, `0` mở lại thẻ `CKPA-151` đã `Done` trong Sprint 9)**.
   - Kể từ thời điểm Phụ lục v3.0 có hiệu lực, `CKPA-151` được phân loại lại chính thức là **Mốc Kiểm soát Giai đoạn 1 — `Gate G3 Phase-1 Interim Checkpoint (W1-G3)`**, làm hồ sơ đối chiếu lịch sử cho `10` ngày lịch / `20` phiên đầu tiên (`P01–P20`).
   - Epic **`CKPA-121`** được duy trì trạng thái `In Progress` (hạn chốt mới: **`17/01/2027`**) để quản trị trọn chu kỳ vận hành nối tiếp `W1–W4`.

---

## ĐIỀU 2: LỆNH TẠM DỪNG QUYẾT ĐỊNH 1 (`25%`) & TẠM HOÃN MỞ KHÓA CỔNG G4 (`CKPA-152`)

Áp dụng trạng thái quản trị bắt buộc (Điều khoản bắt buộc #1):

> **`SUSPEND_DECISION_1_25PCT_UNTIL_FINAL_G3_2027_01_17`**

1. **Tạm dừng hiệu lực thanh toán Mốc 4 — Cổng G3 (`25%`):**
   - Tạm dừng toàn bộ hiệu lực giải ngân `25%` (lũy kế `85%`) nêu tại Phần III của Biên bản `CKPA-151` kể từ ngày `29/12/2026` cho đến khi Hội đồng `10/10` vai trò ký ban hành **Biên bản Quyết định Kép Gate G3 Final (`CKPA-236` / `W12-09`)** vào ngày **`17/01/2027`**.
   - Cam kết chỉ tồn tại **DUY NHẤT một (01) quyết định giải ngân Mốc 4 (`25%`)** sau khi chốt `CKPA-236` và hoàn tất điều kiện thương mại `DEL 05` (`CKPA-208` / `ADD04`) cùng Hóa đơn VAT hợp lệ — tuyệt đối không phát sinh giải ngân trùng lặp giữa `CKPA-151` và `CKPA-236`.
2. **Tạm hoãn mở khóa Cổng G4 (`CKPA-152` — Sprint `13–14`):**
   - Tạm đình chỉ lệnh mở khóa Epic **`CKPA-152`** từ `CKPA-151` đến hết **`17:00 17/01/2027 (UTC+7)`**; toàn bộ `19` thẻ G4 (`CKPA-153..181`) được dời sang **Sprint 13 (`18–24/01/2027`)** và **Sprint 14 (`25–31/01/2027`)** với nhãn `hold-for-g4`.
   - Bảo lưu các kết quả tiền kiểm ngày `28/12/2026` (`CKPA-153` Purchaser `PR #131` & Deliverables `PR #31` tại `40fe2b0`, `CKPA-155` pre-check `#10927` tại `94fb1eb`) làm mốc đối chiếu baseline #1; các thẻ `CKPA-153..156` giữ trạng thái `To Do` cho đến khi mở khóa (trừ trường hợp kích hoạt sớm có kiểm soát theo cổng điều kiện `CKPA-239` tại Điều 4 Mục 2).
   - Ghi nhận kết quả cô lập kho của `CKPA-207` (`ADD03`): Build **Draft PR `#146`** (`f621a51`, nhãn `HOLD-FOR-G4`), Deliverables **PR `#30`** đã chuyển `Draft` + nhãn `HOLD-FOR-G4`, Deliverables **PR `#29`** (`CKPA-151/136/133`, byte-identical) đã merge vào `develop @ 4ef7c53`, và thư mục cấm `.orchestrator/` đã được xóa sạch.
   - Bảo lưu tuyệt đối tag phát hành **`v1.0.0`** cho đến sau khi Hội đồng ký Gate G4 (`CKPA-181` ngày `29/01/2027`) và hoàn tất xóa dữ liệu `Annex C` (`CKPA-177/178` ngày `30–31/01/2027`).

---

## ĐIỀU 3: LỊCH TRÌNH VẬN HÀNH NỐI TIẾP (`W10–W12`), ỦY QUYỀN `T7 02/01/2027` & ĐỊNH DANH MỐC `17/01/2027`

1. **Khung lịch vận hành nối tiếp (`5` ngày vận hành/tuần, không nghỉ lễ Tết Dương lịch `01/01/2027`, đồng bộ `CKPA-238`):**

| Giai đoạn | Sprint Jira | Thời gian (`UTC+7`) | Ngày vận hành chuẩn | Định mức tác vụ mới (`5` Rep Users) | Mốc kiểm soát chính |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`W1-G3`** *(Đã xong)* | `Sprint 7–9` | `18/12 – 27/12/2026` | `10` ngày lịch (`6` ngày T2–T6, `5` ngày có effort) | `144` ca (`72A/72B`) | `CKPA-151` Phase-1 Checkpoint |
| **Ngày đệm `28/12`** *(Đối soát riêng `CKPA-238`)* | `Sprint 10` | `T2 28/12/2026` | `1` ngày đệm chuyển tiếp (`P21–P22`) | `10` ca (`5A/5B`, tách mục riêng `Inter-Week Transition Day`) | Bảo toàn Live DB (`0` xóa), không tính lẫn vào `50` ca thuần mới `W10` |
| **`W2-G3`** | `Sprint 10` | `29/12/2026 – 02/01/2027` *(đóng Sprint `03/01`)* | `5` ngày (`T3–T6` + **`T7 02/01`**) | `50` ca thuần mới (`25A/25B`, `0% DEV/VAL`) | `CKPA-204` (`ADD01..12`), `KS-1` `31/12 23:00`, `CKPA-221` (`[S4]`) |
| **`W3-G3`** | `Sprint 11` | `04/01 – 08/01/2027` *(đóng Sprint `10/01`)* | `5` ngày (`T2–T6`) | `50` ca thuần mới (`25A/25B`, `0% DEV/VAL`) | `CKPA-226` (`[P5]`), `CKPA-227` (`[S4]`) |
| **`W4-G3` & Gate Final** | `Sprint 12` | `11/01 – 15/01/2027` *(chốt Gate `16–17/01`)* | `5` ngày (`T2–T6`) | `50` ca thuần mới (`25A/25B`, `0% DEV/VAL`) | `CKPA-234` (`[S4]`), `CKPA-235` (`[S1]`), **`CKPA-236` (`[P1]`)** |

2. **Ủy quyền ngày làm việc `T7 02/01/2027` (Điều khoản bắt buộc #3):**
   - Bên mua (`[P1]`) chính thức ủy quyền **Thứ Bảy `02/01/2027`** là **ngày làm việc thứ 5 thỏa thuận** của tuần vận hành `W2-G3` (`Sprint 10`, áp dụng cơ chế `5` ngày vận hành/tuần, không nghỉ lễ `01/01/2027`).
   - Cụm `10` ca ngày đệm `T2 28/12/2026` (`P21–P22`) được bảo toàn nguyên trạng trên Live DB và đối soát tách bạch theo đúng `CKPA-238`, không làm giảm định mức `5` ngày / `50` ca thuần mới (`29/12–02/01`) của `CKPA-217` (`W10-01`).
3. **Định danh chính thức mốc chốt ngày `17/01/2027` (Điều khoản bắt buộc #4):**
   - Mốc chốt nghiệm thu Gate G3 Final vào **`17:00 Chủ Nhật 17/01/2027 (UTC+7)`** được định danh thống nhất trên toàn bộ chứng nhận `[S4]` (`CKPA-234`), báo cáo `DEL 03`/`Annex E` (`CKPA-235`) và Biên bản Hội đồng `[P1]` (`CKPA-236`) là:
     > **`Addendum v3.0 Full 20+ Workdays`**
   - Phạm vi tích lũy mục tiêu: đạt tối thiểu **`>= 20` ngày làm việc thỏa thuận** / **`>= 25` ngày vận hành thực tế** (`294` `distinct_task_id` chuẩn cân bằng `147A/147B` từ `W1-G3` + `W2–W4`, kèm mục đối soát minh bạch `10` ca ngày đệm `28/12` theo `CKPA-238`), gộp trọn dữ liệu & chi phí thực tế cả hai kỳ **`2026-12` + `2027-01`**. Tuyệt đối không sử dụng nhãn sai lệch `"0 Waiver"` vì `W1-G3` vẫn thuộc phạm vi lịch sử Waiver v2.2 và `ADD01` thuộc phạm vi Phụ lục v3.0 này.

---

## ĐIỀU 4: KHÓA ĐÓNG BĂNG LIVE PILOT VM (`@ origin/main 3d344ab`), CỔNG ĐIỀU KIỆN `SEC 08` (`CKPA-239`) & BIÊN ĐỘ `ADD01` / `ADD12`

Áp dụng kỷ luật đóng băng mã nguồn `SEC 08` (Điều khoản bắt buộc #5):

1. **Khóa cứng mặc định trên Live Pilot VM (`@ origin/main 3d344ab`):**
   - Live Pilot VM (`https://ckpa.id.vn`) bị **đóng băng mặc định tại mã nguồn `CRM-Knowledge-and-Policy-Assistant @ origin/main 3d344ab` (`v0.3.8-g3-rc`)** đến hết **`17:00 17/01/2027 (UTC+7)`**.
   - **Cấm `100%`** mọi thao tác deploy tự phát, thay đổi prompt/selector/model ONNX/LLM hoặc cấu hình Docker/Nginx ngoài cơ chế phê duyệt tại Mục 2 dưới đây; nghiêm cấm chạy `ops07_backup_restore_replay.py --mode postgres` trên `3d344ab`.
   - Live VM duy trì chạy **`24/7 ON` (`auto-shutdown = OFF`)** để bảo đảm `OPS 06 >= 99,5%` và backup tự động `02:00 VN` (`OPS 07`).
2. **Cổng điều kiện dự phòng duy nhất (`Controlled SEC 08 Cutover` — dẫn chiếu `CKPA-239` / `ADD13`):**
   - Căn cứ điều khoản `SEC 08` (cho phép thay đổi có kiểm soát khi có phân tích rủi ro, chạy lại đầy đủ kiểm thử bị ảnh hưởng và kế hoạch rollback tức thời), Phụ lục v3.0 chỉ cho phép mở tối đa **một (01) đợt nâng cấp có kiểm soát** từ `3d344ab` lên ứng viên `v0.4.0-g3-ext-rc` (UI Option D v2 + Spec 025–032) theo hồ sơ `CKPA-239` **NẾU VÀ CHỈ NẾU** đáp ứng đồng thời `100%` `5` chốt chặn fail-closed trước Kill-Switch **`18:00 31/12/2026 (UTC+7)`**:
     1. Đủ `4/4` biểu quyết đồng thuận `APPROVE_SEC08_CUTOVER_PLAN` của `[P1]`, `[P5]`, `[S1]`, `[S4]` trực tiếp trên Jira `CKPA-239` trước `17:00 30/12/2026`;
     2. Build Draft `PR #146` được vá xanh `100%` toàn bộ CI (gồm `worker-syntax-check` và build offline `next/font/local`), review độc lập đúng `CODEOWNERS` (`0` chạm `[S4]`) và gắn tag `v0.4.0-g3-ext-rc`;
     3. `[S4]` hoàn tất sớm và ký chứng nhận Retest độc lập `CKPA-155` (`100 Sealed + 80 Challenges`, `--network none`, `0` Critical `CC-01..CC-06`, đóng `M-06/M-07/M-08/m-03`) **trước** khi deploy lên Live VM;
     4. `[S5]` hoàn tất backup `pg_dump` + Redis AOF + tag image rollback `< 5p`, giữ cứng `APP_ENV=isolated-test`, đồng bộ Nginx CSP `nonce` trong cửa sổ bảo trì ngoài giờ `<= 30p`;
     5. Ngay sau cutover, **khóa đóng băng tuyệt đối lại tại `origin/main == v0.4.0-g3-ext-rc` đến hết `17:00 17/01/2027`** (bảo lưu tag `v1.0.0` cho Gate G4) và báo cáo `DEL 03` (`CKPA-234`/`235`) trình bày **phân tích phân tầng `2` Cohort** (`Cohort 1 W1 @ 3d344ab` + `Cohort 2 W10–W12 @ v0.4.0-g3-ext-rc` + `Pooled`).
   - **Cơ chế Fail-Closed mặc định:** Nếu Hội đồng chọn `KEEP_3D344AB_FREEZE` hoặc bất kỳ điều kiện nào trong `5` điều kiện trên chưa `PASS` trước `18:00 31/12/2026`, đề xuất `CKPA-239` tự động hủy bỏ và Live VM tiếp tục khóa cứng tuyệt đối tại `origin/main @ 3d344ab` đến hết `17:00 17/01/2027` mà không làm thay đổi hiệu lực của Phụ lục v3.0 này.
3. **Ngoại lệ dữ liệu vận hành bắt buộc (`CKPA-205` / `ADD01` — Gỡ bom hẹn giờ `01/01/2027`):**
   - **Giữ nguyên `100%` Git `data/g1/full/` (`14/14` tệp SHA-256 bất biến)** trên cả Build repo và Purchaser repo (`ci_corpus_sync_check.py` luôn `PASS`).
   - Ghi nhận `[P3]` đã đóng gói sẵn **Gói CSV Vận hành G3-Ext (`effective_from = 2027-03-01T00:00:00+07:00`)** tại `PURCH: data/g3/addendum-v3/` (Purchaser Draft `PR #133 @ e2b6439`, chỉ dịch ngày hiệu lực dự kiến của `4` đoạn stub `PAS-044/045/068/086` & `4` trường `CF-019/020/029/037`, `ci_purchaser_guard.py` PASS). Phê duyệt `[P3]` dùng duy nhất gói này cho lần nhập `full_snapshot` hằng ngày `21:00 VN` (`snapshot_age <= 24h`, kể cả T7/CN).
   - Phê duyệt cho `[S5]` thực hiện tối đa **một (01) lần đồng bộ metadata `effective_from`** cho đúng `3` dòng `DOC001/002/003-VER-002` trong bảng `document_versions` trên Live PostgreSQL **nếu và chỉ nếu** truy vấn kiểm chứng sau lần nhập `ADD01` cho thấy `document_versions.effective_from` vẫn giữ `2027-01-01`, với điều kiện tiên quyết: `0` `DELETE`, lưu dump trước/sau tại `PURCH: data/g3/addendum-v3/` và đủ xác nhận `4/4` (`[P1]/[P2]/[P5]/[S4]` — trong đó `[P5]` đã ký tại `CKPA-216` và `[P1]` đồng ký phê duyệt điều kiện này tại Phụ lục v3.0 này).
   - **Kill-Switch `KS-1` (`23:00 31/12/2026 VN`):** Nếu chưa đạt `0` dòng `scheduled <= 2027-01-31` trên cả `policy_versions` và `document_versions`, `[S5]` bắt buộc kích hoạt `docker stop ckpa-worker-1` lúc `23:50 VN` và báo cáo sự cố `SEC 07 <= 4h` cho `[P1]/[P2]/[P5]/[S4]`.
4. **Kiểm soát quy trình bảo mật bù trừ (`CKPA-216` / `ADD12` — Đã `Done`):**
   - Ghi nhận biên bản `PURCH: security/g3/P5_ADD12_Procedural_Controls_3d344ab.md` đã hoàn tất và merge vào `PURCH@develop` (Purchaser `PR #132 @ ff7f19d`, `SHA-256: eb6309c6ec36e4609c4952cad03b04303997d84dce8a3f197f04402edd6bdc27`), áp dụng bắt buộc suốt `W10–W12`: chỉ `[S5]` đọc `docker logs` (cấm dán raw container log), chỉ `administrator`/`[P5]` gọi `GET /api/v1/audit/export-open/bundle`, duyệt 2 lớp `[P2]`/`[P1]` cho `KNW 03` (`F-08`), giữ cứng `O1 = OFF` (`ENABLE_O1_CONTEXT_IMPORT=false`) và `0%` PII.

---

## ĐIỀU 5: BẢO TOÀN DỮ LIỆU BẤT BIẾN, ĐỐI SOÁT NGÀY `28/12/2026` (`CKPA-238`) & QUY TẮC VẬN HÀNH `W10–W12`

1. **Bất biến Live DB (`0` `DELETE` / `UPDATE`):** Toàn bộ dữ liệu `PilotEffortLog`, `AnswerPackage` và `AuditLog` từ `18/12/2026` trở đi là bất biến; mọi xử lý đối soát (bao gồm `CKPA-238` ngày `28/12` và `CKPA-237` ca chạy bù `W10-D1` của `[P5]`) chỉ thực hiện ở tầng báo cáo đối soát minh bạch kèm kiểm định độc lập `[S4]` tương tự tiền lệ `CKPA-203`.
2. **Minh oan & Đối soát cụm `10` ca ngày `T2 28/12/2026` (`P21–P22`, đồng bộ `CKPA-238`):**
   - Xác nhận minh oan quy trình: `8/10` dòng tối `28/12` của `[P4]`, `[P5]`, `[P2]`, `[P1]` (trong đó `7` dòng có nhãn `DEV/VAL`) được thực hiện lúc `18:41 – 19:16 VN` — **trước** thời điểm ban hành gói thẻ Phụ lục v3.0 & quy tắc `0` dùng lại `DEV/VAL` lúc `20:48 – 20:51 28/12/2026`, và thuộc ngày đệm `Inter-Week Transition Day` nằm ngoài cửa sổ `W2-G3` (`29/12–02/01`). Do đó không tính là vi phạm `W10` và không yêu cầu `4` Rep Users chạy bù cho ngày `28/12`.
   - Toàn bộ `10` bản ghi `28/12` (`5A/5B`, gồm đủ `3` ca `is_lost_effort = true` và `5` gói Telemetry `2026-12`) được bảo toàn nguyên trạng `100%` trên Live DB và liệt kê tại mục đối soát riêng `Inter-Week Transition Day (28/12/2026)` trong `PURCH: uat/g3/w10/` & kiểm toán `[S4]` (`CKPA-221`/`234`), tách bạch khỏi tập `50/50` ca thuần mới `W10` (`29/12–02/01`).
   - Quy tắc bắt buộc **"0 dùng lại câu hỏi từ tập `60 DEV` / `40 VAL`, chỉ dùng tình huống nghiệp vụ thuần mới (`fresh-ops`)"** có hiệu lực tuyệt đối từ **`00:00 29/12/2026 (UTC+7)`** trở đi (đã bắt đầu áp dụng sạch từ ca `P23–P24` rạng sáng `29/12`).
3. **Kỷ luật lấy mẫu, trực ca & `SoD` (`W10–W12`):**
   - **`5` Rep Users chính thức (`0%` `S1–S5`):** `SN-USR-01` (`p4-tra-my`), `SN-USR-02` (`p1-my-van`), `SN-USR-03` (`p2-huu-tai`), `SN-USR-04` (`p3-chi-kha`), `SN-USR-05` (`p5-anh-khoa`); định mức **`1 Arm A + 1 Arm B` / người / ngày** (`10` ca/ngày, giữ đủ `is_lost_effort` trong mẫu số — *No Metric Dilution*, đăng xuất ngay sau mỗi ca bảo đảm `<= 5` CCU).
   - **`5` Nhóm trực chính thức `N1–N5`:** `N1` (`[S1]+[P1]`), `N3` (`[S2]+[P3]`), `N2` (`[S1]+[P4]`), `N4` (`[S3]+[P2]`), `N5` (`[S5]+[P5]`).
   - **Tường lửa `SoD` của `[S4]` Phạm Quý Hải (`RULE-11-05`):** `0` ca trực vận hành, `0%` viết code/sửa dữ liệu, `0` review PR Build hoặc `/Gates_G0_G4/`; độc quyền kiểm toán độc lập hằng tuần bốc mẫu `>= 20%` `AnswerPackage` (`CKPA-221`, `CKPA-227`, `CKPA-234`) và báo cáo trực tiếp `[P1]`.
4. **Cửa sổ yên tĩnh chuyển tháng `OPS 08` (`CKPA-209` / `ADD05`):**
   - Áp dụng cửa sổ yên tĩnh **`23:55 31/12/2026 – 00:05 01/01/2027 (UTC+7)`** (không gửi truy vấn `/chat` xuyên giao thừa); `[S5]` kiểm chứng `0` chuyển trạng thái `superseded` lúc `00:10` và khóa sổ `?month_key=2026-12` lúc `00:15 01/01/2027`.

---

## ĐIỀU 6: BẢNG KÝ XÁC NHẬN `4/4` VAI TRÒ & ĐIỀU KIỆN HIỆU LỰC (`SoD` & `No-Mock`)

> **Kỷ luật No-Mock & SoD (`RULE-11-05`):** Phụ lục v3.0 được `[P1]` ký phát hành trước để mở khóa kịp thời tiến độ `CKPA-205` (`ADD01`) và chỉ đủ điều kiện đóng `CKPA-206` -> `Done` khi có đủ `4/4` xác nhận điện tử của `[P1]`, `[P5]`, `[S1]`, `[S4]` (trên văn kiện này hoặc bình luận xác nhận chính thức trên Jira `CKPA-206`), hoàn tất merge **PR #1 (`PURCH: gov/`)** kèm `governance/g3/SHA256SUMS.txt` UTF-8 no-BOM LF và đồng bộ byte-identical **PR #2 (`DELIV: gate/`)**.

| Vai trò RFP | Họ và tên | Trách nhiệm xác nhận trong Phụ lục v3.0 (`CKPA-206`) | Trạng thái Ký duyệt Thực tế | Ngày (`UTC+7`) |
| :--- | :--- | :--- | :---: | :---: |
| **`[P1]` Sponsor / PO** *(Assignee `CKPA-206`)* | **Vắn Mỹ Vân** | Ký phê duyệt tạm dừng `25%` (`SUSPEND_DECISION_1_25PCT_UNTIL_FINAL_G3_2027_01_17`), phân loại lại `CKPA-151`, ủy quyền `T7 02/01`, khóa VM `@ 3d344ab` (kèm cổng điều kiện `CKPA-239`), phê duyệt điều kiện đồng bộ `ADD01` & mở rộng `Addendum v3.0 Full 20+ Workdays` | **`SIGNED_BY_P1_PO`** | `2026-12-29` |
| **`[P5]` Privacy & Security** | **Nguyễn Anh Khoa** | Xác nhận bảo mật `O1 = OFF`, `0%` PII, liên kết `CKPA-216` (`ADD12`, `Done` tại `PR #132 @ ff7f19d`) và điều kiện đồng ký `ADD01` trên Jira `CKPA-206` | **`PENDING_P5_CONFIRMATION`** | *Chờ xác nhận Jira* |
| **`[S1]` Delivery Lead** *(Reporter `CKPA-206`)* | **Hoàng Tiến** | Cam kết kỷ luật đóng băng Live VM `@ 3d344ab` (và cơ chế fail-closed `CKPA-239`), cách ly Spec 032 / PR `#30` (`CKPA-207`), hoàn tất `DEL 05` (`CKPA-208`), đối soát `CKPA-238` & đồng duyệt `/Gates_G0_G4/G3/` | **`PENDING_S1_CONFIRMATION`** | *Chờ xác nhận Jira* |
| **`[S4]` Independent QA** *(SoD — `0` ca trực)* | **Phạm Quý Hải** | Xác nhận độc lập phạm vi kiểm định `Addendum v3.0 Full 20+ Workdays`, đối soát tách bạch ngày đệm `28/12` (`CKPA-238`), kiểm toán mẫu `>= 20%`/tuần và giám sát `SEC 08` | **`PENDING_S4_CONFIRMATION`** | *Chờ xác nhận Jira* |
| **`[P3]` Knowledge Steward** *(SoD Reviewer PR `gov/`)* | **Trần Chí Kha** | Kiểm tra `ci_purchaser_guard.py`, `SHA256SUMS.txt` UTF-8 no-BOM LF, phê duyệt PR #1 (`PURCH: gov/`) và thực thi gói CSV vận hành `2027-03-01` (`CKPA-205` / `ADD01`) | **`PENDING_P3_PR_REVIEW`** | *Xác nhận qua PR #1* |

### Bảng Đối Chiếu Toàn Vẹn `governance/g3/` (Khớp `governance/g3/SHA256SUMS.txt`)

| Tệp trong `PURCH: governance/g3/` | Dung lượng (B) | SHA-256 (UTF-8 no-BOM LF) | Trạng thái |
| :--- | :---: | :--- | :--- |
| `P1_CKPA136_Bien_Ban_Mid_Pilot_Review_Va_Retro_P01_P10.md` | `17,070` | `d20ffa303128bc2715316f96a82669f1ef1748011e554723cee7c5e650ef606a` | Bất biến (`0` sửa đổi) |
| `P1_CKPA151_Bien_Ban_Quyet_Dinh_Kep_Gate_G3_Va_Retro_Sprint9.md` | `24,672` | `5c549a84195e56543fd6a69f67f9f3355b622f9f3e1a1e36259755f40f02361b` | Bất biến (`0` sửa đổi — Phase-1 Checkpoint) |
| `P1_Addendum_v3_G3_Extension_20d.md` | *Ghi trong `SHA256SUMS.txt`* | *Khớp `governance/g3/SHA256SUMS.txt` (UTF-8 no-BOM LF)* | Văn kiện này (`CKPA-206`, `SIGNED_BY_P1_PO`) |

---

*Ký ban hành điện tử bởi **`[P1]` Vắn Mỹ Vân** — Product Owner / Purchaser Sponsor (Công ty Cổ phần Thiết bị Công nghiệp Song Nhật) — `SIGNED_BY_P1_PO` — Ngày `29/12/2026 (UTC+7)` (Mời `[P5]`, `[S1]`, `[S4]` đồng ký xác nhận điện tử trên Jira `CKPA-206` và `[P3]` duyệt PR #1 `PURCH: gov/`).*
