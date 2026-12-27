# BIÊN BẢN HỘI ĐỒNG NGHIỆM THU CỔNG GATE G3 (25% vs <= 24 THÁNG), BAN HÀNH 2 QUYẾT ĐỊNH KÉP & SPRINT 9 RETROSPECTIVE (`CKPA-151`)
## ĐỐI SOÁT 7/7 TIÊU CHÍ `G3-AC01..G3-AC07` (10 NGÀY / 20 PHIÊN `P01–P20`), QUYẾT ĐỊNH 1: NGHIỆM THU PILOT G3 (`25%` — LŨY KẾ `85%`), QUYẾT ĐỊNH 2: TẠM HOÃN MỞ RỘNG THƯƠNG MẠI (`DEFER <= 24 THÁNG`) & MỞ KHÓA CỔNG G4 (`CKPA-152`)

> **Dự án:** Trợ lý Tri thức và Chính sách CRM (SongNhat CRM Knowledge and Policy Assistant — SCRM / CKPA)
> **Chủ đầu tư / Bên mua (Purchaser):** Công ty Cổ phần Thiết bị Công nghiệp Song Nhật
> **Chủ trì Hội đồng & Cấp thẩm quyền ký duyệt (Assignee):** `[P1]` Vắn Mỹ Vân *(Purchaser Sponsor / Product Owner — Chủ tịch Hội đồng 10 vai trò)*
> **Đồng điều phối / Giám sát (Reporter):** `[S1]` Hoàng Tiến *(Named Lead / Scrum Master — `Assignee != Reporter`)*
> **Kiểm toán & Chứng nhận Độc lập (SoD):** `[S4]` Phạm Quý Hải *(Independent Quality Lead — `0` ca trực vận hành, `0%` sửa code, báo cáo trực tiếp `[P1]`)*
> **Thành phần Hội đồng (10/10 vai trò):** `[P1]` Vắn Mỹ Vân, `[P2]` Trương Đình Hữu Tài, `[P3]` Trần Chí Kha, `[P4]` Ngô Thị Trà My, `[P5]` Nguyễn Anh Khoa, `[S1]` Hoàng Tiến, `[S2]` Trần Quốc Hưng, `[S3]` Phạm Lương Yến Nhi, `[S4]` Phạm Quý Hải, `[S5]` Nguyễn Ngọc Duy
> **Mã công việc Jira:** `CKPA-151` (`[G3][S9][GATE] Hội đồng Ký 2 Quyết định Kép G3 (25% vs <=24m) & Retro`) | **Parent Epic:** `CKPA-121` (`[G3]`)
> **Phiên họp & Hạn chốt:** Hội đồng `GATE-G3` (`14:00–17:00 28/12/2026 UTC+7`) | **Sprint:** `Sprint 9` (`25–28/12/2026`)
> **Tiêu chí Cổng & Truy vết RFP:** `G3-AC01..G3-AC07` (`Mandatory M`), RFP Mục 8 (*Effort gate & Critical gates*), Mục 9 (*Gate G3 — 2 Quyết định Kép độc lập*), Mục 10 (*Schedule control*), Mục 11 (`SoD`), Mục 12 (*Mốc 4: `25%` G3, lũy kế `85%`*), Mục 13 & **Annex E**, **Waiver v2.2 `CKPA-G3-WAIVER-2026-12-18`**
> **Nhánh Git (Purchaser Repo):** `gov/CKPA-151-g3-dual-decision-signoff-and-retro` -> `governance/g3/P1_CKPA151_Bien_Ban_Quyet_Dinh_Kep_Gate_G3_Va_Retro_Sprint9.md`
> **Ngày lập & ký duyệt chính thức của PO (`[P1]`):** `28/12/2026` *(Giờ Việt Nam — `UTC+7`)*
> **Trạng thái văn kiện (Fail-Closed & No-Mock):** **`SIGNED_BY_P1_PO — DUAL_DECISION_ISSUED (DECISION_1_APPROVE_25PCT | DECISION_2_DEFER_SCALE_24M | UNLOCK_G4_CKPA152)`** *(Đủ `100%` đầu vào kỹ thuật & độc lập `CKPA-142/143/144/146/147/149/150` đã `Done` — `[P1]` đã xác nhận tiếp nhận Chứng nhận Độc lập `CKPA-149` tại `#10914` `RECEIVED_AND_APPROVED_BY_P1` ngày `27/12/2026` và ký ban hành Biên bản Quyết định Kép Cổng G3 ngày `28/12/2026`)*

---

## MỤC LỤC VĂN KIỆN NGHIỆM THU CỔNG GATE G3

