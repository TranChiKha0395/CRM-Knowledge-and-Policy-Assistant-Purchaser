# Gói CSV Vận hành G3-Ext (`2027-03-01`) — `CKPA-205` (`ADD01`)

- **Jira Key:** `CKPA-205` (`[G3][ADD01] Gói CSV G3-Ext 2027-03-01 & Sync 3 dòng DV`)
- **Parent:** `CKPA-204` (`[G3][ADD-G3] Phụ lục nối tiếp G3 & Khắc phục 19 Audit`)
- **Blocked By:** `CKPA-206` (`ADD02` — `[P1]` ký Phụ lục v3.0) & `CKPA-216` (`ADD12` — `[P5]` ký kiểm soát quy trình `3d344ab`)
- **Phụ trách:** `[P3]` Trần Chí Kha (Knowledge & Data Steward)
- **Reviewer (SoD):** `[P2]` Hữu Tài (Policy Owner)
- **Baseline Live VM:** `Song-Nhat/CRM-Knowledge-and-Policy-Assistant` `origin/main @ 3d344ab` (`0` sửa mã nguồn, `O1 = OFF`, `0% PII`, `Asia/Ho_Chi_Minh`)
- **Trạng thái hiện tại:** `PREPARED_AWAITING_ADD02_ADD12_SIGNOFF_FOR_LIVE_IMPORT` *(ĐÃ đóng gói & kiểm định cục bộ 100%; chưa nạp Live VM do đang chờ `CKPA-206` & `CKPA-216` hoàn tất ký duyệt)*

---

## 1. Mục tiêu & Căn cứ kỹ thuật trên `origin/main @ 3d344ab`

- **Gỡ rủi ro `CRITICAL-01` (mốc `00:00 01/01/2027`):** Trên `origin/main @ 3d344ab`, tác vụ `worker/src/tasks/index_task.py` (`activate_scheduled_policies`, chạy mỗi 60 giây) truy vấn:
  ```sql
  SELECT ... FROM policy_versions AS pv
  JOIN document_versions AS dv ON dv.id = pv.document_version_id
  WHERE pv.status = 'scheduled' AND pv.effective_from <= :now_vn
  ```
- Nếu giữ nguyên `effective_from = 2027-01-01T00:00:00+07:00`, lúc `00:00 01/01/2027` hệ thống sẽ tự chuyển `scheduled -> effective` và làm `superseded` các phiên bản `v1.0` đang vận hành trong chu kỳ nối tiếp `W10–W12`.
- **Xác minh phạm vi không ảnh hưởng:** Bản ghi `PAS-088` (`DOC003-VER-001-REV`, `effective_from = 2027-01-15T00:00:00+07:00`) có `status = owner_reviewed` (không phải `scheduled`) nên không bị `activate_scheduled_policies` kích hoạt.
- **Bất biến Kho Git `data/g1/full/`:** Toàn bộ `14/14` tệp trong `data/g1/full/` giữ nguyên `100%` SHA-256 (`verify-corpus-sync` **PASS**, `0` chỉnh sửa).

---

## 2. Đối chiếu Diff từng ô của Gói CSV Vận hành (`2027-01-01` -> `2027-03-01`)

| Tệp nguồn (`data/g1/full/`) | Tệp vận hành (`data/g3/addendum-v3/`) | Số dòng / cột | Số ô thay đổi | SHA-256 (LF) |
| :--- | :--- | :---: | :---: | :--- |
| `Policy_Corpus_G1_Full.csv` | `Policy_Corpus_G3_Ext_2027_03_01.csv` | `96` dòng / `21` cột | `4` ô (`effective_from`) | `b0ca181278df0f01ec4012943af1f00c9390a7376e2fcf7fd47ccd1a57b24263` |
| `Critical_Fields_G1_Full.csv` | `Critical_Fields_G3_Ext_2027_03_01.csv` | `40` dòng / `23` cột | `4` ô (`effective_from`) | `2a347a620138d382046c226dde0b0ca943d33851a5b6d4f8951f2c72638d320f` |

### 2.1. Chi tiết `4` đoạn `scheduled` thay đổi (`Policy_Corpus_G3_Ext_2027_03_01.csv`)

