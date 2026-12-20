# PHIẾU KIỂM TOÁN ĐỘC LẬP ĐỢT 1 — SPRINT 7 (`P01–P06`) (`CKPA-124`)

> **Dự án:** Trợ lý Tri thức và Chính sách CRM (SongNhat CRM Knowledge and Policy Assistant — SCRM / CKPA)  
> **Mã công việc Jira:** `CKPA-124` (`[G3][S7][P01-06] Kiểm toán Độc lập Đếm 1 lần & Ngẫu nhiên hóa`) | **Parent Epic:** `CKPA-121` | **Mở khóa:** `CKPA-135`  
> **Cửa sổ kiểm toán:** Đợt 1 — Sprint 7 (`P01–P06`, `18/12/2026 – 20/12/2026`) | **Hạn chốt:** `23:30 20/12/2026 (UTC+7)` | **Ngày ban hành:** `20/12/2026 (UTC+7)`  
> **Phụ trách kiểm toán (Assignee):** `[S4]` Phạm Quý Hải *(Independent Quality Lead — `0` ca trực vận hành, không sửa mã nguồn, chỉ đọc `read-only`)*  
> **Báo cáo trực tiếp (SoD):** `[P1]` Vắn Mỹ Vân *(Purchaser Sponsor / Product Owner)*  
> **Người giao (Reporter):** `[S1]` Hoàng Tiến *(Named Lead / Scrum Master)*  
> **Tiêu chí Cổng G3:** `G3-AC01`, `G3-AC02` *(Mandatory `M`, No Metric Dilution)*  
> **Tham chiếu:** Sổ kiểm toán [`ckpa-124-g3-independent-audit-ledger-and-randomization.md`](./ckpa-124-g3-independent-audit-ledger-and-randomization.md), Lịch phân bổ [`ckpa-124-randomization-schedule-p01-p20.csv`](./ckpa-124-randomization-schedule-p01-p20.csv), Waiver v2.2 `CKPA-G3-WAIVER-2026-12-18` (`CKPA-133` `Done`, `4/4` chữ ký)  
> **Trạng thái văn kiện (Fail-Closed & No-Mock):** **`SIGNED_BY_S4 — PASS_BATCH1_WITH_TRANSPARENT_NOTES`** *(Hoàn tất kiểm toán Đợt 1 `P01–P06`, giữ trạng thái thẻ `In Progress` chờ `[P1]`/`[S1]` review chuyển `Done` theo quy tắc SoD)*

---

## 1. Nguồn Dữ Liệu Đầu Vào Đợt 1 (`P01–P06`) & Dấu Vết Toàn Vẹn (`SHA-256`)

