# Community Template Registry (v3.2)

Registry mở cho sinh viên bổ sung profile bố cục. Đây là gợi ý cộng đồng, không phải quy định chính thức của UIT, không thay thế mẫu hoặc rubric của giảng viên.

## Sử dụng
Router hiện tại đọc candidates từ registry thông qua plan hoặc policy; không cần gọi skill khác. Không tự áp profile khi có mẫu riêng. CLI hỗ trợ kiểm tra:

```powershell
python shared/scripts/community_registry.py list --course CS116 --kind research --sample
python shared/scripts/community_registry.py validate
```

Sau khi đọc đề bài và kiểm tra mẫu, có thể tạo scaffold (không phải báo cáo đã hoàn chỉnh):

```powershell
python shared/scripts/community_registry.py new cs116-research-article paper --reviewed
python shared/scripts/uit_report.py build paper --strict
```

Thêm --metadata student.json hoặc --format docx nếu cần. Profile được ghi lại trong community-profile.json và HANDOFF.md. --reviewed là xác nhận của người sử dụng/agent, không phải chứng nhận độ tương đồng. Font không có trên máy sẽ dùng fallback của LaTeX; Word cần xác minh font thủ công. Nếu mẫu có cấu trúc khác, sửa source theo yêu cầu thay vì ép profile.

## Đóng góp
Mỗi profile là một JSON trong shared/community-profiles/, tên file trùng ID. Tham khảo ba profile đã có. Khai báo schema=1, id, title, course (mã môn hoặc null), kinds, base_profile, layout (font/lề), provenance (type, description, license=MIT, redistribution_confirmed=true), notes. Chỉ chấp nhận override font và lề; không hỗ trợ chèn raw TeX, script, URL tải tự động hoặc đường dẫn template tùy ý. Loại bài và base profile phải tương thích. Không sao chép PDF gốc, logo không được phép, MSSV, tên sinh viên, đề thi riêng tư hoặc nội dung bài nộp.

Chạy validate và unit tests; gửi PR với nguồn gốc, quyền phân phối, layout mong muốn, ảnh render tổng hợp nếu có. Maintainer kiểm tra quyền sử dụng thật và bố cục; khai báo redistribution_confirmed không tự chứng minh quyền. CI compile scaffold tổng hợp, không xác nhận nội dung học thuật. Không ghi official/approved by UIT khi chưa có chứng cứ. Registry không tải dữ liệu từ mạng.

Mọi template mới phức tạp hơn cần PR riêng cho backend và test; không nhét code thực thi vào profile JSON.
