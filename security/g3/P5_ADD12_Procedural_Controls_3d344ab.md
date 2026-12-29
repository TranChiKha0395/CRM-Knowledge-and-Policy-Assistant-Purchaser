\# BIÊN BẢN KIỂM SOÁT QUY TRÌNH BẢO MẬT BÙ TRỪ (G3 / ADD12)



\- \*\*Ticket:\*\* `CKPA-216` (`\[G3]\[ADD12] Ký kiểm soát quy trình G4-05/F-08/O1 trên VM`)

\- \*\*Parent:\*\* `CKPA-204` (`\[G3]\[ADD-G3] Phụ lục nối tiếp G3 \& Khắc phục 19 Audit`)

\- \*\*Linked Issue (Unblocks):\*\* `CKPA-205` (`\[G3]\[ADD01] Gói CSV G...`)

\- \*\*Mục tiêu:\*\* Giải quyết `HIGH-04` (kiểm soát quy trình bảo mật bù trừ trong thời gian giữ Live VM đóng băng) \& cấp phê duyệt bảo mật đồng bộ `ADD01`

\- \*\*Phạm vi \& Baseline:\*\* `origin/main @ 3d344ab` | Giai đoạn: `W10–W12`

\- \*\*Phụ trách ký (Assignee):\*\* `\[P5]` Nguyễn Anh Khoa

\- \*\*Độc lập rà soát (Reviewer - SoD):\*\* `\[P3]` Trần Chí Kha

\- \*\*Repository / Branch:\*\* `PURCH@develop` <- `sec/CKPA-ADD12-procedural-security-controls`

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

\- \*\*Nguyên tắc:\*\* Chỉ duy nhất vai trò \*\*`administrator`\*\* hoặc \*\*`\[P5]`\*\* (Nguyễn Anh Khoa) được phép gọi endpoint: `GET /api/v1/audit/export-open/bundle`.

\- Mọi lượt truy cập phải có vết xác thực đầy đủ và không được chia sẻ token/kết quả thô cho vai trò không đủ thẩm quyền.



\### c. Cơ chế phê duyệt 2 lớp cho `KNW 03` (`F-08`)

\- Áp dụng bắt buộc quy trình \*\*duyệt 2 lớp (Dual-Control)\*\* cho toàn bộ thao tác liên quan đến \*\*`KNW 03` (`F-08`)\*\*:

&#x20; - \*\*Lớp 1 (Review):\*\* `\[P2]`

&#x20; - \*\*Lớp 2 (Approve):\*\* `\[P1]`

\- Không có bất kỳ thay đổi nào được thực thi đơn lẻ bởi một vai trò.



\### d. Kiểm tra định kỳ IAM, `O1`, PII và ZDR/No-Training

\- Duy trì kiểm tra định kỳ các hạng mục sau:

&#x20; - Cơ chế \*\*`iam.token\_exchange`\*\* hoạt động đúng phân quyền.

&#x20; - Trạng thái \*\*`O1 = OFF`\*\* (tuân thủ `Mandatory 'M'`).

&#x20; - Xác nhận \*\*`0% PII`\*\* trong dữ liệu truy vấn, log và gói bàn giao.

&#x20; - Duy trì cấu hình \*\*`ZDR / No-Training`\*\* (không sử dụng dữ liệu nội bộ để huấn luyện mô hình).



\### e. Đồng phê duyệt bảo mật cho `ADD01`

\- Phê duyệt thao tác đồng bộ dữ liệu cho \*\*`ADD01`\*\* với điều kiện bắt buộc:

&#x20; - \*\*`0 DELETE`\*\* (tuyệt đối không xóa bản ghi hiện hữu).

&#x20; - Chỉ đồng bộ \*\*metadata\*\* của đúng \*\*3 dòng `document\_versions`\*\* có trạng thái \*\*`scheduled`\*\* tại mốc \*\*`2027-03-01`\*\*.



\---



\## 3. Xác nhận nghiệm thu \& Ký duyệt (SoD)



\- \[x] Rà soát rủi ro trên baseline `3d344ab` đã được xác minh (`Given`).

\- \[ ] `\[P5]` ký xác nhận và `\[P3]` hoàn tất duyệt độc lập (SoD) trên PR `sec/CKPA-ADD12-procedural-security-controls` -> `PURCH@develop` (`When`).

\- \[ ] Biên bản lưu tại `PURCH: security/g3/P5\_ADD12\_Procedural\_Controls\_3d344ab.md` và pipeline `ci\_purchaser\_guard.py` đạt \*\*`PASS`\*\*, chính thức mở khóa `ADD01` (`CKPA-205`) (`Then`).



| Vai trò | Họ và tên | Trạng thái | Ngày ký (UTC+7) |

| :--- | :--- | :--- | :--- |

| \*\*Phụ trách (`\[P5]`)\*\* | Nguyễn Anh Khoa | Đã ký xác nhận | `29/12/2026` |

| \*\*Reviewer / SoD (`\[P3]`)\*\* | Trần Chí Kha | Chờ duyệt PR | `\_\_\_/\_\_\_/2026` |

