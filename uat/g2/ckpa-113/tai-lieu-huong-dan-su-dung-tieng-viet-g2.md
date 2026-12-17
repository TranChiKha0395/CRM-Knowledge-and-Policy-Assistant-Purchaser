# TÀI LIỆU HƯỚNG DẪN SỬ DỤNG & THỰC HÀNH WORKSPACE TIẾNG VIỆT (CỔNG G2)
## DÀNH CHO 5 PURCHASER REPRESENTATIVE USERS & 20 NAMED USERS (`CKPA-113` — `G2-AC08`)

> **Phạm vi áp dụng:** Công ty Cổ phần Thiết bị Công nghiệp Song Nhật (`Base Scope: OPTION_O1_ENABLED=False`, `0% PII`)  
> **Đối tượng học viên:** 5 Purchaser Rep Users (`[P4], [P1], [P2], [P3], [P5]` — ZERO S1–S5; phạm vi ký xác nhận Pilot theo RFP Trang 13 Mục 11) và 15 suất định danh dự phòng (`SN-USR-06..SN-USR-20` — `RESERVED_CAPACITY_SLOT` theo trần 20 named users RFP Trang 4 Mục 2 & Scope Clarification `[P1]` `#10589`)  
> **Phiên bản phần mềm nghiệm thu:** Supplier Workspace G2 **`v0.3.7.3-g2-rc`** *(kiểm chứng live `2026-12-10` trên `f1e5119`, nay Supplier re-tag `v0.3.6.1-g2-rc`; bản target đóng băng đánh giá độc lập mới nhất là **`v0.3.7.3-g2-rc @ 12b80aa`** — `/login`, `/chat`, `/evidence`, `/referrals`, `/admin`)*  
> **Truy vết RFP:** Mục 8 (Usefulness & Effort 20 ngày), Mục 9 (G2 staff users trained), Mục 11, KNW 01, KNW 02, KNW 05, KNW 07, OPS 05

---

## QUY TẮC VÀNG KHI SỬ DỤNG TRỢ LÝ AI (`CITATION-FIRST` — `KNW 01`, `KNW 02`)

Mọi nhân viên Song Nhật trước khi phản hồi khách hàng hoặc thao tác trên hệ thống CRM nội bộ **BẮT BUỘC** tuân thủ 3 nguyên tắc:
1. **Không nhập dữ liệu cá nhân thật của khách hàng (0% PII):** Không dán CCCD/CMND 12 số, số điện thoại cá nhân, email ngoài `@songnhat.vn` hoặc mã số thuế nhạy cảm vào khung hỏi đáp (`pii_guard.py` sẽ cảnh báo và che lấp).
2. **Kiểm tra hộp trích dẫn & trường định sẵn trước khi hành động (`Citation-First`):** Trợ lý AI chỉ là công cụ tra cứu nội bộ (`Base Scope O1=OFF` — trên màn hình `/chat` luôn hiển thị `Hồ sơ khách hàng (O1): Không đính kèm bản ghi CRM — Phạm vi chuẩn`), **không thay thế thẩm quyền phê duyệt** và **không tự ý ghi CRM**. Nhân viên phải đọc lại điều khoản gốc tại Vùng 3 và con số định lượng tại Vùng 2, có thể dùng nút **`Sao chép tham khảo nội bộ`** để dán ghi chú vào phần mềm CRM nội bộ.
3. **Nhận diện giới hạn làm tươi màn hình (`Active View Refresh 60s`):** Khi tab `/chat` mở lâu, hệ thống tự kiểm tra hiệu lực (`POST /api/v1/validation/verify`, chu kỳ `60 giây`). Nếu văn bản nguồn vừa bị thu hồi (`withdrawn`), màn hình hiện cảnh báo **`Đã hết hiệu lực`** (`stale: true`) — bắt buộc bấm hỏi lại, tuyệt đối không dùng nội dung đã sao chép từ phiên cũ.

---

## HỌC PHẦN 1: ĐĂNG NHẬP SSO & NHẬP NGÀY CHI PHỐI (`GOVERNING DATE — UTC+7`)

