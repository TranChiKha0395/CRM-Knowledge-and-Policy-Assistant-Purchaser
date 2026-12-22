# BIÊN BẢN HỌP MID-PILOT REVIEW & RETROSPECTIVE (`10/20` PHIÊN `P01–P10`) — `CKPA-136`
## TIẾP NHẬN BÁO CÁO KIỂM TOÁN ĐỘC LẬP `CKPA-135`, ĐỐI SOÁT SỐ LIỆU THỰC ĐO NỬA ĐẦU & PHÊ DUYỆT QUYẾT NGHỊ `GO` NỬA SAU PILOT (`P12–P20`)

> **Dự án:** Trợ lý Tri thức và Chính sách CRM (SongNhat CRM Knowledge and Policy Assistant — SCRM / CKPA)  
> **Chủ đầu tư / Bên mua (Purchaser):** Công ty Cổ phần Thiết bị Công nghiệp Song Nhật  
> **Chủ trì & Cấp thẩm quyền ký duyệt (Assignee):** `[P1]` Vắn Mỹ Vân *(Purchaser Sponsor / Product Owner — Nhóm `N1`)*  
> **Đồng điều phối (Reporter):** `[S1]` Hoàng Tiến *(Named Lead / Scrum Master — Nhóm `N1`, `Assignee != Reporter`)*  
> **Trình bày Kiểm toán Độc lập (SoD):** `[S4]` Phạm Quý Hải *(Independent Quality Lead — `0` ca trực vận hành, báo cáo trực tiếp `[P1]`)*  
> **Thành phần phối hợp:** Đủ `10/10` vai trò (`P1–P5`, `S1–S5`) — `[P2]` Trương Đình Hữu Tài, `[P3]` Trần Chí Kha, `[P4]` Ngô Thị Trà My, `[P5]` Nguyễn Anh Khoa, `[S2]` Trần Quốc Hưng, `[S3]` Phạm Lương Yến Nhi, `[S5]` Nguyễn Ngọc Duy  
> **Mã công việc Jira:** `CKPA-136` (`[G3][S8][P11] Họp Mid-Pilot Review & Retro (10/20 Phiên)`) | **Parent Epic:** `CKPA-121` (`[G3]`)  
> **Phiên họp & Hạn chốt:** Phiên `P11` (`00:00–12:00 23/12/2026 UTC+7`) | **Tiêu chí Cổng G3:** `G3-AC01` (`Mandatory M`), RFP Mục 9–10 (*Governance & Schedule control*), Mục 11 (`SoD`), Waiver v2.2 `CKPA-G3-WAIVER-2026-12-18` *(đủ `4/4` xác nhận trên Jira `CKPA-133`: `[S1] #10704`, `[P5] #10706`, `[S4] #10712`, `[P1] #10714`)*  
> **Nhánh Git (Purchaser Repo):** `gov/CKPA-136-mid-pilot-review-signoff` *(Base: `develop @ a325a5d`)*  
> **Tham chiếu bản hợp nhất (`Song-Nhat/CKPA-Deliverables`):** `develop` & `main @ e9efb18` — `DEL03_Evidence/G3_Pilot/CKPA-136_MidPilot_Review_Retro/ckpa-136-mid-pilot-review-and-retro-p01-p10.md` (`SHA-256: f54fb72493c1149ccb9af7b2bb51d34128f9e10ba565f754dbe9680c70243c2d`)  
> **Dấu vết xác nhận trên Jira `CKPA-136`:** Comment `#10809` của `[P1]` Vắn Mỹ Vân (`2026-12-23 02:37:57 UTC+7`), đối chiếu comment `#10807` của `[S1]` Hoàng Tiến (`2026-12-23 00:38:01 UTC+7`)  
> **Ngày lập & ký duyệt gốc của PO (`[P1]`):** `23/12/2026` *(Giờ Việt Nam — `UTC+7`)*  
> **Trạng thái văn kiện (Fail-Closed & No-Mock):** **`SIGNED_CHAIR_P11_GO — RECEIVED_AND_CONFIRMED_BY_P1 (GO P12–P20 & HARD G3 CODE FREEZE | PENDING PR REVIEW & MERGE TO DEVELOP)`**

---

