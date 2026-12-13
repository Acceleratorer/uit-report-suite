# Viết báo cáo UIT với AI coding agent

Đây là bộ công cụ cộng đồng, không phải quy chuẩn chính thức của UIT. Đề bài, rubric và mẫu giảng viên luôn được ưu tiên. Kiểm tra quy định sử dụng AI của môn học; sinh viên chịu trách nhiệm về nội dung và xác nhận kết quả.

## 1. Chuẩn bị

Cài Python 3.10+, Git; để xuất LaTeX PDF cài TeX Live hoặc MiKTeX có XeLaTeX và latexmk. Không cần API key để dùng script local. Môi trường coding agent có yêu cầu riêng.

```powershell
git clone https://github.com/Acceleratorer/uit-report-suite.git
cd uit-report-suite
python -m pip install -r requirements-student.txt
python shared/scripts/uit_report.py doctor
python shared/scripts/uit_report.py install "D:\Code\MyProject" --dry-run
python shared/scripts/uit_report.py install "D:\Code\MyProject"
```

Nếu installer phát hiện xung đột, sao lưu các file cũ và chỉ thay các file thuộc suite. Không xóa toàn bộ .agents nếu có skill khác.

## 2. Chọn đúng loại bài

| Bài cần làm | Skill | Profile gợi ý |
|---|---|---|
| Lab mạng, Python, OOP | uit-lab-report | lab-report |
| Đồ án cài đặt hoặc xây dựng hệ thống | uit-do-an | classic-technical |
| Tiểu luận tổng hợp tài liệu | uit-tieu-luan | classic-technical |
| Đồ án ML/Kaggle hoặc bài nghiên cứu | uit-nckh | scientific-article |
| Rà soát báo cáo đã có | uit-report-qa | giữ nguyên |

Mở Codex tại project đã cài suite và gọi `$uit-report`. Đưa đề bài, rubric, mẫu, code, log và các thông tin được phép sử dụng. Prompt mẫu: "Viết báo cáo theo mẫu giảng viên, audit code và kết quả thật, xuất source và PDF; không bịa bằng chứng, ghi rõ những mục chưa xác minh."

## 3. Dựng source

Copy examples/student.example.json thành student.json và điền thông tin thật. Không có thì để trống; tool tạo TODO. Không commit dữ liệu cá nhân nếu repo công khai.

```powershell
python shared/scripts/uit_report.py new scientific-article paper --metadata student.json
python shared/scripts/uit_report.py build paper --strict
python shared/scripts/uit_report.py qa paper/build/main.pdf paper/qa --render
```

Sửa sections/body.tex, metadata.tex và tài liệu tham khảo. Bật BibTeX trong sections/references.tex khi có citation thật. Bản scaffold chưa phải báo cáo hoàn chỉnh.

Nếu cần Word:
```powershell
python shared/scripts/uit_report.py new lab-report lab-word --format docx --metadata student.json
```
Mở report.docx, chỉnh nội dung, cập nhật field/mục lục và xuất PDF trong Word. Word scaffold chưa có toàn bộ front matter, caption/cross-reference và pagination của LaTeX. Không giả định Word và LaTeX có layout giống nhau.

## 4. Khi thầy có PDF mẫu

```powershell
python shared/scripts/uit_report.py inspect sample.pdf observations.json
```

Đọc observations.json và xem trực tiếp các trang. Thống kê font/cỡ chữ, khổ giấy và ink insets không tương đương lề chính xác. Không xuất nội dung chữ mẫu. Nếu cần điều chỉnh lề/font, copy examples/layout.example.json thành layout.json, sửa giá trị và đặt reviewed=true sau khi kiểm tra.
```powershell
python shared/scripts/uit_report.py new scientific-article paper-custom --layout layout.json
```
Những thay đổi cấu trúc, cỡ chữ, bìa, numbering và bố cục riêng phải sửa source theo mẫu. Không dùng PDF scan thiếu text để suy ra layout tự động.

## 5. Trước khi nộp

Kiểm tra thông tin nhóm, mọi số liệu và ảnh chụp, nguồn trích dẫn, lỗi compile, mục lục, header/footer và từng trang PDF. Đọc HANDOFF.md và xử lý TODO; kiểm tra chính sách AI của môn. Không để credentials, MSSV của người khác hoặc dữ liệu bị hạn chế trong báo cáo public. Tool chỉ hỗ trợ scaffold và QA kỹ thuật, không bảo đảm điểm hoặc tính đúng đắn nghiên cứu.