- **PHẦN I:** ĐỐI SOÁT TIỀN ĐIỀU KIỆN, ĐÓNG TOÀN BỘ EPIC `CKPA-121` & XÁC NHẬN ĐỦ `7/7` TIÊU CHÍ `G3-AC01..G3-AC07`
- **PHẦN II:** TỔNG HỢP SỐ LIỆU KHÓA SỔ `20` PHIÊN (`P01–P20`), CHI PHÍ THỰC TẾ & ĐỘ NHẠY `ANNEX E` (`CKPA-149` & `CKPA-150`)
- **PHẦN III:** QUYẾT ĐỊNH 1 (ĐỘC LẬP) — NGHIỆM THU KỸ THUẬT PILOT CỔNG G3 (`25%` — LŨY KẾ `85%`) & BẢO VỆ TÀI CHÍNH (`DEL 05` / `CKPA-39`)
- **PHẦN IV:** QUYẾT ĐỊNH 2 (ĐỘC LẬP) — QUYẾT ĐỊNH ĐẦU TƯ MỞ RỘNG THƯƠNG MẠI (`<= 24` THÁNG TRÊN `ANNEX E` — `DEFER`)
- **PHẦN V:** SPRINT 9 RETROSPECTIVE, BÀI HỌC KINH NGHIỆM & LỆNH MỞ KHÓA CỔNG G4 (`CKPA-152`, SPRINT 10 TỪ `29/12/2026`)
- **PHẦN VI:** BẢNG KÝ DUYỆT HỘI ĐỒNG 10 VAI TRÒ CỔNG GATE G3 (`SoD` & `No-Mock`)

---

## PHẦN I: ĐỐI SOÁT TIỀN ĐIỀU KIỆN & `7/7` TIÊU CHÍ CHẶN CỔNG `G3-AC01..G3-AC07`

### 1.1. Phạm vi chu kỳ Pilot G3 & Giới hạn Ngoại lệ Học thuật (`CKPA-G3-WAIVER-2026-12-18`)

- Chu kỳ Pilot G3 vận hành thực tế trên môi trường Live VM (`O1 = OFF`, `isolated-test`, `LLM_ALLOW_TRAINING=false`, `LLM_ZERO_DATA_RETENTION=true`) trong **10 ngày lịch / 20 phiên (`P01–P20`, từ `18/12/2026` đến `11:53:08 27/12/2026 UTC+7`)** theo Văn bản Miễn trừ Lịch trình Học thuật **`CKPA-G3-WAIVER-2026-12-18` (v2.2)** đã đủ `4/4` xác nhận trên Jira `CKPA-133` (`[S1] #10704`, `[P5] #10706`, `[S4] #10712`, `[P1] #10714`).
- Hội đồng ghi nhận minh bạch giới hạn ngoại lệ: kết quả `10 ngày / 20 phiên` đủ điều kiện đánh giá **Quyết định 1 (Nghiệm thu kỹ thuật Pilot G3 — mốc `25%`)**, nhưng **KHÔNG** thay thế yêu cầu quan sát đủ **`20` ngày làm việc thực tế** trước khi ra quyết định mở rộng sản xuất dài hạn (**Quyết định 2**).

### 1.2. Bảng đối soát `7/7` Tiêu chí Chặn Cổng `G3-AC01..G3-AC07`