## PHẦN I: TIẾP NHẬN BÁO CÁO KIỂM TOÁN ĐỘC LẬP GIỮA KỲ (`CKPA-135`) & ĐỦ `3/3` ĐẦU VÀO PHỤ (`P01–P10`)

Tại phiên họp `P11` (mốc `10/20` phiên `P01–P10`), Chủ đầu tư `[P1]` Vắn Mỹ Vân đã trực tiếp rà soát và đối chiếu chéo toàn bộ hồ sơ đầu vào giữa kỳ:

- **Báo cáo Kiểm toán Giữa kỳ Độc lập `[S4]`:** [CKPA-135](../../docs/work-packages/g3/ckpa-135-mid-pilot-audit-and-p11-brief-p01-p10.md) *(Purchaser PR `#121 @ a325a5d`, Deliverables PR `#4` & commit `52837a6`, Jira `Done #10806`)*, kế thừa sổ kiểm toán Đợt 1 [CKPA-124](../../docs/work-packages/g3/ckpa-124-batch1-audit-certificate.md) *(PR `#116 @ c090ce8`)*.
- **Đủ `3/3` xác nhận phụ mốc `P10`:**
  1. `[S5]` bàn giao trực tiếp gói bằng chứng bất biến `CKPA-135_S5_P01_P10_Immutable_Evidence.zip` (`11/11` tệp `SHA256SUMS.txt` PASS, đúng tuyến SoD, Jira `#10793`).
  2. `[P5]` hoàn tất kiểm toán PII (`SEC 02`), sự cố `<= 4h` & `Annex C` (`CKPA-127`, Jira `Done`, Deliverables PR `#5 @ 16d1861`).
  3. `[P2]` & `[S3]` hoàn tất Biên bản chấm chất lượng nửa đầu Pilot phiên `P09` (`DEL03_Evidence/G3_Pilot/P09_P2_HuuTai_Bien_Ban_Chat_Luong_CKPA-128.md`, Deliverables PR `#7 @ cf99f5f`), kế thừa hồ sơ Đợt 1 [CKPA-128](../../policy/g3/CKPA-128_Audit_Dot1_2026-12-19.md), [CKPA-129](../../data/g3/ckpa-129/CKPA-129_Doi_Soat_CSV_Dot1_Va_Khoi_Tao_5_Nhan_KNW07.md) và [CKPA-122](../../uat/g3/ckpa-122/ckpa-122-p03-dot1-5rep-users-effort-report.md).

> **Cập nhật trạng thái tiếp nhận của `[P1]` đối với `CKPA-135`:** Chính thức giải tỏa trạng thái `PENDING_RECEIPT` → **`RECEIVED_AND_CONFIRMED_BY_P1`** *(ghi nhận tại Jira `CKPA-136 #10809` và văn kiện ký duyệt gốc này)*.