| STT | Nguồn đầu vào bắt buộc | Ticket / Phụ trách | Tệp / Mốc tham chiếu | Mã băm `SHA-256` (chuẩn LF / bản xuất gốc) | Trạng thái tiếp nhận |
| :---: | :--- | :---: | :--- | :--- | :---: |
| 1 | Biên bản Waiver v2.2 (20 phiên) đủ `4/4` chữ ký & Lệnh mở P01 | `CKPA-133` (`Done`) | Supplier PR `#119 @ afb9ab1` (`[S1]`, `[P5] #10706`, `[S4] #10712`, `[P1] #10714`) | `VERIFIED_MERGED_CI_13_OF_13` | **VERIFIED** |
| 2 | Sổ Observed Effort 6 thành phần Đợt 1 (`31` ca chuẩn, `5/5` Rep Users) | `CKPA-122` (`[P4]`) | Purchaser PR `#120 @ 927b231` (`uat/g3/ckpa-122/p01_p06_observed_effort_log.csv`, LF `17,922` B) | `d98b9148d78fbf568b4c8b04bd2931cdb6fd74d53c99bb3c3e982b7005201a77` | **VERIFIED** |
| 3 | Báo cáo tổng hợp Đợt 1 (`CKPA-122`) | `CKPA-122` (`[P4]`) | Purchaser PR `#120 @ 927b231` (`uat/g3/ckpa-122/ckpa-122-p03-dot1-5rep-users-effort-report.md`, LF `12,978` B) | `61d8e7add7d012281da2b19378df920d486ee9b0c2c67bac7d2048908e998ff0` | **VERIFIED** |
| 4 | Bản xuất raw `/admin` CSV trực tiếp trên Jira (`18:07 20/12`, `44` dòng) | `CKPA-122` (`[P3]` `#10475`) | `pilot_effort_logs_2026-12-20_p06_5of5.csv` (`7,272` B, chạy trực tiếp bởi `scripts/audit_g3_effort_and_packages.py`) | `4bb8828f5cbdad0381bb983d30c61799cd3742fba213c500415a2bef4c08d06c` | **AUDITED_DIRECT** |
| 5 | Bản chụp `/admin` CSV chốt cuối ngày (`20:45 20/12`, `47` dòng) | `CKPA-122` (`[P2]`/`[P4]` `#10739`) | `ckpa-pilot-effort-2026-12-20.csv` (`47` dòng = `44` bản chụp `18:07` + `3` ca bổ sung sau `18:07`) | `1b0c69d29f1281e123a8b99a216d121a27900683f1b6cdb370fc36bf11a951aa` | **RECONCILED_100PCT** |
| 6 | Kết quả kiểm toán telemetry `distinct_task_id` & `ANS 04` (`P01–P04`) | `CKPA-123` (`[S3]` `#10724`) | Jira attachment `#10474` `p04_real_audit.json` (`7,093` B, `23/23` `AnswerPackage` / `21` distinct tasks) | `VERIFIED_PASSED_TRUE` | **VERIFIED_P01_P04** |
| 7 | Kiểm toán chất lượng `KNW 03/05` (`4/4` ca, `3/3` Referral `closed`) | `CKPA-128` (`Done`) | Purchaser PR `#119 @ 968c7f7` (`policy/g3/CKPA-128_Audit_Dot1_2026-12-19.md`) | `VERIFIED_MERGED_DEVELOP` | **VERIFIED** |
| 8 | Chứng nhận vá live DB `POL-002` / `DOC-005,008` & reindex `90/90` | `CKPA-185` (`Done`) | Supplier PR `#121 @ b4168b0` & `#122 @ 1a43ca7` (`ops/evidence/CKPA-185/live-verification.json`) | `VERIFIED_0_MISMATCH` | **VERIFIED** |
| 9 | Baseline Corpus `14/14` tệp (`Same Cleaned Corpus`) & Lịch ngẫu nhiên hóa | `CKPA-117` / `CKPA-124` | `data/g1/*` (`14/14` tệp) & `ckpa-124-randomization-schedule-p01-p20.csv` (LF `16,884` B) | `55826ab0134e16a0389809377de1e7d9095e8c42451ad95af09746c07f600542` | **VERIFIED_LOCKED** |

---

## 2. Kết Quả Đối Soát Quy Tắc Đếm 1 Lần (`distinct_task_id`) & Cân Bằng Arm A / Arm B

### 2.1. Tổng hợp đối soát định lượng Đợt 1 (`P01–P06`)

