# Hướng dẫn sử dụng UIT Report Suite từ A–Z

Dành cho sinh viên UIT mới dùng Codex. Đây là dự án cộng đồng, không phải quy định chính thức của trường. Hãy kiểm tra quy định sử dụng AI của môn và tự xác nhận nội dung trước khi nộp.

## 1. Chuẩn bị một lần

- Cài Git: https://git-scm.com/downloads
- Cài Python 3.10+ (khuyến nghị 3.11+): https://www.python.org/downloads/ — trên Windows chọn Add Python to PATH.
- Cài và đăng nhập Codex theo hướng dẫn https://developers.openai.com/codex/ (quyền truy cập và giới hạn tùy tài khoản).
- Nếu muốn LaTeX + PDF, cài TeX Live hoặc MiKTeX có XeLaTeX và latexmk. Nếu chỉ cần Word thì không cần LaTeX. Word có thể xuất PDF thủ công.

Mở PowerShell, kiểm tra:

    git --version
    python --version

## 2. Cài skill một lần cho mọi project (Windows)

Mở PowerShell tại thư mục muốn lưu source của suite, ví dụ Documents:

    cd "$HOME\Documents"
    git clone https://github.com/Acceleratorer/uit-report-suite.git
    cd uit-report-suite
    python -m pip install -r requirements-student.txt
    python shared/scripts/uit_report.py doctor
    python shared/scripts/uit_report.py install "$HOME" --dry-run
    python shared/scripts/uit_report.py install "$HOME"

Lệnh install đặt skill tại ~/.agents/skills và tài nguyên chung tại ~/.agents/shared, để Codex phát hiện trong các project khác. Nếu chỉ muốn cài cho một project, thay "$HOME" bằng đường dẫn thư mục project đó. Không cài cả hai scope nếu không cần.

Tùy chọn cho báo cáo lớn, khi bản suite có command install-agents:

    python shared/scripts/uit_report.py install-agents "$HOME" --dry-run
    python shared/scripts/uit_report.py install-agents "$HOME"

Lệnh này cài role TOML vào ~/.codex/agents, không sửa config.toml, không đổi model hay quyền. Có thể bỏ qua; suite vẫn hoạt động tuần tự. Nếu muốn cài cho riêng project, thay "$HOME" bằng đường dẫn project.

Đóng và mở session Codex mới sau khi cài. Nếu dùng Linux/macOS, lệnh Python có thể là python3 và đường dẫn tương ứng là ~/Documents.

## 3. Chuẩn bị bài cần viết

Tạo hoặc mở thư mục project chứa những tài liệu bạn được phép sử dụng:

    MyProject/
    ├── assignment.pdf       # Đề bài hoặc rubric
    ├── sample-report.pdf    # Mẫu của giảng viên nếu có
    ├── src/                 # Mã nguồn thật của bạn
    ├── evidence/            # Log, ảnh, kết quả thật
    └── student.json         # Tùy chọn, thông tin nhóm

Không bắt buộc phải có tất cả. Với file cá nhân, tránh đưa lên repo public; xử lý theo chính sách dữ liệu của môn và ứng dụng AI bạn dùng. Không chia sẻ password, token hay bài nộp của người khác.

## 4. Mở Codex tại đúng project và gọi đúng một skill

Trong Codex, nhập $uit-report hoặc chọn skill uit-report trong UI nếu có. Cú pháp @ có thể khác giữa các ứng dụng. Clone repo không tự cài skill vào ChatGPT web.

Prompt mẫu cho mọi môn:

    $uit-report
    Viết báo cáo cho project hiện tại theo đề bài và PDF mẫu.
    Đọc source code, log, kết quả và tài liệu tham khảo thật.
    Tự chọn loại báo cáo, tạo LaTeX + PDF trong report/.
    Kiểm tra compile và từng trang PDF. Không bịa số liệu.
    Ghi phần thiếu hoặc chưa xác minh vào HANDOFF.md.

Nếu chỉ muốn Word, đổi "LaTeX + PDF" thành "Word (.docx), xuất PDF nếu công cụ hỗ trợ".
Nếu chỉ muốn khung, yêu cầu "chỉ tạo scaffold, chưa viết nội dung".
Nếu muốn subagent, thêm "Cho phép sử dụng subagents nếu khả dụng, ưu tiên kiểm tra độc lập". Điều này có thể dùng nhiều token hơn; lab nhỏ không cần.

## 5. Kiểm tra kết quả

Thư mục report/ là đích yêu cầu, tên cụ thể tùy workflow. LaTeX thường có main.tex, metadata.tex, sections/, evidence/, build/main.pdf, qa/ và HANDOFF.md. Word thường có report.docx; nếu không có công cụ xuất PDF, tự mở Word, cập nhật mục lục/field và xuất PDF.

Đọc HANDOFF.md, điền thông tin nhóm, kiểm tra từng kết quả và nguồn trích dẫn, mở từng trang PDF. Nếu còn TODO hoặc kiểm tra chưa chạy, chưa coi là sẵn sàng nộp. Bạn phải hiểu và chịu trách nhiệm về bài báo cáo.

## 6. Cập nhật suite sau này

Quay lại thư mục clone:

    git pull
    python shared/scripts/uit_report.py install "$HOME" --upgrade --dry-run
    python shared/scripts/uit_report.py install "$HOME" --upgrade

Nếu đã cài native agents, làm tương tự với install-agents. Chỉ các file chưa chỉnh sửa được nâng cấp tự động; file cũ chưa có manifest hoặc bị chỉnh sửa sẽ báo xung đột. Sao lưu và xử lý từng file, không xóa cả .agents hoặc .codex.

## 7. Lỗi thường gặp

| Lỗi | Cách xử lý |
|---|---|
| Không thấy uit-report | Kiểm tra ~/.agents/skills/uit-report/SKILL.md (hoặc .agents trong project), shared ở cùng cấp skills, mở lại Codex |
| python không nhận | Cài Python/PATH, mở terminal mới |
| xelatex/latexmk không nhận | Cài TeX distribution và kiểm tra PATH; hoặc yêu cầu Word |
| Thiếu font | Dùng font fallback hoặc cài font hợp lệ; không tải font lậu |
| Installer báo xung đột | Sao lưu, xem diff, giải quyết đúng file suite |
| Không có subagent | Chạy serial; không phải lỗi bắt buộc |
| Có PDF nhưng sai layout | Yêu cầu agent đọc mẫu và render/đối chiếu từng trang, không tắt strict QA |
| Không đủ bằng chứng | Bổ sung log thật hoặc để TODO; không tạo kết quả giả |

Script local không yêu cầu API key; việc dùng Codex phụ thuộc tài khoản và runtime. Các template chỉ là mặc định tham khảo; mẫu giảng viên luôn ưu tiên.

Tài liệu nâng cao: QUICKSTART.vi.md, ROUTING.vi.md, DEMOS.vi.md.
