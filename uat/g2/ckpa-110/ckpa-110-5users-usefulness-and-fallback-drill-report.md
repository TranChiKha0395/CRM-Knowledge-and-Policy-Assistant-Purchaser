# HỒ SƠ CHẤM HỮU ÍCH 5 PURCHASER REP USERS & BIÊN BẢN DIỄN TẬP MANUAL FALLBACK LIVE (`v0.3.7-g2-rc`)
## NHIỆM VỤ `CKPA-110` (TIÊU CHÍ GATE G2: `G2-AC06`, `G2-AC08` | RFP MỤC 8, 9, 11)

---

### THÔNG TIN THEO DÕI VÀ TRUY VẾT
- **Mã công việc Jira:** `CKPA-110`
- **Tiêu đề công việc:** `[G2][Mục8] 5 NSD chấm Hữu ích >=80% & Drill Fallback`
- **Mã Tiêu chí Gate G2:**
  - `G2-AC06` (*Phần A — Usefulness >= 80%, Unsupported Hallucination <= 5% trên 100 Sealed*): **`PENDING_S4_OUTPUT` / `BLOCKED_AWAITING_CKPA106`** (giữ nghiêm nguyên tắc No-Mock & Chinese Wall, chờ `[S4]` bàn giao đầu ra `CKPA-106`)
  - `G2-AC08` (*Phần B — Diễn tập Manual Fallback `OPS 05` & `KNW 05` trên `v0.3.7-g2-rc`*): **`LIVE_EXECUTED_PASS` (`2026-12-10` — ĐÃ HOÀN TẤT CẢ API 5/5 REP USERS & GIAO DIỆN UI THỰC ĐỊA)**