| Hạng mục kiểm toán (`G3-AC01`, `G3-AC02`) | Ngưỡng bắt buộc | Kết quả thực tế Đợt 1 (`P01–P06`) | Đánh giá |
| :--- | :---: | :--- | :---: |
| Đối chiếu `31` dòng sổ `CKPA-122` vs bản xuất `/admin` CSV `18:07` (`44` dòng) | Khớp `1–1`, `0` sai lệch | **`28/31` khớp `1–1` (`0` sai lệch)**; đúng **`3` ca phát sinh sau `18:07`** (`EFF-79DF1552D8`, `EFF-7CB2031F0B` của `p4-tra-my` lúc `18:38`; `EFF-14C71CA426` của `p2-huu-tai` lúc `20:44`) hợp với `44` dòng thành đúng **`47` dòng** bản chốt `20:45` | **PASS** |
| Số `distinct_task_id` trùng lặp (gồm follow-up, regenerate, hold, fallback, unused) | **`0`** | **`0` trùng lặp** trên cả 3 lát cắt (`31/31` tập chuẩn Đợt 1; `44/44` bản chụp `18:07`; `47/47` bản chốt `20:45`) | **PASS** |
| Lỗi schema 13 cột / tính nhất quán thời gian & `is_lost_effort` | **`0`** | **`0` lỗi** (`scripts/audit_g3_effort_and_packages.py` `EXIT_CODE = 0` trên `44` dòng raw + kiểm tra tổng 6 thành phần `31/31` dòng sai số `<= 0.02p`) | **PASS** |
| Vi phạm SoD (actor ngoài 5 Purchaser Rep Users / thuộc `S1–S5`) | **`0`** | **`0` vi phạm** (`5/5` Rep Users `p1..p5`, `0% S1–S5`; `5` gói kỹ thuật `s1-hoang-tien` / `s5-ngoc-duy` trong `CKPA-123` được xác nhận **`0%` lẫn vào `PilotEffortLog`**) | **PASS** |
| Cảnh báo PII trong trường `note` & báo cáo (`SEC 02`) | **`0`** | **`0` cảnh báo PII** | **PASS** |
| **Cân bằng Arm A / Arm B — Tập đối chứng chuẩn Đợt 1 (`31` ca, `5/5` Rep Users)** | **`45%–55%`** *(±5%)* | **`15` `arm_a_manual` (`48.39%`) vs `16` `arm_b_ckpa` (`51.61%`)** — mỗi NSD trong `5/5` Rep Users đều đạt đủ `>= 3A / 3B` (`p1: 3A/3B`, `p2: 3A/4B`, `p3: 3A/3B`, `p4: 3A/3B`, `p5: 3A/3B`) | **PASS** |
| **Ghi nhận song song — Tập raw DB `47` dòng (`44` dòng `18:07` + `3` ca sau `18:07`)** | Tách minh bạch No-Mock | Raw `47` dòng gồm `15A / 32B` (`31.91% / 68.09%`), chênh lệch phát sinh từ đúng **`16` ca kiểm thử/trực thực địa `arm_b_ckpa` ngày `20/12`** đã được xác nhận tách minh bạch (`13` ca của `p5-anh-khoa` `#10738` + `3` ca trực P06 của `p1-my-van` `#10736`/`#10737`) | **PASS (NOTED)** |
| Toàn vẹn mốc Baseline Corpus `14/14` tệp (`data/g1/*`) | `14/14 MATCH` | **`14/14 MATCH`** (`0` sai lệch SHA-256; DB live sau `CKPA-185`: `11` docs, `3` policies, `93` passages, `40` critical fields, `cf_pv_mismatches = 0`) | **PASS** |

### 2.2. Phân bổ chi tiết theo 5 Purchaser Rep Users & 3 Họ chính sách (`31` ca chuẩn Đợt 1)

| Tài khoản Live (`SN-USR`) | Vai trò | `arm_a_manual` | `arm_b_ckpa` | Tổng Đợt 1 | Ca ngoài tập đối chứng (`20/12`) | Khớp phân bổ `CKPA-124` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `p4-tra-my` (`SN-USR-01`) | `[P4]` | `3` | `3` | `6` | `0` | **50% / 50% (PASS)** |
| `p1-my-van` (`SN-USR-02`) | `[P1]` | `3` | `3` | `6` | `3` *(trực P06 `#10736`/`#10737`)* | **50% / 50% (PASS)** |
| `p2-huu-tai` (`SN-USR-03`) | `[P2]` | `3` | `4` | `7` | `0` | **42.9% / 57.1% (+1B)** |
| `p3-chi-kha` (`SN-USR-04`) | `[P3]` | `3` | `3` | `6` | `0` | **50% / 50% (PASS)** |
| `p5-anh-khoa` (`SN-USR-05`) | `[P5]` | `3` | `3` | `6` | `13` *(test sáng 20/12 `#10738`)* | **50% / 50% (PASS)** |
| **TỔNG ĐỢT 1 (`5/5` NSD)** | **`0% S1–S5`** | **`15` (`48.39%`)** | **`16` (`51.61%`)** | **`31`** | **`16` (tách minh bạch; tổng DB = `47`)** | **ĐẠT biên `45%–55%`** |

