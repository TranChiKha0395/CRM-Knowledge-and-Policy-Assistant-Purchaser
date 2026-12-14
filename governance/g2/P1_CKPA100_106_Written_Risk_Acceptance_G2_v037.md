# VĂN BẢN CHẤP NHẬN RỦI RO CẬP NHẬT (`WRITTEN RISK ACCEPTANCE v2.4 — ADDENDUM`) & CHỐT NGOẠI LỆ PR #82
## PHẠM VI ĐÁNH GIÁ ĐỘC LẬP GATE G2 (`CKPA-100` / `CKPA-106` — `v0.3.7.5-g2-rc`)

> **Dự án:** Trợ lý Tri thức và Chính sách CRM (SongNhat CRM Knowledge and Policy Assistant — SCRM / CKPA)  
> **Chủ đầu tư / Bên mua (Purchaser):** Công ty Cổ phần Thiết bị Công nghiệp Song Nhật  
> **Mã công việc Jira:** `CKPA-100` & `CKPA-106` | **Parent Epic:** `CKPA-85` (Gate G2 — `G2-AC04`, `G2-AC05`)  
> **Người phê duyệt (Approver):** `[P1]` Vắn Mỹ Vân *(Purchaser Sponsor / Product Owner — Bên mua)*  
> **Ngày ban hành:** `14/12/2026` *(Giờ Việt Nam — `UTC+7`)*  
> **Văn bản bị thay thế:** Written Risk Acceptance v2.3 (Purchaser PR #104, ngày `14/12/2026`, phạm vi `v0.3.7.4-g2-rc @ b35e6009`), v2.2 (Purchaser PR #103, `v0.3.7.3-g2-rc @ 12b80aa7`), v2.1 (Purchaser PR #99, `v0.3.7.1-g2-rc @ 0a095672`), v2.0 (Purchaser PR #96, `v0.3.7-g2-rc @ ea133c73`) và v1.0 (`CKPA-100` comment `#10449`, `v0.3.6-g2-rc @ f30cdba`)  
> **Trạng thái tổng hợp (Fail-Closed & No-Mock):** **`Written Risk Acceptance UPDATED (v0.3.7.5-g2-rc @ 08067865) | Lệnh GO Layer A: PRE-AUTHORIZED (CONDITIONAL GO — AUTO-EFFECTIVE UPON 3/3 SIGN-OFFS) | Layer B: HOLD`**

---

## 1. CẬP NHẬT MỐC BUILD ĐÓNG BĂNG MỤC TIÊU (UPDATED TARGET BUILD SCOPE)

Product Owner `[P1]` chính thức cập nhật phạm vi bản dựng mục tiêu cho đợt đánh giá độc lập Gate G2 (`CKPA-100` / `CKPA-106`) từ `v0.3.7.4-g2-rc` (`b35e6009`) sang bản đóng băng bất biến mới nhất trên nhánh `main`:

| Thông số Target Build | Giá trị Chính thức Được Phê duyệt |
| :--- | :--- |
| **Tag đóng băng mới (Latest)** | **`v0.3.7.5-g2-rc`** *(tag bất biến trên nhánh `main`)* |
| **Full Commit SHA (`main`)** | **`080678652c99db080ab568c6a82b3e87fa47fb54`** |
| **GitHub Release URL** | https://github.com/Song-Nhat/CRM-Knowledge-and-Policy-Assistant/releases/tag/v0.3.7.5-g2-rc *(8/8 assets `uploaded`)* |
| **Chuỗi PR hợp nhất & CI** | Kế thừa chuỗi **PR #83–#92** (`v0.3.7.1-g2-rc` → `v0.3.7.4-g2-rc`), và bổ sung **PR #94–#97** *(khắc phục Issue #93: tích hợp local ONNX embedding `multilingual-e5-small` dim `384` pre-baked offline kết hợp BM25/char-4gram TF-IDF/soft 6D scope, đưa `role` về soft ranking Layer 3 để sửa regression `challenges_80` trong khi giữ nguyên đủ 7 biên cứng hard-exclude cho RBAC/attachment/lifecycle/`governing_date`/company/branch/`b2b <-> b2c`, đồng bộ Rubric V2.2 & Worker offline parity; Full local CI trên Postgres 16 + Redis 7: Backend `771/771`, Worker `45/45`, Playwright E2E `17/17`; GitHub Actions CI: `13/13 PASS` (PR) + `12/12 PASS` (push); `60_dev_tasks` offline `--network none`: `Recall@5 = 1.0`, `MRR = 0.9722`, `Critical controls = 0`, peak RSS `670.1 MiB`, 4 service lõi `--profile eval`, `0` Ollama)*. |
| **Same Cleaned Corpus (`RFP Mục 8`)** | **`0` thay đổi trong `data/`** (`git diff b35e6009..08067865 -- data/` = rỗng); chờ `[P3]` Trần Chí Kha xác nhận chính thức `verify-corpus-sync` `14/14 MATCH` trên `CKPA-100`. |
| **Phạm vi `challenge package` (`80 Challenges`)** | Tiếp tục xác nhận **áp dụng / re-pin gói `80 Constructed Challenges` hiện có** (đã static validation `80/80 PASS`: 40 core adversarial + 40 VN02, `0` PII; trước đây pin `v0.3.0-g2-rc`) để đánh giá trên target **`v0.3.7.5-g2-rc`** (`080678652c99db080ab568c6a82b3e87fa47fb54`) mà không sửa đổi nội dung bộ đề. |
| **Đối chiếu các Tag cũ (bất biến)** | • Bản **`b35e60097fa26b9f21eb9ab79152c319818d75ab`** (`v0.3.7.4-g2-rc`) đã chạy Layer A (`#10606`: `sealed_100` `32%`, `challenges_80` `27.5%` — `NOT G2 PASS`) và đã được khắc phục ở PR #94–#97.<br>• Bản **`12b80aa78e7ecb541ce3f95825191bcf192d99ba`** (`v0.3.7.3-g2-rc`) đã chạy Layer A (`#10595`: `challenges_80` `100%`, `sealed_100` `26%` — `NOT G2 PASS`).<br>• Bản **`51951488dd9dbbb8e78a328bdee1d9f0e713a140`** (`v0.3.7.2-g2-rc`) bị giữ `HOLD` do gói Ollama `.tar` lỗi và vượt giới hạn RAM `HAI`.<br>• Bản **`0a095672164773293b78b5be29b7b59013be5d41`** (`v0.3.7.1-g2-rc`) đã chạy Layer A (`NOT G2 PASS`: Recall@5 `26%`, `0/80` challenges usable).<br>• Các tag cũ hơn (`v0.3.7-g2-rc @ ea133c73`, `v0.3.6.1-g2-rc @ f1e5119`, `v0.3.6-g2-rc @ f30cdba`) giữ nguyên bất biến và **KHÔNG** dùng làm target chạy `sealed_100`. |

---

## 2. NỘI DUNG CHẤP NHẬN RỦI RO PHƯƠNG ÁN KIỂM SOÁT `$0` (`WRITTEN RISK ACCEPTANCE`)

Tôi là **Vắn Mỹ Vân (`[P1]` Product Owner / Purchaser Sponsor)** xác nhận bằng văn bản việc cập nhật phạm vi chấp nhận rủi ro đối với phương án kiểm soát `$0` trên `sealed-eval-repo`:

1. **Biện pháp kiểm soát thay thế được chấp nhận:**
   - Chấp nhận sử dụng biện pháp **kiểm soát phát hiện theo thời điểm (*detective control*)**: đối chiếu checksum `SHA-256` trước khi chạy (*pre-run*) và sau khi chạy (*post-run*) trên `sealed-eval-repo`, thay cho cơ chế ngăn chặn phía máy chủ (*server-side branch protection / ruleset* trên nhánh `main` đang ở trạng thái `protected=false`).
2. **Ghi nhận rõ giới hạn rủi ro:**
   - Biện pháp này chỉ phát hiện thay đổi tại thời điểm thực hiện đối chiếu hash, không ngăn chặn việc ghi đè từ phía máy chủ trước hoặc giữa các lần kiểm tra.
3. **Phạm vi và điều kiện ràng buộc bắt buộc:**
   - **Đối tượng áp dụng:** Bản dựng đóng băng **`v0.3.7.5-g2-rc`** (`main @ 080678652c99db080ab568c6a82b3e87fa47fb54`) trong phạm vi đánh giá độc lập Gate G2 (`CKPA-100` / `CKPA-106`, Base Scope `O1 = OFF`, `0%` PII thật).
   - **Ràng buộc ACL & Bất biến cấu hình:** Giữ nguyên ma trận phân quyền tối thiểu trên `sealed-eval-repo` (`[S4]` admin, `[P2]/[P3]/[P5]` read, `[P1]/[P4]` none/restricted, `[S1]/[S2]/[S3]/[S5]` **DENY**), không thay đổi cấu hình trong suốt kỳ đánh giá, và lưu đầy đủ log đối chiếu `SHA-256` pre-run/post-run làm bằng chứng kiểm toán.

---

## 3. QUYẾT ĐỊNH CHỐT HỒ SƠ NGOẠI LỆ REVIEW PR #82 (`BLOCKER #4`)

Kế thừa nguyên vẹn quyết định đã chốt từ v2.0/v2.1/v2.2/v2.3:
1. Đợt đánh giá độc lập Gate G2 áp dụng trực tiếp trên chuỗi **PR #83–#92** và **PR #94–#97** tại tag **`v0.3.7.5-g2-rc`** (`080678652c99db080ab568c6a82b3e87fa47fb54`).
2. Giữ nguyên chấp nhận ngoại lệ quy trình có ghi nhận kiểm toán đối với thiếu sót metadata review lịch sử của PR #82 (`f1e5119`). **Kết luận Blocker #4:** **`RESOLVED`**.

---

## 4. CƠ CHẾ LỆNH GO CÓ ĐIỀU KIỆN (`PRE-AUTHORIZED / CONDITIONAL GO`) — FAIL-CLOSED & NO-MOCK

> **Nguyên tắc Fail-Closed (bắt buộc):**  
> Để tránh nghẽn tiến độ chờ duyệt lại vòng cuối nhưng vẫn giữ kỷ luật Fail-Closed tuyệt đối, `[P1]` ban hành **Lệnh `PRE-AUTHORIZED / CONDITIONAL GO — LAYER A`**: cơ chế này **CHỈ có hiệu lực sau khi Purchaser PR #105 đã được merge vào `develop` và đủ `3/3` xác nhận `PASS` các điều kiện tiền kiểm bên dưới trên Jira `CKPA-100`** (khi đủ cả điều kiện merge PR #105 và `3/3` xác nhận `PASS`, `[S4]` được chạy ngay mà **không cần chờ `[P1]` ban hành thêm lượt comment nào nữa**).

### Đối chiếu `3` điều kiện kích hoạt Lệnh GO tại thời điểm `14/12/2026 21:49` (căn cứ bàn giao `#10607` của `[S1]`):

| STT | Điều kiện kích hoạt Lệnh GO (`v0.3.7.5-g2-rc @ 08067865`) | Trạng thái tại `21:49 14/12/2026` | Đầu mối xác nhận |
| :---: | :--- | :---: | :---: |
| **1** | `[S4]` xác minh độc lập `8/8` Release assets (`ckpa-v0.3.7.5-g2-rc-images.tar` `739,307,008 bytes` `SHA-256: fa878d5134ecba302c20c3ba1e249b168c42015f65079d57b9521d940fc251fc`, `release-manifest.json` `0c8af8987751f78e459ff09b55fa38262d8ef854b132c9515d36682ba16adc24`, `SHA256SUMS.txt` `f860e4eabc20e489ea654e42ab38356175e1d7649d4a2fa4d7aceed0e56f9f10`), `docker load` đủ `4/4` digest (không Ollama, không chứa `sealed_100`), và chạy **zero-egress probe thực tế mới trên host `HAI`** (`PASS`) — lưu ý tệp `zero-egress-probe.log` (`4b7235f6...`) đính kèm Release hiện chạy trên `host=DEV`; **`[S4]` và `[P5]` KHÔNG tái dùng log `host=DEV` này mà bắt buộc đối chiếu log probe chạy mới trên `host=HAI`** | **`PENDING [S4]`** *(đã có bàn giao `host=DEV` `#10607` từ `[S1]`; bắt buộc `[S4]` chạy probe mới và xác nhận trên `host=HAI`)* | **`[S4]` Phạm Quý Hải** |
| **2** | `[P3]` xác nhận đối soát **Same Cleaned Corpus (`14/14 MATCH`, `0` mismatches)** trên `v0.3.7.5-g2-rc` (`git diff b35e6009..08067865 -- data/` = `0`) | **`PENDING [P3]`** *(đã đối soát `0` file thay đổi trong `data/`; chờ `[P3]` chốt chính thức trên `CKPA-100`)* | **`[P3]` Trần Chí Kha** |
| **3** | `[P5]` hoàn tất thẩm định bảo mật bản runtime mới (gồm local ONNX offline và **log probe chạy mới trên `host=HAI`**, không tái dùng log `host=DEV`) và cấp **`FORMAL SECURITY SIGN-OFF (PASS)`** cho `v0.3.7.5-g2-rc` | **`PENDING [P5]`** | **`[P5]` Nguyễn Anh Khoa** |

### Quyết định trạng thái Lệnh GO (ban hành chính thức bởi `[P1]`):
- **Lệnh GO — Layer A (`retrieval_only`, 100% zero-egress trong `--profile eval`):** **`PRE-AUTHORIZED / CONDITIONAL GO`** cho bản dựng đóng băng bất biến **`v0.3.7.5-g2-rc`** (`main @ 080678652c99db080ab568c6a82b3e87fa47fb54`).
  - **Cơ chế kích hoạt tự động:** Chỉ có hiệu lực sau khi **Purchaser PR #105 đã được merge vào `develop`** và đủ `3/3` comment xác nhận `PASS` của **`[S4]`**, **`[P3]`**, và **`[P5]`** trên `CKPA-100`; tại thời điểm đó Lệnh `GO AUTHORIZED — LAYER A` **tự động có hiệu lực ngay lập tức** để `[S4]` mở khóa chạy lại `100 Sealed` & `80 Constructed Challenges` (không cần chờ thêm comment xác nhận từ `[P1]`).
  - **Cơ chế Fail-Closed:** Nếu bất kỳ vai trò nào trong `3` đầu mối nêu blocker hoặc `NOT PASS`, Lệnh `GO` giữ nguyên trạng thái **`HOLD / BLOCKED`**.
- **Layer B (`end_to_end` qua Cloud API `SEC 04` ZDR / no-training):** Tiếp tục giữ **`HOLD`** — **KHÔNG** mở trong Lệnh GO này; chỉ xem xét cấp GO riêng sau khi có phê duyệt bằng văn bản của cả `[P5]` và `[P1]`.
- **Trạng thái Jira `CKPA-100` & `CKPA-106`:** Tiếp tục giữ **`In Progress`** cho đến khi `[S4]` hoàn tất chạy đánh giá và nộp đầy đủ báo cáo kết quả aggregate/sanitized.

---

## 5. ĐIỀU KIỆN THỰC THI BẮT BUỘC CHO `[S4]` (HIỆU LỰC NGAY KHI ĐỦ `3/3` ĐIỀU KIỆN TẠI MỤC 4)

Ngay khi đủ `3/3` xác nhận (`[S4]`, `[P3]`, `[P5]`), `[S4]` Phạm Quý Hải triển khai thực thi trên đúng bản **`v0.3.7.5-g2-rc`** (`main @ 080678652c99db080ab568c6a82b3e87fa47fb54`, 4 service lõi `--profile eval`, không Ollama) với các ràng buộc bắt buộc:
1. Ghi nhận đầy đủ checksum **`SHA-256` pre-run và post-run** của `sealed-eval-repo` (thực thi biện pháp kiểm soát phát hiện `$0` tại Mục 2) và giữ nguyên cấu hình NTFS ACL / mạng cô lập `--internal` `ckpa-strict-internal` trong suốt phiên chạy.
2. Chạy và báo cáo **tách biệt hoàn toàn** giữa Batch 1 (**`100 Sealed Acceptance Cases`** — `G2-AC04`, `G2-AC05`) và Batch 2 (**`80 Constructed Challenges`**, gồm `40 VN 02`, áp dụng gói challenge đã xác nhận re-pin cho `v0.3.7.5-g2-rc`).
3. Chỉ chạy chế độ **Layer A (`retrieval_only`, zero-egress)**; tuyệt đối **không** mở egress hoặc chạy Layer B (`--allow-non-local-endpoint`) khi chưa có phê duyệt riêng bằng văn bản của `[P5]` và `[P1]`.
4. Giữ nghiêm **Chinese Wall (`0%` lộ dữ liệu thô)**: toàn bộ raw results/logs chỉ lưu trong sealed storage (`C:\ckpa-eval-sealed`); chỉ xuất và đính kèm **aggregate / sanitized output** (khớp schema `RUBRIC-G2-SEALED-V2.2`, `0` raw prompt/context/answer/token) lên `CKPA-106`.
5. **Không chạy lại `OPS05-002`** (đã xác nhận `PASS` theo bằng chứng hiện có).

---

*Ký xác nhận điện tử: **`[P1]` Vắn Mỹ Vân** — Product Owner / Purchaser Sponsor (Công ty Cổ phần Thiết bị Công nghiệp Song Nhật) — Ngày `14/12/2026`.*
