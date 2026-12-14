# VĂN BẢN CHẤP NHẬN RỦI RO CẬP NHẬT (`WRITTEN RISK ACCEPTANCE v2.3 — ADDENDUM`) & CHỐT NGOẠI LỆ PR #82
## PHẠM VI ĐÁNH GIÁ ĐỘC LẬP GATE G2 (`CKPA-100` / `CKPA-106` — `v0.3.7.4-g2-rc`)

> **Dự án:** Trợ lý Tri thức và Chính sách CRM (SongNhat CRM Knowledge and Policy Assistant — SCRM / CKPA)  
> **Chủ đầu tư / Bên mua (Purchaser):** Công ty Cổ phần Thiết bị Công nghiệp Song Nhật  
> **Mã công việc Jira:** `CKPA-100` & `CKPA-106` | **Parent Epic:** `CKPA-85` (Gate G2 — `G2-AC04`, `G2-AC05`)  
> **Người phê duyệt (Approver):** `[P1]` Vắn Mỹ Vân *(Purchaser Sponsor / Product Owner — Bên mua)*  
> **Ngày ban hành:** `14/12/2026` *(Giờ Việt Nam — `UTC+7`)*  
> **Văn bản bị thay thế:** Written Risk Acceptance v2.2 (Purchaser PR #103, ngày `13/12/2026`, phạm vi `v0.3.7.3-g2-rc @ 12b80aa7`), v2.1 (Purchaser PR #99, ngày `11/12/2026`, phạm vi `v0.3.7.1-g2-rc @ 0a095672`), v2.0 (Purchaser PR #96, phạm vi `v0.3.7-g2-rc @ ea133c73`) và v1.0 (`CKPA-100` comment `#10449`, phạm vi cũ `v0.3.6-g2-rc @ f30cdba`)  
> **Trạng thái tổng hợp (Fail-Closed & No-Mock):** **`Written Risk Acceptance UPDATED (v0.3.7.4-g2-rc @ b35e6009) | Lệnh GO Layer A: ISSUED (AUTHORIZED) | Layer B: HOLD`**

---

## 1. CẬP NHẬT MỐC BUILD ĐÓNG BĂNG MỤC TIÊU (UPDATED TARGET BUILD SCOPE)

Product Owner `[P1]` chính thức cập nhật phạm vi bản dựng mục tiêu cho đợt đánh giá độc lập Gate G2 (`CKPA-100` / `CKPA-106`) từ `v0.3.7.3-g2-rc` (`12b80aa7`) sang bản đóng băng bất biến mới nhất trên nhánh `main`:

| Thông số Target Build | Giá trị Chính thức Được Phê duyệt |
| :--- | :--- |
| **Tag đóng băng mới (Latest)** | **`v0.3.7.4-g2-rc`** *(tag bất biến trên nhánh `main`)* |
| **Full Commit SHA (`main`)** | **`b35e60097fa26b9f21eb9ab79152c319818d75ab`** |
| **GitHub Release URL** | https://github.com/Song-Nhat/CRM-Knowledge-and-Policy-Assistant/releases/tag/v0.3.7.4-g2-rc *(8/8 assets `uploaded`)* |
| **Chuỗi PR hợp nhất & CI** | Kế thừa chuỗi **PR #83–#90** (`v0.3.7.1-g2-rc` → `v0.3.7.3-g2-rc`: 1 mạng duy nhất `ckpa-strict-internal` với `internal: true`, đóng toàn bộ host port, khóa `SEC 04` telemetry & ép rỗng API keys, loại bỏ Ollama để chạy tối thiểu 4 service lõi `db`, `redis`, `backend`, `worker` qua `--profile eval`), và bổ sung **PR #91–#92** *(`fix(retrieval): [CKPA-100] upgrade Vietnamese ranking, 6D scope hierarchy & 24-col eval harness`; retrieval tests `30/30 PASS`; `DEV60` non-sealed `60/60 usable`, `Recall@5: 100%`, `MRR: 99.17%`, `Critical controls: 0`)*. |
| **Same Cleaned Corpus (`RFP Mục 8`)** | **`0` thay đổi trong `data/`** (`git diff 12b80aa7..b35e6009 -- data/` = rỗng), kế thừa nguyên vẹn đối soát **`14/14 MATCH (0 mismatches)`** của `[P3]` Trần Chí Kha tại `CKPA-100 #10583`. |
| **Phạm vi `challenge package` (`80 Challenges`)** | Tiếp tục xác nhận **áp dụng / re-pin gói `80 Constructed Challenges` hiện có** (đã static validation `80/80 PASS`: 40 core adversarial + 40 VN02, `0` PII; trước đây pin `v0.3.0-g2-rc`) để đánh giá trên target **`v0.3.7.4-g2-rc`** (`b35e60097fa26b9f21eb9ab79152c319818d75ab`) mà không sửa đổi nội dung bộ đề. |
| **Đối chiếu các Tag cũ (bất biến)** | • Bản **`12b80aa78e7ecb541ce3f95825191bcf192d99ba`** (`v0.3.7.3-g2-rc`) đã chạy Layer A (`#10595`: `challenges_80` `100%`, nhưng `sealed_100` `NOT G2 PASS` với Recall@5 `26%`, 74 miss outside top-5) và đã được khắc phục ở PR #91–#92.<br>• Bản **`51951488dd9dbbb8e78a328bdee1d9f0e713a140`** (`v0.3.7.2-g2-rc`) bị giữ `HOLD` do gói Ollama `.tar` lỗi và vượt giới hạn RAM `HAI`.<br>• Bản **`0a095672164773293b78b5be29b7b59013be5d41`** (`v0.3.7.1-g2-rc`) đã chạy Layer A (`NOT G2 PASS`: Recall@5 `26%`, `0/80` challenges usable).<br>• Các tag cũ hơn (`v0.3.7-g2-rc @ ea133c73`, `v0.3.6.1-g2-rc @ f1e5119`, `v0.3.6-g2-rc @ f30cdba`) giữ nguyên bất biến và **KHÔNG** dùng làm target chạy `sealed_100`. |

---

## 2. NỘI DUNG CHẤP NHẬN RỦI RO PHƯƠNG ÁN KIỂM SOÁT `$0` (`WRITTEN RISK ACCEPTANCE`)

Tôi là **Vắn Mỹ Vân (`[P1]` Product Owner / Purchaser Sponsor)** xác nhận bằng văn bản việc cập nhật phạm vi chấp nhận rủi ro đối với phương án kiểm soát `$0` trên `sealed-eval-repo`:

1. **Biện pháp kiểm soát thay thế được chấp nhận:**
   - Chấp nhận sử dụng biện pháp **kiểm soát phát hiện theo thời điểm (*detective control*)**: đối chiếu checksum `SHA-256` trước khi chạy (*pre-run*) và sau khi chạy (*post-run*) trên `sealed-eval-repo`, thay cho cơ chế ngăn chặn phía máy chủ (*server-side branch protection / ruleset* trên nhánh `main` đang ở trạng thái `protected=false`).
2. **Ghi nhận rõ giới hạn rủi ro:**
   - Biện pháp này chỉ phát hiện thay đổi tại thời điểm thực hiện đối chiếu hash, không ngăn chặn việc ghi đè từ phía máy chủ trước hoặc giữa các lần kiểm tra.
3. **Phạm vi và điều kiện ràng buộc bắt buộc:**
   - **Đối tượng áp dụng:** Bản dựng đóng băng **`v0.3.7.4-g2-rc`** (`main @ b35e60097fa26b9f21eb9ab79152c319818d75ab`) trong phạm vi đánh giá độc lập Gate G2 (`CKPA-100` / `CKPA-106`, Base Scope `O1 = OFF`, `0%` PII thật).
   - **Ràng buộc ACL & Bất biến cấu hình:** Giữ nguyên ma trận phân quyền tối thiểu trên `sealed-eval-repo` (`[S4]` admin, `[P2]/[P3]/[P5]` read, `[P1]/[P4]` none/restricted, `[S1]/[S2]/[S3]/[S5]` **DENY**), không thay đổi cấu hình trong suốt kỳ đánh giá, và lưu đầy đủ log đối chiếu `SHA-256` pre-run/post-run làm bằng chứng kiểm toán.

---

## 3. QUYẾT ĐỊNH CHỐT HỒ SƠ NGOẠI LỆ REVIEW PR #82 (`BLOCKER #4`)

Kế thừa nguyên vẹn quyết định đã chốt từ v2.0/v2.1/v2.2:
1. Đợt đánh giá độc lập Gate G2 áp dụng trực tiếp trên chuỗi **PR #83–#92** tại tag **`v0.3.7.4-g2-rc`** (`b35e60097fa26b9f21eb9ab79152c319818d75ab`).
2. Giữ nguyên chấp nhận ngoại lệ quy trình có ghi nhận kiểm toán đối với thiếu sót metadata review lịch sử của PR #82 (`f1e5119`). **Kết luận Blocker #4:** **`RESOLVED`**.

---

## 4. NGUYÊN TẮC TÁCH BIỆT PHÊ DUYỆT TARGET VÀ LỆNH GO (FAIL-CLOSED & NO-MOCK)

> **Nguyên tắc bắt buộc (đồng thuận với `[S4]` và `[P5]`):**  
> **Phê duyệt Target build và Written Risk Acceptance này KHÔNG tự động cho phép mở dataset `sealed_100` hay khởi chạy đánh giá.** Việc mở khóa `sealed_100` và `challenges_80` chỉ được thực hiện sau khi `[P1]` ban hành **Lệnh GO tách biệt** khi đã đủ `3/3` điều kiện tiền kiểm.

### Đối chiếu `3` điều kiện tiền kiểm Lệnh GO tại thời điểm `14/12/2026` (căn cứ Jira `CKPA-100` tại `#10598`, `#10599`, `#10600` của `[S4]`/`[S2]` và `#10601` của `[P5]`):

| STT | Điều kiện tiền kiểm Lệnh GO | Trạng thái hiện tại (`14/12/2026`) | Đầu mối xác nhận |
| :---: | :--- | :---: | :---: |
| **1** | Bộ **runtime artifact, `release-manifest.json`, `SHA256SUMS.txt` & 4/4 repo digest `@sha256`** khớp đúng commit **`b35e6009`** (`v0.3.7.4-g2-rc`) | **`PASS — FINAL HANDOVER COMPLETE (#10599, #10600)`** *(GitHub Release đủ `8/8` assets `uploaded`; `release-manifest.json` `4,892 bytes` `SHA-256: bdb3d0cc796914fbb6622ce76704a3893b649450878e4727ae3e573b3f55d66a` với `handover_complete: true`, `validation.zero_egress_probe: PASS`, `pending: []`; `SHA256SUMS.txt` `657 bytes` `SHA-256: b9fbf56911eaf86a153d7d0e919e0f91bedc8b78842379017ce2ba754c91e2dd` khớp `7/7`; Source archive `TAR.GZ` `SHA-256: 65cf6ce47f38828648635dda0edd60779dffaad50e58ac1d136f189d1f489199`; đủ 4/4 `@sha256` cho `db`, `redis`, `backend`, `worker`; không Ollama; không chứa `sealed_100`)* | `[S2]` / `[S4]` / `[P5]` |
| **2** | **Same Cleaned Corpus (`14/14 MATCH`)** & **Tiền kiểm Retrieval / Non-Sealed (`PR #91–#92`)** | **`PASS (#10583, #10598 & PR #91–#92)`** *(`git diff 12b80aa7..b35e6009 -- data/` = `0` thay đổi, kế thừa `verify-corpus-sync` `14/14 MATCH`; `[S4]` xác nhận retrieval tests `30/30 PASS` và `DEV60` non-sealed `60/60 usable`, `Recall@5: 100%`, `MRR: 99.17%`, `Critical controls: 0`)* | `[S4]` / `[P3]` |
| **3** | Bằng chứng xác minh **Isolated Evaluator Host `HAI`**, NTFS ACL và **probe chặn egress thực tế trên host `HAI`** | **`PASS — FORMAL SECURITY SIGN-OFF (#10601)`** *(`[P5]` cấp FORMAL SECURITY SIGN-OFF (`PASS`); `zero-egress-probe.log` `656 bytes` `SHA-256: 835c10faba5f8df49f8bb93781277ac0545d8a29721db791a78fada3570ea7af` xác nhận `backend/worker -> db:5432, redis:6379` PASS, External DNS / TCP 443 / HTTPS `BLOCKED`, `network_internal=true`; giữ nguyên NTFS ACL `C:\ckpa-eval-sealed` cho `HAI\quyha`)* | `[S4]` / `[P5]` |

### Quyết định trạng thái Lệnh GO (ban hành chính thức bởi `[P1]`):
- **Lệnh GO — Layer A (`retrieval_only`, 100% zero-egress trong `--profile eval`):** **`ISSUED — AUTHORIZED (3/3 điều kiện tiền kiểm PASS)`** cho bản dựng đóng băng bất biến **`v0.3.7.4-g2-rc`** (`main @ b35e60097fa26b9f21eb9ab79152c319818d75ab`).
- **Mở khóa `sealed_100` & `challenges_80` (Layer A):** Chính thức cho phép **`[S4]` Phạm Quý Hải** mở khóa và chạy lại 2 batch tách biệt (`100 Sealed` + `80 Constructed Challenges`) ở chế độ **Layer A (`retrieval_only`, zero-egress)** trên Isolated Evaluator Host `HAI` theo đúng các điều kiện bắt buộc tại Mục 5.
- **Layer B (`end_to_end` qua Cloud API `SEC 04` ZDR / no-training):** Tiếp tục giữ **`HOLD`** — **KHÔNG** mở trong Lệnh GO này; chỉ xem xét cấp GO riêng sau khi có phê duyệt bằng văn bản của cả `[P5]` và `[P1]`.
- **Trạng thái Jira `CKPA-100` & `CKPA-106`:** Tiếp tục giữ **`In Progress`** cho đến khi `[S4]` hoàn tất chạy đánh giá và nộp đầy đủ báo cáo kết quả aggregate/sanitized.

---

## 5. ĐIỀU KIỆN THỰC THI BẮT BUỘC CHO `[S4]` (HIỆU LỰC NGAY THEO LỆNH GO)

Ngay khi nhận Lệnh GO chính thức này, `[S4]` Phạm Quý Hải triển khai thực thi trên đúng bản **`v0.3.7.4-g2-rc`** (`main @ b35e60097fa26b9f21eb9ab79152c319818d75ab`, 4 service lõi `--profile eval`, không Ollama) với các ràng buộc bắt buộc:
1. Ghi nhận đầy đủ checksum **`SHA-256` pre-run và post-run** của `sealed-eval-repo` (thực thi biện pháp kiểm soát phát hiện `$0` tại Mục 2) và giữ nguyên cấu hình NTFS ACL / mạng cô lập `--internal` `ckpa-strict-internal` trong suốt phiên chạy.
2. Chạy và báo cáo **tách biệt hoàn toàn** giữa Batch 1 (**`100 Sealed Acceptance Cases`** — `G2-AC04`, `G2-AC05`) và Batch 2 (**`80 Constructed Challenges`**, gồm `40 VN 02`, áp dụng gói challenge đã xác nhận re-pin cho `v0.3.7.4-g2-rc`).
3. Chỉ chạy chế độ **Layer A (`retrieval_only`, zero-egress)**; tuyệt đối **không** mở egress hoặc chạy Layer B (`--allow-non-local-endpoint`) khi chưa có phê duyệt riêng bằng văn bản của `[P5]` và `[P1]`.
4. Giữ nghiêm **Chinese Wall (`0%` lộ dữ liệu thô)**: toàn bộ raw results/logs chỉ lưu trong sealed storage (`C:\ckpa-eval-sealed`); chỉ xuất và đính kèm **aggregate / sanitized output** (khớp schema `RUBRIC-G2-SEALED-V2.2`, `0` raw prompt/context/answer/token) lên `CKPA-106`.
5. **Không chạy lại `OPS05-002`** (đã xác nhận `PASS` theo bằng chứng hiện có).

---

*Ký xác nhận điện tử: **`[P1]` Vắn Mỹ Vân** — Product Owner / Purchaser Sponsor (Công ty Cổ phần Thiết bị Công nghiệp Song Nhật) — Ngày `14/12/2026`.*
