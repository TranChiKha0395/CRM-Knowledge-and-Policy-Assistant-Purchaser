# TÀI LIỆU HƯỚNG DẪN SỬ DỤNG & THỰC HÀNH WORKSPACE TIẾNG VIỆT (CỔNG G2)
## DÀNH CHO 5 PURCHASER REPRESENTATIVE USERS & 20 NAMED USERS (`CKPA-113` — `G2-AC08`)

> **Phạm vi áp dụng:** Công ty Cổ phần Thiết bị Công nghiệp Song Nhật (`Base Scope: OPTION_O1_ENABLED=False`, `0% PII`)  
> **Đối tượng học viên:** 5 Purchaser Rep Users (`[P4], [P1], [P2], [P3], [P5]` — ZERO S1–S5) và 15 Named Users vận hành (`SN-USR-06..SN-USR-20`)  
> **Phiên bản phần mềm mục tiêu:** Supplier Workspace G2 (`v0.3.1-g2-rc` / `/chat`, `/referrals`, `/evidence`)  
> **Truy vết RFP:** Mục 8 (Usefulness & Effort 20 ngày), Mục 9 (G2 staff users trained), Mục 11, KNW 01, KNW 02, KNW 05, KNW 07, OPS 05

---

## QUY TẮC VÀNG KHI SỬ DỤNG TRỢ LÝ AI (`CITATION-FIRST` — `KNW 01`, `KNW 02`)

Mọi nhân viên Song Nhật trước khi phản hồi khách hàng hoặc thao tác trên hệ thống CRM nội bộ **BẮT BUỘC** tuân thủ 3 nguyên tắc:
1. **Không nhập dữ liệu cá nhân thật của khách hàng (0% PII):** Không dán CCCD/CMND 12 số, số điện thoại cá nhân, email ngoài `@songnhat.vn` hoặc mã số thuế nhạy cảm vào khung hỏi đáp (`pii_guard.py` sẽ cảnh báo và che lấp).
2. **Kiểm tra hộp trích dẫn & trường định sẵn trước khi hành động (`Citation-First`):** Trợ lý AI chỉ là công cụ tra cứu nội bộ (`Base Scope O1=OFF`), **không thay thế thẩm quyền phê duyệt** và **không tự ý ghi CRM**. Nhân viên phải đọc lại điều khoản gốc tại Vùng 3 và con số định lượng tại Vùng 2.
3. **Nhận diện giới hạn làm tươi màn hình (`Active View Refresh 60s`):** Khi tab `/chat` mở lâu, hệ thống tự kiểm tra hiệu lực (`POST /api/v1/validation/verify`, chu kỳ 60 giây). Nếu văn bản nguồn vừa bị thu hồi (`withdrawn`), màn hình hiện cảnh báo `Stale / Withdrawn` — bắt buộc bấm hỏi lại, tuyệt đối không dùng nội dung đã sao chép từ phiên cũ.

---

## HỌC PHẦN 1: NHẬP & KIỂM TRA NGÀY CHI PHỐI (`GOVERNING DATE — UTC+7`)

Hệ thống tính hiệu lực chính sách chính xác theo múi giờ Việt Nam **`Asia/Ho_Chi_Minh` (`UTC+7`)**:
* **Bước 1:** Tại màn hình `/chat`, kiểm tra trường **Ngày chi phối (`Governing Date`)** ở bộ lọc đầu phiên (mặc định là ngày hiện tại theo giờ Việt Nam).
* **Bước 2:** Đối với yêu cầu rà soát báo giá hoặc khiếu nại bảo hành lịch sử (ví dụ phát sinh trước `06/11/2026 09:00 +07:00`), nhập đúng ngày phát sinh giao dịch vào ô `governing_date` để hệ thống truy xuất đúng phiên bản lịch sử (`superseded`, như `CF-016..018`, `CF-028`, `CF-036`).
* **Bước 3:** Tuyệt đối **không áp dụng chính sách tương lai (`scheduled`)** có `effective_from` ở `01/01/2027` (`CF-019`, `CF-020`, `CF-029`, `CF-037`) cho giao dịch phát sinh năm `2026`; đồng thời hiểu rõ mọi văn bản **`withdrawn`** (`CF-022`, `CF-030`) bị chặn `100%`.

