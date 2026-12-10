# Glossary toàn khóa

Các mục hiện có từ [Lecture 1](../content/lecture-01.md). Khi thêm bài, cập nhật định nghĩa và liên hệ nguồn; không tạo bản định nghĩa mâu thuẫn cho cùng một thuật ngữ.

| Thuật ngữ | Giải thích |
| --- | --- |
| Agent Loop | Chu trình nhận thông tin, chọn hành động, thực thi và cập nhật từ kết quả. |
| Observation | Thông tin nhận từ môi trường, như nội dung file, kết quả API hoặc lỗi. |
| Action | Một bước hệ thống thực hiện, như gọi tool, hỏi người dùng hoặc kết thúc bằng câu trả lời. |
| Trajectory / Trace | Bản ghi các bước trong một lần thực hiện nhiệm vụ. |
| Harness / Scaffold | Phần tổ chức context, tools, vòng lặp và thực thi quanh mô hình. |
| Authorization | Kiểm tra một chủ thể có được thực hiện thao tác cụ thể trên dữ liệu/tài nguyên trong phạm vi đã cấp hay không; khác kiểm tra schema. |
| Idempotency | Tính chất giúp thực hiện lại cùng thao tác không tạo thêm tác dụng phụ ngoài kết quả của một lần; cần hợp đồng và cơ chế ở lớp thực thi phù hợp. |
| Budget | Giới hạn tài nguyên như số lượt, thời gian hoặc chi phí; hết budget không đồng nghĩa nhiệm vụ thành công. |
| Memory lifecycle | Các quyết định chọn, lưu, truy xuất, dùng, cập nhật và loại bỏ thông tin; checklist thực hành ở Lecture 1 là diễn giải của repo. |
| In-context Learning | Định hướng cách làm bằng mô tả hoặc ví dụ trong context mà không cập nhật weights ở lần dùng đó. |
| Hallucination | Nội dung được tạo ra nhưng không có căn cứ phù hợp; không đồng nghĩa mọi loại Reasoning Error. |
| Retrieval | Tìm và lấy thông tin liên quan từ một kho dữ liệu. |
| Grounding | Gắn nhận định với bằng chứng hoặc trạng thái thực tế có thể kiểm tra. |
| Rollout | Một quá trình cho hệ thống thực hiện chuỗi bước trong môi trường. |
| Sparse Reward | Tín hiệu reward ít xuất hiện, chẳng hạn chỉ có ở cuối nhiệm vụ dài. |
| Context Drift | Thông tin hoặc hướng xử lý dần lệch khỏi mục tiêu và ràng buộc cần giữ. |
| Benchmark / Evals | Bộ nhiệm vụ và quá trình đo những khả năng, hành vi hoặc kết quả được định nghĩa. |
