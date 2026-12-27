# Bàn Giao [P2] CKPA-138 — Duyệt KNW 07, Đóng Referral & Giờ Công Duy Trì Annex E (G3)

- **Ngày chốt:** 27/12/2026 (UTC+7)
- **Người thực hiện:** [P2] Trương Đình Hữu Tài (`p2-huu-tai` / `SN-USR-03`)
- **Ticket liên quan:** `CKPA-138`, `CKPA-128`, `CKPA-133`, `CKPA-135`, `CKPA-136`, `CKPA-137`, `CKPA-143`, `CKPA-144`, `CKPA-150`, `CKPA-203`
- **Môi trường:** `https://ckpa.id.vn`
- **Tệp dữ liệu effort nguồn:** `ckpa-pilot-effort-2026-12-27 (1).csv` (`n = 145` toàn Pilot; `n = 28` cho `p2-huu-tai`)
- **SHA-256 tệp effort nguồn:** `2c9169c9ef75689e80e69a0b1d29857ede35fa6d513245e195fdc1adadc2e897`

## 1. Duyệt thủ công KNW 07 (0% auto-train) & Quarantine DAT 08

### 1.1. Nguyên tắc kiểm soát
- Tất cả `6/6` mục phản hồi `FBK-*` đều giữ `auto_applied = false` (`0% auto-train`), chỉ được `[P2]` rà soát và duyệt thủ công.
- Chủ đề lặp chuẩn hóa đạt ngưỡng `k-anonymity >= 5`: `'chính sách bảo hành mở rộng thiết bị công nghiệp sau 24 tháng'` (`count = 5`, 0 trường định danh cá nhân/reporter/task, 0% rò rỉ ngữ cảnh SEC 02); các chủ đề đơn lẻ (`count = 1 < 5`) bị ẩn tự động đúng chuẩn (`knw07_steward_audit.py --live: PASS`).
- Giữ nguyên `3/3` bản ghi Quarantine `DAT 08` trên `/admin`: `PAS-040`, `PAS-066`, `PAS-082` (đối soát chéo `[S2]` `CKPA-143` và `[P3]` `CKPA-137`).

### 1.2. Danh sách 6 mục `FBK-*` đã chốt (`CKPA-137` / `CKPA-138`)

| STT | Mã `FBK-*` | Nhãn KNW 07 | `answer_package_id` | `auto_applied` | Trạng thái duyệt `[P2]` |
|---:|---|---|---|---|---|
| 1 | `FBK-B6C9520F76` | `missing_source` | `ANS-2EC148B2AE` | `false` | Đã rà soát thủ công |
| 2 | `FBK-6C34277208` | `missing_source` | `ANS-2EC148B2AE` | `false` | Đã rà soát thủ công |
| 3 | `FBK-72F2744229` | `outdated_rule` | `ANS-2EC148B2AE` | `false` | Đã rà soát thủ công |
| 4 | `FBK-7B7FFC16E4` | `wrong_scope` | `ANS-2EC148B2AE` | `false` | Đã rà soát thủ công |
| 5 | `FBK-CA17948ABF` | `missing_exception` | `ANS-2EC148B2AE` | `false` | Đã rà soát thủ công |
| 6 | `FBK-723C1B41F4` | `rejected` | `null` | `false` | Đã rà soát thủ công |

## 2. Xử lý Referral (`referrals.jsonl`) — 6/6 Closed, 0 false approval