---

## HỌC PHẦN 2: ĐỐI CHIẾU BỐ CỤC 3 VÙNG, HỘP TRÍCH DẪN & TRƯỜNG ĐỊNH SẴN (`ANS 03`)

Mỗi câu trả lời đạt chuẩn (`AnswerPackage` trả về từ `POST /api/v1/answer`) hiển thị tách bạch 3 vùng trên `AnswerPackageRenderer.tsx`:

1. **Vùng 1 — Tóm tắt điều kiện & trạng thái kết luận (`guidance_text` & `status`):**
   - Xem nhanh trạng thái câu trả lời: trả lời trực tiếp, **`HOLD`** (thiếu dữ kiện / xung đột điều khoản `DAT 05`) hoặc **`REFUSED_OUT_OF_SCOPE`** (`ANS 07` — cấm phán quyết bảo hành miễn phí/tính phí qua ảnh hoặc hướng dẫn tự tháo thiết bị).
2. **Vùng 2 — Bảng Trường định sẵn (`Critical Fields` — `CF-001..CF-040`):**
   - Đối chiếu 4 thông tin bắt buộc: **Thẩm quyền phê duyệt (`approval_role`)**, **Thời hạn SLA (`time_limit`)**, **Điều kiện ngoại lệ (`exception_condition`)** và **Chứng từ bắt buộc (`required_documents`)**.
   - *Ví dụ kiểm tra thực tế:* Chiết khấu `> 15%` hoặc đơn `>= 1 tỷ VND` (`CF-003`) -> `Sales Director`, **`48 giờ làm việc`**, chứng từ `Hợp đồng nguyên tắc/Hợp đồng dự thảo; Tờ trình phê duyệt ngoại lệ thương mại`. Động cơ phòng nổ `Ex-d` mọi công suất (`CF-032`) -> bắt buộc `Vendor Chief Engineer` (Tuyến 2), cấm xưởng mở vỏ.
3. **Vùng 3 — Hộp Trích dẫn Nguyên văn (`Citation Box`) & Cảnh báo nội bộ:**
   - Nhấp vào từng thẻ trích dẫn (`document_id`, `clause_ref`, `page_number`, `quoted_text`) để đối chiếu câu chữ gốc trước khi chốt giao dịch trên CRM.

---

## HỌC PHẦN 3: GẮN CỜ 5 NHÃN PHẢN HỒI `KNW 07` (`POST /api/v1/feedback`)

Khi phát hiện điểm chưa khớp hoặc thiếu sót trong câu trả lời, nhấn **nút Cờ đỏ (`Flag`)** ở góc trên bên phải thẻ trả lời và chọn đúng **1 trong 5 nhãn `FeedbackReason`**:
1. **`missing_source`:** Câu trả lời thiếu điều khoản nguồn hoặc chưa tìm thấy văn bản chính sách tương ứng.
2. **`outdated_rule`:** Phát hiện nội dung viện dẫn quy định cũ đã hết hiệu lực / đã thay thế mà chưa cập nhật.
3. **`wrong_scope`:** Áp dụng nhầm đối tượng (`role`), dòng sản phẩm (`product`), hoặc ngưỡng giá trị hợp đồng (`< 500tr` vs `>= 500tr`).
4. **`missing_exception`:** Bỏ sót điều kiện ngoại lệ quan trọng (ví dụ ngoại lệ ngoài giờ `CF-008` hoặc cấm miễn trừ VIP).
5. **`rejected`:** Người dùng từ chối sử dụng câu trả lời do sai trọng yếu hoặc diễn đạt gây hiểu nhầm.

> **Lưu ý kiểm soát (`KNW 06`):** Mọi phản hồi gắn cờ đều mang `auto_applied = false` và đi vào hàng đợi ứng viên để Policy Owner (`[P2]`) & Data Steward (`[P3]`) thẩm định, tuyệt đối không tự động sửa đổi tri thức hệ thống.

---

## HỌC PHẦN 4: TẠO & THEO DÕI CHUYỂN TUYẾN NỘI BỘ (`LOCAL REFERRAL — KNW 05`)