| Hạng mục kiểm toán giữa kỳ (`P01–P10`) | Ngưỡng / Tiêu chí G3 | Kết quả đã xác minh (`CKPA-135`, `CKPA-127`, `P09`) | Đánh giá `[P1]` |
| :--- | :---: | :--- | :---: |
| Toàn vẹn dữ liệu `[P4]` CSV ↔ Live DB `[S5]` | `100%` khớp byte | `63` vs `63` dòng (`SHA-256: 6ff975f3...`), `exact_byte_match = true`, `0` lệch trường | **PASS** |
| Quy tắc đếm 1 lần (`once-only`) & Schema | `0` trùng `task_id` | **`63 / 63` `distinct_task_id` duy nhất**, `0` trùng lặp, `0` lỗi schema/thời gian | **PASS** |
| Độ phủ Rep Users & Tách vai (`SoD`) | `5/5` NSD, `0%` `S1–S5` | **`5/5` Purchaser Rep Users** đều đạt `>= 5A / 5B` *(riêng `[P1]` `p1-my-van`: `5A / 6B = 11` ca)*, **`0` bản ghi từ `S1–S5`** | **PASS** |
| Giảm Effort trung bình (`Arm B` vs `Arm A`) | `>= 20%` (tại `P20`) | Arm A Mean **`2.25`p** (`135.04s`) vs Arm B Mean **`1.07`p** (`64.22s`) → **Giảm `52.44%`**, **Bootstrap 95% CI `[30.21%, 67.97%]`** | **PASS (`CI_LOW >= 20%`)** |
| Giảm Effort trung vị (`Arm B` vs `Arm A`) | Tham chiếu song song | Arm A Median **`1.73`p** (`104.0s`) vs Arm B Median **`0.72`p** (`43.0s`) → **Giảm `58.65%`**, **95% CI `[40.77%, 78.58%]`** | **PASS** |
| Critical Controls (`CC-01..CC-06`), PII & `Annex C` | **`0` vi phạm** | **`0` vi phạm** trên cả `6` nhóm kiểm soát; **`0%` PII** trên `648` audit logs + `6/6` referrals + `63` effort rows; `Annex C` `5/5 PASS`; `O1 = OFF` | **PASS (`0` CRITICAL)** |
| Phiếu chuyển tuyến (`Referrals`) & An toàn `P09` | `0` false approval | **`6 / 6` phiếu `closed` (`100%`)**, `0` tự phê duyệt ngoài luồng (`PR #7`: `P05–P10` giảm `-58.8%`) | **PASS** |
| Cân bằng mẫu `Arm A / Arm B` (lịch chuẩn `25/25`) | `45%–55%` (`+/-5%`) | Raw `63` ca: **`26A (41.27%) / 37B (58.73%)`** *(đã cải thiện từ `31.9%` sau Đợt 2 `11A/5B`)* | **ĐIỀU PHỐI BÙ `Arm A` Ở `P12–P20`** |

---

## PHẦN II: ĐỐI SOÁT SỐ LIỆU `N`, CHI PHÍ THỰC ĐO, HẠN MỨC `OPS 08` & SLA `>= 99,5%`

`[P1]` đã đối chiếu trực tiếp biên bản hợp nhất `CKPA-136` (`Song-Nhat/CKPA-Deliverables @ e9efb18`, kiểm khớp `2/2` tệp chuẩn UTF-8 LF no-BOM với `SHA256SUMS.txt`: `ckpa-136-mid-pilot-review-and-retro-p01-p10.md` = `f54fb724...`, `README.md` = `ff795869...`) với gói dữ liệu gốc `Daily_Snapshots/2026-12-22_2359/` (`cutoff_vn: 2026-12-23T00:08:47+07:00`, `source_bundle_sha256: e94dddab...`) — **khớp `100%`, `0` sai lệch**:

| Chỉ số vận hành (Live `https://ckpa.id.vn`) | Mốc kiểm toán `P10` (`22/12 14:54 VN`) | Mốc chốt ngày `2026-12-22_2359` (`23/12 00:08 VN`) | Ngưỡng / Hạn mức RFP | Kết luận |
| :--- | :---: | :---: | :---: | :---: |
| Tổng `audit_logs` / `answer_execute_pipeline` | `642` / `360` | **`670` / `370`** | Không gián đoạn | **KHỚP 100%** |
| Mẫu Effort `distinct_task_id` (`Arm A / Arm B`) | `63` (`26A / 37B`) | **`63` (`26A / 37B`)** | `>= 50` giữa kỳ | **KHỚP 100%** |
| Gói trả lời đã khởi tạo (`total_packages`) | `75 / 1,000` (`7.5%`) | **`85 / 1,000` (`8.5%`)** | `<= 1,000` / tháng (`OPS 08`) | **PASS** |
| Lượt gọi LLM (`total_llm_calls`) | `63 / 2,000` (`3.15%`) | **`73 / 2,000` (`3.65%`)** | `<= 2,000` / tháng (`OPS 08`) | **PASS** |
| Token tiêu thụ (`input / output`) | `224,814 / 21,811` | **`260,517 / 24,953`** | `<= 6,000 in / 900 out` mỗi call | **PASS** |
| Số lượt `hold_count` / `error_count` | `34` hold / **`0` error** | **`38` hold / `0` error** | Fail-closed, `0` unhandled error | **PASS** |
| Chi phí API LLM thực đo (`cost_meter.json`) | `19,815.68 VNĐ` | **`22,880.88 VNĐ`** | Thực đo (không dùng số minh họa) | **PASS** |
| Chi phí hạ tầng Cloud (`5` ngày `P01–P10`) | `345,000 VNĐ` (`5 x 69,000`) | **`345,000 VNĐ`** | Khớp sổ `ckpa-133` ledger | **RECORDED** |
| Độ trễ đồng bộ dữ liệu (`snapshot_age.json`) | `< 25h` | **`12.47h` (`is_stale = false`)** | `<= 25h` (`DAT 02`) | **PASS** |
| SLA (`OPS 06`), Backup (`OPS 07`) & Kill-switch (`SEC 07`) | `100%` (`482/482`) | **`100.0% >= 99.5%`**, Backup 35d `LIVE_VERIFIED_AND_DRILL_PASS`, `SEC07-02 READY_VERIFIED` | `>= 99.5%`, `O1 = OFF` | **PASS** |