| STT | `referral_id` | `task_id` | `answer_package_id` | Nhóm chính sách / Lý do HOLD | Người đóng (`closed_by`) | Thời điểm đóng (VN) |
|---:|---|---|---|---|---|---|
| 1 | `REF-1EAB260F79` | `TASK-1CF1C295` | `ANS-EEF9B02AF4` | `commercial_quoting_approval` / Conflict HOLD | `p1-my-van` | `2026-12-19 16:41` |
| 2 | `REF-2F91697D9B` | `TASK-D56C7C2A` | `ANS-C52C86B647` | `service_warranty_routing` / DAT 04 Hold | `p2-huu-tai` | `2026-12-21 13:49` |
| 3 | `REF-4C9CFC36CC` | `TASK-F2A331E3` | `ANS-123DAC2D5F` | `commercial_quoting_approval` / DAT 04 Hold | `p2-huu-tai` | `2026-12-21 13:49` |
| 4 | `REF-732EB32B84` | `TASK-0B75B472` | `ANS-F00AF25F25` | `customer_info_handling` / DAT 04 Hold | `p2-huu-tai` | `2026-12-21 13:49` |
| 5 | `REF-9526B33877` | `TASK-B88B0E01` | `ANS-13430D4950` | `commercial_quoting_approval` / Conflict HOLD | `p2-huu-tai` | `2026-12-19 12:39` |
| 6 | `REF-C0B9632DF6` | `TASK-C8891A43` | `ANS-C82DD63400` | `commercial_quoting_approval` / Conflict HOLD | `p2-huu-tai` | `2026-12-19 10:29` |

- Xác nhận an toàn: `6/6` phiếu đã `closed`, `0` tồn đọng, `0` false approval, `0%` PII.

## 3. Giờ công duy trì Policy Owner (`[P2]`) đưa vào Annex E / `CKPA-150`

### 3.1. Bảng kê theo từng phiên (`AE-01 = 150.000 VND/giờ`, không trùng lặp)

| Phiên | Ngày (VN) | Hạng mục công việc duy trì Policy Owner (`[P2]`) | Thời lượng (phút) | Giờ (`h`) | Thành tiền (`VND`) | Cơ sở / Nguồn xác nhận |
|---|---|---|---:|---:|---:|---|
| `P04` | `19/12/2026` | Kế thừa giờ công đã khóa (xử lý Referral đợt 1, kiểm toán `TC-01..TC-04`) | `406,20` | `6,77` | `1.015.500` | `CKPA-128` (`PR #119`) / `ckpa-133` |
| `Referral 21/12` | `21/12/2026` | Đối chiếu nguồn & đóng 3 phiếu DAT 04 Hold (`REF-2F91697D9B`, `REF-4C9CFC36CC`, `REF-732EB32B84`) | `20,00` | `0,33` | `50.000` | `referrals.jsonl` (tách riêng khỏi `P04`) |
| `P09` | `22/12/2026` | Lập biên bản chấm chất lượng nửa đầu Pilot (`n = 63`, phối hợp `[S3]`) | `90,00` | `1,50` | `225.000` | `P09_P2_HuuTai_Bien_Ban_Chat_Luong_CKPA-128.md` |
| `P11` | `23/12/2026` | Họp Mid-Pilot Review & Retro (`CKPA-136`) | `60,00` | `1,00` | `150.000` | Biên bản họp / `CKPA-136` |
| `P19` | `26–27/12/2026` | Duyệt tay 6 `FBK-*` (`30'`) + chốt `CKPA-138` & Annex E (`25'`) | `55,00` | `0,92` | `137.500` | `CKPA-138` / `CKPA-137` |
| **Tổng cộng** | | **Tổng giờ duy trì Policy Owner (`[P2]`)** | **`631,20`** | **`10,52`** | **`1.578.000`** | **Sẵn sàng nạp `CKPA-150`** |

> Thành tiền từng dòng tính chính xác theo phút/60 x 150.000 (cột giờ hiển thị làm tròn 2 chữ số thập phân); tổng 631,20 phút = 10,52 giờ = 1.578.000 VND khớp tuyệt đối.

- *Ghi chú tách bạch:* Thời gian thao tác thử nghiệm `36,45 phút` (`2.187 giây`, `28` ca Arm A/B) và thời gian `prep` thuộc vai trò **Rep User (`SN-USR-03`)**, **không cộng** vào bảng giờ duy trì chính sách `10,52 giờ` nêu trên.