| Mã Tiêu chí | Hạng mục Kiểm soát Cổng G3 (RFP Mục 8, 9, 10, 12, 13 & Annex E) | Hồ sơ & Thẻ Jira Đối soát | Bằng chứng Thực tế Khóa sổ `P01–P20` (No-Mock, `0%` PII) | Đánh giá |
| :---: | :--- | :--- | :--- | :---: |
| **`G3-AC01`** | **Vận hành đủ 20 phiên (`P01–P20`), `5/5` Purchaser Rep Users (`0%` `S1–S5`), đếm `once-only` & cân bằng `Arm A/B`** | `CKPA-133` (`Done`), `CKPA-136` (`Done`), `CKPA-144` (`Done`, Purchaser PR `#126 @ 93a3716` & `#129 @ 3bd0d34` MERGED), `CKPA-203` (`Done`), `CKPA-149` (`Done`, `#10914`) | `145` dòng gốc bất biến trên Live DB (`0` `DELETE`/`UPDATE`), sau đối soát minh bạch `CKPA-203` (Deliverables PR `#18 @ d289da29`, `APPROVED_BY_S4_RECONCILIATION`; 2 mã băm `169b0657...` & `8efa56e0...` cùng từ `4` bản ghi gốc theo giải trình `#10855` & `#10907`): **`144/144` `distinct_task_id` duy nhất**, `0` trùng lặp, `0` SoD, `0` PII; cân bằng tuyệt đối **`72 Arm A (50,00%) / 72 Arm B (50,00%)`** trên cả `5/5` Rep Users (`p1..p4: 14A/14B`, `p5: 16A/16B`), khớp `100%` `[P4]` ↔ `[S5]` (`full_multiset_match = true`). | **PASS** |
| **`G3-AC02`** | **Effort Gate: Giảm `>= 20%` nỗ lực trung bình (giữ nguyên `is_lost_effort` trong mẫu số — No Metric Dilution)** | `CKPA-149` (`Done`, `#10914` `RECEIVED_AND_APPROVED_BY_P1`, Deliverables PR `#21 @ 121fe510` MERGED, Purchaser PR `#128 @ 5458b99f` MERGED) | `[S4]` ký `CERTIFIED_G3_PASS_UNDER_WAIVER_V2_2` (`SHA-256: fc799bad...28600`, seed `CKPA-149-G3-FINAL-2026-12-28`):<br>- **Mean:** Arm A `2,135` phút (`128,10s`) vs Arm B `0,860` phút (`51,60s`) -> **giảm `59,72%`** (Bootstrap 95% CI `[46,95%, 69,49%]`, cận dưới gấp `2,35x` ngưỡng `20%`).<br>- **Median:** Arm A `1,73` phút vs Arm B `0,58` phút -> **giảm `66,35%`** (95% CI `[58,33%, 80,00%]`).<br>- Giữ nguyên `34/144` ca `is_lost_effort = true` (`23,61%`) trong mẫu số. | **PASS** |
| **`G3-AC03`** | **Critical Controls (`CC-01..CC-06` = `0` vi phạm), Bảo mật `SEC 01/02/07/08`, Audit Log bất biến & `ANS 04`** | `CKPA-142` (`Done`, Deliverables PR `#24 @ 08dcac2`), `CKPA-146` (`Done`, Deliverables PR `#25 @ fb53d03`), `CKPA-147` (`Done`), `CKPA-149` (`Done`, `#10914`) | - **`0` vi phạm `CC-01..CC-06`**, `0%` PII, `0` rò rỉ dữ liệu, `0` sự cố `SEC 07 > 4h`.<br>- **`1,019/1,019`** Audit Log bất biến (`ID 1 -> 1,019`), `417` lượt pipeline (`285` tiền kỳ + `132` Pilot `P01–P20`: `77` answered_with_conditions / `55` hold / `0` errors), `0%` sai lệch số học `ANS 04` (`20` live guard holds, `40/40` `critical_fields` không tombstoned).<br>- **RBAC `SEC 01`:** `20/20` named users, `5` concurrent sessions (`pytest HTTP 403` `12/12 PASSED`).<br>- **Code Freeze `SEC 08`:** Kiểm toán đúng Build repo (`v0.3.8-g3-rc -> 3d344ab`), duy nhất `prompt_version = v1-124b99880f7c`, `0` thay đổi trái phép. | **PASS** |
| **`G3-AC04`** | **Quản trị Tri thức, Change Impact, Batch CSV `<= 25h`, `KNW 05` Referral & `KNW 07` (`0%` Auto-train)** | `CKPA-137` (`Done`), `CKPA-138` (`Done`), `CKPA-143` (`Done`, Deliverables PR `#20`) | - Batch CSV Ngày 10 (`P20`): `93` passages accepted, `3` quarantined, `40` critical_fields, `snapshot_age = 0,0h <= 25h`, `Same Cleaned Corpus 14/14 MATCH`.<br>- `6/6` phiếu Referral (`KNW 05`) đã xử lý đóng; `6/6` Feedback Candidates (`KNW 07` đủ 5 nhãn) duyệt tay bởi `[P2]`, **`0%` auto-train / auto-apply (`SEC 04`)**. | **PASS** |
| **`G3-AC05`** | **SLA Uptime `OPS 06 >= 99,5%`, Backup 35 ngày `OPS 07` & Trần vận hành `OPS 08` (`1k/2k`, `0%` cắt ngắn ngầm)** | `CKPA-147` (`Done`, ZIP `SHA-256: ebefdda9...`, `12/12` `SHA256SUMS`), `CKPA-146` (`Done`, PR `#25 @ fb53d03`) | - **`OPS 06`:** `234/234` probes ngày chốt `27/12` (`482/482` tích lũy giữa kỳ `P10`, giải trình `#10907`) = **`100,0% >= 99,5%`**.<br>- **`OPS 07`:** Backup 35 ngày `LIVE_VERIFIED + DRILL_PASS` (`RTO = 0,027s`, `RPO = 1,0h`, `0` resurrections).<br>- **`OPS 08`:** `132/1.000` gói (`55` holds, **`0` errors**), `118/2.000` LLM calls (`max = 1/2` calls/gói, `repair_attempted = 0`), `417.472` in (`max_budget_log = 3.845/6.000`) / `40.733` out tokens, **`0%` silent truncation**. | **PASS** |
| **`G3-AC06`** | **Báo cáo Tổng hợp `DEL 03` & Mô hình Value Case 3 năm VND (`Annex E` — tách `Capacity` vs `Cash`, tính đủ `P2/P3`)** | `CKPA-150` (`Done`, Deliverables PR `#22 @ f4c9846` & PR `#26 @ 794457b` MERGED) | - Khớp `100%` số liệu kiểm toán `CKPA-149`, `CKPA-147`, `CKPA-146`, giờ duy trì `P2/P3` (`21,52h = 3.228.000 VND`, tỷ trọng `83,40%` API Ref / `84,09%` OpenAI Pilot) và **hóa đơn thực tế Azure (`605.434,90 VND`) & OpenAI trọn 10 ngày (`18–27/12`)** (`10/10` tệp `SHA256SUMS.txt` PASS, `0%` PII, đã redact mã org/project/user/key).<br>- Tách bạch `Capacity Value Only`, `Cash Savings = 0 VND`, `Prohibited Benefits = 0 VND`. | **PASS** |
| **`G3-AC07`** | **Hội đồng G3 ban hành 2 Quyết định Kép độc lập (`25%` vs `<= 24 tháng`), Retro Sprint 9 & Mở khóa G4 (`CKPA-152`)** | `CKPA-151` *(văn kiện này)* | Biên bản chính thức này ban hành đồng thời 2 Quyết định độc lập (Phần III & IV), ghi nhận Retro Sprint 9 và lệnh mở khóa `CKPA-152` (Phần V), đủ xác nhận Hội đồng 10 vai trò (Phần VI). | **PASS (TẠI VĂN KIỆN NÀY)** |