Hệ thống xác thực tại `/login` (tối đa `5` phiên đồng thời trên toàn hệ thống trong Pilot) và tính hiệu lực chính sách chính xác theo múi giờ Việt Nam **`Asia/Ho_Chi_Minh` (`UTC+7`)**:
* **Bước 1:** Tại màn hình `/chat`, kiểm tra trường **Ngày hiệu lực (`Governing Date`)** ở cột trái (mặc định là ngày hiện tại theo giờ Việt Nam) và bộ lọc phạm vi 6 chiều (`Công ty: SongNhat`, `Chi nhánh`, `Vai trò`, `Nhóm KH`, `Sản phẩm`, `Phạm vi GD` — mặc định `Tất cả`).
* **Bước 2:** Đối với yêu cầu rà soát báo giá hoặc khiếu nại bảo hành lịch sử (ví dụ phát sinh trước `06/11/2026 09:00 +07:00`), nhập đúng ngày phát sinh giao dịch vào ô **Ngày hiệu lực** (`governing_date`) để hệ thống truy xuất đúng phiên bản lịch sử (`superseded`, như `CF-016..018`, `CF-028`, `CF-036`) kèm cờ `is_historical: true`.
* **Bước 3:** Tuyệt đối **không áp dụng chính sách tương lai (`scheduled`)** có `effective_from` ở `01/01/2027` (`CF-019`, `CF-020`, `CF-029`, `CF-037`) cho giao dịch phát sinh năm `2026` (tài khoản `reader` bị hệ thống chặn `HTTP 403 FUTURE_PREVIEW_FORBIDDEN`); mọi văn bản **`withdrawn`** (`CF-022`, `CF-030`) bị chặn `100%` trên cả `/chat` và `/evidence`.

---

## HỌC PHẦN 2: ĐỐI CHIẾU BỐ CỤC 3 VÙNG, HỘP TRÍCH DẪN & TRƯỜNG ĐỊNH SẴN (`ANS 03`)

Mỗi câu trả lời đạt chuẩn (`AnswerPackage` trả về đồng bộ từ `POST /api/v1/answer`, `stream=false`) hiển thị tách bạch 3 vùng trên `AnswerPackageRenderer.tsx`:

1. **Vùng 1 — Tóm tắt hướng dẫn & trạng thái kết luận (`guidance_text` & `status`):**
   - Xem nhanh trạng thái câu trả lời: **`Đã trả lời`**, **`Trả lời có điều kiện`**, **`Tạm dừng & Chuyển xử lý`** (`HOLD` khi thiếu dữ kiện / xung đột điều khoản `DAT 05`) hoặc **`Từ chối ngoài phạm vi`** (`ANS 07` — cấm phán quyết bảo hành miễn phí/tính phí qua ảnh hoặc hướng dẫn tự tháo nắp thiết bị/vỏ chống cháy nổ Ex-d).
   - Xác nhận độ dài tiếng Việt nằm trong khung chuẩn **`100–250 từ`** (hiển thị sẵn badge số từ ngay phía trên hộp hướng dẫn).
2. **Vùng 2 — Bảng Thông số trọng yếu (`Critical Fields` — `CF-001..CF-040`):**
   - Đối chiếu 4 thông tin bắt buộc: **Thẩm quyền phê duyệt (`approval_role`)**, **Thời hạn SLA (`time_limit`)**, **Điều kiện ngoại lệ (`exception_condition`)** và **Chứng từ bắt buộc (`required_documents`)**.
   - *Ví dụ kiểm tra thực tế trên Workspace G2 (`f1e5119` / `v0.3.6.1-g2-rc`, đồng bộ `v0.3.7.3-g2-rc`):* Chiết khấu `> 5%` đến `15%` (`CF-002`) -> `Sales Manager`, `04 giờ làm việc`, `Phiếu đề xuất chiết khấu trên CRM; Bảng tính biên lợi nhuận dự kiến`. Chiết khấu `> 15%` hoặc đơn `>= 1 tỷ VND` (`CF-003`) -> `Sales Director`, **`48 giờ làm việc`**, `Hợp đồng nguyên tắc/Hợp đồng dự thảo; Tờ trình phê duyệt ngoại lệ thương mại`. Động cơ phòng nổ `Ex-d` mọi công suất (`CF-032`) -> bắt buộc `Vendor Chief Engineer` (Tuyến 2), cấm xưởng mở vỏ.