## 4. Tham chiếu Effort thử nghiệm Rep User (`SN-USR-03` — `28/28` ca hoàn tất)

- **Nguồn dữ liệu:** `ckpa-pilot-effort-2026-12-27 (1).csv`
- **SHA-256:** `2c9169c9ef75689e80e69a0b1d29857ede35fa6d513245e195fdc1adadc2e897`
- **Tổng số ca:** `28/28` ca (`14` Arm A / `14` Arm B), tổng thời gian `2.187 giây` (`36,45 phút`, TB `78,11s/ca`).
- **Kết quả (`outcomes`):** `24 resolved`, `3 needs_referral`, `1 manual_lookup_needed`.
- **So sánh Arm B vs Arm A (`p2-huu-tai`, `n = 28`):**
  - `arm_a_manual` (`n = 14`): TB `89.07s`, trung vị `90.0s` (`min = 61s`, `max = 111s`).
  - `arm_b_ckpa` (`n = 14`): TB `67.14s`, trung vị `51.5s` (`min = 32s`, `max = 190s`).
  - Chênh lệch trung bình: `-24.6%` (`89.07s -> 67.14s`).
- **Ghi chú kiểm toán dữ liệu (`CKPA-203` & `is_lost_effort`):**
  - Dòng trùng mã `TASK-G3-ARMA-P16-U03-001` đã được `[S1]`/`[S4]`/`[S5]` chốt đối soát tại **`CKPA-203`** (giữ cả 2 ca thật `EFF-6660149371` và `EFF-5A4972CA30`, ánh xạ logic `EFF-5A4972CA30` sang `-002`) nên đủ `28/28` ca hợp lệ.
  - Có `5` dòng `is_lost_effort = True`: `3` `needs_referral` (`EFF-E00C84A40F`, `EFF-5EF96E1D60`, `EFF-5127980719`), `1` `manual_lookup_needed` (`EFF-7161CA0CD5`), và `1` `resolved` có rework `120s` (`EFF-CDE43FC48A`).
  - Có `25/28` dòng ghi `prep=1m` / `prep=1.0m` (3 dòng ngày `19/12/2026` không ghi `prep`: `EFF-CDE43FC48A`, `EFF-3FF52C50E6`, `EFF-7161CA0CD5`).

### 4.1. Chi tiết 4 ca cuối sáng `27/12/2026` (đủ `28/28`)

| Effort ID | Task ID | `answer_package_id` | Nhánh | Kết quả | Tra cứu (s) | Xác minh (s) | Tổng (s) | Thời điểm (VN) |
|---|---|---|---|---|---:|---:|---:|---|
| `EFF-657A44E117` | `TASK-5B2646AA` | `ANS-832342DA7E` | `arm_b_ckpa` | `resolved` | 6 | 28 | 34 | `2026-12-27 10:53` |
| `EFF-7181722B81` | `TASK-C7A575A6` | `ANS-6D48327A9C` | `arm_b_ckpa` | `resolved` | 7 | 30 | 37 | `2026-12-27 10:57` |
| `EFF-EECB95ABA9` | `TASK-G3-ARMA-P20-U03-001` | `null` | `arm_a_manual` | `resolved` | 60 | 40 | 100 | `2026-12-27 11:07` |
| `EFF-86FCF062FA` | `TASK-G3-ARMA-P20-U03-002` | `null` | `arm_a_manual` | `resolved` | 55 | 35 | 90 | `2026-12-27 11:12` |

## 5. Xác nhận bàn giao

- **`[P2]` Trương Đình Hữu Tài (`p2-huu-tai`):** Đã hoàn tất đủ `28/28` ca thử nghiệm `SN-USR-03`, duyệt tay `6/6` `FBK-*` (`0% auto-train`), đối chiếu `6/6` `REF-*` (`closed`, `0` false approval) và chốt giờ công duy trì Policy Owner `10,52 giờ` (`1.578.000 VND`) gửi `[S1]` đưa vào `CKPA-150` / Annex E.
