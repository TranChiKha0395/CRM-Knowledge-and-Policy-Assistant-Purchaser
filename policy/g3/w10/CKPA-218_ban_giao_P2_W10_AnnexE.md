# Bàn Giao [P2] CKPA-218 — Duyệt CSV 2027-03-01, Referral, KNW 07 & Giờ Công Duy Trì Annex E (W10 / G3)

- **Ngày chốt:** 02/01/2027 (Hạn chót: 17:00 03/01/2027 UTC+7)
- **Sprint:** Sprint 10: `28/12/2026 – 02/01/2027`; cửa sổ `W10` (`W2-G3`) hiệu lực: `29/12/2026 – 02/01/2027` (5 ngày làm việc; ngày `28/12/2026` là ngày đệm tách riêng *Inter-Week Transition Day*, P21–P22 theo `CKPA-206`, `CKPA-238` và `CKPA-217` `PR #137`)
- **Người thực hiện:** [P2] Trương Đình Hữu Tài (`p2-huu-tai` / `SN-USR-03`)
- **Reviewer (SoD):** [P3] Trần Chí Kha (`p3-chi-kha`)
- **Ticket liên quan:** `CKPA-218`, `CKPA-205`, `CKPA-217`, `CKPA-238`, `CKPA-137`, `CKPA-138`
- **Môi trường:** `https://ckpa.id.vn` (`O1 = OFF`, `0% PII`, `Asia/Ho_Chi_Minh`)
- **Tệp dữ liệu effort nguồn:** `ckpa-pilot-effort-2027-01-02.csv` (`n = 209` toàn Pilot; `n = 40` lũy kế cho `p2-huu-tai` = `28` W1 + `2` ngày đệm `28/12` theo `CKPA-238` + `10` `W10`; `n = 10` riêng `W10`)
- **SHA-256 tệp effort nguồn:** `9e78777f2f4651a8fc6bb979cf035d00230068c155285d9df0668b4fcaa89fa6`

## 1. Phê duyệt chuyên môn gói CSV vận hành `2027-03-01` (`CKPA-205`)

- **Xác nhận nguồn (`PURCH: data/g3/addendum-v3/`):**
  - `PR #133` đã được `[P2]` review SoD (`#10987`) và hợp nhất vào `PURCH@develop` (`37df29a`); `14/14` tệp `data/g1/full/` giữ nguyên vẹn `100%` SHA-256.
  - Đã nạp `full_snapshot` lên Live VM lúc `2026-12-29T15:56:07+07:00` (`96 = 93 accepted + 3 quarantined`, `40/40 Critical Fields`, `90/90 active/indexed`, `snapshot_age_hours = 0.0`).
  - `[S5]` đã kiểm chứng SQL 2 bảng & đồng bộ metadata `3` dòng `document_versions` (`0 DELETE`, dump trước/sau lưu tại `DELIV: DEL03_Evidence/G3_Pilot/W2_W4_Controls/vm_host_and_sql_verify_2026-12-30.txt`, dẫn chiếu tại `CKPA-205 #11002`); truy vấn `status='scheduled' AND effective_from <= '2027-01-31 23:59:59+07'` trả về **`0` dòng** trên cả `policy_versions` và `document_versions`.
  - `[P3]` Trần Chí Kha đã đối soát 100% DoD và chuyển `CKPA-205 -> Done`.

### 1.1. SHA-256 đối soát tệp vận hành (`SHA256SUMS.txt`)

| Tệp (`data/g3/addendum-v3/`) | Kích thước / Schema | SHA-256 (LF) |
|---|---|---|
| `Policy_Corpus_G3_Ext_2027_03_01.csv` | `96` dòng / `21` cột | `b0ca181278df0f01ec4012943af1f00c9390a7376e2fcf7fd47ccd1a57b24263` |
| `Critical_Fields_G3_Ext_2027_03_01.csv` | `40` dòng / `23` cột | `2a347a620138d382046c226dde0b0ca943d33851a5b6d4f8951f2c72638d320f` |
| `CKPA-205_ADD01_Goi_CSV_G3_Ext_2027_03_01_Bao_Cao.md` | Báo cáo nạp Live VM | `1eeba4fd45f78d3e03b1f56381164228ffa9986e373291360149134d54e1f13b` |

### 1.2. Xác nhận dời ngày hiệu lực `2027-03-01` (4 `PAS-*` & 4 `CF-*`)