Khi hệ thống trả trạng thái `HOLD` hoặc gặp tình huống vượt thẩm quyền/xung đột (`Conflict Hold DAT 05`, xin nợ ĐKKD VIP `PAS-018`, mất tem Serial/Phiếu BH `PAS-026`):
1. Nhấn **Tạo Local Referral** tại Vùng 3 (`LocalReferralCard.tsx`).
2. Hệ thống vận hành chuẩn **3 trạng thái vòng đời (`KNW 05`)**:
   - **Trạng thái 1 — `referral`:** Tạo phiếu chuyển tuyến gửi đúng chủ sở hữu (`[P2]` Policy Owner cho POL-001/003, `[P3]` Data Steward cho xung đột dữ liệu CRM POL-002).
   - **Trạng thái 2 — `owner response recorded`:** Ghi nhận phản hồi và quyết định xử lý chính thức của Owner tại `/referrals`.
   - **Trạng thái 3 — `closure`:** Nhân viên hoàn tất đối soát và đóng phiếu.

---

## HỌC PHẦN 5: CHUYỂN SANG MANUAL FALLBACK KHI AI TẮT (`OPS 05`, `Mục 9`, `SEC 07/08`)

Khi hệ thống AI bảo trì hoặc bị kích hoạt ngắt khẩn cấp Fail-Closed (`/api/v1/admin/emergency-disable`):
1. **Nhận diện:** Màn hình Workspace hiển thị cảnh báo *"Hệ thống AI đang tạm dừng theo chế độ khẩn cấp (OPS 05)"* và trả trạng thái `HOLD`.
2. **Tra cứu tĩnh ngoại tuyến:** Mở thư mục Corpus 3 họ chính sách bản quyền Song Nhật (`DOC-001..DOC-011` lưu cục bộ PDF/Markdown) và **Bảng ma trận thẩm quyền 1 trang** theo Từ điển CRM `VN01`.
3. **Ghi nhận nhật ký dự phòng (`Manual_Fallback_Operational_Log`):** Ghi rõ Mã yêu cầu, Khách hàng, Ngày phát sinh, Điều khoản áp dụng, Người xử lý/Phê duyệt.
4. **Hậu kiểm phục hồi (`SEC 07/08`):** Khi IT (`SN-USR-20` / `[S5]`) mở lại AI, `[P4]` cùng các Rep Users đối soát toàn bộ ca trong nhật ký dự phòng và gửi `[P3]` kiểm tra tính toàn vẹn trong vòng **2 giờ làm việc**.

---

## HỌC PHẦN 6: QUY TRÌNH GHI NHẬN OBSERVED EFFORT 20 NGÀY PILOT (G3)

Chuẩn bị cho giai đoạn Pilot 20 ngày làm việc tại Cổng G3, cả 5 Rep Users & 20 Named Users thống nhất ghi nhận đầy đủ **6 thành phần thời gian (`T1..T6`)** theo chuẩn `CKPA-109` / Mục 8 RFP:
* **`T1`:** Thời gian chuẩn bị & nhập câu hỏi (giây).
* **`T2`:** Thời gian hệ thống xử lý trả kết quả (`OPS 02`: `p95 <= 25s` @ 5 người dùng đồng thời).
* **`T3`:** Thời gian đọc hiểu và kiểm tra hộp trích dẫn nguyên văn (`Citation Box`).
* **`T4`:** Thời gian đối soát trường trọng yếu (`CF-001..CF-040`).
* **`T5`:** Thời gian hiệu chỉnh văn bản và **các lượt thử thất bại (`failed attempts`)**.
* **`T6`:** Thời gian tạo `Local Referral` hoặc xử lý **`Manual Fallback` / câu trả lời không dùng**.
* **Mốc đối chứng Baseline G0:** So sánh với **Cleaned Searchable Baseline = 15,53 phút** (`Median = 14,30 phút`) đã chốt tại `CKPA-7` & `CKPA-40/42` nhằm đánh giá mục tiêu tiết kiệm `>= 20%` công sức ở G3 (`<= 12,42 phút/tác vụ`).