---

## PHẦN II: TỔNG HỢP SỐ LIỆU KHÓA SỔ `P01–P20`, CHI PHÍ THỰC TẾ & ĐỘ NHẠY `ANNEX E`

### 2.1. Tổng hợp Chi phí Trực tiếp Thực đo 10 Ngày Pilot (`18–27/12/2026`, `150.000 VND/giờ`)

| Khoản mục chi phí trực tiếp Pilot (`P01–P20`) | Nguồn đối soát gốc | Giá trị thực đo (`P01–P20`) | Quy đổi Run-Rate tháng (`30` ngày) |
| :--- | :--- | :---: | :---: |
| **1. Hạ tầng Azure Cloud** (`Standard_B2s_v2`, `64 GiB SSD`, Backup `35d`) | Hóa đơn thực Azure `18–27/12` (`CKPA-150` PR `#22`) | **`$23,8360` (`605.434,90 VND`)** *(8 ngày trọn: `$2,9297/ngày`)* | **`2,232 triệu VND/tháng`** |
| **2. API LLM** (`gpt-4o-mini` / `gpt-4o`, ZDR / No-Training) | `Cost Meter` tháng `2026-12` (`132` gói, `118` calls) / Hóa đơn OpenAI Pilot `19–27/12` (`126` reqs) | **`36.855,62 VND`** *(Ref)* / **`5.305,91 VND`** *(OpenAI Pilot thực)* | **`0,141 – 0,256 triệu VND/tháng`** *(Ref)* |
| **3. Giờ duy trì nội bộ `[P2]` Policy Owner** | `CKPA-138` (`Done`, Purchaser PR `#127`) | **`10,52 giờ` = `1.578.000 VND`** | — |
| **4. Giờ duy trì nội bộ `[P3]` Knowledge Steward** | `CKPA-137` (`Done`) + `CKPA-150 #10866` | **`11,00 giờ` = `1.650.000 VND`** | — |
| **Tổng giờ duy trì `P2 + P3`** | Khóa sổ trọn `P01–P20` | **`21,52 giờ` = `3.228.000 VND`** *(gấp `2,69x` định mức `8h/tháng` của Annex E)* | **`1,200 – 3,228 triệu VND/tháng`** |
| **TỔNG CHI PHÍ TRỰC TIẾP PILOT (10 NGÀY)** | Azure thực + OpenAI Pilot thực + `P2/P3` | **`3.838.740,81 VND`** *(hoặc `3.870.290,52 VND` theo API Ref)* | — |
| **Giá trị Năng lực Gộp quan sát (`144` ca x `1,275p`)** | `CKPA-149` & `CKPA-150` (`Capacity Value Only`) | **`459.000 VND`** (`Cash Savings = 0 VND`; `Prohibited = 0 VND`) | — |

