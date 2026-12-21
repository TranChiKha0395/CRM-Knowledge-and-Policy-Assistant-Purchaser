# BÁO CÁO KIỂM TOÁN GIỮA KỲ (10/20 PHIÊN `P01–P10`), MẬT ĐỘ MẪU & TÓM TẮT TRÌNH BÀY MID-PILOT REVIEW `P11` (`CKPA-135`)

> **Dự án:** Trợ lý Tri thức và Chính sách CRM (SongNhat CRM Knowledge and Policy Assistant — SCRM / CKPA)  
> **Mã công việc Jira:** `CKPA-135` (`[G3][S8][P10] Kiểm toán Giữa kỳ (10/20 Phiên) & Mật độ mẫu`) | **Parent Epic:** `CKPA-121` | **Mở khóa:** `CKPA-136` (Họp Mid-Pilot Review & Retro P11 sáng `23/12/2026`)  
> **Cửa sổ kiểm toán:** Nửa đầu Pilot G3 — **10/20 Phiên (`P01–P10`, `18/12/2026 – 22/12/2026`)** | **Hạn chốt:** `23:30 22/12/2026 (UTC+7)`  
> **Phụ trách kiểm toán (Assignee):** `[S4]` Phạm Quý Hải *(Independent Quality Lead — `0` ca trực vận hành, chỉ đọc `read-only`, nhận gói log bất biến trực tiếp từ `[S5]`, không qua `[S2]/[S3]`)*  
> **Báo cáo trực tiếp (SoD):** `[P1]` Vắn Mỹ Vân *(Purchaser Sponsor / Product Owner)*  
> **Tiêu chí Cổng G3:** `G3-AC01`, `G3-AC03` *(Mandatory `M`, No Metric Dilution)*  
> **Tham chiếu:** Waiver v2.2 `CKPA-G3-WAIVER-2026-12-18` (`PR #119 @ afb9ab1`, `SIGNED_BY_S4 #10712`), Build `origin/develop @ 542f09b`, Sổ kiểm toán `CKPA-124`  
> **Trạng thái văn kiện (Fail-Closed & No-Mock):** **`DRAFT_PRE_EXECUTION — PENDING_P10_LIVE_DATA ([S5] immutable log & [P4] PilotEffortLog P01–P10)`**

---

## 1. Dấu Vết Tiếp Nhận Đầu Vào Giữa Kỳ (`P01–P10`) & Xác Minh Tuyến SoD

| STT | Nguồn đầu vào bắt buộc (10/20 phiên) | Phụ trách bàn giao | Tệp / Mốc tham chiếu | Mã băm `SHA-256` | Trạng thái |
| :---: | :--- | :---: | :--- | :--- | :---: |
| 1 | Gói telemetry & log bất biến 10 phiên đầu (nhận trực tiếp, không qua `[S2]/[S3]`) | `[S5]` Nguyễn Ngọc Duy | `PENDING_S5_P10_IMMUTABLE` | `PENDING` | `PENDING` |
| 2 | Nhật ký `PilotEffortLog` tích lũy `P01–P10` (`export.csv`) | `[P4]` Ngô Thị Trà My | `PENDING_P4_P10_CSV` | `PENDING` | `PENDING` |
| 3 | Tập xuất `AnswerPackage` nửa đầu Pilot (`P01–P10`) | `[S5]` / `[S3]` | `PENDING_P10_PACKAGES` | `PENDING` | `PENDING` |
| 4 | Báo cáo Kiểm toán PII (`SEC 02`), Sự cố `<= 4h` & `Annex C` (`CKPA-127`, bản chốt `P10`) | `[P5]` Nguyễn Anh Khoa | `PENDING_CKPA127` | `PENDING` | `PENDING` |
| 5 | Nền hạ tầng & telemetry `P01–P06` (`OPS 06`: `541/541 = 100%`, `OPS 08`: `55/1000` gói, `46/2000` calls, `0` sự cố `SEC 07`) | `CKPA-125` (`Done`) | Supplier PR `#123 @ e2e4c04` (`18/18` LF `SHA256SUMS.txt` đã xác minh) | `VERIFIED_18_OF_18` | **VERIFIED_P01_P06** |
| 6 | Diễn tập `SEC07-02` chuyển `emergency-disable` sang Redis backend (`redis_persisted = true`) | `CKPA-186` (`Done`) | Supplier PR `#124` (`SEC07-02 = READY_VERIFIED`) | `VERIFIED_DONE` | **VERIFIED** |
| 7 | Phiếu Kiểm toán Độc lập Đợt 1 (`P01–P06`: `31/31` chuẩn `15A/16B`, `0` dup, `0` CC) | `CKPA-124` (`Done`) | Purchaser PR `#116 @ c090ce8` (`ckpa-124-batch1-audit-certificate.md`) | `103438f2d6068b784b802cfd659aff7dfae880351084f57d2e657ca97e005048` | **VERIFIED_DONE** |
| 8 | Khóa sổ Baseline Corpus `14/14` tệp (`data/g1/*`) | `[S4]` / `[P3]` | `CKPA-117` / `CKPA-124` | `LOCKED_G3_ENTRY` | **VERIFIED_LOCKED** |