| Dòng CSV | `passage_id` | `document_version_id` | `status` | `effective_from` cũ | `effective_from` mới |
| :---: | :--- | :--- | :---: | :--- | :--- |
| `45` | `PAS-044` | `DOC001-VER-002` | `scheduled` | `2027-01-01T00:00:00+07:00` | `2027-03-01T00:00:00+07:00` |
| `46` | `PAS-045` | `DOC001-VER-002` | `scheduled` | `2027-01-01T00:00:00+07:00` | `2027-03-01T00:00:00+07:00` |
| `69` | `PAS-068` | `DOC002-VER-002` | `scheduled` | `2027-01-01T00:00:00+07:00` | `2027-03-01T00:00:00+07:00` |
| `87` | `PAS-086` | `DOC003-VER-002` | `scheduled` | `2027-01-01T00:00:00+07:00` | `2027-03-01T00:00:00+07:00` |

### 2.2. Chi tiết `4` trường trọng yếu `scheduled` thay đổi (`Critical_Fields_G3_Ext_2027_03_01.csv`)

| Dòng CSV | `field_id` | `policy_version_id` | `document_version_id` | `status` | `effective_from` cũ | `effective_from` mới |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| `20` | `CF-019` | `PV-002` | `DOC001-VER-002` | `scheduled` | `2027-01-01T00:00:00+07:00` | `2027-03-01T00:00:00+07:00` |
| `21` | `CF-020` | `PV-002` | `DOC001-VER-002` | `scheduled` | `2027-01-01T00:00:00+07:00` | `2027-03-01T00:00:00+07:00` |
| `30` | `CF-029` | `PV-002-V2` | `DOC002-VER-002` | `scheduled` | `2027-01-01T00:00:00+07:00` | `2027-03-01T00:00:00+07:00` |
| `38` | `CF-037` | `PV-003-V2` | `DOC003-VER-002` | `scheduled` | `2027-01-01T00:00:00+07:00` | `2027-03-01T00:00:00+07:00` |

---

## 3. Kế hoạch nạp Live VM & Đối soát 2 bảng SQL (chạy ngay sau khi `CKPA-206` & `CKPA-216` ký xong)

1. **Điều kiện mở khóa (bắt buộc):**
   - `CKPA-206` (`ADD02`) được `[P1]` / `[P5]` / `[S1]` / `[S4]` ký duyệt (`PURCH: governance/g3/`).
   - `CKPA-216` (`ADD12`) được `[P5]` ký & `[P3]` phê duyệt (`PURCH: security/g3/`).
2. **Bước nạp của `[P3]` trên `https://ckpa.id.vn` (`steward` `p3-chi-kha`, đăng xuất sạch cuối phiên `<= 5` CCU):**
   - Nạp `full_snapshot` cặp tệp `Policy_Corpus_G3_Ext_2027_03_01.csv` (`96 = 93 + 3` quarantine) và `Critical_Fields_G3_Ext_2027_03_01.csv` (`40 = 40 + 0`).
   - Lưu `batch_id`, `snapshot_age.json`, `manifest.json` vào thư mục này.
3. **Bước kiểm chứng & đồng bộ 3 dòng `document_versions` của `[S5]` (`0 DELETE`):**
   - Vì `_upsert_critical_field` trên `3d344ab` cập nhật `policy_versions.effective_from` nhưng không tự ghi đè `document_versions.effective_from` của bản ghi đã tồn tại, `[S5]` kiểm tra SQL chỉ đọc cả `policy_versions` và `document_versions`.
   - Nếu `DOC001-VER-002`, `DOC002-VER-002`, `DOC003-VER-002` trong `document_versions` vẫn giữ `2027-01-01`, `[S5]` thực hiện đồng bộ metadata 1 lần đúng `3` dòng sang `2027-03-01T00:00:00+07:00` (`0 DELETE`, có đồng thuận `4/4` `[P1]/[P2]/[P5]/[S4]` & dump trước/sau) sao cho truy vấn `status='scheduled' AND effective_from <= '2027-01-31 23:59:59+07'` trả về **`0` dòng** trên cả 2 bảng.

---

## 4. Kiểm định tự động cục bộ (`2026-12-29`)

- `ci_purchaser_guard.py`: **PASS** (`0` lỗi BOM/PII/O1/CSV schema `21`/`23` cột/`SHA256SUMS.txt`).
- `g2_metrics_auditor.py verify-corpus-sync`: **PASS** (`14/14` tệp `data/g1/full/` khớp `100%` SHA-256 giữa Purchaser & Supplier).
- `g3_pr_evidence_auditor.py audit-md`: **PASS** (`0` BOM, `0` CRLF, bảng Markdown chuẩn).