### 2.2. Đối chiếu 3 Kịch bản Độ nhạy `Annex E` (Thực đo `P01–P20` vs Mốc chuẩn RFP)

- **Mốc chuẩn `Annex E` RFP (minh họa, không phải báo giá):** `150.000 VND/h`, tiết kiệm `3,00 phút/tác vụ` (`7 -> 4p`), `3` tháng ramp-up (`21/36`), hòa vốn **`458` tác vụ/tháng**, hoàn vốn `<= 24` tháng cần **`1.240` tác vụ/tháng** (vượt trần Base Scope `1.000`) hoặc **`3,68` phút/tác vụ**, trần đầu tư Nhà cung cấp **`64,8 triệu VND`**; thời gian hoàn vốn 3 kịch bản RFP lần lượt **`24,2` / `33,3` / `53,0` tháng** (đều `> 24` tháng).
- **3 Kịch bản thực đo `P01–P20` (`ckpa-150-final-annex-e-3-scenarios.csv`, Azure thực `2,232M/tháng`):**

| Mã Kịch bản | Giả định khối lượng & giờ `P2/P3` | Gross Capacity / tháng | Tổng OPEX + Owner / tháng | **Net Capacity / tháng** | Hoàn vốn `<= 24` tháng |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **`G3-FINAL-SCEN-01`** | `550` tác vụ/tháng (G0) x `1,275p`, Owner `12h/tháng` | `1,753M VND` | `4,173M VND` | **`-2,420M VND`** | **KHÔNG ĐẠT (`Net < 0`)** |
| **`G3-FINAL-SCEN-02`** | `1.000` tác vụ/tháng (Base Cap) x `1,275p`, Owner `8h/tháng` | `3,188M VND` | `3,688M VND` | **`-0,500M VND`** | **KHÔNG ĐẠT (`Net < 0`)** |
| **`G3-FINAL-SCEN-03`** | `1.000` tác vụ x `80%` util (`1,020p`), Owner `21,52h/tháng` | `2,550M VND` | `5,716M VND` | **`-3,166M VND`** | **KHÔNG ĐẠT (`Net < 0`)** |

---

## PHẦN III: QUYẾT ĐỊNH 1 (ĐỘC LẬP) — NGHIỆM THU PILOT CỔNG G3 (`25%` — LŨY KẾ `85%`)

Căn cứ RFP Mục 9 (*Gate G3 — tách bạch 2 quyết định*), Mục 12 (*Mốc thanh toán 4: `25%`*), Chứng nhận Độc lập `[S4]` (`CKPA-149`), Báo cáo `DEL 03` (`CKPA-150`) và Waiver v2.2 `CKPA-G3-WAIVER-2026-12-18`:

1. **PHÊ DUYỆT NGHIỆM THU KỸ THUẬT PILOT CỔNG GATE G3 (`DECISION 1 = APPROVE / PASS`):**
   - Công nhận hệ thống **ĐẠT `7/7` tiêu chí chấp nhận Cổng G3 (`G3-AC01..G3-AC07`)** trong khuôn khổ chu kỳ **10 ngày lịch / 20 phiên (`P01–P20`)** theo ngoại lệ học thuật **`CKPA-G3-WAIVER-2026-12-18`**.
   - Ghi nhận mức giảm Effort thực đo vượt chuẩn (**Mean `-59,72%`**, Bootstrap 95% CI `[46,95%, 69,49%]`, cận dưới vượt xa ngưỡng `>= 20%`), **`0` lỗi Critical Control (`CC-01..CC-06`)**, **`100,0%` SLA (`OPS 06`)**, **`0` unhandled errors**, **`0%` PII**, **`0%` auto-train**, và **`SEC 08` Code Freeze nguyên vẹn**.
2. **PHÊ DUYỆT MỐC THANH TOÁN 4 — CỔNG G3 (`25%`, LŨY KẾ `85%`):**
   - **Tỷ lệ nghiệm thu Mốc 4 (Gate G3):** **`25%`** Tổng giá trị Hợp đồng Base Scope chính thức (đã bao gồm VAT).
   - **Lũy kế tỷ lệ nghiệm thu thanh toán đến hết Cổng G3:** **`85%`** (`G0: 10%` + `G1: 25%` + `G2: 25%` + `G3: 25%`; còn lại `Mốc 5 G4: 15%`).
