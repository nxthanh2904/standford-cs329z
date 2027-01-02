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

## Cách viết bài tự học theo mẫu bài 1

Người mới cần hiểu được ý chính ngay khi mở trang. Khi đọc xong, họ có thể giải thích cơ chế bằng lời của mình và biết dựa vào đâu để kiểm tra một kết quả. Có thể đối chiếu với [bài 1](../content/lecture-01.md) và [ghi chú biên tập](../notes/lecture-01/review.md).

### 1. Chọn mạch giải thích trước khi sửa câu

Đọc slide cùng transcript rồi viết thử một câu trả lời cho câu hỏi “Học xong, người đọc giải thích được điều gì?”. Dùng câu này để chọn nội dung chính và sắp xếp lại các mục. Đưa kiến thức cần để hiểu phần sau lên trước. Gộp các đoạn lặp ý, giữ lại lời đính chính, điều kiện áp dụng và các ngoại lệ quan trọng.

Ở bài 1, người đọc tìm hiểu cách Agent chọn bước tiếp theo, sau đó mới tìm hiểu các thành phần giúp nó làm việc. Lịch sử phát triển được chuyển xuống phần đọc thêm. Với bài khác, hãy tìm thứ tự phù hợp với chính chủ đề đó.

### 2. Mở bài bằng lý thuyết ngắn, dễ hiểu

- **Tiêu đề** gọi tên vấn đề chính. Có thể dùng câu hỏi mà phần thân sẽ trả lời.
- **Đoạn dẫn** dùng một hoặc hai câu để định nghĩa khái niệm và nói rõ cách nó hoạt động.
- **Nội dung chính** dùng một hoặc hai đoạn ngắn để nối các khái niệm quan trọng, chỉ ra điểm cần phân biệt hoặc tiêu chí đánh giá. Viết thẳng vào kiến thức. Bỏ những câu chỉ thông báo “bài này sẽ giới thiệu…”.
- Để ví dụ, câu hỏi gợi mở, số liệu nghiên cứu và bài tập ở phần thân. Đưa thông tin về buổi học, video và mốc đối chiếu nguồn xuống cuối bài. Nếu cần kiến thức nền, có thể đặt hướng dẫn ngắn trong mục mở rộng ngay sau tóm tắt.

**Đối chiếu mở bài 1**

| Vị trí | Bản trước | Bản đã sửa |
| --- | --- | --- |
| Tiêu đề | Hiểu cách một AI Agent hoạt động | AI Agent hoạt động như thế nào? |
| Câu đầu | Bạn nhờ AI tìm một đoạn trong bài giảng. | AI Agent là hệ thống có thể quan sát môi trường và hành động để đạt mục tiêu. |
| Phần định hướng | Tìm lại một đoạn bạn nhớ mang máng | Nội dung chính |

Tình huống tìm tài liệu được viết lại thành hai ghi chú A và B trong phần thân. Đến đây, người đọc đã biết Agent là gì và có thể tập trung vào việc tìm bằng chứng.

### 3. Viết để người đọc tự hiểu khi chỉ có trang bài học

Dùng giọng giải thích bình tĩnh, trực tiếp. Gọi người đọc là “bạn” khi mời họ thử, dự đoán hoặc kiểm tra. Trong câu giải thích, gọi đúng tên chủ thể thực hiện từng việc. Ví dụ, mô hình đề nghị mở tệp, ứng dụng kiểm tra quyền, công cụ trả về nội dung hoặc thông báo lỗi.

| Cách viết cần sửa | Cách viết gợi ý | Vì sao sửa |
| --- | --- | --- |
| Ở slide tiếp theo, giảng viên giải thích vòng lặp. | Sau mỗi hành động, Agent xem kết quả để quyết định làm tiếp hay dừng lại. | Người đọc hiểu ngay cơ chế. |
| Agent thực hiện việc điều chỉnh truy vấn dựa trên observation. | Khi thấy nhiều kết quả trùng tên, Agent thêm từ khóa để tìm đúng mục. | Nêu rõ điều Agent thấy và việc nó làm. |
| Agent đã gọi công cụ nên đã đọc tài liệu. | Agent đã yêu cầu mở tài liệu. Hãy xem công cụ trả về nội dung hay thông báo lỗi. | Phân biệt yêu cầu với kết quả thực tế. |
| Như đã thấy ở trên, phương pháp này tốt hơn. | Trong lần thử này, ReAct tìm đúng mục sau khi đổi từ khóa. | Nêu rõ phương pháp, kết quả và phạm vi kết luận. |

Các câu trong bảng là ví dụ biên tập. Khi sửa bài khác, hãy áp dụng cả cho chú thích hình, tiêu đề bảng, câu hỏi, gợi ý, đáp án và thông báo trong mô phỏng.

- Mỗi đoạn giải quyết một ý. Đặt kết luận gần lý do. Tách câu khi đổi chủ thể hoặc chuyển từ nguyên nhân sang kết quả mà người đọc khó theo dõi.
- Giữ tên tiếng Anh để người học tra cứu. Lần đầu, giải thích bằng tiếng Việt ngay tại chỗ, chẳng hạn “bộ nhớ (Memory) giữ lại thông tin cần cho các bước sau”. Chỉ dùng chữ viết tắt khi còn dùng lại.
- Thay cụm danh từ dài bằng động từ cụ thể. Viết “kiểm tra quyền mở tệp” thay cho “thực hiện việc xác minh quyền truy cập tài nguyên”.
- Giữ những từ quyết định độ chính xác như “có thể”, “trong lần thử này”, “khi được cấp quyền”. Nếu bỏ đi làm thay đổi kết luận, hãy giữ nguyên điều kiện và rút gọn phần khác.

