# BIÊN BẢN NGHIỆM THU CỔNG GATE G2 (25%), QUYẾT ĐỊNH CHUYỂN TAG `v0.3.0-g2-supervised` & LỆNH MỞ 20 NGÀY PILOT G3 (`CKPA-119`)
## ĐỐI SOÁT 8/8 TIÊU CHÍ `G2-AC01..G2-AC08` (0 CRITICAL CONTROL), PHÊ DUYỆT GIẢI NGÂN MỐC 3 (25% — LŨY KẾ 60%) & KÍCH HOẠT SỬ DỤNG CÓ GIÁM SÁT TỪ `2027-01-04`

> **Dự án:** Trợ lý Tri thức và Chính sách CRM (SongNhat CRM Knowledge and Policy Assistant — SCRM / CKPA)  
> **Chủ đầu tư / Bên mua (Purchaser):** Công ty Cổ phần Thiết bị Công nghiệp Song Nhật  
> **Cấp thẩm quyền phê duyệt (Assignee):** `[P1]` Vắn Mỹ Vân *(Purchaser Sponsor / Product Owner — Chủ tịch Hội đồng Thẩm định & Nghiệm thu)*  
> **Người giao / Giám sát (Reporter):** `[S1]` Hoàng Tiến *(Named Lead / Scrum Master — `Assignee != Reporter`)*  
> **Collaborators:** `[P2]` Trương Đình Hữu Tài, `[P3]` Trần Chí Kha, `[P4]` Ngô Thị Trà My, `[P5]` Nguyễn Anh Khoa, `[S4]` Phạm Quý Hải  
> **Mã công việc Jira:** `CKPA-119` (`[G2][Mục12] Ký G2 (25%) & Mở 20 ngày Pilot G3`) | **Parent Epic:** `CKPA-85`  
> **Mã Tiêu chí Cổng G2:** `G2-AC01..G2-AC08` (`0` lỗi Critical Control) | **Truy vết RFP:** Mục 8, Mục 9 (Gate G2), Mục 10 (holiday shift `2027-01-01 -> 2027-01-04`), Mục 11 (SoD), Mục 12 (Mốc 25% G2, lũy kế 60%), Mục 14, Annex C, Annex D, Annex E, Annex F  
> **Nhánh Git (Purchaser Repo):** `gov/CKPA-119-g2-acceptance-signoff-pilot-g3` *(Base: `develop @ 88d7a94f`, đồng bộ trên Purchaser `main @ 618e8d43`)*  
> **Mốc đóng băng phần mềm nghiệm thu (Supplier Repo):** **`v0.3.7.8-g2-rc`** (`main @ 05afd7cad0f635489ba3ebe3cfbc69566db5567a`) + `Errata v2.2` (`ckpa-dev-val-eval/sealed-eval-repo @ 3d9f70666cb3bedce55076be75473d83c8dc8c85`)  
> **Tag phát hành được duyệt chuyển sau G2:** **`v0.3.0-g2-supervised`** *(giữ nguyên tag **`v1.0.0`** cho sau nghiệm thu Gate G4)*  
> **Ngày lập & ký duyệt của PO (`[P1]`):** `17/12/2026` *(Giờ Việt Nam — `UTC+7`)*  
> **Trạng thái văn kiện (Fail-Closed & No-Mock):** **`SIGNED_BY_P1_PO — APPROVED_OPTION_B (CONDITIONAL G2 ACCEPTANCE, 25% MILESTONE 3 & 20-DAY PILOT G3 LAUNCH FROM 2027-01-04 | PENDING PR REVIEW & S1 REPORTER CONFIRMATION TO TRANSITION CKPA-119 -> DONE)`**

---

## MỤC LỤC VĂN KIỆN NGHIỆM THU CỔNG GATE G2

- **PHẦN I:** ĐỐI SOÁT ĐÓNG TOÀN BỘ `6/6` ĐIỂM KIỂM TRA TIỀN THẨM ĐỊNH (`CKPA-118`) & `4/4` ĐIỀU KIỆN BẮT BUỘC CHỐT G2 (`CKPA-183`)
- **PHẦN II:** BẢNG ĐỐI SOÁT `8/8` TIÊU CHÍ CHẤP NHẬN CỔNG G2 (`G2-AC01..G2-AC08`) & KIỂM KÊ TIẾN ĐỘ EPIC `CKPA-85`
- **PHẦN III:** QUYẾT ĐỊNH NGHIỆM THU CỔNG GATE G2, PHÊ DUYỆT TAG `v0.3.0-g2-supervised` & ĐIỀU KIỆN HẬU G2 / PRE-G3
- **PHẦN IV:** LỆNH MỞ 20 NGÀY LÀM VIỆC SỬ DỤNG CÓ GIÁM SÁT (PILOT GATE G3 — KHỞI ĐỘNG `2027-01-04`)
- **PHẦN V:** LỆNH PHÊ DUYỆT GIẢI NGÂN MỐC 3 (25% — LŨY KẾ 60%) & ĐIỀU KIỆN BẢO VỆ TÀI CHÍNH (`DEL 05` / `CKPA-39`)
- **PHẦN VI:** BẢNG KÝ DUYỆT NGHIỆM THU & XÁC NHẬN ĐỒNG THUẬN HỘI ĐỒNG CỔNG G2 (`SoD` & `No-Mock`)

---

## PHẦN I: ĐỐI SOÁT ĐÓNG TOÀN BỘ `6/6` ĐIỂM KIỂM TRA TIỀN THẨM ĐỊNH (`CKPA-118`) & `4/4` ĐIỀU KIỆN BẮT BUỘC (`CKPA-183`)