3. **DUY TRÌ ĐIỀU KIỆN BẢO VỆ TÀI CHÍNH (`DEL 05` / `CKPA-39`):**
   - Ban Tài chính - Kế toán Công ty Cổ phần Thiết bị Công nghiệp Song Nhật **CHỈ THỰC HIỆN CHUYỂN KHOẢN** khi hội đủ 03 điều kiện: (i) `CKPA-151` đã ký ban hành, merge lên Purchaser & đồng bộ `CKPA-Deliverables/Gates_G0_G4/G3/`, chuyển Jira `CKPA-151` sang **`Done`**; (ii) hoàn tất Bảng giá Thương mại `DEL 05` chính thức (`14` dòng đơn giá VND thực tế + VAT tại `CKPA-39`, tuyệt đối không dùng số minh họa `Annex E`); và (iii) có Hóa đơn VAT hợp lệ kèm hồ sơ nghiệm thu.

---

## PHẦN IV: QUYẾT ĐỊNH 2 (ĐỘC LẬP) — QUYẾT ĐỊNH ĐẦU TƯ MỞ RỘNG THƯƠNG MẠI (`<= 24` THÁNG)

Tách biệt hoàn toàn với Quyết định 1 (theo RFP Mục 9 & Mục 13 / `Annex E`):

1. **QUYẾT ĐỊNH ĐẦU TƯ MỞ RỘNG (`DECISION 2 = DEFER — TẠM HOÃN MỞ RỘNG THƯƠNG MẠI`):**
   - **KHÔNG tự động phê duyệt mở rộng sản xuất thương mại** ngay tại Cổng G3 do cả `3/3` kịch bản độ nhạy thực đo `Annex E` (`G3-FINAL-SCEN-01..03`) đều cho **`Net Capacity < 0`** (`-0,500M` đến `-3,166M VND/tháng`; tiết kiệm thực đo tăng thêm trên thư viện sạch là `1,275` phút/tác vụ `< 3,68` phút ngưỡng hoàn vốn `<= 24` tháng; chi phí duy trì `P2/P3` thực tế `21,52h` và Azure thực `2,232M/tháng` vượt giả định minh họa).
   - Giữ nguyên giới hạn **Base Scope** (`<= 20` named users, `<= 5` concurrent sessions, `<= 1.000` gói/tháng, `<= 2.000` calls/tháng, **`O1 = OFF`**).
2. **ĐIỀU KIỆN & LỘ TRÌNH XEM XÉT LẠI SAU CỔNG G4:**
   - **Khuyến nghị vận hành đủ `20` ngày làm việc thực tế** (bù đủ chu kỳ chuẩn RFP ngoài giới hạn học thuật `10 ngày / 20 phiên`) nếu Doanh nghiệp có nhu cầu đánh giá mở rộng sản xuất thực tế.
   - Yêu cầu so sánh công bằng **TCO 3 năm (đã gồm giờ `P2/P3` và VAT)** giữa **3 lộ trình RFP (`DEL 05`)**:
     - *Route 1:* Duy trì Thư viện chính sách sạch (không AI — tận dụng phần giảm `-86,3%` đã đạt từ G0 `15,53p` xuống Arm A `2,135p`).
     - *Route 2:* Sản phẩm đóng gói sẵn (*Configured Product*) có cam kết ZDR/No-Training.
     - *Route 3:* Hệ thống Custom Build hiện tại sau khi tối ưu mạnh OPEX Cloud (`Azure` giảm từ `2,232M/tháng` xuống `<= 1,0M/tháng`) và chuẩn hóa quy trình giảm giờ duy trì `P2/P3` xuống `<= 6h/tháng`.

---

## PHẦN V: SPRINT 9 RETROSPECTIVE & LỆNH MỞ KHÓA CỔNG G4 (`CKPA-152`, SPRINT 10)

### 5.1. Sprint 9 Retrospective (`P15–P20`, `25–28/12/2026`)

