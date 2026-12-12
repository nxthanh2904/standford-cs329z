# Tiêu chuẩn biên soạn

## Nguồn và cách đọc

### Kiểm kê trước khi viết

1. Liệt kê tài liệu thực sự có trong repo, không dựa vào tên tab IDE để suy ra toàn bộ dữ liệu.
2. Xác định bài giảng, người trình bày, số trang PDF, phạm vi transcript và phần còn thiếu.
3. Phân biệt metadata lấy từ nguồn với thông tin đã kiểm chứng độc lập. Ngày đăng video khác ngày thu hình.
4. Nếu không đọc được PDF, tìm cách trích xuất hoặc xem trang. Nêu rõ giới hạn; không viết rằng đã đọc slide chỉ vì đã đọc transcript.

### Slide

- Áp dụng quy tắc tối ưu sử dụng slide trong [CLAUDE.md](../CLAUDE.md): ưu tiên hình tại chỗ cho cơ chế quan trọng, hướng dẫn cách đọc và ghi rõ lý do gộp/bỏ hình trong review.
- Đọc theo thứ tự; ghi số **trang PDF tính từ 1** để tham chiếu nhất quán.
- Trích text để tìm kiếm và lập bản đồ, nhưng xem trực tiếp những trang có sơ đồ, bảng, biểu đồ hoặc ảnh mang nội dung quan trọng.
- Các trang nhắc lại kiến trúc hoặc mục lục có thể gộp khi biên soạn, vẫn giữ vai trò liên kết giữa các phần.
- Không suy ra số liệu, nhãn trục, xu hướng hoặc kết luận từ phần text trích xuất bị thiếu hình.

### Transcript

- File bài đầu tiên là bản sao cả trang YouTube. Tách phần lời giảng có timestamp khỏi giao diện, bình luận, phần mô tả và video gợi ý.
- Phần mô tả video có thể dùng làm metadata hoặc mục lục tham khảo, không được trộn vào lời giảng.
- Chuẩn hóa timestamp thành `MM:SS` hoặc `HH:MM:SS`; giữ được ánh xạ với dòng nguồn. Không coi phần tiếng Việt lặp lại thời gian là lời giảng.
- Giữ Q&A có giá trị khái niệm, các giới hạn và lời đính chính của giảng viên.
- Dùng slide và paper gốc để kiểm tra tên riêng hoặc lỗi nhận dạng. Chỗ không đủ bằng chứng ghi `[chưa rõ]` hoặc nêu mức độ chắc chắn, không tự điền.
- Không lấy lượt xem, bình luận hay lời tóm tắt tự động làm bằng chứng cho kiến thức kỹ thuật.

### Bản đối chiếu

Trước khi viết HTML của mỗi bài, lưu một ghi chú trong `notes/` gồm:

| Trường | Nội dung cần ghi |
| --- | --- |
| Khái niệm | Chủ đề và vai trò trong bài |
| Slide | Trang PDF liên quan |
| Transcript | Mốc hoặc khoảng thời gian liên quan |
| Ý chính | Tóm lược bằng lời riêng |
| Ví dụ / Q&A | Minh họa và giải thích thêm từ lời giảng |
| Điểm cần kiểm chứng | Lỗi nhận dạng, bất đồng nguồn, dữ kiện chưa đủ |
| Bổ sung | Nguồn ngoài và lý do cần thêm |

Với bài 1, dùng `notes/lecture-01/source-map.md` làm bản đối chiếu. Với bài mới, tạo bản riêng sau khi đọc nguồn.

## Tiêu chuẩn nội dung bài học

Mỗi bài phải có các thành phần sau, có thể tổ chức linh hoạt để mạch đọc tự nhiên:

1. **Định hướng:** bài giải quyết câu hỏi gì, kiến thức cần biết và mục tiêu có thể tự kiểm tra.
2. **Giải thích cốt lõi:** định nghĩa, cơ chế, lý do thiết kế và liên hệ giữa các khái niệm.
3. **Ví dụ:** ưu tiên một tình huống xuyên suốt, mô tả rõ đầu vào, trạng thái, hành động, quan sát và tiêu chí hoàn thành.
4. **So sánh và giới hạn:** khi nào dùng, khi nào không hiệu quả, điều kiện của kết quả nghiên cứu và đánh đổi chi phí/chất lượng.
5. **Ngộ nhận:** những cách hiểu sai và cách kiểm chứng lại.
6. **Thực hành:** câu hỏi và bài tập với sản phẩm đầu ra, cách tự đánh giá; gợi ý và đáp án tách khỏi câu hỏi.
7. **Nguồn:** liên kết raw, trang slide và timestamp phù hợp, cùng tài liệu nghiên cứu đã đọc.

Trong HTML, phân biệt bằng nhãn văn bản: **Nội dung bài giảng**, **Diễn giải**, **Nghiên cứu bổ sung**, **Bài tập tự học**. Không chỉ dựa vào màu để phân biệt. Không làm người học tưởng ví dụ mới là lời giảng nguyên gốc.

### Các điểm cần giữ chính xác ở bài mở đầu

- Workflow và agent khác nhau chủ yếu ở quyền quyết định luồng bước đi; nhiều công cụ hoặc nhiều lời gọi LLM chưa đủ để kết luận là agent.
- ReAct kết hợp reasoning với action và observation theo vòng lặp; một kết quả giảm hallucination không chứng minh agent luôn đúng.
- Self-consistency là lấy nhiều phương án rồi tổng hợp đáp án; Reflexion dùng phản hồi và nội dung phản tư để hỗ trợ lần thử tiếp theo. Không mặc nhiên gọi chúng là huấn luyện trọng số.
- Phân biệt episodic, semantic và procedural memory theo nội dung lưu. Cửa sổ context dài vẫn có vấn đề về chọn thông tin liên quan.
- Tool call cần kiểm tra tham số và lớp thực thi. JSON đúng schema không chứng minh hành động đúng mục đích hay đã được cấp quyền.
- MCP là cơ chế chuẩn hóa kết nối, không tự bảo đảm tính đúng, an toàn hoặc quyền truy cập phù hợp.
- Phân biệt system, data và evals khi phân tích lỗi. Khả năng hoàn thành nhiệm vụ, reliability và safety là các mặt cần đánh giá riêng.
- Những ví dụ sự cố trong bài giảng cần dẫn nguồn và bối cảnh; không kể lại dưới dạng sự kiện đã kiểm chứng độc lập nếu chưa đọc tài liệu gốc.
- Không dùng các biểu đồ benchmark hoặc hỗ trợ compute trên slide như thông tin hiện hành cho người đọc.

## Nguồn giáo trình duy nhất

- Sửa nội dung tại `content/lecture-NN.md`; dùng Markdown cho heading, đoạn văn và các khối HTML cho figure, table, details hoặc mô phỏng khi cần.
- Section chứa Markdown dùng `markdown="1"`. Giữ ID ổn định để các link và mục lục không bị hỏng.
- Link và ảnh trong giáo trình luôn tính tương đối từ thư mục `content/`; builder chuyển đường dẫn sang trang đầu ra.
- Chạy `python scripts/build_site.py` để cập nhật HTML. Không sửa tay `site/lectures/*.html` hoặc `site/index.html`; các file này được sinh lại.
- `notes/` lưu chứng cứ và xử lý nguồn, không phải một bản giáo trình thứ hai. `knowledge/` giữ thuật ngữ và nguồn dùng chung, đồng bộ với bài học.