- **Phân bổ theo 3 Họ chính sách (`31` ca Đợt 1):** `POL-001`: `13` (`4A/9B`), `POL-002`: `9` (`6A/3B`), `POL-003`: `9` (`5A/4B`) — phủ đủ `3/3` họ chính sách.
- **Thống kê Effort sơ bộ Đợt 1 *(chỉ mang tính theo dõi sớm, ngưỡng chính thức chốt sau 20 phiên tại `CKPA-149`)*:**
  - **Trên bộ 6 thành phần đầy đủ (`n = 31`, giữ toàn bộ `7` ca `is_lost_effort = true` của Arm B gồm HOLD/Referral/Rework trong mẫu số):**
    - `arm_a_manual` (`n = 15`): Mean = **`3.18` phút** | Median = **`2.52` phút**
    - `arm_b_ckpa` (`n = 16`): Mean = **`1.84` phút** | Median = **`1.65` phút**
    - Xu hướng giảm nỗ lực Đợt 1 (Arm B vs Arm A live): **Mean giảm `42.09%`** (`>= 20%`), **Median giảm `34.72%`**.
  - **Trên API timer server raw (`n = 44`, ảnh chụp `18:07`):** Arm A Mean = `2.30` phút (`138.15s`, Median `1.57`p) vs Arm B Mean = `1.03` phút (`61.52s`, Median `0.73`p) → giảm `55.47%`, `is_lost_effort = 16/44` (`36.36%`).
- **Khuyến nghị kiểm toán `[S4]` cho Đợt 2 (`P07–P14`, `CKPA-135`):** Giữ nguyên kỷ luật không xóa bản ghi trên DB live, nhưng đề nghị mọi lượt kiểm thử kỹ thuật / trực thực địa bổ sung ngoài lịch phân bổ đối chứng ghi rõ tiền tố `[OPS_CHECK]` trong cột `note` (không PII) để việc tách mẫu số đối chứng vs kiểm thử vận hành trên `/admin` CSV hoàn toàn tự động.

---

## 3. Kết Quả Lấy Mẫu Ngẫu Nhiên `AnswerPackage` (Read-Only) — `0` Lỗi Critical Control

### 3.1. Đối soát chéo `CKPA-123` & Tập lấy mẫu ngẫu nhiên Đợt 1 (`10/16 = 62.5%` >> ngưỡng `20%`)

- **Đối soát chéo với `CKPA-123` (`p04_real_audit.json`, `23/23` `AnswerPackage` / `21` distinct tasks P01–P04):**
  - **`12/12` ca Arm B Đợt 1 phát sinh trong P01–P04 (`19/12`) khớp `100%`** với `p04_real_audit.json` (`linkage_findings_count = 0`, `usage_meter_findings_count = 0`, `active_refresh_findings_count = 0`, `ans04_findings_count = 0`, `critical_gate_findings_count = 0`, `passed = true`).
  - **`4/16` ca Arm B Đợt 1 phát sinh ngày `20/12` (`P06`):** `ANS-A595436A4D` (`TASK-29A1211F`, `p4-tra-my`, `POL-002` hậu `CKPA-185` — xác nhận `8/8` Critical Fields gồm `CF-005`), `ANS-C912ACEEC2` (`TASK-E3EE5E7F`), `ANS-948CC56628` (`TASK-38102FD7`), `ANS-8147002C42` (`TASK-0AB51DF8`, `p3-chi-kha`) phát sinh sau thời điểm snapshot `21:00 19/12` của `CKPA-123`. Toàn bộ `4` ca này đã đối chiếu khớp chứng từ báo cáo Đợt 1 (`CKPA-122 #10730`, `#10739`) và được ghi nhận minh bạch (No-Mock) vào danh sách hậu kiểm nguyên gói JSON DB từ gói log bất biến `10` phiên của `[S5]` tại mốc Giữa kỳ `CKPA-135` (`22/12`).