---

## PHẦN III: HIỆN TRẠNG BACKLOG GATE G3 (`CKPA-121`) & RETROSPECTIVE NỬA ĐẦU (`P01–P10`)

1. **Tiến độ Backlog `CKPA-121` tại mốc `P11` (`23/12/2026`):**
   - **Đã hoàn tất (`Done` — `14` tasks gồm `CKPA-136`):** Toàn bộ Sprint 7 (`11/11`: `CKPA-122`, `123`, `124`, `125`, `126`, `128`, `129`, `133`, `184`, `185`, `186`), mốc giữa kỳ Sprint 8 (`CKPA-127`, `CKPA-135`, `CKPA-136`).
   - **Đang triển khai Sprint 8 (`In Progress` — `3` tasks Pilot G3):** `CKPA-137` (`[P3]`, due `23/12`), `CKPA-143` (`[S2]`, due `24/12`), `CKPA-144` (`[P4]`, due `24/12`).
   - **Kế hoạch Sprint 9 (`To Do` — `7` tasks, `25/12 – 28/12`):** `CKPA-138` (`[P2]`), `CKPA-142` (`[P5]`), `CKPA-146` (`[S3]`), `CKPA-147` (`[S5]`), `CKPA-149` (`[S4]` Chứng nhận `DEL 03`), `CKPA-150` (`[S1]` `DEL 03` & `Annex E`), `CKPA-151` (`[P1]` Hội đồng ký 2 Quyết định Kép Gate `G3`).
2. **Tổng kết Retrospective (`P01–P10`):**
   - **Điểm làm tốt:** `0` vi phạm Critical Gate, `0` lỗi hệ thống, `100%` SLA, giảm Effort trung bình `52.44%` (cận dưới `95% CI = 30.21% > 20%`), đóng gọn toàn bộ `3` rủi ro Sprint 7 (`CKPA-185`, `CKPA-186`, `CKPA-128`), kỷ luật SoD và đối soát byte-level `100%`.
   - **Điểm cần khắc phục ở nửa sau (`P12–P20`):**
     - Tỷ trọng mẫu raw còn lệch `41.27% Arm A / 58.73% Arm B` (cần ưu tiên bù `Arm A` trong `P12–P20`).
     - `26` ca `Arm B` nửa đầu chưa gắn mã phiên `Pxx` trong `note` (bắt buộc gắn `P12..P20` từ hôm nay).
     - `feedback_candidates = 0` và `policy_lifecycle_events = 0` trên live DB (cần chạy kịch bản kiểm soát trong `CKPA-137` và `CKPA-143`).
     - **Ghi chú đồng bộ hồ sơ lưu trữ (không chặn `Done`):** Nhờ `[S1]`/`[S2]` cập nhật bảng chữ ký trong tệp `docs/work-packages/ckpa-g3-schedule-waiver-draft.md` trên repo Code để phản ánh đủ `4/4` xác nhận đã ký trên Jira `CKPA-133` (`[S1] #10704`, `[P5] #10706`, `[S4] #10712`, `[P1] #10714`) trước khi đóng gói sang `Song-Nhat/CKPA-Deliverables` (`CKPA-192`).

---

## PHẦN IV: QUYẾT NGHỊ `GO` NỬA SAU PILOT (`P12–P20`) & `6` LỆNH ĐIỀU PHỐI (`RETRO-P11-01..06`)