| Hạng mục | Nội dung tổng kết Hội đồng 10 vai trò |
| :--- | :--- |
| **Điểm làm tốt (Keep)** | - Hoàn thành `100%` mục tiêu kỹ thuật & chất lượng `20/20` phiên (`144` ca cân bằng `50/50` trên cả `5/5` Rep Users, `-59,72%` Mean Effort, `0` Critical Controls, `100%` SLA, `0` errors).<br>- Kỷ luật minh bạch dữ liệu & SoD rất cao: xử lý `CKPA-203` (`2` mã `task_id` trùng) không đụng chạm Live DB (`0` `DELETE`/`UPDATE`), đủ đồng thuận `S5`/`S4`/`S1`; `[P5]` + `[S5]` khắc phục triệt để `CKPA-142` (đủ `1,019` audit logs & `SEC 08` đúng Build repo); `[S1]` khóa sổ `CKPA-150` bằng hóa đơn thực tế Azure & OpenAI trọn 10 ngày. |
| **Điểm cần cải thiện (Improve)** | - Một số gói bằng chứng ban đầu nộp sớm trước khi kết thúc phiên `P20` (`CKPA-142` vòng 1) hoặc chậm cập nhật số liệu live cuối kỳ (`CKPA-146`), gây dồn việc review vào cuối ngày `27/12`.<br>- Cần kiểm soát chặt hơn cơ chế chống double-submit `task_id` ở phía UI/backend (chuyển vào phạm vi hậu G3 / `CKPA-153` nếu nằm trong diff kiểm toán).<br>- Giờ công duy trì `P2/P3` (`21,52h` trong 10 ngày) cao gấp `2,69x` giả định `8h/tháng` của `Annex E` — cần tối ưu quy trình vận hành tài liệu ở `DEL 04` Runbooks. |
| **Hành động mang sang Sprint 10 / Gate G4 (Action Items)** | 1. Đóng băng cứng mã nguồn & thực hiện Kiểm toán Diff sau G3 (`CKPA-153`), bao gồm `4` tồn đọng kỹ thuật từ kiểm toán RFP G3 (`audit-20261227-085040`): bổ sung phụ lục mẫu `>= 20%` `AnswerPackage` (`[M-03]`), diễn tập `KNW 04` Change Impact live có ONNX (`[M-06]`), hoàn thiện `7/7` trạng thái `PolicyVersion` trên `/admin` (`[M-07]`), và siết `k-anonymity >= 5` theo `distinct_reporters` (`[M-08]`).<br>2. Diễn tập `OPS 07` DR Restore `RTO <= 4h / RPO <= 24h` + Replay `35d` (`0` resurrections — `CKPA-156`) và `OPS 08` Open Exit ZIP v2.0 + Test cạn trần (`CKPA-159`, `CKPA-162`).<br>3. Đóng gói đầy đủ `DEL 04` (Code, 280 Lawful Fixtures, 4 Tài liệu VN, Đào tạo 4 vai trò ký chung `P2–P5`), xóa dữ liệu `Annex C`, thu hồi API Key và chốt Gate G4 (`15%`) đúng hạn `17:00 01/01/2027`. |

### 5.2. Lệnh Đóng Sprint 9 & Mở khóa Cổng G4 (`CKPA-152`)

- **Đóng Sprint 9 & Epic `CKPA-121`:** Ngay khi hoàn tất đủ chữ ký & chuyển `CKPA-151` sang **`Done`** (trước `17:00 28/12/2026`), chính thức đóng **Sprint 9** và hoàn tất **Epic `CKPA-121`** (`Gate G3`).
- **Mở khóa Cổng G4 (`CKPA-152` — Sprint 10):** Chính thức kích hoạt **Epic `CKPA-152`** (*Bàn giao, Khôi phục, Thoát & Đóng Pilot G4*) từ **`08:00 29/12/2026` đến `17:00 01/01/2027 (UTC+7)`**, giải tỏa các thẻ chặn `CKPA-153`, `CKPA-156`, `CKPA-159`, `CKPA-162` và `CKPA-191`.
- **Giữ nguyên quy tắc bảo lưu tag `v1.0.0`:** Tuyệt đối **KHÔNG** gắn tag `v1.0.0` tại Cổng G3; `v1.0.0` chỉ được phát hành sau khi Hội đồng ký nghiệm thu **Cổng Gate G4 (`15%`)**.

---

## PHẦN VI: BẢNG KÝ DUYỆT HỘI ĐỒNG 10 VAI TRÒ CỔNG GATE G3 (`SoD` & `No-Mock`)

> **Kỷ luật No-Mock & SoD (`RULE-11-05`):** Bảng dưới đây dẫn chiếu trung thực trạng thái hồ sơ đã ký của từng vai trò; giữ nguyên trạng thái `PENDING` cho các bước ký duyệt/review trực tiếp trên `CKPA-151` chưa phát sinh.