| Loại | Mã | `document_version_id` | `policy_version_id` | `status` | `effective_from` mới |
|---|---|---|---|---|---|
| Passage | `PAS-044` | `DOC001-VER-002` | — | `scheduled` | `2027-03-01T00:00:00+07:00` |
| Passage | `PAS-045` | `DOC001-VER-002` | — | `scheduled` | `2027-03-01T00:00:00+07:00` |
| Passage | `PAS-068` | `DOC002-VER-002` | — | `scheduled` | `2027-03-01T00:00:00+07:00` |
| Passage | `PAS-086` | `DOC003-VER-002` | — | `scheduled` | `2027-03-01T00:00:00+07:00` |
| Critical Field | `CF-019` | `DOC001-VER-002` | `PV-002` | `scheduled` | `2027-03-01T00:00:00+07:00` |
| Critical Field | `CF-020` | `DOC001-VER-002` | `PV-002` | `scheduled` | `2027-03-01T00:00:00+07:00` |
| Critical Field | `CF-029` | `DOC002-VER-002` | `PV-002-V2` | `scheduled` | `2027-03-01T00:00:00+07:00` |
| Critical Field | `CF-037` | `DOC003-VER-002` | `PV-003-V2` | `scheduled` | `2027-03-01T00:00:00+07:00` |

## 2. Duy trì quản trị tri thức `KNW 05` (Referral) & `KNW 07` (Feedback) trong `W10`

### 2.1. Phiếu Referral (`KNW 05`) — `100%` xử lý đúng luồng, `0` tồn đọng
- **Phát sinh mới trong `W10` (`29/12/2026 – 02/01/2027`):** `0` phiếu.
- **Lũy kế toàn hệ thống (`/referrals`):** `6/6` phiếu đã `Đã đóng` (`0` chờ xử lý, `0` chủ chính sách đã phản hồi), `0` false approval, `0% PII`, tuân thủ luồng 2 lớp `[P2]/[P1]` (`F-08`).
- Các phiếu đóng trước `W10` (19–21/12/2026): `REF-4C9CFC36CC`, `REF-2F91697D9B`, `REF-732EB32B84`, `REF-9526B33877`, `REF-C0B9632DF6` (`p2-huu-tai`) và `REF-1EAB260F79` (`p1-my-van`).

### 2.2. Feedback (`KNW 07`) — Duyệt thủ công, `0% auto-train`
- **Phát sinh tự nhiên mới trong `W10` (`29/12/2026 – 02/01/2027`):** `0` mục.
- **Trạng thái hàng đợi (`/referrals?tab=feedback`):** `6` mục hiển thị từ `CKPA-137` ngày `23/12/2026 10:37 (VN)` (`FBK-B6C9520F76`, `FBK-6C34277208`, `FBK-72F2744229`, `FBK-7B7FFC16E4`, `FBK-CA17948ABF`, `FBK-723C1B41F4`) đều đã được `[P2]` rà soát thủ công tại `CKPA-138` (hệ thống giữ nguyên `feedback_candidate` / `auto_applied = false` trên UI, `0% auto-train`).
- Toàn bộ giữ `auto_applied = false` (`0% auto-train`), chỉ rà soát/duyệt thủ công bởi `[P2]`.
- Giữ nguyên `3/3` bản ghi Quarantine `DAT 08`: `PAS-040`, `PAS-066`, `PAS-082`.

## 3. Giờ công duy trì Policy Owner (`[P2]`) tuần `W10` đưa vào Annex E

### 3.1. Bảng kê giờ công (`AE-01 = 150.000 VND/giờ`, không trùng lặp)

| Ngày (VN) | Hạng mục công việc duy trì Policy Owner (`[P2]`) | Thời lượng (phút) | Giờ (`h`) | Thành tiền (`VND`) | Cơ sở / Nguồn xác nhận |
|---|---|---:|---:|---:|---|
| `29–30/12/2026` | SoD review `PR #133` gói CSV vận hành `2027-03-01` (`CKPA-205`, đối soát `PAS-044/045/068/086` & `CF-019/020/029/037`, kiểm tra SHA-256) | `120,00` | `2,00` | `300.000` | `CKPA-205` (`PR #133` / `#10987`, merged `01:40 30/12`) |
| `30/12/2026` | Xác nhận đồng thuận metadata SQL 3 dòng `document_versions` (`CKPA-205`, `0 DELETE`) & kiểm tra Live VM | `45,00` | `0,75` | `112.500` | `DELIV / CKPA-205 #11002` (`vm_host_and_sql_verify_2026-12-30.txt`) |
| `31/12/2026 – 02/01/2027` | Theo dõi & rà soát Referral `KNW 05` (`6/6 closed`, `0` phiếu mới `W10`) và Feedback `KNW 07` (`6` mục `CKPA-137` đã rà soát thủ công tại `CKPA-138`, `0% auto-train`) | `60,00` | `1,00` | `150.000` | `/referrals`, `/referrals?tab=feedback` |
| `02/01/2027` | Đối soát effort pilot `W10` (`10/10` ca `SN-USR-03`), lập biên bản bàn giao `CKPA-218` & đóng gói PR `policy/g3/w10/` | `75,00` | `1,25` | `187.500` | `ckpa-pilot-effort-2027-01-02.csv` / `CKPA-218` |
| **Tổng cộng** | **Tổng giờ duy trì Policy Owner (`[P2]`) tuần `W10`** | **`300,00`** | **`5,00`** | **`750.000`** | **Sẵn sàng `[P3]` duyệt `policy/g3/w10/`** |