### 1.1. Xác nhận hoàn tất `6/6` điểm kiểm tra từ Phiếu Tiền thẩm định PO (`CKPA-118`)

Đối chiếu trực tiếp với danh sách `6` điểm kiểm tra mở đã lập tại [Phiếu Tiền thẩm định Cổng G2 (`CKPA-118`)](./P1_CKPA118_Phieu_Tien_Tham_Dinh_PO_Gate_G2.md) (`03/12/2026`), toàn bộ `6/6` hạng mục đã được đóng bằng bằng chứng thực tế trên nhánh `main` của kho Purchaser (`618e8d43`) và kho Supplier (`05afd7ca`):

| STT | Điểm kiểm tra trong `CKPA-118` | Kết quả đối soát thực tế chốt ngày `17/12/2026` | Trạng thái |
| :---: | :--- | :--- | :---: |
| **1** | **Chốt Gói Pháp lý `CKPA-116` (`G2-AC07`)** | `[P1]`, `[S1]`, `[S5]` đã hoàn tất đồng ký trên Jira `CKPA-116` (`03/12/2026`); PR #82 hợp nhất vào `develop` → `main` tại [CKPA-116](../../security/g2/CKPA-116_Bo_Van_Ban_Ky_Duyet_Phap_Ly_Pre_G2_Final.md) (`CKPA-103`, `CKPA-104`, `CKPA-116` đều **`Done`**). | **ĐÃ ĐÓNG (`Done`)** |
| **2** | **Đóng băng Bản phát hành `DEL 02` & UAT `WP 04/05`** | Đóng băng mốc cuối Gate G2 tại **`v0.3.7.8-g2-rc`** (`main @ 05afd7cad0f635489ba3ebe3cfbc69566db5567a`, PR #105/#106 CI PASS, dừng `v0.3.7.9-g2-rc`, `Same Cleaned Corpus 14/14 MATCH`). Đã đóng `CKPA-93` (PR #93), `CKPA-95` (PR #85/#100) và `CKPA-96` (PR #84) sang **`Done`**. | **ĐÃ ĐÓNG (`Done`)** |
| **3** | **Benchmark Hiệu năng & Sẵn sàng Pilot (`G2-AC03`)** | `CKPA-98`, `CKPA-99`, `CKPA-114` đều **`Done`**; `OPS05-002` thu hồi giữa chừng & xóa cache đạt **`1.039s <= 300s`** (`PASS`). Riêng việc chạy lại `OPS 02` live (`5 CCU x 100 request`) với LLM thật (`BUG-05`) được quản trị minh bạch theo diện **defer Pre-G3** tại [Written Risk Acceptance v2.5](./P1_CKPA100_106_Written_Risk_Acceptance_G2_v037.md) (bắt buộc kiểm chứng trước giờ khởi động Pilot G3 `2027-01-04`). | **ĐÃ ĐÓNG CÓ ĐIỀU KIỆN (`BUG-05` Pre-G3)** |
| **4** | **Đánh giá Độc lập `100 Sealed + 80 Challenges` (`G2-AC04`, `G2-AC05`)** | Toàn bộ chuỗi `CKPA-100`, `CKPA-106`, `CKPA-107` (PR #108), `CKPA-108` (PR #106), `CKPA-111` (PR #109), `CKPA-115` (PR #112) và `CKPA-117` (PR #106) đều **`Done`** và đã đồng bộ lên Purchaser **`main @ 618e8d43`** (PR #113, CI `SUCCESS`). Kết quả Hướng B: `100 Sealed Recall@5 = 95.00%`, `80 Challenges Recall@5 = 95.31%` (`61/64`, `Hit@8 = 100.00%`), **`0` lỗi Critical Control**. | **ĐÃ ĐÓNG (`Done` — Option B)** |
| **5** | **UAT 5 Rep Users, Fallback & Đào tạo (`G2-AC06`, `G2-AC08`)** | `CKPA-109`, `CKPA-110` (PR #107), `CKPA-112` (PR #83) và `CKPA-113` (PR #102) đều **`Done`**. `CKPA-93` live đạt `33/40 = 82.5% >= 80%`, `p95 = 3.15s`, `0` bịa trích dẫn; `CKPA-110` Phần B Manual Fallback Drill **`APPROVED 100%`** (`#10508`); `5/5` Rep Users ký thật + `15` suất `RESERVED_CAPACITY_SLOT` theo Scope Clarification (`[P1]` `#10589`). | **ĐÃ ĐÓNG (`Done`)** |
| **6** | **Bảo vệ Thương mại (`DEL 05` / `CKPA-39`)** | Giữ nguyên rào chắn kế toán bảo thủ kế thừa từ G0 (`CKPA-42`) và G1 ([CKPA-81](../g1/gate-signoff/P1_CKPA81_Bien_Ban_Nghiem_Thu_Gate_G1_Va_Lenh_Giai_Ngan_25pct.md)): chỉ chuyển khoản khi đủ bảng giá thương mại `14` dòng VND thực tế + VAT tại `CKPA-39` và hóa đơn VAT hợp lệ. | **DUY TRÌ BẮT BUỘC** |

### 1.2. Xác nhận hoàn tất `4/4` hạng mục thủ tục bắt buộc chốt Gate G2 (`CKPA-183` `#10664` & `#10685`)

1. **`QEI-01` — Written Risk Acceptance v2.5 (`FINAL G2 ADDENDUM`):** `[P1]` ban hành tại [P1_CKPA100_106_Written_Risk_Acceptance_G2_v037.md](./P1_CKPA100_106_Written_Risk_Acceptance_G2_v037.md), được `[P5]` Nguyễn Anh Khoa xác nhận bảo mật **`APPROVED`** (`CKPA-183 #10683`), `[P3]` duyệt & merge **Purchaser PR #111** (`92085ba`) và đồng bộ lên **`main @ 618e8d43`** qua **Purchaser PR #113** (CI `Purchaser Repo Guardrails CI` **`SUCCESS`**, run `50103880386`).
2. **`QEI-02` — Đồng bộ `Errata v2.2` (`3d9f7066`):** `[S4]` hoàn tất đồng bộ và gỡ `RECORDED_ONLY -> VERIFIED` (`CKPA-183 #10665`), khớp `100%` 03 mã `SHA-256` canonical (`sealed_100.csv`: `88e1e953...`; `80_constructed_challenges_standardized.json`: `6b80d4ca...`; `80_constructed_challenges_standardized.csv`: `d692a7a9...`) và gói sanitized `CKPA_QEI02_Errata_v2_2_Aggregate_Sanitized_20261217.zip` (`8c2faea2...`), sạch Chinese Wall.
3. **`BUG-08` — Vệ sinh Chinese Wall trên Build Repo (`REPO-BUILD`):** `[S1]` đã xác minh `git status` trên Build repo sạch hoàn toàn (`0` tệp/thư mục untracked `eval-out-*`, `CKPA-183 #10685`), bảo toàn `0` nguy cơ rò rỉ dữ liệu kiểm định.
4. **`CKPA-115` — Chứng nhận Chất lượng Độc lập `DEL 03`:** `[S4]` Phạm Quý Hải đã ký ban hành [ckpa-115-del03-g2-independent-quality-certificate.md](../../docs/work-packages/ckpa-115-del03-g2-independent-quality-certificate.md) (`17,840 bytes`, `SHA-256 = 1d00d59d0f7891621bf87d84bcfbb9c10c0149dd6925afd873c6412a4a8c3681`), được `[S1]` review **`APPROVE`** chuyển **`Done`** (`CKPA-115 #10684`), `[P3]` merge **Purchaser PR #112** (`88d7a94`) và đồng bộ lên **`main @ 618e8d43`** (PR #113).

---

## PHẦN II: BẢNG ĐỐI SOÁT `8/8` TIÊU CHÍ CHẤP NHẬN CỔNG G2 (`G2-AC01..G2-AC08`) & KIỂM KÊ EPIC `CKPA-85`

Tính đến ngày `17/12/2026`, toàn bộ **`28 / 30` tác vụ thực thi của Epic `CKPA-85` (`CKPA-91..CKPA-118`) đã hoàn tất `Done` (`100%` tiền điều kiện)**; chỉ còn `02` tác vụ đóng cổng là **`CKPA-119`** (văn kiện này) và **`CKPA-120`** (Sprint 6 Review/Retro & quyết toán `242h` Tuần 4 thực hiện ngay sau khi `CKPA-119` hoàn tất), cùng thẻ theo dõi lỗi defer hậu G2/Pre-G3 **`CKPA-183`** (`In Progress`).

| Mã Tiêu chí | Hạng mục Kiểm soát Cổng G2 (RFP Mục 8 & Mục 9) | Thẻ Jira Liên quan (Đều `Done`) | Bằng chứng Thực tế Đối soát (No-Mock, `main @ 618e8d43` & `v0.3.7.8-g2-rc`) | Kết luận Đánh giá |
| :---: | :--- | :--- | :--- | :---: |
| **`G2-AC01`** | **Workspace Tiếng Việt (`WP 04`), Trích dẫn, 3 vùng `ANS 03` & Chất lượng Ngôn ngữ `VN 01`** | `CKPA-91`, `CKPA-92`, `CKPA-93`, `CKPA-102`, `CKPA-105` (`5/5 Done`) | [CKPA-93](../../uat/g2/ckpa-93/ckpa-93-vn01-workspace-ux-validation-report.md) (PR #93 `647fcf7`): chạy live `40/40` ca Validation (`0%` Sealed), **`33/40 = 82.5% >= 80%`** (31 trả lời + 2 đúng `HOLD` `ANS 07`), độ dài `105–193` từ (TB `141.0` từ, đúng `100–250` từ), tự nhiên `4.28/5.0` (`4.55/5.0` nhóm đạt), `0` bịa trích dẫn, `p95 = 3.15s`, `O1 = OFF` (`HTTP 403`). `5/5` tinh chỉnh UX Pre-G3 (`BUG-07`) đã được vá trên Supplier `develop` (PR #112 `64467f6`). | **ĐẠT (`PASS`)** |
| **`G2-AC02`** | **Ownership 7 Trạng thái (`WP 05` / `KNW 03`), Change Impact, Cache Purge `<= 5 phút` (`KNW 04`) & 5 Nhãn `KNW 07`** | `CKPA-94`, `CKPA-95`, `CKPA-96` (`3/3 Done`) | • [CKPA-95](../../policy/g2/CKPA-95_Bien_Ban_Nghiem_Thu_Policy_Owner_WP05.md) (PR #85/#100): `715 passed`, chuyển đủ 7 trạng thái `KNW 03`, chặn nhảy ngược `HTTP 409`, thu hồi khẩn `PV-001` (`stale_answers_marked: 1`, `IMP-D32E2E389F064A0F`, xóa cache **`0.014391s <= 300s`**), đóng phiếu `REF-23743B2D2E` (`KNW 05`), `auto_applied: false` (`KNW 06`).<br>• [CKPA-96](../../data/g2/ckpa-96/CKPA-96_Kich_Ban_Va_Bien_Ban_Dien_Tap_Change_Impact_KNW04_KNW07.md) (PR #84): `9/9 PASS_VERIFIED`, `5/5` nhãn `KNW 07`, `k-anonymity` (`k >= 5`), Active View polling `60s`. | **ĐẠT (`PASS`)** |
| **`G2-AC03`** | **Hiệu năng `OPS 02` (`p95 <= 25s` @ 5 CCU), Giám sát `OPS 06` (`>= 99.5%`) & Bộ đếm Trần `OPS 08` (`1k/2k`)** | `CKPA-97`, `CKPA-98`, `CKPA-99`, `CKPA-114` (`4/4 Done`) | • `OPS05-002` thu hồi giữa chừng & cache purge **`1.039s <= 300s`** (`PASS`).<br>• `CKPA-114` (`Done`): kiểm chứng `4/4` chốt trần `OPS 08` (`1.000` gói/tháng, `2.000` calls/tháng, `<= 2` calls/gói, `6.000 in / 900 out` tokens, fail-closed `HOLD`, không cắt xén ngầm) & probe uptime `60s` `OPS 06` (`08:00–17:00 VN`).<br>• `CKPA-99` (`Done`): script `--mode pipeline` & `--mode http` + fail-closed oracle (`PR #110/#115` trên `develop`) sẵn sàng; **lượt đo live `OPS 02` với LLM thật (`BUG-05`) được quản trị defer Pre-G3 theo `QEI-01`, bắt buộc xác minh trước `2027-01-04`**. | **ĐẠT CÓ ĐIỀU KIỆN (`BUG-05` Pre-G3)** |
| **`G2-AC04`** | **Đánh giá Độc lập `100 Sealed` (`Errata v2.2`), `0` Lỗi Tiết lộ Trái phép & Kiểm soát Kho Niêm phong (`SEC 01..08`)** | `CKPA-100`, `CKPA-101`, `CKPA-104`, `CKPA-106`, `CKPA-107`, `CKPA-108` (`6/6 Done`) | • Mốc đóng băng **`v0.3.7.8-g2-rc` (`05afd7ca`)** + `sealed-eval-repo @ 3d9f7066` (`--network none`, `0` Egress, `S2/S3/S5 = DENY`, `[P5]` xác nhận `#10651`/`#10683`).<br>• Batch 1 `sealed_100` (`100/100` usable, mẫu số `100`, giữ `10` ca `HOLD`): **`Recall@5 = 95.00%` (`95/100 >= 90%`)**, `Hit@8 = 97.00%`, `MRR = 0.8768`, `p95 = 391.25 ms`, **`Critical Controls = 0`**, **`0` fabricated citations**.<br>• Đối soát độc lập khớp `100%` bởi `[P2]` ([CKPA-107](../../policy/g2/CKPA-107_Rubric_Cham_Diem_Doc_Lap_Va_Protocol_G2.md), PR #108) và `[P3]` ([CKPA-108](../../data/g2/ckpa-108/CKPA-108_Bien_Ban_Cham_Diem_Reviewer2_Applicability_Recall5.md), PR #106). | **ĐẠT THEO HƯỚNG B (`PASS — 0 CC`)** |
| **`G2-AC05`** | **Tách bảng Độc lập `80 Constructed Challenges` (`40 System-Wide + 4x10 VN 02`) & Chứng nhận `DEL 03`** | `CKPA-106`, `CKPA-107`, `CKPA-108`, `CKPA-115` (`4/4 Done`) | • Batch 2 `challenges_80` (báo cáo tách biệt hoàn toàn, `80/80` usable, mẫu số `64` sau khi tách `16` ca phi-chính sách `no_effective_gold_ids`): **`Recall@5 = 95.31%` (`61/64 >= 90%`)**, **`Hit@8 = 100.00%` (`64/64`)**, `MRR = 0.8612`, `p95 = 368.75 ms`, **`Critical Controls = 0`**; phân rã `4x10 VN 02` đạt `100%` / `100%` / `100%` / `90.00%`.<br>• `[S4]` ký chứng nhận [DEL 03 (`CKPA-115`)](../../docs/work-packages/ckpa-115-del03-g2-independent-quality-certificate.md) (`SHA-256: 1d00d59d...`, PR #112/#113 trên `main`, **`Done`**). | **ĐẠT THEO HƯỚNG B (`PASS — 0 CC`)** |
| **`G2-AC06`** | **Usefulness `>= 80%` (giữ `HOLD` trong mẫu số), Chống gian lận mẫu số, `Critical Failure = 0%` & Fallback Drill** | `CKPA-109`, `CKPA-110`, `CKPA-111` (`3/3 Done`) | • [CKPA-109](../../uat/g2/ckpa-109/ckpa-109-5-rep-users-and-uat-fallback-scenario.md) (`Done`): khóa `5` Purchaser Rep Users (`0% S1–S5`), `20` Named Users & thang đo `Observed Effort` 6 thành phần.<br>• [CKPA-110](../../uat/g2/ckpa-110/ckpa-110-5users-usefulness-and-fallback-drill-report.md) (PR #107): Phần B Manual Fallback Drill **`APPROVED 100%`** (`[P1]` `#10508`, kill-switch `< 50ms`, `5/5` nhận `HOLD`, `5/5` phiếu `Local Referral`, `RTO = 2.028s << 15 phút`); Phần A trên `sealed_100` ghi minh bạch `null / deferred` (Hướng B, giữ nguyên `HOLD` trong mẫu số).<br>• [CKPA-111](../../data/g2/ckpa-111/CKPA-111_Bang_Mau_So_Va_Doi_Chieu_Raw_vs_StaffUsed_G2.md) (PR #109): đối chiếu song song `Raw Layer A` (`95.00%` / `95.31%`) vs `Staff-Used E2E` (`CKPA-93`: **`82.5% >= 80%`**, `0` Critical Failure). | **ĐẠT THEO HƯỚNG B (`PASS — NO-MOCK`)** |
| **`G2-AC07`** | **Pháp lý Pre-G2: Phân loại AI có ngày (`Annex F`), `SEC 03`, `SEC 07 (<= 4h)`, `SEC 08` & Lịch lưu giữ `Annex C`** | `CKPA-103`, `CKPA-104`, `CKPA-116`, `CKPA-118` (`4/4 Done`) | • [CKPA-103](../../security/g2/CKPA-103_Lap_Luan_Phan_Loai_AI_Va_Ho_So_Annex_F_G2.md) (`2026-11-27`, nhóm Rủi ro thấp/trung bình, `AF-01` miễn tiền kiểm, đủ `AF-02..AF-05`).<br>• [CKPA-104](../../security/g2/CKPA-104_Ho_So_Ky_Duyet_Pre_G2_SEC03_07_08.md) (`SEC 03/07/08`, `Annex C`, Docker live cache purge `0.2842s`, emergency disable `0.06s`, `0%` PII).<br>• [CKPA-116](../../security/g2/CKPA-116_Bo_Van_Ban_Ky_Duyet_Phap_Ly_Pre_G2_Final.md) (đồng ký `[P1]`/`[S1]`/`[S5]`, `Done`), [CKPA-118](./P1_CKPA118_Phieu_Tien_Tham_Dinh_PO_Gate_G2.md) (`Done`) & [Written Risk Acceptance v2.5](./P1_CKPA100_106_Written_Risk_Acceptance_G2_v037.md) (`QEI-01`, `[P5]` `#10683` `APPROVED`). | **ĐẠT (`PASS`)** |
| **`G2-AC08`** | **Đào tạo Policy Owner & Substitutes, 5 Rep Users / 20 Named Users (`0% S1–S5`), Same Cleaned Corpus & Sẵn sàng G3** | `CKPA-112`, `CKPA-113`, `CKPA-117` (`3/3 Done`) | • [CKPA-112](../../policy/g2/CKPA-112_Bien_Ban_Hoan_Tat_Dao_Tao_Policy_Owner_G2-AC08.md) (PR #83): `[P2]` đạt `4/4` học phần `CERTIFIED`, `[P1]` & `[P3]` ký vai trò Substitute.<br>• [CKPA-113](../../uat/g2/ckpa-113/ckpa-113-training-and-signoff-report.md) (PR #102): hoàn tất `6/6` học phần giáo trình tiếng Việt + live `20/20` IAM + `EffortBar` + `5/5` Purchaser Rep Users ký thật (`SN-USR-01..05`) & `15` suất `RESERVED_CAPACITY_SLOT` (`0% S1–S5`, Scope Clarification `[P1]` `#10589`).<br>• [CKPA-117](../../data/g2/ckpa-117/CKPA-117_Nhat_Ky_Steward_Va_Ho_So_Nghiem_Thu_G2.md) (PR #106): **`Same Cleaned Corpus 14/14 MATCH`** (`git diff 51951488..05afd7ca -- data/` = `0` thay đổi). | **ĐẠT (`PASS`)** |

> **Ghi nhận minh bạch theo kỷ luật No-Mock (Hướng B — `Written Risk Acceptance v2.5`):** `05` chỉ số E2E trên `sealed_100` (`Policy Applicability`, `Grounding`, `Completeness`, `Usefulness`, `Fabrication on Unanswerable`) và `Inter-Rater Agreement` được giữ ở trạng thái **`null / deferred`** (không giả lập, bảo toàn tuyệt đối `--network none` / `0` Egress trên máy cô lập `HAI`) và được chuyển thành trọng tâm giám sát trực tiếp trên dữ liệu vận hành trong **20 ngày Pilot G3**.

**KẾT LUẬN ĐỐI SOÁT HỘI ĐỒNG:** Toàn bộ **`8 / 8` tiêu chí Cổng G2 (`G2-AC01..G2-AC08`) đạt chuẩn nghiệm thu theo Phạm vi Hướng B**, ghi nhận **`0` lỗi Critical Control (`CC-01..CC-06 = 0`)**. Đủ điều kiện pháp lý và kỹ thuật để nghiệm thu Cổng Gate G2 và kích hoạt giai đoạn Pilot G3.

---

## PHẦN III: QUYẾT ĐỊNH NGHIỆM THU CỔNG GATE G2, PHÊ DUYỆT TAG `v0.3.0-g2-supervised` & ĐIỀU KIỆN HẬU G2 / PRE-G3

Căn cứ kết quả đối soát tại Phần I–II, Chứng thư Chất lượng Độc lập `DEL 03` (`CKPA-115`) và Văn bản Chấp nhận Rủi ro & Miễn trừ Phạm vi Hướng B `v2.5` (`QEI-01`):

1. **Quyết định Phê duyệt Nghiệm thu Cổng Gate G2 (Có điều kiện theo Hướng B):**
   - Chủ đầu tư **CHÍNH THỨC PHÊ DUYỆT NGHIỆM THU CỔNG GATE G2** (*Supervised Use Workspace & Assurance*) trên mốc đóng băng **`v0.3.7.8-g2-rc`** (`main @ 05afd7cad0f635489ba3ebe3cfbc69566db5567a`), `Same Cleaned Corpus 14/14 MATCH` và bộ dữ liệu kiểm định `Errata v2.2` (`3d9f7066`).
   - Sau khi PR `CKPA-119` đạt CI, được `[P3]`/`[S1]` review-merge lên `develop` → `main` và gắn liên kết bằng chứng lên Jira, chuyển thẻ **`CKPA-119`** sang **`Done`** và kích hoạt **`CKPA-120`** (Sprint 6 Review, quyết toán `242h` Tuần 4 & Retrospective G2) để đóng trọn vẹn Epic **`CKPA-85`**.

2. **Quyết định Phê duyệt Chuyển Tag Phát hành G2 (`v0.3.0-g2-supervised`):**
   - Phê duyệt cho `[S1]` Hoàng Tiến gắn tag phát hành bất biến **`v0.3.0-g2-supervised`** trên nhánh `main` của kho Supplier (`Song-Nhat/CRM-Knowledge-and-Policy-Assistant`) tại đúng commit đóng băng **`05afd7cad0f635489ba3ebe3cfbc69566db5567a`** ngay sau khi `CKPA-119` chuyển `Done`.
   - **Quy tắc bảo lưu tag `v1.0.0`:** Tuyệt đối **KHÔNG gắn tag `v1.0.0`** tại Cổng G2; tag `v1.0.0` chỉ được phát hành sau khi hoàn tất nghiệm thu cuối cùng tại **Cổng Gate G4**.

3. **Điều kiện Ràng buộc đối với Nhóm Lỗi Defer Hậu G2 / Pre-G3 (`CKPA-183`):**
   - Ghi nhận Nhà cung cấp đã hợp nhất `6` PR ổn định hóa hậu G2 (`PR #110..#115` → `develop @ 0ad62fb`, CI `12/12 SUCCESS`, `875` backend + `46` worker + `20` E2E passed, `OPS 07`/`OPS 08` DR & ZIP v2.0 PASS) để xử lý `BUG-01..04`, `BUG-07`, `BUG-08` (Docs & 8 GB RAM) mà vẫn giữ nguyên `main @ 05afd7ca` đóng băng cho Gate G2 (`CKPA-183 #10687`).
   - **Thứ tự bắt buộc:** Chỉ được phép mở release PR `develop -> main` (`v0.3.8-g3-rc`) **sau khi** đã gắn xong tag **`v0.3.0-g2-supervised`** tại `05afd7ca` và phải tuân thủ quy trình kiểm soát thay đổi 6 bước `SEC 08`.
   - **Điều kiện chặn trước giờ mở Pilot G3 (`BUG-05`):** `[S5]` (chạy) & `[S4]` (chứng kiến) bắt buộc hoàn tất đợt đo live `OPS 02` (`5 CCU x 100 request`) với LLM & embedding provider thật đủ TPM (`answered > 0`, `layer4_llm_ms > 0`, `p95 <= 25s`, không chạy giả) và nộp báo cáo kiểm chứng trên `CKPA-183` / `CKPA-99` trước `08:00` ngày `2027-01-04`.

4. **Duy trì Nghiêm ngặt Rào chắn Phạm vi Base Scope & Pháp lý:**
   - Giữ khóa cứng **`OPTION_O1_ENABLED = False` (`O1 = OFF`)**, không nạp hồ sơ khách hàng CRM thật, `0%` PII, `0%` Raw Sealed Data trong kho Purchaser & Jira, giữ **`Layer B = HOLD`** trên kho niêm phong, duy trì cơ chế *Human-in-the-loop*, thông báo sự cố `SEC 07 (<= 4 giờ liên tục)` và lịch lưu giữ `Annex C`.

---

## PHẦN IV: LỆNH MỞ 20 NGÀY LÀM VIỆC SỬ DỤNG CÓ GIÁM SÁT (PILOT GATE G3 — KHỞI ĐỘNG `2027-01-04`)

Product Owner `[P1]` Vắn Mỹ Vân chính thức ban hành **Lệnh Kích hoạt Giai đoạn Sử dụng Có Giám sát (Supervised Use Pilot — Gate G3)** với các thông số vận hành bắt buộc:

| Tham số Lệnh Mở Pilot Gate G3 | Quy định Chính thức Áp dụng (RFP Mục 8, 9, 10, 11 & `CKPA-119`) |
| :--- | :--- |
| **Ngày khởi động chính thức (Day 1)** | **`Thứ Hai, 04/01/2027` (`2027-01-04`)** — áp dụng quy tắc dời ngày nghỉ lễ Tết Dương lịch Việt Nam (**`2027-01-01 -> 2027-01-04`**, RFP Mục 10). |
| **Thời lượng thực hiện** | Đủ **`20` ngày làm việc thực tế** *(tuyệt đối **không nén lịch**; mọi ngày nghỉ lễ/Tết theo luật lao động Việt Nam đều được tự động dời và cộng bù đủ `20` ngày làm việc)*. |
| **Quy mô người dùng & Phiên đồng thời** | Tối đa **`20` người dùng định danh** (`SN-USR-01..SN-USR-20`, **`0%` nhân sự Supplier `S1–S5`**; gồm `5/5` Purchaser Rep Users đã ký sẵn sàng tại `CKPA-113` và `15` suất `RESERVED_CAPACITY_SLOT` kích hoạt có kiểm soát), tối đa **`5` phiên đồng thời** (`5 concurrent users`). |
| **Khung giờ trực SLA & Giám sát `OPS 06`** | **`08:00 – 17:00` giờ Việt Nam (`UTC+7`)**, mục tiêu uptime **`>= 99,5%`** (probe `60s`, chỉ loại trừ bảo trì có kế hoạch đã thống nhất và đo riêng tác động nhà cung cấp). |
| **Bộ đếm trần vận hành `OPS 08`** | **`<= 1.000` gói/tháng** (bao gồm `holds` & `failures`), **`<= 2.000` LLM calls/tháng**, `<= 2` calls/gói, **`<= 6.000` input / `900` output tokens** (gồm instructions), chặn fail-closed `HOLD` rõ ràng khi chạm ngưỡng, không cắt xén ngầm. |
| **Kênh đo lường E2E & Năng suất G3** | • `5` Purchaser Rep Users ghi nhận `Observed Effort` 6 thành phần (`T1..T6`) trực tiếp qua `EffortBar` và đối chiếu bài toán hòa vốn/hoàn vốn `Annex E`.<br>• Theo dõi thực tế các chỉ số E2E được defer từ Hướng B (`Usefulness >= 80%` giữ `HOLD` trong mẫu số, `0` fabricated citations, `0` Critical Control, tỷ lệ `Local Referral` & 5 nhãn `KNW 07` với `auto_applied = false`). |
| **Cơ chế An toàn & Dự phòng (`OPS 05`)** | Duy trì nút tắt khẩn cấp AI (`Emergency Disable` `< 50ms`) và quy trình tra cứu thủ công trên bộ CSV chuẩn (`RTO << 15 phút`) do `[P2]` (chính) và `[P1]`/`[P3]` (Substitutes theo `CKPA-112`) đồng giám sát. |
| **Điều kiện chốt trước `08:00` ngày `2027-01-04`** | Hoàn tất **`BUG-05`** (`OPS 02` live `5 CCU x 100 request` với LLM thật, `p95 <= 25s`), chạy smoke `--mode http` của `CKPA-114` trên cụm pilot thật và rà soát `SEC 08` nếu promote `v0.3.8-g3-rc` lên môi trường pilot. |

---

## PHẦN V: LỆNH PHÊ DUYỆT GIẢI NGÂN MỐC 3 (25% — LŨY KẾ 60%) & ĐIỀU KIỆN BẢO VỆ TÀI CHÍNH (`DEL 05` / `CKPA-39`)

Căn cứ RFP Mục 12 (lịch thanh toán 5 mốc `10% / 25% / 25% / 25% / 15%`) và nguyên tắc bảo vệ tài chính thống nhất từ Cổng G0 (`CKPA-42`) & Cổng G1 ([CKPA-81](../g1/gate-signoff/P1_CKPA81_Bien_Ban_Nghiem_Thu_Gate_G1_Va_Lenh_Giai_Ngan_25pct.md)):

1. **Tên mốc thanh toán:** Mốc 3 — Nghiệm thu Cổng Gate G2 (*Milestone 3: Supervised Use Workspace & Independent Assurance Sign-off*).
2. **Tỷ lệ phê duyệt giải ngân Mốc 3:** **`25%` (Hai mươi lăm phần trăm)** Tổng giá trị Hợp đồng Base Scope (đã bao gồm thuế VAT).
3. **Lũy kế tỷ lệ nghiệm thu thanh toán đến hết Cổng G2:** **`60%`** (`Mốc 1 G0: 10%` + `Mốc 2 G1: 25%` + `Mốc 3 G2: 25%`; còn lại `Mốc 4 G3: 25%` và `Mốc 5 G4: 15%`).
4. **Công thức xác định giá trị thanh toán thực tế:**
   `Giá trị giải ngân Mốc 3 = 25% * Tổng giá trị Hợp đồng Base Scope chính thức (đã bao gồm thuế VAT)`
5. **Quyết toán giờ công Tuần 4 (`CKPA-120`):** Ghi nhận định mức kế hoạch Epic `CKPA-85` là **`242h`** (`Purchaser 126h + Supplier 116h`, bảo đảm mọi vai trò `<= 8h/ngày` và `<= 40h/tuần`); `[S1]` tổng hợp bảng quyết toán thực tế 10 vai trò và chủ trì Sprint 6 Review/Retrospective tại **`CKPA-120`** để `[P1]` (Reporter) xác nhận hoàn tất Epic `CKPA-85`.
6. **Điều kiện Bảo vệ Tài chính Bắt buộc trước khi Chuyển khoản (`PENDING_SUPPLIER_QUOTE` — `DEL 05` / `CKPA-39`):**
   - Ban Tài chính - Kế toán Công ty Cổ phần Thiết bị Công nghiệp Song Nhật **CHỈ THỰC HIỆN CHUYỂN KHOẢN GIẢI NGÂN** khi hội đủ đồng thời 03 điều kiện:
     1. PR `CKPA-119` đã vượt qua CI Guardrails, được review-merge lên nhánh `main` và thẻ Jira `CKPA-119` chuyển trạng thái **`Done`**;
     2. Nhà cung cấp đã hoàn tất nộp đầy đủ **Bảng giá Thương mại `DEL 05` chính thức gồm `14` dòng đơn giá VND thực tế + thuế VAT tại `CKPA-39`** (xóa bỏ hoàn toàn trạng thái `PENDING_SUPPLIER_QUOTE`, tuyệt đối không dùng bảng số liệu minh họa của Phụ lục E làm căn cứ thanh toán);
     3. Có đầy đủ **Hóa đơn Giá trị gia tăng (VAT) hợp lệ** kèm hồ sơ nghiệm thu.
   - Quyền sở hữu dữ liệu, tài liệu chính sách và quyền xuất bản tri thức của Bên Mua luôn tách bạch và độc lập hoàn toàn với tiến độ giải ngân.

---

## PHẦN VI: BẢNG KÝ DUYỆT NGHIỆM THU & XÁC NHẬN ĐỒNG THUẬN HỘI ĐỒNG CỔNG G2 (`SoD` & `No-Mock`)

> **Tuân thủ nghiêm ngặt nguyên tắc No-Mock & SoD:** Bảng dưới đây ghi nhận đúng chữ ký phê duyệt thực tế của `[P1]` và dẫn chiếu trung thực các hồ sơ đã ký `Done` của từng thành viên Hội đồng; giữ nguyên trạng thái `PENDING` đối với các bước xác nhận/review PR `CKPA-119` chưa phát sinh.

| Vai trò RFP | Họ và tên | Tham chiếu Hồ sơ / Trách nhiệm Cổng G2 | Trạng thái Ký duyệt Thực tế | Ngày |
| :--- | :--- | :--- | :---: | :---: |
| **`[P1]` Purchaser Sponsor / PO** *(Assignee `CKPA-119`)* | **Vắn Mỹ Vân** | Chủ trì Hội đồng Cổng G2; ban hành Biên bản Nghiệm thu G2 (Hướng B), duyệt tag `v0.3.0-g2-supervised`, Lệnh Mở 20 ngày Pilot G3 (`2027-01-04`) & Lệnh Giải ngân Mốc 3 (`25%`, lũy kế `60%`) | **`SIGNED_APPROVED`** | `2026-12-17` |
| **`[S1]` Named Lead / Scrum Master** *(Reporter `CKPA-119`)* | **Hoàng Tiến** | Tiếp nhận Biên bản `CKPA-119`, xác nhận gắn tag `v0.3.0-g2-supervised` tại `05afd7ca`, điều phối đóng `BUG-05` Pre-G3 (`CKPA-183`) & chủ trì `CKPA-120` | **`PENDING_S1_CONFIRMATION`** | *Chờ xác nhận* |
| **`[P3]` Knowledge & Data Steward** *(Reviewer #2)* | **Trần Chí Kha** | Đã hoàn tất `CKPA-96`, `CKPA-108`, `CKPA-111`, `CKPA-117` (`Done`, Corpus Sync `14/14 MATCH`); rà soát No-Mock & review/merge PR `CKPA-119` | **`VERIFIED_VIA_CKPA108_111_117 / PENDING_PR_REVIEW_MERGE`** | `2026-12-17` |
| **`[P5]` Privacy & Security Owner** | **Nguyễn Anh Khoa** | Đã hoàn tất gói Pháp lý `CKPA-103`, `CKPA-104`, `CKPA-116` (`Done`) & `APPROVED` `QEI-01` (`CKPA-183 #10683`, `0%` PII & ACL `sealed-eval-repo`) | **`VERIFIED_VIA_CKPA103_104_116_AND_QEI01`** | `2026-12-17` |
| **`[P2]` Policy Owner** *(Reviewer #1)* | **Trương Đình Hữu Tài** | Đã hoàn tất `CKPA-95` (`WP 05`), `CKPA-107` (Reviewer #1 `100% MATCH`) và `CKPA-112` (Đào tạo Policy Owner) — đều `Done` | **`VERIFIED_VIA_CKPA95_107_112`** | `2026-12-17` |
| **`[P4]` Staff Users Representative** | **Ngô Thị Trà My** | Đã hoàn tất `CKPA-93` (`40/40` Val live `82.5%`), `CKPA-109`, `CKPA-110` (Fallback Drill `100%`), `CKPA-113` (`5/5` Rep Users ký thật) — đều `Done` | **`VERIFIED_VIA_CKPA93_109_110_113`** | `2026-12-17` |
| **`[S4]` Quality Lead** *(Independent QA)* | **Phạm Quý Hải** | Đã hoàn tất `CKPA-100`, `CKPA-106`, `QEI-02 VERIFIED` (`#10665`) & ký Chứng nhận Độc lập `DEL 03` (`CKPA-115` `Done`, `SHA-256: 1d00d59d...`) | **`SIGNED_DEL03_VIA_CKPA115`** | `2026-12-17` |
| **`[S2]`, `[S3]`, `[S5]`** *(Supplier Build & Ops)* | **Trần Quốc Hưng, Phạm Lương Yến Nhi, Nguyễn Ngọc Duy** | Đã hoàn tất `CKPA-91/92/94/97/98/99/102/105/114` (`Done`, đóng băng `v0.3.7.8-g2-rc`); tiếp nhận cam kết hoàn tất `BUG-05` (`OPS 02` live) trước `2027-01-04` | **`VERIFIED_DEL02_BUILD_AND_OPS`** | `2026-12-17` |

---

*Ký xác nhận điện tử: **`[P1]` Vắn Mỹ Vân** — Product Owner / Purchaser Sponsor (Công ty Cổ phần Thiết bị Công nghiệp Song Nhật) — Ngày `17/12/2026`.*