3. **Vùng 3 — Trích dẫn nguyên văn liên kết (`Citation Box`) & Lưu ý sử dụng nội bộ:**
   - Nhấp nút **`Xem chứng cứ`** (mở ngăn kéo đối chiếu trực tiếp) hoặc **`Mở toàn trang`** để đối chiếu `document_id`, `clause_ref`, `page_number`, `quoted_text` trước khi chốt giao dịch trên CRM.

---

## HỌC PHẦN 3: GẮN CỜ 5 NHÃN PHẢN HỒI `KNW 07` (`POST /api/v1/feedback`)

Khi phát hiện điểm chưa khớp hoặc thiếu sót trong câu trả lời, nhấn nút **`Báo lỗi nội dung`** ở cuối thẻ trả lời và chọn đúng **1 trong 5 nhãn `FeedbackReason`**:
1. **`missing_source` (*Thiếu nguồn chính sách*):** Câu trả lời thiếu điều khoản nguồn hoặc chưa tìm thấy văn bản chính sách tương ứng.
2. **`outdated_rule` (*Quy định đã lỗi thời*):** Phát hiện nội dung viện dẫn quy định cũ đã hết hiệu lực / đã thay thế mà chưa cập nhật.
3. **`wrong_scope` (*Áp dụng sai phạm vi*):** Áp dụng nhầm đối tượng (`role`), dòng sản phẩm (`product`), hoặc ngưỡng giá trị hợp đồng (`< 500tr` vs `>= 500tr`).
4. **`missing_exception` (*Thiếu trường hợp ngoại lệ*):** Bỏ sót điều kiện ngoại lệ quan trọng (ví dụ ngoại lệ ngoài giờ `CF-008` hoặc cấm miễn trừ VIP).
5. **`rejected` (*Nội dung chưa chính xác*):** Người dùng từ chối sử dụng câu trả lời do sai trọng yếu hoặc diễn đạt gây hiểu nhầm.

> **Lưu ý kiểm soát (`KNW 06`):** Mọi phản hồi gắn cờ đều mang `auto_applied = false` và đi vào tab **`Hàng đợi phản hồi & Chủ đề chưa trả lời`** trên `/referrals` để Policy Owner (`[P2]`) & Data Steward (`[P3]`) thẩm định, tuyệt đối không tự động sửa đổi tri thức hệ thống.

---

## HỌC PHẦN 4: TẠO & THEO DÕI CHUYỂN TUYẾN NỘI BỘ (`LOCAL REFERRAL — KNW 05`)

Khi hệ thống trả trạng thái `HOLD` hoặc gặp tình huống vượt thẩm quyền/xung đột (`Conflict Hold DAT 05`, xin nợ ĐKKD VIP `PAS-018`, mất tem Serial/Phiếu BH `PAS-026`, ranh giới `ANS 07`):
1. Nhấn **`Chuyển Chủ sở hữu chính sách`** tại `/chat` hoặc mở trang **`Chuyển xử lý`** (`/referrals`) → bấm **`Tạo phiếu mới`** *(lưu ý ghi nhận khi kiểm chứng trên `f1e5119` / `v0.3.6.1-g2-rc`: nếu thẻ `HOLD` có chuỗi lý do dài `> 64` ký tự thì dùng trực tiếp nút `Tạo phiếu mới` trên `/referrals` nếu chưa có bản vá `UX-BUG-01`)*.
2. Hệ thống vận hành chuẩn **3 trạng thái vòng đời (`KNW 05`)** hiển thị theo 4 tab lọc (`Tất cả`, `Chờ xử lý`, `Chủ chính sách đã phản hồi`, `Đã đóng`):
   - **Trạng thái 1 — `referred` (*Chờ xử lý*):** Tạo phiếu chuyển tuyến gửi đúng chủ sở hữu (`[P2]` Policy Owner cho POL-001/003, `[P3]` Data Steward cho xung đột dữ liệu CRM POL-002).
   - **Trạng thái 2 — `owner_responded` (*Chủ chính sách đã phản hồi*):** Policy Owner / Steward ghi nhận phản hồi và quyết định xử lý chính thức tại `/referrals`.
   - **Trạng thái 3 — `closed` (*Đã đóng*):** Hoàn tất đối soát và đóng phiếu kèm ghi chú xử lý.

