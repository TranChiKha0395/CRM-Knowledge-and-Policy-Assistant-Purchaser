# Đóng Tồn Đọng Kiểm Toán `m-04` & `m-06` (`PURCH: data/`) — `CKPA-213` (`ADD09`)

- **Jira Key:** `CKPA-213` (`[G3][ADD09] Đóng M-04/M-05/m-04 CSV & Sửa công thức m-05`)
- **Parent:** `CKPA-204` (`[G3][ADD-G3] Phụ lục nối tiếp G3 & Khắc phục 19 Audit`)
- **Phụ trách:** `[P3]` Trần Chí Kha (Knowledge & Data Steward)
- **Reviewer (SoD):** `[P2]` Hữu Tài (Policy Owner)
- **Phạm vi PR #1 (`PURCH: data/`):** Chỉ chỉnh sửa/bổ sung trong cây thư mục `data/g3/`, giữ nguyên `14/14` tệp `data/g1/full/` (`verify-corpus-sync` **PASS**, `0` thay đổi `governance/`).

## Nội dung khắc phục (`m-04` & `m-06`)

1. **Đóng `m-04` — Nguồn CSV giờ công `[P3]` giai đoạn `P13–P20` (`3,50h` = `525.000 VND`, lũy kế `11,00h` = `1.650.000 VND`):**
   - Bổ sung [`ckpa-213-p3-steward-maintenance-hours-p13-p20-and-p01-p20-annex-e.csv`](./ckpa-213-p3-steward-maintenance-hours-p13-p20-and-p01-p20-annex-e.csv) kế thừa chuẩn 13 cột từ [`data/g3/ckpa-137/ckpa-137-p3-steward-maintenance-hours-p01-p12-annex-e.csv`](../ckpa-137/ckpa-137-p3-steward-maintenance-hours-p01-p12-annex-e.csv).
   - Khớp `100%` chi tiết `P3-G3-LOG-008..010` (`1,50h + 1,00h + 1,00h = 3,50h`) với comment bàn giao `CKPA-150 #10866` (`27/12/2026`) và bảng khóa sổ `CKPA-150` (`OWN-P3-006..008`, lũy kế `P01–P20 = 11,00h = 1.650.000 VND`).
2. **Đóng `m-06` (`PURCH: data/g3/ckpa-129/`) — Dọn chuỗi trạng thái `PENDING` cũ:**
   - Cập nhật dòng ký duyệt của `[P3]` trong [`data/g3/ckpa-129/CKPA-129_Doi_Soat_CSV_Dot1_Va_Khoi_Tao_5_Nhan_KNW07.md`](../ckpa-129/CKPA-129_Doi_Soat_CSV_Dot1_Va_Khoi_Tao_5_Nhan_KNW07.md) từ `PENDING_P3_APPROVAL_AND_MERGE` sang `SIGNED_APPROVED_AND_MERGED` (truy vết chính xác `PR #117 @ f0a35b3`, Jira `CKPA-129 #10729`, `Done 2026-12-18`).

## Danh mục tệp
- `ckpa-213-p3-steward-maintenance-hours-p13-p20-and-p01-p20-annex-e.csv` — Nguồn CSV giờ công `[P3]` `P13–P20` (`3,50h`) & tổng lũy kế `P01–P20` (`11,00h`).
- `README.md` — Tài liệu truy vết đóng `m-04` & `m-06` phía Purchaser.
- `SHA256SUMS.txt` — Manifest SHA-256 chuẩn UTF-8 no-BOM LF.
