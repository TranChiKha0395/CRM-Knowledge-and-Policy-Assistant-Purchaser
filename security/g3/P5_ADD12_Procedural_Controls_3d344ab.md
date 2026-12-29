\# BIÊN BẢN KIỂM SOÁT QUY TRÌNH BẢO MẬT BÙ TRỪ (G3 / ADD12)



\- \*\*Ticket:\*\* `CKPA-216` (`\[G3]\[ADD12] Ký kiểm soát quy trình G4-05/F-08/O1 trên VM`)

\- \*\*Parent:\*\* `CKPA-204` (`\[G3]\[ADD-G3] Phụ lục nối tiếp G3 \& Khắc phục 19 Audit`)

\- \*\*Linked Issue (Unblocks):\*\* `CKPA-205` (`\[G3]\[ADD01] Gói CSV G...`)

\- \*\*Mục tiêu:\*\* Giải quyết `HIGH-04` (kiểm soát quy trình bảo mật bù trừ trong thời gian giữ Live VM đóng băng) \& cấp phê duyệt bảo mật đồng bộ `ADD01`

\- \*\*Phạm vi \& Baseline:\*\* `origin/main @ 3d344ab` | Giai đoạn: `W10–W12`

\- \*\*Phụ trách ký (Assignee):\*\* `\[P5]` Nguyễn Anh Khoa

\- \*\*Độc lập rà soát (Reviewer - SoD):\*\* `\[P3]` Trần Chí Kha

\- \*\*Repository / Branch:\*\* `PURCH@develop` ← `sec/CKPA-ADD12-procedural-security-controls`

\- \*\*Ngày hiệu lực:\*\* `29/12/2026` (Hạn chót: `17:00 UTC+7`)

\- \*\*Tham chiếu RFP / Gate:\*\* `G3-AC03`, `Mandatory 'M'` (`O1 = OFF`, `0% PII`), `SEC 01/02/04/07`, `Annex C`, `G4-05`, `F-08`



\---



\## 1. Bối cảnh \& Rủi ro cần kiểm soát (`HIGH-04`)



Trong suốt giai đoạn `W10–W12`, Live VM được giữ ở trạng thái đóng băng trên bản commit `origin/main @ 3d344ab` nhằm bảo toàn tính toàn vẹn của môi trường Pilot G3. Do đó, các biện pháp kiểm soát quy trình bảo mật bù trừ dưới đây được ban hành bắt buộc để ngăn ngừa rò rỉ dữ liệu, truy cập trái phép và đảm bảo an toàn trước khi mở khóa đồng bộ metadata `ADD01`.



\---



\## 2. Nội dung kiểm soát quy trình bắt buộc



\### a. Kiểm soát truy cập `docker logs` (Phòng ngừa `G4-05`)

\- \*\*Nguyên tắc:\*\* Chỉ duy nhất vai trò \*\*`\[S5]`\*\* được phép đọc trực tiếp `docker logs` trên Live VM (`3d344ab`).

\- \*\*Quy định cấm:\*\* Nghiêm cấm mọi cá nhân/vai trò khác xuất, sao chép hoặc đính kèm \*\*raw log container\*\* lên Git, Jira, email hoặc các kênh trao đổi nội bộ/bên ngoài.



\### b. Kiểm soát API xuất gói kiểm toán (`export-open/bundle`)

\- \*\*Nguyên tắc:\*\* Chỉ duy nhất vai trò \*\*`administrator`\*\* hoặc \*\*`\[P5]`\*\* (Nguyễn Anh Khoa) được phép gọi endpoint:

&#x20; ```http

&#x20; GET /api/v1/audit/export-open/bundle