---

## HỌC PHẦN 5: CHUYỂN SANG MANUAL FALLBACK KHI AI TẮT (`OPS 05`, `Mục 9`, `SEC 07/08`)

Khi hệ thống AI bảo trì hoặc Quản trị viên (`[S5]` / `SN-USR-20`) bật **`Chế độ tạm khóa khẩn cấp`** tại `/admin` (`POST /api/v1/admin/emergency-disable`):
1. **Nhận diện:** Thanh tiêu đề hiện nhãn đỏ **`Đang tạm khóa khẩn cấp`** cùng banner hướng dẫn; mọi câu hỏi tại `/chat` đều fail-closed tức thì (`< 1s`, `status: hold`, `0` lời gọi LLM).
2. **Tra cứu thủ công tức thì (RTO `< 15 phút`):**
   - Nhấn nút **`Tài liệu dự phòng`** trên thanh tiêu đề để tải 2 tệp CSV đã phê duyệt đúng phân quyền (`GET /api/v1/admin/manual-csv-fallback?dataset=passages` & `critical_fields`), hoặc tra cứu trực tiếp theo từ khóa trên **`Kho nguồn`** (`/evidence` — vẫn hoạt động bình thường khi AI tạm khóa).
   - Đối chiếu song song bộ tài liệu ngoại tuyến `DOC-001..DOC-011` và Từ điển CRM `VN01`.
3. **Tạo phiếu chuyển tuyến trong khi AI tắt:** Trang **`Chuyển xử lý`** (`/referrals`) vẫn hoạt động bình thường để tạo, phản hồi và đóng phiếu `Local Referral`.
4. **Hậu kiểm phục hồi (`SEC 07/08`):** Khi Quản trị viên tắt chế độ tạm khóa (`Đang hoạt động`), `[P4]` cùng các Rep Users đối soát các ca xử lý thủ công và gửi `[P3]` kiểm tra tính toàn vẹn trong vòng **2 giờ làm việc**.

---

## HỌC PHẦN 6: QUY TRÌNH GHI NHẬN OBSERVED EFFORT 20 NGÀY PILOT (`EFFORTBAR` — G3)

Chuẩn bị cho giai đoạn Pilot 20 ngày làm việc tại Cổng G3, cả 5 Rep Users & 20 Named Users sử dụng trực tiếp thanh **`EffortBar`** ghim ở cuối màn hình `/chat` (`POST /api/v1/audit/effort-logs`, bị chặn SoD `HTTP 403` đối với `[S4]`):
* **Tự động bấm giờ & ghi nhận 6 thành phần (`T1..T6`):**
  - `Tra cứu` (`lookup_seconds`: `T1 + T2`, chuẩn `OPS 02 p95 <= 25s`),
  - `Đối chiếu` (`verify_seconds`: `T3 + T4` kiểm tra Hộp trích dẫn & Critical Fields),
  - `Tra tay thêm / Chỉnh sửa` (`manual_rework_seconds`: `T5 + T6` bao gồm `failed attempts` và `fallback`).
* **Chọn đúng 1 trong 4 kết quả ca ngay sau khi hoàn tất:** **`Giải quyết được`** (`resolved`), **`Cần chuyển Referral`** (`needs_referral`), **`Phải tra tay thêm`** (`manual_lookup_needed`), hoặc **`Chưa sử dụng`** (`unused_or_abandoned`).
* **Theo dõi & xuất báo cáo G3:** Data Steward (`[P3]`), Policy Owner (`[P2]`) và Quality Lead (`[S4]`) kiểm tra tổng hợp tại `/admin` → tab **`Nhật ký nỗ lực Pilot`** và xuất tệp `UTF-8 CSV` (`GET /api/v1/audit/effort-logs/export.csv`) để đối chứng với **Cleaned Searchable Baseline = 15,53 phút** (`Median = 14,30 phút`, mục tiêu G3 tiết kiệm `>= 20%`, tức `<= 12,42 phút/tác vụ`).