Trên cơ sở kết quả đối soát tại Phần I–III và thẩm quyền Chủ đầu tư kế thừa từ [Biên bản Nghiệm thu Gate G2 (`CKPA-119`)](../g2/P1_CKPA119_Bien_Ban_Nghiem_Thu_Gate_G2_Va_Lenh_Mo_Pilot_G3.md), `[P1]` Vắn Mỹ Vân **CHÍNH THỨC PHÊ DUYỆT QUYẾT NGHỊ `GO`** triển khai nửa sau Pilot (`P12–P20`, `23/12 – 28/12/2026`) kèm `6` lệnh điều phối bắt buộc và nguyên tắc giữ cứng **G3 Code Freeze**:

| Mã lệnh | Nội dung điều phối bắt buộc (No Metric Dilution — No-Mock) | Phụ trách | Mốc hoàn thành |
| :---: | :--- | :---: | :---: |
| **`RETRO-P11-01`** | **Cân bằng mật độ `Arm A / Arm B` về dải `45%–55%` tại `P20`:** Ưu tiên bổ sung **`>= 24–29` ca `Arm A`** và **`~13–18` ca `Arm B`** trên đủ `5/5` Purchaser Rep Users *(bao gồm `p1-my-van` của `[P1]`)*. Giữ nguyên quy tắc `once-only distinct_task_id`, không xóa `lost_effort`, `0%` nhân sự Supplier. | `[P4]`, `5` Rep Users | Liên tục `P12–P20` (`CKPA-144`) |
| **`RETRO-P11-02`** | **Bắt buộc gắn mã phiên `P12..P20` trong trường `note` khi log `Arm B`:** Chấm dứt tình trạng bản ghi rơi vào nhóm `OTHER` để bảo đảm truy vết từng phiên. | `[P4]`, `5` Rep Users | Từ `P12` (`23/12`) |
| **`RETRO-P11-03`** | **Thực thi có kiểm soát `feedback_candidates` & `policy_lifecycle_events`:** Hoàn tất kịch bản `5` nhãn `KNW 07` + chủ đề lặp ẩn danh + giờ công `P3` (`CKPA-137`, hạn `23/12`) và diễn tập Change Impact / Withdrawal Purge `<= 5` phút + đối soát CSV Đợt 2 (`CKPA-143`, hạn `24/12`). | `[P3]`, `[S2]`, `[P2]` | `P12–P13` (`23–24/12`) |
| **`RETRO-P11-04`** | **Vận hành tự động hóa snapshot `23:59 VN` trên `main`:** Ghi nhận `[S1]` đã đồng bộ `develop -> main` (`e9efb18`) trên `Song-Nhat/CKPA-Deliverables`; duy trì chạy tự động `g3-daily-snapshot.yml` hằng đêm cho toàn bộ `P12–P20`. | `[S1]`, `[S5]` | Xuyên suốt `P12–P20` |
| **`RETRO-P11-05`** | **Giữ cứng G3 Code Freeze & Kỷ luật SoD (`CKPA-191`):** Tái khẳng định `5` điều kiện `APPROVED WITH CONDITIONS` tại `CKPA-191` — mọi công việc tinh gọn Pre-G4 (`CKPA-192..195`) chỉ làm trên nhánh cách ly `chore/ckpa-191-g4-cleanup`, tuyệt đối không merge lên `develop`/`main` và không deploy lên Live VM trước khi ký xong Gate G3 (`28/12`). Ghi nhận `[S1]`/`[S2]`/`[S4]` đã kịp thời chặn `HOLD / DO NOT MERGE` PR `#132` chạm vùng cấm `SEC 08`. | `[S1]`, `[S2]`, `[S3]`, `[S4]`, `[S5]` | Xuyên suốt đến `28/12` |
| **`RETRO-P11-06`** | **Khóa đủ giờ công `[P2]`/`[P3]` & sổ chi phí thực tế cho Gate G3 (`CKPA-150`, `CKPA-151`):** Ghi nhận đủ giờ công thực tế và chi phí thực đo để lập `DEL 03` / `Annex E` phục vụ **2 Quyết định Kép Gate G3 (`28/12`)** tách bạch giữa nghiệm thu giao phẩm `25%` *(ghi rõ giới hạn Waiver `10` ngày / `20` phiên)* và quyết định đầu tư hoàn vốn `<= 24` tháng. | `[P2]`, `[P3]`, `[S1]`, `[S4]`, `[P1]` | `P16–P20` (`25–28/12`) |