### 4. Giữ hứng thú bằng một việc người đọc có thể tự thử

Chọn một tình huống có đủ dữ liệu ngay trên trang. Mỗi lần trở lại ví dụ, thêm một câu hỏi mới. Ở bài 1, hai ghi chú A và B được dùng để kiểm tra ba điều.

1. **Tìm kiếm.** Che nội dung, chỉ để mã A và B. Người đọc tự thấy mình còn thiếu gì để dẫn chứng.
2. **Ra quyết định.** Khi A chưa đủ thông tin, ai chọn mở B? Cùng một tình huống giúp phân biệt quy trình định sẵn với Agent.
3. **Kiểm chứng.** Thêm ghi chú C mâu thuẫn với B. Người đọc phải chỉ ra điểm mâu thuẫn và dữ liệu cần xem trước khi kết luận.

Nếu cần ví dụ mới để giải thích một giới hạn khác, hãy giới thiệu rõ mục đích của nó. Giữ ví dụ gốc khi nó cho thấy một lỗi hoặc kết quả quan trọng.

Với sơ đồ, chỉ cho người đọc điểm bắt đầu và mũi tên cần theo dõi. Với biểu đồ, giải thích trục, đơn vị, điều kiện đo và kết luận có thể rút ra. Đặt nguồn và ghi công cạnh hình. Giữ liên kết nghiên cứu gần nhận định cần kiểm chứng.

### 5. Rút gọn mà vẫn đủ kiến thức

Đọc từng đoạn và tự hỏi “Nếu bỏ đoạn này, người mới sẽ thiếu gì để hiểu hoặc làm bài tập?”. Giữ định nghĩa, cách hoạt động, bằng chứng và giới hạn cần thiết trong phần chính. Đưa lịch sử, chi tiết triển khai, công thức nâng cao và mã tùy chọn vào phần đọc thêm khi người đọc có thể bỏ qua chúng mà vẫn theo được bài.

Kết thúc bằng một nhiệm vụ nhỏ. Nêu dữ liệu đầu vào, việc cần làm và dấu hiệu cho thấy câu trả lời đạt yêu cầu. Để gợi ý và đáp án trong mục có thể mở sau khi thử. Nếu phần lý thuyết dành cho người mới, hãy cho họ một cách tự kiểm tra trên giấy hoặc ngay trên trang.

### 6. Mẫu để bắt đầu một bài mới

Thay các phần trong ngoặc vuông bằng nội dung của bài. Dùng các câu hỏi dưới đây để soạn nháp rồi bỏ lời nhắc khi viết bản chính.

~~~markdown
# [Tên chủ đề hoặc câu hỏi trung tâm]

[Khái niệm] là … [Giải thích cơ chế chính bằng một câu.]

## Nội dung chính

[Thành phần nào tham gia? Chúng liên hệ với nhau như thế nào?]
[Điểm dễ nhầm, giới hạn hoặc cách đánh giá quan trọng nhất là gì?]

## [Câu hỏi đầu tiên người mới cần hiểu]

[Trả lời trực tiếp. Giải nghĩa thuật ngữ ngay khi dùng.]
[Đưa tình huống và dữ liệu để người đọc tự thử.]

## [Điều gì thay đổi khi một điều kiện thay đổi?]

[Giải thích nguyên nhân, kết quả và cách kiểm tra bằng chứng.]

## Tự kiểm tra

[Nhiệm vụ cụ thể và tiêu chí tự chấm. Đặt gợi ý trong phần mở rộng.]

## Tài liệu tham khảo

[Nguồn gốc và vị trí đối chiếu từng chủ đề.]
~~~

Khi sửa bài đã có, giữ các ID, liên kết và cấu trúc tương tác theo quy định bên dưới. Linh hoạt thêm phần đọc thêm và thuật ngữ tùy nội dung.

### 7. Tự rà soát trước khi bàn giao

- [ ] Chỉ đọc tiêu đề, đoạn dẫn và phần tóm tắt, tôi có thể nói lại ý chính bằng hai câu. Phần này thuần lý thuyết và không có ví dụ.
- [ ] Đóng video và PDF, tôi vẫn hiểu từng bước, đọc được hình và làm được bài tập từ dữ liệu trên trang.
- [ ] Tôi biết ai làm gì, dựa vào thông tin nào và khi nào kết luận có thể sai.
- [ ] Mỗi thuật ngữ cần thiết đều được giải thích ở lần đầu xuất hiện. Các câu hỏi và đáp án dùng cùng cách gọi.
- [ ] Tôi đã bỏ lời kể về buổi giảng, lời dẫn thừa và đoạn lặp. Người đọc vẫn tra được nguồn, số liệu và điều kiện áp dụng.
- [ ] Tôi đã đọc lại cả chú thích, bảng, phần mở rộng và phản hồi của bài tập. Tôi đã ghi kết quả cùng phần chưa kiểm chứng theo [tiêu chí nghiệm thu](quality-review.md).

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