- *Ghi chú tách bạch:* Thời gian thao tác thử nghiệm `W10` của vai trò **Rep User (`SN-USR-03`)** là `13,08 phút` (`785 giây`, `10` ca Arm A/B) cùng thời gian `prep` **không cộng** vào bảng giờ duy trì chính sách `5,00 giờ` nêu trên.

## 4. Tham chiếu Effort thử nghiệm Rep User (`SN-USR-03` — `10/10` ca `W10` hoàn tất)

- **Nguồn dữ liệu:** `ckpa-pilot-effort-2027-01-02.csv`
- **SHA-256:** `9e78777f2f4651a8fc6bb979cf035d00230068c155285d9df0668b4fcaa89fa6`
- **Tổng số ca `W10`:** `10/10` ca (`5` Arm A / `5` Arm B), `10 resolved`, `0 is_lost_effort`, tổng thời gian `785 giây` (`13,08 phút`, TB `78,50s/ca`).
- **So sánh Arm B vs Arm A (`p2-huu-tai`, `W10`, `n = 10`):**
  - `arm_a_manual` (`n = 5`): TB `102,00s`, trung vị `100,0s` (`min = 95s`, `max = 110s`).
  - `arm_b_ckpa` (`n = 5`): TB `55,00s`, trung vị `49,0s` (`min = 20s`, `max = 99s`).
  - Chênh lệch trung bình: `-46,08%` (`102,00s -> 55,00s`).

### 4.1. Chi tiết `10/10` ca `W10` (`p2-huu-tai`)

| Effort ID | Task ID | `answer_package_id` | Nhánh | Kết quả | Tra cứu (s) | Xác minh (s) | Tổng (s) | Thời điểm (VN) |
|---|---|---|---|---|---:|---:|---:|---|
| `EFF-6F3F1A780F` | `TASK-G3-W10-D1-U03-A1` | `null` | `arm_a_manual` | `resolved` | 45 | 55 | 100 | `2026-12-29 13:36` |
| `EFF-EAFF8A0862` | `TASK-0B4F5E79` | `ANS-5DBC933F33` | `arm_b_ckpa` | `resolved` | 5 | 15 | 20 | `2026-12-29 13:37` |
| `EFF-BF4144E184` | `TASK-9332BF40` | `ANS-94819FE7AB` | `arm_b_ckpa` | `resolved` | 0 | 48 | 48 | `2026-12-30 13:31` |
| `EFF-B7CB7FF99A` | `TASK-G3-W10-D2-U03-A1` | `null` | `arm_a_manual` | `resolved` | 50 | 50 | 100 | `2026-12-30 13:37` |
| `EFF-2A00BABDEB` | `TASK-G3-W10-D3-U03-A1` | `null` | `arm_a_manual` | `resolved` | 60 | 45 | 105 | `2026-12-31 14:17` |
| `EFF-3369A7994D` | `TASK-55290601` | `ANS-5D3F73393C` | `arm_b_ckpa` | `resolved` | 7 | 42 | 49 | `2026-12-31 14:22` |
| `EFF-EF9E714E13` | `TASK-03C53CA7` | `ANS-F81442C045` | `arm_b_ckpa` | `resolved` | 2 | 97 | 99 | `2027-01-01 10:48` |
| `EFF-C82D7F60FC` | `TASK-G3-W10-D4-U03-A1` | `null` | `arm_a_manual` | `resolved` | 50 | 45 | 95 | `2027-01-01 10:51` |
| `EFF-8D424FC36A` | `TASK-G3-W10-D5-U03-A1` | `null` | `arm_a_manual` | `resolved` | 50 | 60 | 110 | `2027-01-02 08:33` |
| `EFF-E8375F9874` | `TASK-3750603F` | `ANS-A40BF96E19` | `arm_b_ckpa` | `resolved` | 7 | 52 | 59 | `2027-01-02 08:36` |

## 5. Xác nhận bàn giao

- **`[P2]` Trương Đình Hữu Tài (`p2-huu-tai`):** Đã phê duyệt chuyên môn gói CSV vận hành `2027-03-01` (`CKPA-205`), duy trì quản trị tri thức `KNW 05/07` (`100%` Referral đúng luồng, `0` tồn đọng, `0% auto-train`, `0% PII`, `O1 = OFF`), hoàn tất `10/10` ca pilot `W10` (`SN-USR-03`) và chốt bảng giờ công duy trì Policy Owner `5,00 giờ` (`750.000 VND`) nộp tại `PURCH: policy/g3/w10/` chờ `[P3]` Trần Chí Kha review SoD.
