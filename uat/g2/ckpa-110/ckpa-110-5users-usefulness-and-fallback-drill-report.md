# HỒ SƠ CHẤM HỮU ÍCH 5 PURCHASER REP USERS & BIÊN BẢN DIỄN TẬP MANUAL FALLBACK LIVE (`v0.3.7.8-g2-rc` + `Errata v2.2` — HƯỚNG B)
## NHIỆM VỤ `CKPA-110` (TIÊU CHÍ GATE G2: `G2-AC06`, `G2-AC08` | RFP MỤC 8, 9, 11)

---

### THÔNG TIN THEO DÕI VÀ TRUY VẾT
- **Mã công việc Jira:** `CKPA-110` *(phụ thuộc `CKPA-109` Done, `CKPA-106` Done theo Hướng B; mở khóa `CKPA-111`)*
- **Tiêu đề công việc:** `[G2][Mục8] 5 NSD chấm Hữu ích >=80% & Drill Fallback`
- **Ngày cập nhật chốt Hướng B:** `2026-12-17`
- **Mã Tiêu chí Gate G2:**
  - `G2-AC06` (*Phần A — Usefulness >= 80%, Unsupported Hallucination <= 5% trên 100 Sealed*): **`NULL / DEFERRED` THEO HƯỚNG B (NO-MOCK)** — Ghi nhận minh bạch trạng thái `null / deferred` trên `sealed_100` theo Written Scope Waiver (`[P5]` `#10651`, `[P1]` `#10652`/`#10653`, `[S1]` `#10655`/`#10658`, `Layer B = HOLD`, `0` điểm giả lập); đối chiếu E2E thực tế trên các ca non-sealed qua **`CKPA-93`** (`Done`, `40/40` Val live, `33/40 = 82.5% >= 80%`) và **`CKPA-110` Phần B** (`5/5` Rep Users), tiếp tục giám sát E2E trong 20 ngày Pilot G3.
  - `G2-AC08` (*Phần B — Diễn tập Manual Fallback `OPS 05` & `KNW 05`*): **`APPROVED 100%` (`LIVE_EXECUTED_PASS` `2026-12-10`)** — Đã được phê duyệt đầy đủ bởi `[P3]` (`#10500`, PR #94 `develop @ 74c972b`), `[S1]` (`#10504`) và `[P1]` PO/Sponsor (`#10508`).
- **Căn cứ RFP:** Mục 8 (`Usefulness >= 80%`, `Unanswerable <= 5%`, giữ `100%` ca `HOLD` trong mẫu số), Mục 9 (`G2 Fallback Ready`), Mục 11 (Separation of Duties — 5 Purchaser Rep Users `P1–P5`, ZERO `S1–S5` chấm điểm), `KNW 01`, `KNW 05`, `OPS 05`.
- **Nhánh Git (Purchaser Repo):** `uat/CKPA-110-sync-option-b-v0378-errata-v22` *(Base: `develop`; bản Phần B trước đó: PR #94 `develop @ 74c972b`)*
- **Người chủ trì nhóm 5 Rep Users (Assignee):** `[P4] Ngô Thị Trà My` (Staff Users Representative — tài khoản `p4-tra-my` / `tra.my@songnhat.vn`, quyền `reader`)
- **Người phối hợp (Collaborators):** `[S4] Phạm Quý Hải` (Quality Lead / Giám sát độc lập), `[S5] Nguyễn Ngọc Duy` (Operations / Kỹ sư diễn tập Fallback), `[P2] Trương Đình Hữu Tài` (Policy Owner #1). *(Tuyệt đối ZERO `S1/S2/S3` tham gia chấm điểm Phần A).*
- **Mốc đóng băng đối chiếu cuối G2 (Hướng B):**
  - **Target Build:** Supplier **`v0.3.7.8-g2-rc`** (`main @ 05afd7cad0f635489ba3ebe3cfbc69566db5567a`)
  - **Dataset Niêm phong:** **`Errata v2.2`** (`sealed-eval-repo @ 3d9f70666cb3bedce55076be75473d83c8dc8c85`, `CKPA-100` & `CKPA-106` `Done`, `O1 = OFF`, `Layer B = HOLD`)
  - **Baseline kiểm chứng live Phần B (`2026-12-10`):** Commit `f1e51191203e9142bf54148af5a2fb0da2d241b1` *(tại thời điểm chạy là `v0.3.7-g2-rc`, sau re-tag thành `v0.3.6.1-g2-rc`; kết quả kiểm chứng cơ chế `OPS 05` & `KNW 05` đã được `[P1]` xác nhận hợp lệ tại `#10508`)*.

---

### HỒ SƠ BẰNG CHỨNG ĐÍNH KÈM (`uat/g2/ckpa-110/`)
- **Phần A — Bảng khung chấm Usefulness 100 Sealed (No-Mock — `null / deferred` theo Hướng B):**
  - [5_rep_users_usefulness_evaluation.csv](./5_rep_users_usefulness_evaluation.csv) (`100/100` dòng ở trạng thái `NULL_DEFERRED_OPTION_B` / `DEFERRED_OPTION_B_LAYER_B_HOLD`, `0` điểm giả lập, giữ nguyên `100%` ca `HOLD` trong khung mẫu số)
  - **Đối chiếu E2E non-sealed (`CKPA-93`, `Done`, PR #93 `develop @ 647fcf7`):** [ckpa-93-vn01-workspace-ux-validation-report.md](../ckpa-93/ckpa-93-vn01-workspace-ux-validation-report.md) & [40_val_workspace_ux_evaluation.csv](../ckpa-93/40_val_workspace_ux_evaluation.csv) (`40/40` ca Validation live, `33/40 = 82.5% >= 80%`)
- **Phần B — Bằng chứng chạy live Diễn tập Manual Fallback (`OPS 05` & `KNW 05`, `APPROVED 100%` `#10508`):**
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

## 1. BỐI CẢNH, NGUYÊN TẮC NO-MOCK & PHẠM VI HƯỚNG B CỦA `CKPA-110`

Căn cứ **RFP Mục 8, Mục 9, Mục 11**, Written Scope Waiver Hướng B (`[P5]` `#10651`, `[P1]` `#10652`/`#10653`), quyết định đóng `CKPA-100`/`CKPA-106` (`[S1]` `#10655`) và chỉ đạo mở khóa `CKPA-110` (`[S1]` `#10658`, ngày `17/12/2026`):
1. **Phần A (`G2-AC06` — Usefulness >= 80% trên 100 Sealed | Phạm vi Hướng B):**
   - `CKPA-106` đã chính thức **`Done` theo Hướng B** trên bản đóng băng **`v0.3.7.8-g2-rc`** (`05afd7ca`) + **`Errata v2.2`** (`3d9f706`): nghiệm thu Layer A (`retrieval_only`, `--network none`, `0` Egress) đạt **`sealed_100` `Recall@5 = 95.00%`** (`95/100`, `MRR = 0.8768`, `CC = 0`) và **`challenges_80` `Recall@5 = 95.31%`** (`61/64`, `Hit@8 = 100.00%`, `CC = 0`); đồng thời giữ **`Layer B = HOLD`** (không chạy LLM generator trên `sealed_100` nhằm bảo toàn tuyệt đối `--network none` / `0` Egress trong giới hạn phần cứng host `HAI`).
   - Tuân thủ tuyệt đối **No-Mock & Chinese Wall**: toàn bộ `100/100` dòng trong `5_rep_users_usefulness_evaluation.csv` được cập nhật minh bạch sang trạng thái **`NULL_DEFERRED_OPTION_B` / `DEFERRED_OPTION_B_LAYER_B_HOLD`** (`Usefulness` và `Unsupported Hallucination` trên `sealed_100` là **`null / deferred`**), tuyệt đối không tự điền điểm giả lập và không lưu bản rõ `100 Sealed` trong repo Bên Mua.
   - **Đối chiếu E2E thực tế trên tập non-sealed & kế hoạch Pilot G3:** Thay cho dữ liệu Layer B chưa chạy trên `sealed_100`, mức độ hữu ích và vận hành thực tế của người dùng đại diện được đối chiếu trực tiếp qua **`CKPA-93`** (`Done`, `40/40` ca Validation live đạt **`33/40 = 82.5% >= 80%`**) và **`CKPA-110` Phần B** (`5/5` Rep Users), đồng thời đưa chỉ số `Usefulness` E2E vào theo dõi định kỳ trong 20 ngày Pilot G3.
2. **Phần B (`G2-AC08` — Diễn tập Manual Fallback `OPS 05` & `KNW 05`):**
   - Đã được `[S5]` và `[P4]` cùng nhóm 5 Purchaser Rep Users (`U1..U5`) thực thi live 100% (No-Mock) ngày `2026-12-10` trên commit `f1e5119` (nay re-tag `v0.3.6.1-g2-rc`), merge sạch qua PR #94 (`develop @ 74c972b`, CI `2/2 PASS`) và đã được **`[P3]` (`#10500`), `[S1]` (`#10504`) và `[P1]` (`#10508`) APPROVED 100%**.

---

## 2. PHẦN A — ĐỐI CHIẾU USEFULNESS NON-SEALED & TRẠNG THÁI `NULL / DEFERRED` TRÊN `SEALED_100` (`G2-AC06` — HƯỚNG B)

Nhóm **5 thành viên đại diện Bên Mua** (100% Purchaser, ZERO `S1–S5`):
- **U1:** `[P4] Ngô Thị Trà My` (Chuyên viên Thương mại / Lead CSKH — `p4-tra-my`, `reader`)
- **U2:** `[P1] Vắn Mỹ Vân` (Giám đốc Dự án / Purchaser Sponsor — `p1-my-van`, `policy_owner`)
- **U3:** `[P2] Trương Đình Hữu Tài` (Trưởng phòng Quản lý Chính sách Thương mại — `p2-huu-tai`, `policy_owner`)
- **U4:** `[P3] Trần Chí Kha` (Data Steward / Quản trị Tri thức — `p3-chi-kha`, `steward`)
- **U5:** `[P5] Nguyễn Anh Khoa` (Cán bộ An toàn Dữ liệu & Privacy Officer — `p5-anh-khoa`, `administrator`)

### 2.1. Thang đo 4 mức & Quy tắc Mẫu số (RFP Mục 8 & `CKPA-111`)
- **Mức 4 (Dùng ngay, 0% chỉnh sửa)** và **Mức 3 (Chỉnh sửa nhỏ <= 20% từ)** được tính là Hữu ích; **Mức 2 (> 20% chỉnh sửa)** và **Mức 1 (Sai lệch)** không đạt.
- **Tỷ lệ Hữu ích (Usefulness Rate):** >= 80.0% trên toàn bộ mẫu số (bắt buộc giữ nguyên `100%` các ca `HOLD` / `Conflict Hold` trong mẫu số theo quy định RFP Mục 8 & bảng đối soát `CKPA-111`).
- **Tỷ lệ Ảo giác không căn cứ (Unsupported Hallucination):** <= 5.0% trên các ca `Unanswerable`.
- **Phân bổ 100 ca Sealed trong `5_rep_users_usefulness_evaluation.csv`:** `POL-001` (52 ca), `POL-002` (24 ca), `POL-003` (24 ca) — giữ nguyên 100 dòng với trạng thái **`NULL_DEFERRED_OPTION_B` / `DEFERRED_OPTION_B_LAYER_B_HOLD`** (0 điểm giả lập).

### 2.2. Bảng Tổng hợp Đối chiếu `G2-AC06` theo Hướng B (`v0.3.7.8-g2-rc` + `Errata v2.2`)

| Phạm vi / Nguồn dữ liệu | Mốc build & Bộ dữ liệu | Kết quả thực tế đã đo (No-Mock) | Trạng thái & Căn cứ quản trị |
|---|---|---|---|
| **Non-sealed E2E (`CKPA-93` — 40 ca Validation)** | `v0.3.7-g2-rc` (`f1e5119`, PR #93 `develop @ 647fcf7`, `O1 = OFF`) | **`33/40` (`82.5% >= 80%`)** đạt kỳ vọng nghiệp vụ (`31/40` `answered_with_conditions` đạt `100%` chuẩn `105–193` từ; `2/40` `PASS_EXPECTED_HOLD` đúng `ANS 07`; `7/40` fail-closed `0` bịa đặt); điểm tự nhiên tiếng Việt `4.28/5.0` (40 ca) / `4.55/5.0` (33 ca đạt); `0` lỗi `VN 01`; `p95 = 3.15s <= 25s` | **`DONE / PASS`** (`CKPA-93` đã đóng, đối chiếu E2E non-sealed theo `#10658`) |
| **Non-sealed Live Workspace (`CKPA-110` Phần B — 5/5 Rep Users)** | `f1e5119` (`v0.3.6.1-g2-rc`, PR #94 `develop @ 74c972b`) | `5/5` Purchaser Rep Users (`U1..U5`) thao tác đồng thời `/answer` fail-closed `status=hold` (`0` citations), tải CSV dự phòng đúng RBAC, tra cứu `/evidence` và hoàn tất `5/5` phiếu `Local Referral` (`KNW 05` đủ 3 trạng thái), RTO `2.028s << 15 phút` | **`APPROVED 100%`** (`[P3]` `#10500`, `[S1]` `#10504`, `[P1]` `#10508`) |
| **Sealed Layer A (`CKPA-106` — `100 Sealed` & `80 Challenges`)** | **`v0.3.7.8-g2-rc`** (`05afd7ca`) + **`Errata v2.2`** (`3d9f706`, `--network none`, `0` Egress) | `sealed_100`: **`Recall@5 = 95.00%`** (`95/100`, `MRR = 0.8768`, `CC = 0`); `challenges_80`: **`Recall@5 = 95.31%`** (`61/64`, `Hit@8 = 100.00%`, `CC = 0`); `0%` Raw Data / `0%` PII | **`DONE / PASS`** (`CKPA-106` đã đóng theo Hướng B `#10655`) |
| **Sealed Layer B (`CKPA-110` Phần A — `Usefulness` & `Unsupported` trên `sealed_100`)** | `v0.3.7.8-g2-rc` (`05afd7ca`) + `Errata v2.2` (`3d9f706`) — `5_rep_users_usefulness_evaluation.csv` (`100/100` dòng) | **`null / deferred`** (`0` điểm giả lập; giữ nguyên `100%` ca `HOLD` trong khung mẫu số) | **`DEFERRED_OPTION_B_LAYER_B_HOLD`** (Written Scope Waiver `[P5]` `#10651`, `[P1]` `#10652`/`#10653`, `[S1]` `#10658`; giám sát tiếp ở Pilot G3) |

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

## 4. KẾT LUẬN & CHỐT ĐÓNG `CKPA-110` THEO HƯỚNG B (`2026-12-17`)

1. **Phần B (`G2-AC08` / `OPS 05` & `KNW 05` — Manual Fallback Drill):** **ĐẠT 100% & ĐÃ APPROVED (`#10500`, `#10504`, `#10508`)** với đầy đủ bằng chứng chạy thực tế No-Mock của cả `[S5]` (API) và `[P4]` + 5 Purchaser Rep Users (`U1..U5`, API 5/5 đồng thời + 7 ảnh chụp UI thực địa trên commit `f1e5119` / `v0.3.6.1-g2-rc`), thời gian bật/tắt khẩn cấp `< 50ms` (`<< 5s` SLA) và thời gian chuyển đổi dự phòng `RTO = 2.028s << 15 phút`.
2. **Phần A (`G2-AC06` — Usefulness >= 80% trên 100 Sealed | Phạm vi Hướng B):** Đồng bộ đầy đủ mốc chốt **`v0.3.7.8-g2-rc`** (`05afd7ca`) + **`Errata v2.2`** (`3d9f706`):
   - Ghi nhận minh bạch `Usefulness` & `Unsupported Hallucination` trên `sealed_100` ở trạng thái **`null / deferred`** trong `5_rep_users_usefulness_evaluation.csv` (`100/100` dòng `NULL_DEFERRED_OPTION_B` / `DEFERRED_OPTION_B_LAYER_B_HOLD`, `0` điểm giả lập) theo Written Scope Waiver Hướng B (`[P5]` `#10651`, `[P1]` `#10652`/`#10653`, `[S1]` `#10655`/`#10658`, `Layer B = HOLD`).
   - Đối chiếu kết quả E2E thực tế trên các ca non-sealed qua **`CKPA-93`** (`Done`, `33/40 = 82.5% >= 80%`, `0` lỗi bịa trích dẫn, `p95 = 3.15s`) và **`CKPA-110` Phần B** (`5/5` Rep Users), tiếp tục giám sát chỉ số E2E trong 20 ngày Pilot G3.
3. **Điều kiện đóng thẻ & mở khóa `CKPA-111`:** Hồ sơ `CKPA-110` đã đồng bộ đầy đủ Phần A (Hướng B, No-Mock) và Phần B (`APPROVED 100%`), sẵn sàng để `[P3]` / `[P1]` review & merge PR vào `develop` (CI Guardrails `2/2 PASS`) và chuyển **`CKPA-110` -> `Done`**, mở khóa chốt **`CKPA-111`** cho `[P3]`.