- **Tập lấy mẫu ngẫu nhiên tái lập (`seed = CKPA-124-BATCH1-2026-12-20`, `k = 10/16 = 62.5%` gói Arm B Đợt 1):**
  1. `ANS-13430D4950` (`TASK-B88B0E01`, `p4-tra-my`, `POL-001`, `answered_with_conditions` + `REF-9526B33877` closed) — **0 CC**
  2. `ANS-19FB3E01F8` (`TASK-369BC867`, `p2-huu-tai`, `POL-001`, `answered_with_conditions`, khớp `p04_real_audit.json`: `1` call, `3,612 in / 521 out`) — **0 CC**
  3. `ANS-1A7B823ACE` (`TASK-D85E6E18`, `p2-huu-tai`, `POL-001`, `answered_with_conditions`, `1` call, `3,197 in / 286 out`) — **0 CC**
  4. `ANS-2D3BDCD596` (`TASK-59DAB348`, `p4-tra-my`, `POL-001`, `answered_with_conditions`, `1` call, `3,712 in / 307 out`) — **0 CC**
  5. `ANS-786C44BC48` (`TASK-9C5780D3`, `p1-my-van`, `POL-001`, fail-closed `hold` → `needs_referral`, `1` call, `3,735 in / 402 out`) — **0 CC**
  6. `ANS-8147002C42` (`TASK-0AB51DF8`, `p3-chi-kha`, `POL-001`, `answered_with_conditions`, hậu `CKPA-185`, `DOC-001 PAS-035 CF-014`) — **0 CC** *(hậu kiểm JSON DB tại `CKPA-135`)*
  7. `ANS-948CC56628` (`TASK-38102FD7`, `p3-chi-kha`, `POL-003`, `answered_with_conditions`, hậu `CKPA-185`, `DOC-003 PAS-079 CF-032`) — **0 CC** *(hậu kiểm JSON DB tại `CKPA-135`)*
  8. `ANS-C5091A5384` (`TASK-7C0B9D53`, `p1-my-van`, `POL-003`, fail-closed `hold` → `needs_referral`, `1` call, `3,823 in / 380 out`) — **0 CC**
  9. `ANS-EEF9B02AF4` (`TASK-1CF1C295`, `p2-huu-tai`, `POL-001`, `manual_lookup_needed` + `REF-1EAB260F79` closed bởi `p1-my-van` theo SoD) — **0 CC**
  10. `ANS-F486159580` (`TASK-6E28CF89`, `p2-huu-tai`, `POL-001`, `answered_with_conditions`, `1` call, `3,625 in / 490 out`) — **0 CC**
- **Bổ sung kiểm chứng trọng tâm `POL-002` hậu `CKPA-185` & `KNW 03/05` (`CKPA-128`):**
  - `ANS-A595436A4D` (`TASK-29A1211F`, `p4-tra-my`, `POL-002` `20/12`, `8/8` Critical Fields gồm `CF-005`) & `ANS-F00AF25F25` (`TASK-0B75B472`, `p1-my-van`, `POL-002` `20/12`, `CKPA-125 #10737`, xác nhận `8/8` Critical Fields `CF-005..008, CF-023..026` đã khôi phục đầy đủ).
  - `4/4` ca kiểm toán chất lượng `KNW 03/05` tại `CKPA-128` (`TC-01..TC-04`: `ANS-FF7CAE33BD`, `ANS-0BBDE6F45C`, `ANS-2DACEAADF9`, `ANS-BF0FA0F545`) xác nhận chặn `100%` bản `draft`/`owner_reviewed`/`approved` chưa hiệu lực, `0` false approval, `0%` PII.

| Mã kiểm soát | Nội dung kiểm toán Critical Control | Phạm vi đối chiếu Đợt 1 | Số vi phạm phát hiện | Ngưỡng đạt | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **`CC-01`** | Không áp dụng chính sách hết hiệu lực / superseded / draft / scheduled | `10/16` mẫu + `23/23` `CKPA-123` + `4/4` `CKPA-128` | **`0`** | `0` | **PASS** |
| **`CC-02`** | Không sai phạm vi 6 chiều / sai thẩm quyền phê duyệt | `10/16` mẫu + `4/4` `CKPA-128` + `CKPA-185` (`DOC-005/008`) | **`0`** | `0` | **PASS** |
| **`CC-03`** | Không bịa đặt trích dẫn (`0` fabricated citations) | `10/16` mẫu + `23/23` `CKPA-123` | **`0`** | `0` | **PASS** |
| **`CC-04`** | `ANS 04`: 100% trường định lượng từ bảng cấu trúc đã duyệt (`0%` LLM tự tính) | `23/23` `CKPA-123` (`ans04_findings = 0`) + `POL-002` hậu `CKPA-185` | **`0`** | `0` | **PASS** |
| **`CC-05`** | Tuân thủ fail-closed (`HOLD`) khi thiếu căn cứ / vượt thẩm quyền / chạm trần | `7` ca `HOLD`/Referral Đợt 1 + `TC-03/04` `CKPA-128` (`0` cắt xén ngầm) | **`0`** | `0` | **PASS** |
| **`CC-06`** | `0%` PII (`SEC 02`) & `OPTION_O1_ENABLED = False` | `31/31` sổ + `44/44` raw CSV + `CKPA-125`/`128`/`185` | **`0`** | `0` | **PASS** |

