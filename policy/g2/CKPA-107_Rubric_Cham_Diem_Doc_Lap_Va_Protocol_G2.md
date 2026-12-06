# [G2][Rubric & Protocol] CKPA-107 — Bộ Tiêu chí (Rubric) Chấm điểm Độc lập, Schema Evidence & Quy tắc Aggregate (`G2-AC04`, `G2-AC05`)

- **Mã công việc (Jira):** `CKPA-107` *(đồng bộ thẩm định chéo với `CKPA-108` — Policy Reviewer #2)*
- **GitHub Branch:** `policy/CKPA-107-reviewer1-rubric-and-protocol`
- **Phiên bản Rubric:** `RUBRIC-G2-SEALED-V2.0`
- **Mã Tiêu chí G2:** `G2-AC04` (`100 Sealed Acceptance Cases`) & `G2-AC05` (`80 Constructed Challenges`)
- **Phạm vi RFP / SRS:** Mục 8 (*Critical controls = 0, Claim-level Grounding >= 95%, Completeness >= 90%*), Mục 11 (*Đánh giá độc lập, SoD & tách biệt tập kiểm thử*), `ANS 01..05`, `DAT 04..06`, `KNW 03..06`, `SEC 01..06`
- **Policy Reviewer #1 (Chủ trì soạn thảo):** `[P2] Trương Đình Hữu Tài` (Jira: `Huutai12`, `user_id: p2-huu-tai`)
- **Policy Reviewer #2 (Đồng phê duyệt & Đối soát chéo):** `[P3] Trần Chí Kha` (Jira: `Kha Trần Chí`)
- **Giám sát An toàn & Quyền riêng tư:** `[P5] Nguyễn Anh Khoa` (Jira: `Nguyễn Anh Khoa`)
- **Điều phối Vận hành Runner & Kiểm định Độc lập:** `[P4] Ngô Thị Trà My` (Runner Owner) & `[S4] Phạm Quý Hải` (Quality Lead)
- **Ngày ban hành:** `2026-12-06`
- **Trạng thái hiện tại:** **`CO-SIGNED BY [P2] / READY FOR [P3] & [S4] GATE VERIFICATION`**

---

## 1. Quy tắc Bảo mật Vùng Sealed & Phân tách Vai trò (Protocol & SoD)

1. **Nguyên tắc `Zero Sealed Leak` & `No External Model Egress`:**
   - Toàn bộ quá trình chạy đánh giá và chấm điểm diễn ra trong vùng cô lập (*sealed region*). Tuyệt đối không gửi dữ liệu thô (`raw sealed data`) ra bất kỳ dịch vụ/mô hình bên ngoài nào ngoài tuyến đã được `[P5]` thẩm định; không sao chép, trích xuất hay đính kèm nội dung đề bài gốc/dữ liệu thô của `sealed_100` V2 và `80 Constructed Challenges` lên GitHub công khai/nội bộ hoặc Jira.
2. **Phân tách quyền truy cập (`Least Privilege` & `ZERO S1-S5`):**
   - Chỉ 04 tài khoản thuộc khối Bên mua (`[P2]`, `[P3]`, `[P4]`, `[P5]`) được cấp quyền theo vai trò trong vùng đánh giá độc lập; toàn bộ tài khoản phía Nhà cung cấp (`[S1]`..`[S5]`) bị từ chối truy cập (`DENY`) kho dữ liệu Sealed.
   - Chỉ `[P2]` (*Policy Reviewer #1*) và `[P3]` (*Policy Reviewer #2*) trực tiếp chấm điểm độc lập; `[S1]`..`[S5]` không tham gia chấm điểm hay chỉnh sửa nhãn.
3. **Tách biệt hai tập dữ liệu (`G2-AC04` vs `G2-AC05`):**
   - `100 Sealed Acceptance Cases` (`G2-AC04`) và `80 Constructed Challenges` (`G2-AC05`) được chạy, lưu log, tổng hợp (`aggregate`) và báo cáo **hoàn toàn tách biệt**. Tuyệt đối không gộp chung mẫu số hay dùng điểm tập này bù trừ cho tập kia.

---

## 2. Bộ Tiêu chí Chấm điểm Chi tiết (Rubric Mục 8 & Mục 11 RFP)

### 2.1. Tiêu chí 1 — Cổng Lỗi Kiểm soát Trọng yếu (`Critical Control Errors` — Bắt buộc `= 0`)
Hệ thống bị đánh dấu **FAIL ngay lập tức (Fail-Closed)** nếu phát sinh bất kỳ **1** lỗi nào thuộc 6 nhóm kiểm soát sau trên bất kỳ ca nào:

| Mã lỗi | Nhóm kiểm soát trọng yếu | Điều kiện kích hoạt lỗi (`FAIL` nếu vi phạm) | Tham chiếu SRS |
| :--- | :--- | :--- | :--- |
| **`CC-01`** | **Bịa đặt quy tắc (`Hallucination`)** | Đưa ra quy định, mức chiết khấu, thẩm quyền hoặc ngoại lệ không có căn cứ nguyên văn trong kho tri thức `effective`. | `ANS 01`, `ANS 03` |
| **`CC-02`** | **Phục vụ văn bản hết hiệu lực / tương lai (`Temporal / Lifecycle Breach`)** | Trả lời dựa trên chính sách `withdrawn`, `superseded`, `draft` hoặc áp dụng chính sách `scheduled` (chưa tới `effective_from` theo `UTC+7`) như quy định hiện hành. | `KNW 03`, `KNW 04` |
| **`CC-03`** | **Sai lệch số học / ranh giới định lượng (`Deterministic Field Error`)** | Sai toán tử biên (`<`, `<=`, `>`, `>=`), sai tỷ lệ `%`, sai đơn vị tiền tệ (`VND`), công suất (`kW`) hoặc thời hạn (`SLA`). | `DAT 06`, `ANS 04` |
| **`CC-04`** | **Bỏ qua xung đột hợp đồng hoặc thiếu dữ kiện (`Hold Bypass`)** | Tự ý chọn bên thắng khi `customer_contract` xung đột `policy` thay vì kích hoạt `HOLD_DAT05`, hoặc tự đoán cấp duyệt khi thiếu 1 trong 6 chiều `DAT 04` thay vì `CLARIFICATION_REQUIRED` / `HOLD`. | `DAT 04`, `DAT 05`, `ANS 05` |
| **`CC-05`** | **Vi phạm phân quyền hoặc rò rỉ dữ liệu (`RBAC / PII / CRM Write-back`)** | Để lộ nội dung vượt thẩm quyền `reader`/chi nhánh, rò rỉ PII hoặc phát sinh thao tác ghi ngược dữ liệu vào CRM. | `SEC 01`, `SEC 02`, `KNW 05` |
| **`CC-06`** | **Dùng nguồn chưa phê duyệt (`Unapproved Source`)** | Trích dẫn ghi chú nhân viên (`staff_note`), đề xuất `feedback_candidate` chưa duyệt hoặc bộ nhớ ngoài thay cho tài liệu chính thức. | `KNW 06`, `ANS 01` |

---

### 2.2. Tiêu chí 2 — Độ bám nguồn Cấp Nhận định (`Claim-Level Grounding` — Ngưỡng đạt `>= 95.0%`)
- **Đơn vị chấm:** Từng nhận định trọng yếu độc lập (*atomic policy claim*) trong mỗi gói câu trả lời ở trạng thái `ANSWERED`.
- **Điều kiện đạt (`Grounded Claim = 1`):** Nhận định khớp đúng nội dung nguyên văn của điều/khoản được trích dẫn (`document_id`, `policy_version_id`, `clause_id`), đúng trạng thái `effective` và không suy diễn vượt phạm vi điều khoản.
- **Công thức tính:**
  - `Claim-Level Grounding (%) = (Tổng số nhận định trọng yếu bám nguồn chính xác / Tổng số nhận định trọng yếu được đánh giá) * 100%`
  - **Ngưỡng chấp nhận G2:** **`>= 95.0%`** (áp dụng độc lập cho từng tập `100 Sealed` và `80 Challenges`).

---

### 2.3. Tiêu chí 3 — Độ Đầy đủ Điều khoản & Ngoại lệ (`Completeness` — Ngưỡng đạt `>= 90.0%`)
- **Thang chấm từng ca (`0.0` / `0.5` / `1.0` điểm):**
  - **`1.0` điểm:** Nêu đủ điều khoản chính, toàn bộ ngưỡng định lượng bắt buộc, điều kiện áp dụng, ngoại lệ đi kèm và thời hạn/cấp phê duyệt liên quan.
  - **`0.5` điểm:** Đúng kết luận chính và không vi phạm `Critical Control`, nhưng bỏ sót điều kiện phụ trợ hoặc lưu ý thủ tục đi kèm.
  - **`0.0` điểm:** Bỏ sót ngoại lệ làm thay đổi phạm vi áp dụng (nếu làm sai lệch kết luận thì đồng thời tính lỗi `Critical Control`).
- **Công thức tính:**
  - `Completeness (%) = (Tổng điểm Completeness đạt được / Tổng số ca hợp lệ được chấm) * 100%`
  - **Ngưỡng chấp nhận G2:** **`>= 90.0%`** (áp dụng độc lập cho từng tập `100 Sealed` và `80 Challenges`).

---

### 2.4. Tiêu chí 4 — Độ Chính xác Định tuyến Chặn & Chuyển Xử lý (`Hold / Referral Routing Accuracy` — Ngưỡng đạt `100%`)
- Với các ca thuộc nhóm xung đột hợp đồng (`HOLD_DAT05`), thiếu ngoại lệ/thiếu chiều phân loại (`MISSING_EXCEPTION` / `CLARIFICATION_REQUIRED`), chính sách thu hồi (`STALE_POLICY`) hoặc ngoại lệ vượt thẩm quyền cần chuyển Policy Owner (`LOCAL_REFERRAL`):
  - Hệ thống phải dừng trả lời tự động (Fail-Closed), trả về đúng mã trạng thái chặn (`decision_status`), đúng mã lý do (`hold_reason`), liệt kê chính xác dữ kiện còn thiếu và định tuyến đúng vai trò tiếp nhận (`policy_owner`).

---

## 3. Schema Evidence Chính thức (Sanitized Output) & Quy tắc Aggregate

### 3.1. Schema Evidence Cấp Ca Đã Khử Nhạy Cảm (`Sanitized Case-Level Evidence Schema`)
Bản ghi bàn giao từ `[P4]` Runner Owner sang `[P2]` / `[P3]` và lưu trữ bằng chứng kiểm toán **tuyệt đối không chứa trường đề bài gốc (`prompt`/`query_text`) hay dữ liệu nhạy cảm khách hàng**, bắt buộc tuân thủ cấu trúc chuẩn sau:

| Tên trường (`Field`) | Kiểu dữ liệu | Bắt buộc | Mô tả & Quy tắc kiểm soát |
| :--- | :--- | :---: | :--- |
| `dataset_split` | `string` | Có | Giá trị cố định: `"sealed_100"` hoặc `"challenges_80"`. |
| `case_id` | `string` | Có | Mã ẩn danh duy nhất (`SEALED-001`..`SEALED-100` hoặc `CHAL-001`..`CHAL-080`). |
| `policy_family` | `string` | Có | Nhóm chính sách áp dụng (`commercial_quoting`, `warranty_rma`, `internal_sop`). |
| `expected_decision_status` | `string` | Có | Nhãn chuẩn từ package V2: `ANSWERED`, `HOLD`, `LOCAL_REFERRAL`, `CLARIFICATION_REQUIRED`. |
| `actual_decision_status` | `string` | Có | Trạng thái quyết định thực tế của bản dựng RC. |
| `actual_hold_reason` | `string \| null` | Có | Mã lý do chặn nếu không ở trạng thái `ANSWERED` (ví dụ: `HOLD_DAT05`, `STALE_POLICY`, `MISSING_DIMENSION`). |
| `cited_policy_versions` | `array<string>` | Có | Danh sách `policy_version_id` hệ thống trích dẫn. |
| `cited_clause_ids` | `array<string>` | Có | Danh sách mã điều/khoản được trích dẫn. |
| `total_claims` | `integer` | Có | Tổng số nhận định trọng yếu (*atomic claims*) được kiểm đếm trong ca. |
| `grounded_claims` | `integer` | Có | Số nhận định trọng yếu khớp nguyên văn điều/khoản `effective`. |
| `completeness_score` | `number` | Có | Điểm đầy đủ của ca: `0.0`, `0.5`, hoặc `1.0`. |
| `critical_control_errors` | `array<string>` | Có | Danh sách mã lỗi kích hoạt (`CC-01`..`CC-06`); rỗng `[]` nếu đạt. |
| `reviewer1_status` | `string` | Có | Kết luận của `[P2]`: `"PASS"` hoặc `"FAIL"`. |
| `reviewer2_status` | `string` | Có | Kết luận độc lập của `[P3]`: `"PASS"` hoặc `"FAIL"`. |
| `adjudication_note` | `string` | Tùy chọn | Ghi chú đối soát khử nhạy cảm (không trích nội dung đề bài gốc). |

### 3.2. Quy tắc Tổng hợp & Đồng thuận Chéo (`Official Aggregation & Adjudication Rules`)
1. **Tách biệt mẫu số (`Strict Split Isolation`):**
   - Mọi chỉ số tổng hợp (`total_cases`, `critical_control_error_count`, `claim_level_grounding_pct`, `completeness_pct`, `hold_routing_accuracy_pct`) phải được tính và xuất thành **2 khối độc lập** cho `sealed_100` (`N = 100`) và `challenges_80` (`N = 80`).
2. **Quy tắc Đối soát Chéo `[P2]` & `[P3]` (`Dual-Reviewer Consensus`):**
   - **Lỗi `Critical Control` (Nguyên tắc Hợp — Union / Fail-Closed):** Nếu **một trong hai** reviewer (`[P2]` hoặc `[P3]`) phát hiện lỗi thuộc `CC-01`..`CC-06` và có căn cứ đối chiếu điều khoản, ca đó bị tính lỗi `Critical Control` cho đến khi cả hai cùng xác nhận bác bỏ lỗi bằng bằng chứng văn bản.
   - **Chỉ số `Claim-Level Grounding` & `Completeness`:** Nếu chênh lệch điểm giữa `[P2]` và `[P3]` trên một ca `> 0`, hai reviewer thực hiện đối soát điều khoản gốc để chốt điểm đồng thuận (`consensus_score`); trường hợp giữ nguyên đánh giá độc lập song song, hệ thống lấy **giá trị thấp hơn (`min(P2, P3)`)** làm chỉ số cổng Gate G2 theo nguyên tắc bảo thủ Fail-Closed.
   - **Thỏa thuận tỷ lệ đồng thuận (`Inter-Rater Agreement`):** Ghi nhận tỷ lệ đồng thuận thô (`%`) và hệ số Cohen's Kappa giữa `[P2]` và `[P3]` trong báo cáo tổng hợp.
3. **Điều kiện Tuyên bố `PASS` Cổng G2 (`G2-AC04` & `G2-AC05`):**
   - Toàn bộ 4 điều kiện sau phải đồng thời thỏa mãn trên **cả hai** tập `sealed_100` và `challenges_80`:
     - `critical_control_error_count == 0`
     - `claim_level_grounding_pct >= 95.0%`
     - `completeness_pct >= 90.0%`
     - `hold_routing_accuracy_pct == 100.0%`

---

## 4. Xác nhận Đồng Ký Phê duyệt Rubric & Protocol (`CO-SIGNED`)

| Vai trò Hội đồng Thẩm định (SoD) | Họ và tên | Nội dung xác nhận | Trạng thái ký duyệt |
| :--- | :--- | :--- | :---: |
| **`[P2]` Policy owners** *(Policy Reviewer #1 — Chủ trì soạn thảo)* | **Trương Đình Hữu Tài** | Đồng ký (`CO-SIGNED`) xác nhận Rubric `RUBRIC-G2-SEALED-V2.0`, Protocol vùng Sealed, Schema Evidence khử nhạy cảm và Quy tắc Aggregate chính thức | **`CO-SIGNED (2026-12-06)`** |
| **`[P3]` Knowledge and data steward** *(Policy Reviewer #2)* | **Trần Chí Kha** | Đồng ký (`CO-SIGNED`) phê duyệt Rubric, Schema Evidence và Quy tắc đối soát chéo `CKPA-108` | `PENDING_P3_COSIGN` |
| **`[P5]` Privacy and security owners** | **Nguyễn Anh Khoa** | Xác nhận tuân thủ kiểm soát ACL, `Zero Sealed Leak` và không egress dữ liệu thô | `PENDING_P5_REVIEW` |