| Vai trò RFP | Họ và tên | Tham chiếu Hồ sơ Cổng G3 (`P01–P20`) | Trạng thái Ký duyệt Thực tế | Ngày |
| :--- | :--- | :--- | :---: | :---: |
| **`[P1]` Sponsor / PO** *(Assignee `CKPA-151`)* | **Vắn Mỹ Vân** | Chủ trì Hội đồng G3; ban hành **Quyết định 1 (`APPROVE 25%`)**, **Quyết định 2 (`DEFER <= 24m`)**, Retro Sprint 9 & Mở khóa `CKPA-152` | **`SIGNED_APPROVED`** | `2026-12-28` |
| **`[S1]` Delivery Lead** *(Reporter `CKPA-151`)* | **Hoàng Tiến** | Đã hoàn tất `CKPA-133`, `CKPA-150` (`Done`, PR `#22` & `#26`), `CKPA-203` (`Done`, PR `#18`); tiếp nhận Quyết định Kép G3 & đồng duyệt `/Gates_G0_G4/G3/` | **`VERIFIED_VIA_CKPA150_203 / PENDING_S1_CONFIRMATION`** | *28/12/2026* |
| **`[S4]` Independent QA** *(SoD — `0` ca trực)* | **Phạm Quý Hải** | Đã ký Chứng nhận Độc lập `DEL 03` (`CKPA-149` `Done`, `#10914`, `CERTIFIED_G3_PASS_UNDER_WAIVER_V2_2`, PR `#21` & `#128`), `CKPA-124`, `CKPA-135`, `CKPA-195`, `CKPA-202` | **`SIGNED_DEL03_VIA_CKPA149`** | `2026-12-27` |
| **`[P2]` Policy Owner** | **Trương Đình Hữu Tài** | Đã hoàn tất `CKPA-128`, `CKPA-138` (`Done`, PR `#127`: `6/6` referrals, `6/6` KNW 07 `0%` auto-train, `10,52h`) | **`VERIFIED_VIA_CKPA128_138`** | `2026-12-27` |
| **`[P3]` Knowledge Steward** | **Trần Chí Kha** | Đã hoàn tất `CKPA-129`, `CKPA-137` (`Done`, PR `#123`), `11,00h` (`CKPA-150 #10866`), review/merge PR `#128`, `#129` & `#22`; review/merge PR `CKPA-151` | **`VERIFIED_VIA_CKPA137_PR128_129_22 / PENDING_PR_REVIEW`** | `2026-12-27` |
| **`[P4]` Lead Rep User** | **Ngô Thị Trà My** | Đã hoàn tất `CKPA-122`, `CKPA-144` (`Done`, PR `#126` & `#129`: `5/5` Rep Users, `144/144` ca `50/50`) | **`VERIFIED_VIA_CKPA122_144`** | `2026-12-27` |
| **`[P5]` Privacy & Security** | **Nguyễn Anh Khoa** | Đã hoàn tất `CKPA-127`, `CKPA-142` (`Done`, PR `#24 @ 08dcac2`: `20/20` RBAC, `5` CCU, `1,019` audit logs, `SEC 08` Build repo, `0%` PII) | **`VERIFIED_VIA_CKPA127_142`** | `2026-12-27` |
| **`[S2]` Backend / Data** | **Trần Quốc Hưng** | Đã hoàn tất `CKPA-126`, `CKPA-143` (`Done`, PR `#20`: Batch CSV Ngày 10 `snapshot_age = 0,0h`), `CKPA-192`, `CKPA-199` | **`VERIFIED_VIA_CKPA126_143`** | `2026-12-27` |
| **`[S3]` Frontend / AI App** | **Phạm Lương Yến Nhi** | Đã hoàn tất `CKPA-123`, `CKPA-146` (`Done`, Deliverables PR `#25 @ fb53d03`: `ANS 04` & `OPS 08` `P01–P20` PASS), `CKPA-193`, `CKPA-200` | **`VERIFIED_VIA_CKPA123_146`** | `2026-12-27` |
| **`[S5]` DevOps / Infra / Sec** | **Nguyễn Ngọc Duy** | Đã hoàn tất `CKPA-125`, `CKPA-147` (`Done`, ZIP bất biến `12/12` `SHA256SUMS`, `OPS 06 = 100%`, `OPS 07` PASS), `CKPA-186`, `CKPA-194`, `CKPA-201` | **`VERIFIED_VIA_CKPA125_147`** | `2026-12-27` |

---

*Ký xác nhận điện tử (`SIGNED_APPROVED` — `DUAL_DECISION_ISSUED`): **`[P1]` Vắn Mỹ Vân** — Product Owner / Purchaser Sponsor (Công ty Cổ phần Thiết bị Công nghiệp Song Nhật) — Ngày `28/12/2026 (UTC+7)`.*
