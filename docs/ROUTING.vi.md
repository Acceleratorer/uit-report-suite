# Một entry point: uit-report

Trong Codex, cài đầy đủ suite rồi dùng `$uit-report` (hoặc chọn skill uit-report trong giao diện nếu có). Cú pháp @ khác nhau giữa các ứng dụng; không giả định skill đã được cài trong ChatGPT hoặc runtime khác. Không cần gọi skill con.

Ví dụ:
- $uit-report Làm báo cáo Lab 8 CS116 theo đề bài và notebook, xuất Word.
- $uit-report Viết đồ án CS116 về Kaggle từ repo này, theo PDF mẫu, xuất LaTeX và PDF.
- $uit-report Viết báo cáo triển khai NT536 theo log và ảnh kiểm thử.
- $uit-report Rà soát PDF hiện tại, giữ nguyên bố cục.

Router phân loại theo deliverable/methodology trước, rồi mới đọc guidance theo mã môn. Mã CS116 có thể là lab, nghiên cứu, tiểu luận hoặc project. Các mã CS116, IT005, IT010, IT002, NT536 có gợi ý nội dung trong registry; không có rubric hay quy định chính thức được xác nhận. Môn chưa đăng ký vẫn dùng skill chung.

Lệnh hỗ trợ debug (không bắt buộc khi dùng agent):
```powershell
python shared/scripts/uit_report.py plan "Đồ án Kaggle CS116" --sample
python shared/scripts/uit_report.py plan "Báo cáo CS116" --kind research
```

Tool chỉ trả JSON gợi ý, không tự đọc đề bài hay PDF. Nếu có nhiều tín hiệu trái nhau, agent phải đọc tài liệu thực tế và quyết định. Không lấy template mặc định thay thế mẫu giảng viên. Không tự nộp bài, chạy GPU tốn phí hoặc tạo số liệu giả.