- **Căn cứ RFP:** Mục 8 (`Usefulness >= 80%`, `Unanswerable <= 5%`, giữ `100%` ca `HOLD` trong mẫu số), Mục 9 (`G2 Fallback Ready`), Mục 11 (Separation of Duties — 5 Purchaser Rep Users `P1–P5`, ZERO `S1–S5` chấm điểm), `KNW 01`, `KNW 05`, `OPS 05`.
- **Nhánh Git (Purchaser Repo):** `uat/CKPA-110-live-fallback-drill-v037-rc` (Base: `develop`)
- **Người chủ trì nhóm 5 Rep Users (Assignee):** `[P4] Ngô Thị Trà My` (Staff Users Representative — tài khoản `p4-tra-my` / `tra.my@songnhat.vn`, quyền `reader`)
- **Người phối hợp (Collaborators):** `[S4] Phạm Quý Hải` (Quality Lead / Giám sát độc lập), `[S5] Nguyễn Ngọc Duy` (Operations / Kỹ sư diễn tập Fallback), `[P2] Trương Đình Hữu Tài` (Policy Owner #1). *(Tuyệt đối ZERO `S1/S2/S3` tham gia chấm điểm Phần A).*
- **Baseline hệ thống kiểm chứng Phần B:** Supplier **`v0.3.7-g2-rc`** (`main @ f1e51191203e9142bf54148af5a2fb0da2d241b1`, `CKPA-101` Done — không sửa code sản phẩm).

---

### HỒ SƠ BẰNG CHỨNG ĐÍNH KÈM (`uat/g2/ckpa-110/`)
- **Phần A — Khung chấm Usefulness 100 Sealed (No-Mock, giữ nguyên chờ `CKPA-106`):**
  - [5_rep_users_usefulness_evaluation.csv](./5_rep_users_usefulness_evaluation.csv) (`100/100` dòng ở trạng thái `PENDING_S4_OUTPUT` / `BLOCKED_AWAITING_CKPA106`)
- **Phần B — Bằng chứng chạy live Diễn tập Manual Fallback (`OPS 05` & `KNW 05`) trên `v0.3.7-g2-rc` (`f1e5119`):**
  - **Đợt 1 — `[S5]` Nguyễn Ngọc Duy (`2026-12-10 21:13:23 – 21:13:25 +07:00`, API 5/5 Rep Users):**
    - [CKPA-110_v037_Manual_Fallback_Drill_Evidence_2026-12-10.log](./CKPA-110_v037_Manual_Fallback_Drill_Evidence_2026-12-10.log)
    - [CKPA-110_v037_Manual_Fallback_Drill_Evidence_2026-12-10.json](./CKPA-110_v037_Manual_Fallback_Drill_Evidence_2026-12-10.json)
  - **Đợt 2 — `[P4]` Ngô Thị Trà My & 5 Purchaser Rep Users (`2026-12-10 23:18 – 23:22 +07:00`, API 5/5 đồng thời + UI thực địa `http://localhost:3000`):**
    - [CKPA-110_P4_5RepUsers_Live_Fallback_Drill_2026-12-10.log](./CKPA-110_P4_5RepUsers_Live_Fallback_Drill_2026-12-10.log)
    - [CKPA-110_P4_5RepUsers_Live_Fallback_Drill_2026-12-10.json](./CKPA-110_P4_5RepUsers_Live_Fallback_Drill_2026-12-10.json)
    - Bộ 7 ảnh chụp màn hình UI thực địa (`v0.3.7-g2-rc`):
      1. [CKPA-110_UI_01_admin_emergency_disable_on.png](./CKPA-110_UI_01_admin_emergency_disable_on.png) — `[S5]` bật `Chế độ tạm khóa khẩn cấp` (`Đang tạm khóa`, xác nhận 2 bước trên `/admin`)
      2. [CKPA-110_UI_02_chat_emergency_failclosed_hold.png](./CKPA-110_UI_02_chat_emergency_failclosed_hold.png) — `[P4]` kiểm chứng `/chat` fail-closed `HOLD` trong `0.07s` (`ANS-488BBA58AD`, `OPS 05 Emergency Disable active`)
      3. [CKPA-110_UI_03_fallback_manual_evidence.png](./CKPA-110_UI_03_fallback_manual_evidence.png) — `[P4]` mở `Tài liệu dự phòng` & tra cứu thủ công từ khóa `chiết khấu` trên `/evidence` trong lúc AI đang tắt (`5` trích đoạn hiệu lực)
      4. [CKPA-110_UI_04a_referrals_p4_scoped.png](./CKPA-110_UI_04a_referrals_p4_scoped.png) — `[P4]` xem danh sách phiếu chuyển tuyến theo phạm vi quyền `reader` trên `/referrals` (`REF-5EB9011695` `Đã đóng`)
      5. [CKPA-110_UI_04_referrals_5users_during_outage.png](./CKPA-110_UI_04_referrals_5users_during_outage.png) — `[P2]` xem trọn bộ 5 phiếu diễn tập của 5 Rep Users (`U1..U5`) trên `/referrals` trong lúc AI đang tắt
      6. [CKPA-110_UI_05_referrals_p2_updated.png](./CKPA-110_UI_05_referrals_p2_updated.png) — `[P2]` phản hồi phiếu `REF-797102B509` (`DRILL-CKPA110-U2`) sang `Chủ chính sách đã phản hồi` ngay trên UI khi banner `Đang tạm khóa khẩn cấp` vẫn kích hoạt
      7. [CKPA-110_UI_06_admin_emergency_restored.png](./CKPA-110_UI_06_admin_emergency_restored.png) — `[S5]` tắt chế độ tạm khóa khẩn cấp, khôi phục trạng thái `Đang hoạt động` trên `/admin`

---

## 1. BỐI CẢNH, NGUYÊN TẮC NO-MOCK & PHÂN TÁCH TRẠNG THÁI 2 PHẦN CỦA `CKPA-110`

Căn cứ **RFP Mục 8, Mục 9, Mục 11** và các ghi chú nghiệm thu của `[P3]` (`#10457`), `[S1]` (`#10487`), `[S5]` (`#10496`):
1. **Phần A (`G2-AC06` — 5 Purchaser Rep Users chấm Usefulness >= 80% trên 100 Sealed):**
   - Phụ thuộc trực tiếp vào `sanitized output` từ **`CKPA-106`** (`[S4]` Phạm Quý Hải — hiện đang `In Progress`, `0/100 Sealed`).
   - Tuân thủ tuyệt đối **No-Mock & Chinese Wall**: toàn bộ `100/100` dòng trong `5_rep_users_usefulness_evaluation.csv` được giữ nguyên ở trạng thái **`PENDING_S4_OUTPUT` / `BLOCKED_AWAITING_CKPA106`**, không điền khống điểm và không lưu bản rõ `100 Sealed` trong repo Bên Mua.
2. **Phần B (`G2-AC08` — Diễn tập Manual Fallback `OPS 05` & `KNW 05`):**
   - **Không bị chặn bởi `CKPA-106`**, đã được `[S5]` và `[P4]` cùng nhóm 5 Purchaser Rep Users (`U1..U5`) thực thi live 100% (No-Mock) trên bản chốt cuối **`v0.3.7-g2-rc`** (`main @ f1e5119`), bao gồm đầy đủ bằng chứng API đồng thời 5/5 phiên và ảnh chụp thực địa toàn bộ giao diện Workspace (`/admin`, `/chat`, `/evidence`, `/referrals`).

---

## 2. PHẦN A — KHUNG GIAO THỨC CHẤM HỮU ÍCH 4 MỨC (`G2-AC06`, CHỜ `CKPA-106`)

Nhóm **5 thành viên đại diện Bên Mua** (100% Purchaser, ZERO `S1–S5`) đã chốt sẵn lịch họp tập trung ngay khi `[S4]` bàn giao `CKPA-106`:
- **U1:** `[P4] Ngô Thị Trà My` (Chuyên viên Thương mại / Lead CSKH — `p4-tra-my`, `reader`)
- **U2:** `[P1] Vắn Mỹ Vân` (Giám đốc Dự án / Purchaser Sponsor — `p1-my-van`, `policy_owner`)
- **U3:** `[P2] Trương Đình Hữu Tài` (Trưởng phòng Quản lý Chính sách Thương mại — `p2-huu-tai`, `policy_owner`)
- **U4:** `[P3] Trần Chí Kha` (Data Steward / Quản trị Tri thức — `p3-chi-kha`, `steward`)
- **U5:** `[P5] Nguyễn Anh Khoa` (Cán bộ An toàn Dữ liệu & Privacy Officer — `p5-anh-khoa`, `administrator`)

### Thang đo 4 mức & Tiêu chuẩn chấp nhận (RFP Mục 8 & `CKPA-111`)
- **Mức 4 (Dùng ngay, 0% chỉnh sửa)** và **Mức 3 (Chỉnh sửa nhỏ <= 20% từ)** được tính là Hữu ích; **Mức 2 (> 20% chỉnh sửa)** và **Mức 1 (Sai lệch)** không đạt.
- **Tỷ lệ Hữu ích (Usefulness Rate):** >= 80.0% trên toàn bộ mẫu số (bắt buộc giữ nguyên `100%` các ca `HOLD` / `Conflict Hold` trong mẫu số theo quy định RFP Mục 8 & bảng đối soát `CKPA-111`).
- **Tỷ lệ Ảo giác không căn cứ (Unsupported Hallucination):** <= 5.0% trên các ca `Unanswerable`.
- **Phân bổ 100 ca Sealed trong `5_rep_users_usefulness_evaluation.csv`:** `POL-001` (52 ca), `POL-002` (24 ca), `POL-003` (24 ca) — hiện giữ nguyên `PENDING_S4_OUTPUT` / `BLOCKED_AWAITING_CKPA106`.

---

## 3. PHẦN B — KẾT QUẢ THỰC THI LIVE DIỄN TẬP MANUAL FALLBACK (`G2-AC08` / `OPS 05` & `KNW 05`)

### 3.1. Tổng hợp Đối chiếu 2 Đợt Diễn tập Live trên `v0.3.7-g2-rc` (`main @ f1e5119`)

| Hạng mục kiểm chứng (`OPS 05` / `KNW 05`) | Đợt 1 — `[S5]` Backend API (`21:13:23 – 21:13:25`) | Đợt 2 — `[P4]` + 5 Rep Users API & UI (`23:18 – 23:22`) | Tiêu chuẩn G2 | Kết quả |
|---|---|---|---|:---:|
| **Pre-check cô lập (`SEC 04/06`)** | `/health` HTTP 200; `isolated_from_production=True`; 4/4 lớp isolation `True`; `llm_allow_training=False` | `/health` HTTP 200 (`db=ok, redis=ok`); `isolated_from_production=True`; `llm_allow_training=False` | 100% cô lập | **PASS** |
| **Bước 1 — Bật Emergency Disable (`OPS 05`)** | `0.0072s` (`disabled=True`) | API `44.91ms` (`disabled=True`) + UI `/admin` xác nhận 2 bước (`CKPA-110_UI_01`, badge `Đang tạm khóa`) | `< 5s` SLA | **PASS** |
| **Phiên đồng thời 5/5 Rep Users (`U1..U5`)** | 5/5 phiên hoạt động đồng thời (`U1..U5`) | 5/5 phiên hoạt động đồng thời (`U1..U5`) | Đủ 5/5 Rep Users | **PASS** |
| **Bước 2a — Fail-Closed `/api/v1/answer` khi AI tắt** | 5/5 trả HTTP 200 `status=hold`, `llm_calls_used=0`, `citations=0` | API 5/5 trả `status=hold` (`40.1–107.9ms`, `citations=0`) + UI `/chat` (`ANS-488BBA58AD`, `0.07s`, `CKPA-110_UI_02`) | 100% Fail-Closed `0` LLM call | **PASS** |
| **Bước 2b — Tra cứu thủ công CSV & `/evidence`** | `U1 (reader)`: `75x21` passages & `26x23` CF (`100% effective`); `U2..U5`: `96x21` & `40x23` | `U1 (reader)`: `75x21` passages & `26x23` CF; `U2..U5`: `96x21` & `40x23` + UI `/evidence` tìm `chiết khấu` trả 5 trích đoạn (`CKPA-110_UI_03`) | Đúng RBAC & sẵn sàng offline | **PASS** |
| **Bước 3 — Local Referral 3 trạng thái (`KNW 05`)** | 5/5 tạo HTTP 201 (`REF-0B47E9E20E`..`REF-9D025881B8`, `6.92–9.58ms`); `P2` đóng 3 trạng thái `REF-0B47E9E20E` | 5/5 tạo HTTP 201 (`REF-5EB9011695`..`REF-9B5E93B0B0`, `20.1–40.2ms`); `P2` đóng `REF-5EB9011695` (`referred -> owner_responded -> closed`) & phản hồi `REF-797102B509` trên UI (`CKPA-110_UI_04..05`) | 100% tạo & chuyển đủ 3 trạng thái | **PASS** |
| **Bước 4 — Khôi phục & Đối soát Audit** | Tắt trong `0.0075s` (`disabled=False`), `/health` HTTP 200, ghi Audit `ops05.emergency_disable`, dọn 5 phiếu tạm | API tắt trong `11.38ms` (`disabled=False`, tổng API `2.028s`) + UI `/admin` khôi phục `Đang hoạt động` (`23:22 VN`, `CKPA-110_UI_06`) | `< 5s` SLA, RTO `< 15 phút` | **PASS** |

### 3.2. Chi tiết 5/5 Purchaser Rep Users Thực hành Trong Phiên Diễn tập Đợt 2 (`23:18 – 23:22 VN`)

| Rep User | Tài khoản (`role`) | Fail-Closed `/answer` (`status=hold`, `0` citations) | Tải CSV thủ công (`passages` / `CF`) | Phiếu Local Referral tạo khi AI tắt | Xác nhận 3 trạng thái `KNW 05` |
|---|---|---|---|---|---|
| **U1** Ngô Thị Trà My | `p4-tra-my` (`reader`) | `ANS-B4FA67CE7F` (`62.7ms`) + UI `ANS-488BBA58AD` (`0.07s`) | `75x21` / `26x23` (`100% effective`) | `REF-5EB9011695` (`HTTP 201`, `25.0ms`) | `P2` chuyển `owner_responded -> closed` (`Đã đóng`) |
| **U2** Vắn Mỹ Vân | `p1-my-van` (`policy_owner`) | `ANS-7C89DB969D` (`40.6ms`) | `96x21` / `40x23` | `REF-797102B509` (`HTTP 201`, `21.6ms`) | `P2` chuyển `owner_responded` trên UI (`23:21 VN`) |
| **U3** Trương Đình Hữu Tài | `p2-huu-tai` (`policy_owner`) | `ANS-BFDEE7B3FC` (`107.9ms`) | `96x21` / `40x23` | `REF-42D7EA6A55` (`HTTP 201`, `40.2ms`) | Hiển thị đầy đủ trong hàng đợi `/referrals` |
| **U4** Trần Chí Kha | `p3-chi-kha` (`steward`) | `ANS-910D90300A` (`93.0ms`) | `96x21` / `40x23` | `REF-BE8929FB2A` (`HTTP 201`, `20.1ms`) | Hiển thị đầy đủ trong hàng đợi `/referrals` |
| **U5** Nguyễn Anh Khoa | `p5-anh-khoa` (`administrator`) | `ANS-EB10BA610D` (`40.1ms`) | `96x21` / `40x23` | `REF-9B5E93B0B0` (`HTTP 201`, `24.7ms`) | Hiển thị đầy đủ trong hàng đợi `/referrals` |

---

## 4. KẾT LUẬN & KẾ HOẠCH CHỐT ĐÓNG `CKPA-110`

1. **Phần B (`G2-AC08` / `OPS 05` & `KNW 05` — Manual Fallback Drill):** **ĐẠT 100% (`LIVE_EXECUTED_PASS`)** trên bản chốt cuối **`v0.3.7-g2-rc`** (`main @ f1e5119`), có đầy đủ bằng chứng chạy thực tế No-Mock của cả `[S5]` (API) và `[P4]` + 5 Purchaser Rep Users (API 5/5 đồng thời + 7 ảnh chụp UI thực địa), thời gian bật/tắt khẩn cấp `< 50ms` (`<< 5s` SLA) và thời gian chuyển đổi dự phòng `RTO << 15 phút`.
2. **Phần A (`G2-AC06` — Usefulness >= 80% trên 100 Sealed):** Giữ nguyên trạng thái **`PENDING_S4_OUTPUT` / `BLOCKED_AWAITING_CKPA106`** (và giữ thẻ Jira `CKPA-110` ở **`In Progress`**) đúng nguyên tắc No-Mock & Chinese Wall. Ngay khi `[S4]` Phạm Quý Hải bàn giao `sanitized output` của `CKPA-106`, `[P4]` sẽ kích hoạt ngay phiên chấm độc lập 5 Purchaser Rep Users (`P1–P5`, ZERO `S1–S5`), đối chiếu `CKPA-111` và mở PR hoàn tất cuối cùng để đóng `CKPA-110`.