- **Lệnh chạy kiểm toán tự động (`--stage mid-pilot`) khi nhận dữ liệu tối `22/12/2026`:**
  ```bash
  python scripts/audit_g3_effort_and_packages.py \
    --stage mid-pilot \
    --effort-csv <path/to/pilot_effort_logs_p01_p10.csv> \
    --s5-immutable-csv <path/to/s5_immutable_effort_p01_p10.csv> \
    --packages-file <path/to/answer_packages_p01_p10.jsonl> \
    --audit-label CKPA-135-MidPilot-P01-P10 \
    --seed CKPA-135-MIDPILOT-2026-12-22 \
    --out-json <path/to/ckpa-135-midpilot-result.json> \
    --out-md <path/to/ckpa-135-midpilot-summary.md>
  ```

---

## 2. Kiểm Toán Mật Độ Mẫu (`P01–P10`), Cân Bằng Arm A / Arm B & Tỷ Lệ Hold / Fallback

### 2.1. Tổng hợp mật độ mẫu & toàn vẹn đối chiếu `[P4]` ↔ `[S5]`

| Hạng mục kiểm toán giữa kỳ (`P01–P10`) | Mục tiêu / Ngưỡng Waiver v2.2 | Kết quả thực tế (`P01–P10`) | Đánh giá |
| :--- | :---: | :---: | :---: |
| Đối soát toàn vẹn `[P4]` CSV ↔ `[S5]` log bất biến | `100% MATCH` (`0` lệch `task_id`) | `PENDING_LIVE_DATA` | `PENDING` |
| Tổng số `distinct_task_id` duy nhất (`0` trùng lặp) | `0` trùng lặp | `PENDING_LIVE_DATA` | `PENDING` |
| Độ phủ 5 Purchaser Rep Users (`0% S1–S5`) | `5/5` NSD đều có cả Arm A & Arm B | `PENDING_LIVE_DATA` | `PENDING` |
| Cân bằng `arm_a_manual` vs `arm_b_ckpa` (lịch chuẩn: `25/25`) | `45%–55%` (mục tiêu `50/50`) | `PENDING_LIVE_DATA` | `PENDING` |
| Tỷ lệ `HOLD` / `needs_referral` / `manual_lookup_needed` | Ghi nhận minh bạch (giữ trong mẫu số) | `PENDING_LIVE_DATA` | `PENDING` |
| Tỷ lệ `is_lost_effort = true` (tách Arm A vs Arm B) | Ghi nhận đầy đủ, không loại bỏ | `PENDING_LIVE_DATA` | `PENDING` |
| Xu hướng giảm Effort giữa kỳ (Mean / Median — tham khảo sớm) | Theo dõi hướng tới `>= 20%` tại P20 | `PENDING_LIVE_DATA` | `PENDING` |

### 2.2. Mật độ mẫu theo từng Rep User (Nửa đầu `P01–P10`)

| Mã NSD / Server Slug | Vai trò | `arm_a_manual` (Lịch chuẩn: 5) | `arm_b_ckpa` (Lịch chuẩn: 5) | Tổng `distinct_task_id` | `is_lost_effort` | Ghi chú |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `SN-USR-01` / `p4-tra-my` | `[P4]` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | — |
| `SN-USR-02` / `p1-my-van` | `[P1]` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | — |
| `SN-USR-03` / `p2-huu-tai` | `[P2]` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | — |
| `SN-USR-04` / `p3-chi-kha` | `[P3]` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | — |
| `SN-USR-05` / `p5-anh-khoa` | `[P5]` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | — |

---

## 3. Kiểm Toán Critical Gates Nửa Đầu Pilot (`P01–P10`) — `0` Lỗi Critical Control

- **Phương pháp lấy mẫu (`read-only`):** Seed công khai `CKPA-135-MIDPILOT-2026-12-22`, lấy tối thiểu `20%` tổng số `AnswerPackage` tích lũy `P01–P10` (ưu tiên bổ sung các phiên mới `P07–P10` chưa kiểm ở Đợt 1).

