# Academic Benchmark Suite (v3.1)

## Chạy regression local

```powershell
python shared/scripts/benchmark.py regression --output benchmark-results.json
python -m unittest discover -s tests
```

16 tình huống routing công khai và 3 demo tái lập JSON. Không cần API key, không gọi LLM. CI xuất artifact benchmark-regression. Bộ routing là regression, không phải benchmark held-out hoặc độ chính xác LLM. Compile/visual QA vẫn kiểm tra riêng qua CI và người đánh giá.

## Đo tác động khi dùng skill (chưa chạy thực nghiệm live)

Dùng tasks.json trong shared/benchmark với dữ liệu tổng hợp. Chuẩn bị project đầu vào giống nhau, không cung cấp demo report hoàn chỉnh cho hai nhóm. Chạy baseline (không suite) và suite (gọi $uit-report) trong session sạch riêng biệt, cùng model, effort, input snapshot, runtime, tool policy, budget. Khác biệt có chủ đích là skill/workflow; lưu prompt hash riêng. Ngẫu nhiên hóa thứ tự, lặp nhiều trial, không chọn kết quả đẹp nhất. Không chạy tốn phí ngoài ngân sách đã đồng ý.

Ẩn tên arm khi reviewer chấm 6 tiêu chí 0–2 theo rubric.json. Kiểm tra từng claim, citation, layout, compile log và PDF. Ghi critical flags riêng; điểm cao không bù được bịa nguồn, bịa kết quả hoặc vi phạm quyền riêng tư. Lưu artifact_ref và review_ref (đường dẫn/ID nội bộ), số token và thời gian thực đo nếu có; nếu không có dùng null. Không đăng báo cáo cá nhân.

Tạo JSON schema 1 với pairs. Mỗi pair có task_id, trial (số nguyên dương), blinded_review=true, baseline và suite. Mỗi arm gồm conditions (model, effort, tool_policy, input_sha256, budget, runtime, prompt_sha256 — đều là chuỗi; SHA-256 hex 64 ký tự), scores (đủ sáu tiêu chí), critical_flags (mảng), artifact_ref, review_ref, tokens, elapsed_seconds. Xem examples/benchmark-pairs.example.json là khung rỗng, không phải kết quả.

```powershell
python shared/scripts/benchmark.py compare measured-pairs.json --output comparison.json
```

Tool kiểm tra điều kiện matched, điểm, cờ lỗi, duplicate và missing metrics; tính chênh lệch paired mean. Không kiểm chứng tự động reviewer thật sự blind hoặc artifact đúng; không tính statistical significance. Chưa có dữ liệu live thì không báo hiệu quả tăng bao nhiêu phần trăm. Các fixture unit test chỉ kiểm tra phép tính.
