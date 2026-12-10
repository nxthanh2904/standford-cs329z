# Lab Lecture 1 — Harness offline

Bài tập tùy chọn, chuyển thể từ `mini_agent.py` trong gói **Lecture 01 — Engineering Extension** do người dùng cung cấp. Gói gốc gồm README, content.md, lecture-01-engineering.html và mini_agent.py; không có tên tác giả cá nhân hoặc giấy phép trong các file đã cung cấp. Ghi nhận xuất xứ này không xác nhận quyền phát hành lại. Lab trong repo đã được sửa và dùng tình huống học tài liệu thay cho PostgreSQL.

Chỉ cần Python 3.9+, không có dependency ngoài thư viện chuẩn. Từ root repo:

```powershell
python labs/lecture-01/mini_agent.py
python labs/lecture-01/mini_agent.py --test
```

Nếu tải riêng file, dùng `python mini_agent.py` và `python mini_agent.py --test` trong thư mục chứa file.

Goal: so sánh ReAct và CoT từ ghi chú giả lập. `search` trả vị trí gợi ý, `read` trả ghi chú. Mọi dữ liệu đều nằm trong code, không đọc tài liệu thật và không dùng mạng. Fixture là diễn giải dạy học, không phải trích dẫn Stanford.

Luồng mặc định: `search → read → final`, `status=model_finished`, `model_calls=3`. Trace có hai tool calls thành công. Các nhánh model stub cố định giúp học giao diện và vòng lặp Harness, chưa mô phỏng khả năng suy luận của một LLM.

`max_steps` đếm lượt gọi model, bao gồm lượt final. Dạng decision hợp lệ là đúng một trong hai:

```python
{"tool": "read", "args": {}}
{"final": "Câu trả lời không rỗng"}
```

Tool chỉ nhận arguments rỗng. Tool ngoài allowlist hoặc arguments khác rỗng trả `denied`; decision sai dạng trả `invalid_decision`. Lỗi model trả `model_error`; lỗi tool trả `tool_error` và giữ bản ghi lần gọi lỗi. Hết budget trả `budget_exhausted`. Chỉ lưu loại exception, không lưu thông báo lỗi có thể chứa dữ liệu nhạy cảm. `model_finished` không tự chấm `task_success`.

Thực hiện các biến thể và rubric trong [Lecture 1](../../content/lecture-01.md#lab-offline). Nộp trace mặc định, hai trace thay đổi và nhận xét Task success/Groundedness/Safety. Ví dụ sửa lời gọi cuối file thành `run_agent(max_steps=2)` sẽ hết budget sau hai tool calls, trước khi có lượt final.

Lab dùng allowlist đơn giản, chưa có phân quyền theo danh tính, timeout, retry, memory qua phiên hoặc evaluator độc lập. Deep copy bảo vệ trace khỏi việc sửa qua history truyền cho adapter; code Python truyền vào vẫn được tin cậy và không bị sandbox. Test không chứng minh chống prompt injection hay độ đúng của một LLM thật.