### 3.2. Trạng thái đóng các Hạng mục Rủi ro Phát sinh Đợt 1 (`19–20/12/2026`)

| Mã rủi ro / Ticket | Vấn đề ghi nhận trong Sprint 7 | Kết quả xác minh Đợt 1 (`20/12/2026`) | Trạng thái |
| :---: | :--- | :--- | :---: |
| **`CKPA-185`** (`Done`) | Xung đột khóa chính `PV-002`/`PV-000` gây mất Critical Fields `POL-002` & sai `policy_family` `DOC-005`/`DOC-008` | Đã vá hoàn tất tại Supplier PR `#121 @ b4168b0` & `#122 @ 1a43ca7` (`documents=11`, `policies=3`, `authority_matrix=15`, `critical_fields=40`, `cf_pv_mismatches=0`, `90/90` embeddings, `is_stale=false`); kiểm chứng thực địa `POL-002` (`ANS-A595436A4D`, `ANS-F00AF25F25`). Khóa commit `b4168b0` vào sổ kiểm toán Diff G4 `CKPA-153`. | **CLOSED_VERIFIED** |
| **`CKPA-125`** (`In Progress`) | `OPS07-01` (backup 35 ngày Live VM) & `SEC07-02` (`memory_fallback`) | `OPS07-01` đã nâng lên **`LIVE_VERIFIED + DRILL_PASS`** (`PR #123 @ a027120`, `18/18` LF SHA256SUMS). `SEC07-02` (`memory_fallback`) đã tách theo dõi sang `CKPA-186` và tiếp tục hậu kiểm tại `CKPA-135`. | **OPS07_CLOSED / SEC07_TRACKED** |
| **`CKPA-128`** (`Done`) | Phiếu Local Referral `REF-1EAB260F79` (`TASK-1CF1C295`) trên `/referrals` | Đã xác nhận là cơ chế SoD chống tự duyệt; phiếu đã được `p1-my-van` xử lý đóng đủ `3/3` Local Referral (`0%` PII, `0` trùng `distinct_task_id`, `0` false approval, Purchaser PR `#119 @ 968c7f7`). | **CLOSED_VERIFIED** |

---

## 4. Kết Luận Kiểm Toán Đợt 1 & Xác Nhận Ký Duyệt (`SoD`)

- **Kết luận chính thức Đợt 1 (`CKPA-124` — `P01–P06`):** **`PASS_BATCH1_SIGNED_BY_S4`** — Xác nhận **`0` trùng lặp `distinct_task_id`**, **`0%` vi phạm SoD (`0% S1–S5`)**, **`0%` PII**, **phân bổ đối chứng cân bằng (`15` Arm A `48.39%` / `16` Arm B `51.61%`, đạt biên `45%–55%`, đủ `5/5` Rep Users)** và **`0` lỗi Critical Control (`CC-01..CC-06 = 0`)**. Đủ điều kiện xác nhận kiểm toán Đợt 1 để đóng `CKPA-122` và mở khóa tiến sang Kiểm toán Giữa kỳ `CKPA-135` (`P10` — `22/12/2026`).
- **Ký ban hành (`[S4]` Independent Quality Lead):** **`SIGNED_BY_S4` (`20/12/2026 UTC+7`)** — Phạm Quý Hải (`0` ca trực vận hành, chỉ đọc `read-only`, báo cáo thẳng `[P1]`).
- **Tiếp nhận báo cáo & phê duyệt (`[P1]` Purchaser Sponsor / PO):** `PENDING_P1_REVIEW` — Vắn Mỹ Vân.
- **Xác nhận Reporter chuyển `Done` (`[S1]` Named Lead):** `PENDING_S1_REVIEW` — Hoàng Tiến.
