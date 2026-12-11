# VĂN BẢN CHẤP NHẬN RỦI RO CẬP NHẬT (`WRITTEN RISK ACCEPTANCE v2.1 — ADDENDUM`) & CHỐT NGOẠI LỆ PR #82
## PHẠM VI ĐÁNH GIÁ ĐỘC LẬP GATE G2 (`CKPA-100` / `CKPA-106` — `v0.3.7.1-g2-rc`)

> **Dự án:** Trợ lý Tri thức và Chính sách CRM (SongNhat CRM Knowledge and Policy Assistant — SCRM / CKPA)  
> **Chủ đầu tư / Bên mua (Purchaser):** Công ty Cổ phần Thiết bị Công nghiệp Song Nhật  
> **Mã công việc Jira:** `CKPA-100` & `CKPA-106` | **Parent Epic:** `CKPA-85` (Gate G2 — `G2-AC04`, `G2-AC05`)  
> **Người phê duyệt (Approver):** `[P1]` Vắn Mỹ Vân *(Purchaser Sponsor / Product Owner — Bên mua)*  
> **Ngày ban hành:** `11/12/2026` *(Giờ Việt Nam — `UTC+7`)*  
> **Văn bản bị thay thế:** Written Risk Acceptance v2.0 (Purchaser PR #96, ngày `11/12/2026`, phạm vi `v0.3.7-g2-rc @ ea133c73`) và v1.0 (`CKPA-100` comment `#10449`, ngày `08/12/2026`, phạm vi cũ `v0.3.6-g2-rc @ f30cdba`)  
> **Trạng thái tổng hợp (Fail-Closed & No-Mock):** **`Written Risk Acceptance UPDATED (v0.3.7.1-g2-rc @ 0a095672) | Lệnh GO: PENDING`**

---

## 1. CẬP NHẬT MỐC BUILD ĐÓNG BĂNG MỤC TIÊU (UPDATED TARGET BUILD SCOPE)

Product Owner `[P1]` chính thức cập nhật phạm vi bản dựng mục tiêu cho đợt đánh giá độc lập Gate G2 (`CKPA-100` / `CKPA-106`) từ `v0.3.7-g2-rc` (`ea133c73`) sang bản đóng băng bất biến mới nhất trên nhánh `main`:

| Thông số Target Build | Giá trị Chính thức Được Phê duyệt |
| :--- | :--- |
| **Tag đóng băng mới (Latest)** | **`v0.3.7.1-g2-rc`** *(tag bất biến trên nhánh `main`)* |
| **Full Commit SHA (`main`)** | **`0a095672164773293b78b5be29b7b59013be5d41`** |
| **GitHub Release URL** | https://github.com/Song-Nhat/CRM-Knowledge-and-Policy-Assistant/releases/tag/v0.3.7.1-g2-rc |
| **Chuỗi PR hợp nhất & CI** | Kế thừa chuỗi **PR #83**, **PR #84**, **PR #85** *(`25/25` CI checks PASS)*, bổ sung **PR #86** *(`fix/011-eval-runner-rubric-v2-2-e2e → develop`, merge `393ee733`, CI `13/13 PASS` — chuẩn hóa schema 20+1 `RUBRIC-G2-SEALED-V2.2`, tách file chẩn đoán an toàn, CLI Layer B `end_to_end` offline, mã `CC-01..CC-06` và chặn tự gán trạng thái reviewer)* và **PR #87** *(`develop → main`, merge `0a095672`, Workflow `CKPA Quality & Contract CI #191` Run `#48772728503` đạt **`12/12` jobs PASS**)*. |
| **Đối chiếu các Tag cũ (bất biến)** | • Bản **`ea133c73e796d31b566f33ac320c7f21388188c8`** *(tag cũ `v0.3.7-g2-rc`, https://github.com/Song-Nhat/CRM-Knowledge-and-Policy-Assistant/releases/tag/v0.3.7-g2-rc)* được giữ nguyên bất biến nhưng **KHÔNG** dùng làm target chạy `sealed_100` sau khi đã phát hành bản vá runner `v0.3.7.1-g2-rc`.<br>• Bản **`f1e51191203e9142bf54148af5a2fb0da2d241b1`** *(PR #81/#82 cũ, đã re-tag thành `v0.3.6.1-g2-rc`, https://github.com/Song-Nhat/CRM-Knowledge-and-Policy-Assistant/releases/tag/v0.3.6.1-g2-rc)* — **KHÔNG** dùng làm target chạy `sealed_100`.<br>• Bản **`f30cdba45d79d9db5123395f6b4921112fcc39bb`** *(tag cũ `v0.3.6-g2-rc`)* đã bị loại do lỗi P0 `Issue #78`. |

---

## 2. NỘI DUNG CHẤP NHẬN RỦI RO PHƯƠNG ÁN KIỂM SOÁT `$0` (`WRITTEN RISK ACCEPTANCE`)

Tôi là **Vắn Mỹ Vân (`[P1]` Product Owner / Purchaser Sponsor)** xác nhận bằng văn bản việc cập nhật phạm vi chấp nhận rủi ro đối với phương án kiểm soát `$0` trên `sealed-eval-repo`:

1. **Biện pháp kiểm soát thay thế được chấp nhận:**
   - Chấp nhận sử dụng biện pháp **kiểm soát phát hiện theo thời điểm (*detective control*)**: đối chiếu checksum `SHA-256` trước khi chạy (*pre-run*) và sau khi chạy (*post-run*) trên `sealed-eval-repo`, thay cho cơ chế ngăn chặn phía máy chủ (*server-side branch protection / ruleset* trên nhánh `main` đang ở trạng thái `protected=false`).
2. **Ghi nhận rõ giới hạn rủi ro:**
   - Biện pháp này chỉ phát hiện thay đổi tại thời điểm thực hiện đối chiếu hash, không ngăn chặn việc ghi đè từ phía máy chủ trước hoặc giữa các lần kiểm tra.
3. **Phạm vi và điều kiện ràng buộc bắt buộc:**
   - **Đối tượng áp dụng:** Bản dựng đóng băng **`v0.3.7.1-g2-rc`** (`main @ 0a095672164773293b78b5be29b7b59013be5d41`) trong phạm vi đánh giá độc lập Gate G2 (`CKPA-100` / `CKPA-106`, Base Scope `O1 = OFF`, `0%` PII thật).
   - **Ràng buộc ACL & Bất biến cấu hình:** Giữ nguyên ma trận phân quyền tối thiểu trên `sealed-eval-repo` (`[S4]` admin, `[P2]/[P3]/[P5]` read, `[P1]/[P4]` none/restricted, `[S1]/[S2]/[S3]/[S5]` **DENY**), không thay đổi cấu hình trong suốt kỳ đánh giá, và lưu đầy đủ log đối chiếu `SHA-256` pre-run/post-run làm bằng chứng kiểm toán.

---

## 3. QUYẾT ĐỊNH CHỐT HỒ SƠ NGOẠI LỆ REVIEW PR #82 (`BLOCKER #4`)

Đối với ghi nhận tại `CKPA-100` comment `#10493` của `[S4]` (GitHub metadata của PR #82 trên repo Supplier không ghi nhận review):

1. **Chuyển phạm vi thẩm định sang chuỗi PR đã kiểm duyệt đầy đủ:** Đợt đánh giá độc lập Gate G2 **không chạy** trên bản PR #82 (`f1e5119`, nay đã re-tag thành `v0.3.6.1-g2-rc`), mà áp dụng trực tiếp trên chuỗi **PR #83, PR #84, PR #85 (`25/25` CI checks PASS), PR #86 (`13/13` PASS) và PR #87 (`12/12` jobs PASS)** tại tag **`v0.3.7.1-g2-rc`** (`0a095672164773293b78b5be29b7b59013be5d41`).
2. **Chấp nhận ngoại lệ quy trình có ghi nhận kiểm toán đối với lịch sử PR #82:** Với tư cách `[P1]` Purchaser Sponsor / Product Owner, tôi chính thức **chấp nhận ngoại lệ quy trình** đối với thiếu sót metadata review lịch sử trên PR #82 trong nhánh `main`, căn cứ vào việc mã nguồn tại `f1e5119` đã được kiểm chứng thực tế (`54/54` DEV/VAL regression PASS, live PostgreSQL 16 + Redis 7 PASS) và đã tiếp tục đi qua đầy đủ chuỗi kiểm duyệt & CI của PR #83, PR #84, PR #85 (`25/25` checks PASS), PR #86 (`13/13` PASS) và PR #87 (`12/12` jobs PASS).
3. **Kết luận Blocker #4:** **`RESOLVED` (Đã đóng hồ sơ ngoại lệ PR #82)**.

---

## 4. NGUYÊN TẮC TÁCH BIỆT PHÊ DUYỆT TARGET VÀ LỆNH GO (FAIL-CLOSED & NO-MOCK)

> **Nguyên tắc bắt buộc (đồng thuận với `[S4]`):**  
> **Phê duyệt Target build và Written Risk Acceptance này KHÔNG tự động cho phép mở dataset `sealed_100` hay khởi chạy đánh giá.** Việc mở khóa `sealed_100` chỉ được thực hiện sau khi `[P1]` ban hành **Lệnh GO tách biệt** khi đã đủ `3/3` điều kiện tiền kiểm.

### Đối chiếu `3` điều kiện tiền kiểm Lệnh GO tại thời điểm `11/12/2026` (căn cứ Jira `CKPA-100` đến comment `#10524`):

| STT | Điều kiện tiền kiểm Lệnh GO | Trạng thái hiện tại (`11/12/2026`) | Đầu mối cần hoàn tất |
| :---: | :--- | :---: | :---: |
| **1** | Bộ **6 artifact + `runner_v22_evidence.log` & `SHA-256`** khớp đúng commit mới **`0a095672`** (`v0.3.7.1-g2-rc`) | **`DELIVERED / CHỜ S4-P5 ĐỐI SOÁT`** *(`[S2]` đã bàn giao đủ 7 tệp + 7 mã `SHA-256` tại `#10523` và `[S1]` đã duyệt tại `#10524`; chờ `[S4]`/`[P5]` đối soát độc lập)* | `[S4]` / `[P5]` |
| **2** | Xác nhận **runner khớp schema `RUBRIC-G2-SEALED-V2.2`** (`20` trường bắt buộc + `1` tùy chọn) và tách mã chẩn đoán an toàn trên **fixture không sealed** cho bản `0a095672` | **`PASS TRÊN FIXTURE / CHỜ S4 CHỐT`** *(`[S4]` đã test fixture `13/13 + 1/1 PASS` trên nhánh `fix/011` tại `#10520`; `[S2]` chạy lại `13/13 PASSED` trên `0a095672` tại `#10523`, CI `12/12 PASS`; chờ `[S4]` tổng hợp bảng Go/No-Go)* | `[S4]` / `[P5]` |
| **3** | Bằng chứng xác minh **evaluator host** (host/OS, ACL/storage) và **probe chặn egress/telemetry thực tế trên chính evaluator host** *(không dùng cấu hình Docker Compose thay thế)* | **`PENDING`** *(Chưa có bằng chứng probe thực tế trên evaluator host theo `#10493` và `#10524`)* | `[S4]` / `[P5]` |

### Quyết định trạng thái Lệnh GO:
- **Lệnh GO:** **`PENDING` (chờ `[S4]`/`[P5]` hoàn tất đối soát `SHA-256` bản `0a095672`, bằng chứng evaluator host/no-egress và bảng tổng hợp Go/No-Go)** — **KHÔNG phát lệnh GO sớm**.
- **Trạng thái `sealed_100`:** Tiếp tục giữ **`BLOCKED (0/100)`**.
- **Trạng thái Jira `CKPA-100` & `CKPA-106`:** Giữ nguyên **`In Progress`**.

---

## 5. ĐIỀU KIỆN THỰC THI BẮT BUỘC CHO `[S4]` (ÁP DỤNG KHI CÓ LỆNH GO CHÍNH THỨC)

Ngay khi `[S2]`, `[P5]`, `[S4]` hoàn tất đủ `3/3` điều kiện tiền kiểm trên và `[P1]` ban hành Lệnh GO tách biệt:
1. Chạy và báo cáo **tách biệt hoàn toàn** giữa `100 Sealed Acceptance Cases` và `80 Constructed Challenges`.
2. Giữ nghiêm **Chinese Wall (`0%` lộ dữ liệu thô)**: toàn bộ raw results/logs chỉ lưu trong sealed storage; chỉ chia sẻ **aggregate / sanitized output** theo đúng ma trận ACL.
3. **Không chạy lại `OPS05-002`** (đã xác nhận `PASS` theo bằng chứng hiện có).

---

*Ký xác nhận điện tử: **`[P1]` Vắn Mỹ Vân** — Product Owner / Purchaser Sponsor (Công ty Cổ phần Thiết bị Công nghiệp Song Nhật) — Ngày `11/12/2026`.*
