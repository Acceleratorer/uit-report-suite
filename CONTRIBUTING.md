# Contributing / Đóng góp

Sinh viên UIT và cộng đồng có thể đề xuất profile, cải thiện skill, sửa lỗi và bổ sung demo. Đây không phải quy định chính thức của trường.

1. Fork, tạo branch và mô tả bài toán, môn hoặc loại báo cáo được hỗ trợ.
2. Nếu thêm template, cung cấp thông số layout, provenance và dữ liệu minh họa tự tạo. Không gửi PDF bài nộp của người khác, MSSV, email, điểm số, thông tin nội bộ hoặc logo chưa được phép phân phối.
3. Giữ tách biệt workflow nội dung và template. Không thêm quy định chung từ một mẫu đơn lẻ.
4. Chạy `python -m pip install -r requirements-student.txt` và `python -m unittest discover -s tests`.
5. Với thay đổi LaTeX, chạy `python tests/smoke_build.py smoke-output` và `python tests/demo_build.py demo-output`, kiểm tra từng trang PDF. Nêu rõ các kiểm tra chưa chạy.
6. Mở PR nhỏ, kèm lý do, lệnh tái hiện và kết quả test. Không commit build artifacts hoặc dữ liệu sinh viên.

Contributions to the suite are under MIT. Do not submit materials for which you lack redistribution rights. Student report content and third-party works are not automatically relicensed.

## Báo lỗi
Gửi phiên bản/commit, OS, Python, TeX engine, lệnh tái hiện và log đã xóa dữ liệu riêng tư. Không đăng credentials, bài nộp cá nhân hoặc file mẫu chưa được phép chia sẻ.