---

## PHẦN V: BẢNG KÝ DUYỆT CHÍNH THỨC (`SoD` & `No-Mock`)

> **Tuân thủ nghiêm ngặt nguyên tắc No-Mock & SoD:** Bảng dưới đây ghi nhận chữ ký phê duyệt thực tế của `[P1]` và dẫn chiếu trung thực các xác nhận đã phát sinh của từng vai trò; giữ nguyên trạng thái `PENDING` đối với bước review/merge PR này lên nhánh `develop` của kho Purchaser.

| Vai trò RFP | Họ và tên | Tham chiếu Hồ sơ / Xác nhận | Trạng thái Ký duyệt Thực tế | Ngày (`UTC+7`) |
| :--- | :--- | :--- | :---: | :---: |
| **`[P1]` Purchaser Sponsor / PO** *(Chủ trì `P11`, Assignee `CKPA-136`)* | **Vắn Mỹ Vân** | Chủ trì phiên `P11`, tiếp nhận `CKPA-135`, đối chiếu `100%` số liệu `2026-12-22_2359`, ban hành quyết nghị **`GO`** (`P12–P20`) & `RETRO-P11-01..06` *(Jira `CKPA-136 #10809`)* | **`SIGNED_CHAIR_P11_GO`** | `2026-12-23` |
| **`[S1]` Named Lead / Scrum Master** *(Đồng điều phối `N1`, Reporter `CKPA-136`)* | **Hoàng Tiến** | Tổng hợp số liệu `N`, chi phí thực đo, SLA `100%`, kích hoạt cron `23:59 VN` & lưu trữ bản hợp nhất tại `CKPA-Deliverables @ e9efb18` *(Jira `#10807`)* | **`SIGNED_CO_LEAD_N1`** | `2026-12-23` |
| **`[S4]` Independent Quality Lead** *(SoD — Trình bày `CKPA-135`)* | **Phạm Quý Hải** | Đã chốt Báo cáo Kiểm toán Giữa kỳ Độc lập `CKPA-135` (`Done #10806`, Purchaser PR `#121`, Deliverables PR `#4`) & khuyến nghị `GO` cho `P11` | **`PRESENTED_CKPA_135_DONE`** | `2026-12-22` |
| **`[P3]` Knowledge & Data Steward** *(Admin Purchaser Repo)* | **Trần Chí Kha** | Hoàn tất `CKPA-129` (`Done`), thực thi `CKPA-137` (`P12`) & review/merge PR `gov/CKPA-136-mid-pilot-review-signoff -> develop` | **`PENDING_PR_REVIEW_MERGE`** | *Chờ review* |
| **`[P2]`, `[P4]`, `[P5]`** *(Purchaser Team)* | **Trương Đình Hữu Tài, Ngô Thị Trà My, Nguyễn Anh Khoa** | Đã hoàn tất đầu vào nửa đầu (`CKPA-128` & `P09` PR `#7`, `CKPA-122` & CSV `63/63`, `CKPA-127` `Done` PR `#5`); tiếp nhận lệnh điều phối `P12–P20` | **`VERIFIED_P01_P10_INPUTS`** | `2026-12-22` |
| **`[S2]`, `[S3]`, `[S5]`** *(Supplier Build & Ops)* | **Trần Quốc Hưng, Phạm Lương Yến Nhi, Nguyễn Ngọc Duy** | Đã hoàn tất vận hành nửa đầu (`CKPA-123/125/126/186`, gói bất biến `[S5]` `11/11` PASS, `P09` PR `#7`); thực thi `CKPA-143` & giữ cứng G3 Code Freeze | **`VERIFIED_P01_P10_OPS`** | `2026-12-22` |

---

*Ký xác nhận điện tử: **`[P1]` Vắn Mỹ Vân** — Product Owner / Purchaser Sponsor (Công ty Cổ phần Thiết bị Công nghiệp Song Nhật) — Ngày `23/12/2026` (`UTC+7`, tham chiếu Jira `CKPA-136 #10809`).*