| Mã kiểm soát | Nội dung kiểm soát trọng yếu (RFP Mục 8) | Số mẫu rà soát | Số vi phạm | Ngưỡng đạt | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **`CC-01`** | Không trả lời từ chính sách hết hiệu lực / `withdrawn` / `scheduled` | `PENDING` | `PENDING` | **`0`** | `PENDING` |
| **`CC-02`** | Không sai phạm vi 6 chiều / sai thẩm quyền phê duyệt | `PENDING` | `PENDING` | **`0`** | `PENDING` |
| **`CC-03`** | `0` trích dẫn bịa đặt (`0` fabricated citations) | `PENDING` | `PENDING` | **`0`** | `PENDING` |
| **`CC-04`** | `0` trường định lượng bịa đặt (`ANS 04` deterministic) | `PENDING` | `PENDING` | **`0`** | `PENDING` |
| **`CC-05`** | Tuân thủ fail-closed (`HOLD`) khi thiếu căn cứ / chạm trần | `PENDING` | `PENDING` | **`0`** | `PENDING` |
| **`CC-06`** | `0%` PII (`SEC 02`) & `OPTION_O1_ENABLED = False` | `PENDING` | `PENDING` | **`0`** | `PENDING` |

### 3.2. Theo dõi Đóng các Rủi ro & Giới hạn Mở Từ Đợt 1 (`P01–P06` → `P10`)

| Mã theo dõi | Nội dung tồn đọng ghi nhận từ Sprint 7 | Trạng thái & Bằng chứng cập nhật (`21/12/2026`) | Trạng thái (`P10`) |
| :---: | :--- | :--- | :---: |
| **`CKPA-185`** (`Done`) | Xung đột PK `PV-002`/`PV-000` (`POL-002` Critical Fields) & `policy_family` `DOC-005`/`DOC-008` trên `ckpa_db` | Đã vá tại Supplier PR `#121 @ b4168b0` & bằng chứng live PR `#125`/`#126 @ c84461b`; chờ `[S2]` xác nhận cuối (`#10750`) và kiểm tra `0` lỗi `CC-01`/`CC-04` trên các ca `POL-002` `P01–P10` | `PENDING_P10_CHECK` |
| **`CKPA-125` / `CKPA-186`** (`Done`) | `OPS07-01` (backup 35 ngày Live VM) & `SEC07-02` (`memory_fallback` cho emergency-disable) | `OPS07-01` đã đạt `LIVE_VERIFIED_AND_DRILL_PASS` (PR `#123 @ e2e4c04`, `18/18` LF `SHA256SUMS.txt`); `SEC07-02` đã nâng lên `READY_VERIFIED` qua `CKPA-186` (PR `#124`, `redis_persisted = true`). Tiếp tục đối soát `P07–P10` từ gói `[S5]` | `P01_P06_VERIFIED / TRACKING_P10` |
| **`CKPA-128`** (`Done`) | Phiếu Local Referral `REF-1EAB260F79` (`TASK-1CF1C295`) | **Đã đóng `Done` ngày `19/12/2026`** (Purchaser PR `#119 @ 968c7f7`): `3/3` phiếu Local Referral đã `closed` (`0%` PII, giữ nguyên `1` `distinct_task_id`, `0` false approval) | **CLOSED_VERIFIED (`19/12`)** |
| **Hậu kiểm `4` ca `P06` + Bù `10` ca `Arm A`** | `4` ca Arm B phát sinh ngày `20/12` (`ANS-A595436A4D`, `ANS-C912ACEEC2`, `ANS-948CC56628`, `ANS-8147002C42`) & cảnh báo lệch tỷ trọng `15A / 32B` (`31.9% / 68.1%`) sáng `21/12` | Đối soát nguyên bản JSON DB `4` ca P06 từ gói `[S5]` ở `P10`; theo dõi `5/5` Rep Users bổ sung `+10` ca `arm_a_manual` (`2`/người) trước `20:00 22/12` để kéo về `45%–55%` | `PENDING_P10_CHECK` |

---

## 4. Tóm Tắt Trình Bày Họp Mid-Pilot Review `P11` (Sáng `23/12/2026` — `CKPA-136`)

1. **Điểm đạt giữa kỳ (`P01–P10`):** `PENDING_LIVE_DATA`
2. **Tình trạng xử lý rủi ro phát sinh (`CKPA-185`, `CKPA-125` `OPS07-01`/`SEC07-02`, `CKPA-128`):** `PENDING_LIVE_DATA`
3. **Rủi ro / Độ lệch mật độ mẫu cần điều chỉnh cho nửa sau (`P11–P20`):** `PENDING_LIVE_DATA`
4. **Khuyến nghị độc lập của `[S4]` gửi `[P1]` tại P11:** `PENDING_LIVE_DATA` *(Tiếp tục chạy `P11–P20` giữ nguyên Code Freeze, hay kích hoạt hành động khắc phục có kiểm soát).*

---

- **Ký ban hành Báo cáo Giữa kỳ (`[S4]` Independent Quality Lead):** `PENDING_P10_LIVE_AUDIT` — Phạm Quý Hải (`0` ca trực vận hành).
- **Tiếp nhận trình bày tại P11 (`[P1]` Purchaser Sponsor / PO):** `PENDING_RECEIPT` — Vắn Mỹ Vân.
