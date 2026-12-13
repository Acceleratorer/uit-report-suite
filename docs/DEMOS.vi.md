# Demo báo cáo có thể tái lập

Ba ví dụ đều là dữ liệu tổng hợp, không phải bài nộp sinh viên. Mục đích: học cấu trúc, cách lưu bằng chứng và kiểm tra output.

| Profile | Nội dung | Evidence |
|---|---|---|
| lab-report | Sắp xếp và thống kê danh sách Python | JSON, kiểm tra bảo toàn phần tử |
| classic-technical | Pipeline kiểm tra bản ghi | JSON bản ghi hợp lệ/bị loại |
| scientific-article | Hồi quy OLS so với baseline trung bình | Train/test, dự đoán, MAE |

```powershell
python shared/scripts/uit_report.py demo lab-report demo-lab
python shared/scripts/uit_report.py demo classic-technical demo-system
python shared/scripts/uit_report.py demo scientific-article demo-paper
python shared/scripts/uit_report.py build demo-paper --strict
python shared/scripts/uit_report.py qa demo-paper/build/main.pdf demo-paper/qa --render
```

Mỗi lệnh demo chạy script Python thật, lưu source và kết quả. Từ thư mục demo-paper:
```powershell
python evidence/run_demo.py scientific-article evidence/recomputed.json
```
So sánh JSON mới với evidence/results.json. Không ghi đè kết quả cũ. CI tạo PDF và ảnh render của cả ba demo, tải từ artifact student-demo-reports trong Actions khi job thành công. Kiểm tra trực quan vẫn cần người hoặc agent thực hiện; demo nhỏ không chứng minh chất lượng trên mọi báo cáo thật.
