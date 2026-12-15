<!-- Source of truth: edit this file, then run scripts/build_site.py. -->
<header id="dau-trang">
<div class="eyebrow">Stanford CS329Z · Lesson 4</div>
<h1>Cho Agent khả năng hành động<span>Tool Use · Diyi Yang</span></h1>
<p class="lead">Tool giúp mô hình tìm thông tin mới, tính toán chính xác và thay đổi trạng thái bên ngoài. Nhưng biết viết một lời gọi chưa đủ: Agent còn phải chọn đúng công cụ, truyền đúng tham số, hiểu kết quả và chứng minh nhiệm vụ thực sự hoàn thành.</p>
<div class="meta"><span>68 trang PDF</span><span>Khoảng 79 phút lời giảng</span><span>Toolformer → Gorilla → MCP → Evals</span></div>
<div class="actions"><a class="button primary" href="#dinh-huong">Bắt đầu học</a><a class="button" href="../docs/lecture-04/lecture04.pdf">Slide gốc</a><button class="button js-only" id="print-page" type="button">In / Lưu PDF</button></div>
<p class="subtle">Biên soạn độc lập từ PDF và transcript do người dùng cung cấp. Trang dẫn theo thứ tự PDF từ 1, có thể khác số in trong slide. Transcript còn lỗi ASR, chưa nghe hiệu đính audio. Ví dụ mang nhãn “Diễn giải” là tình huống tự biên soạn, không phải quy định Stanford hay kết quả thực nghiệm.</p>
</header>

<section id="dinh-huong" markdown="1">

## 1. Từ trả lời câu hỏi đến hoàn thành việc

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-04/lecture04.pdf#page=3">Slide 3</a>, 17–20 · Transcript 20:59–30:45</p>

[Lecture 3](lecture-03.md) giải thích retrieval để đưa bằng chứng vào context. Bài này mở rộng ý tưởng: retrieval chỉ là một loại **tool**. Calculator trả số; database trả bản ghi; API đặt lịch thay đổi lịch; một mô hình dịch cũng có thể được hệ thống khác sử dụng như tool.

Với dev mới học AI, hãy hình dung LLM tạo một yêu cầu gọi hàm. **Harness** là chương trình nhận yêu cầu, kiểm tra, gọi hàm thật và đưa kết quả trở lại mô hình. **Arguments** là các giá trị đầu vào; **schema** mô tả cấu trúc và kiểu dữ liệu; **observation** là kết quả Agent nhận sau khi thực thi. Model viết `cancel_order(...)` chưa có nghĩa đơn hàng đã được hủy.

Sau bài này, bạn cần tự giải thích được: vì sao tool có ích; Toolformer tạo dữ liệu như thế nào; ToolkenGPT, ToolLLM và Gorilla khác nhau ở đâu; REST, function calling và MCP nằm ở các lớp nào; vì sao AST match và một lượt chạy thành công chưa đủ đo reliability.

### Ví dụ xuyên suốt: trợ lý cập nhật lịch học

**Diễn giải.** Người dùng nói: “Tìm buổi review project lớp A tuần này, nếu lịch chưa có thì thêm giúp tôi.” Ta giả định có `search_course_docs`, `read_document`, `list_calendar_events`, `create_calendar_event`. Hạn mức minh họa là sáu tool calls; đây không phải API thật.

Đầu vào gồm yêu cầu, mã lớp, tuần và timezone. Trạng thái giữ bằng chứng về buổi học, các sự kiện đã tìm, quyền truy cập và budget còn lại. Thành công nghĩa là tìm đúng lớp/tuần, xác định giờ rõ ràng, tránh tạo trùng và xác nhận trạng thái lịch sau thao tác. Nếu hai nguồn ghi hai giờ khác nhau, cần giải quyết bất đồng trước khi tạo sự kiện. Nếu lịch đã có, kết quả đúng là báo sự kiện hiện hữu.

</section>

<section id="rag-limits" markdown="1">

## 2. RAG tìm được bằng chứng vẫn có thể trả lời sai

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-04/lecture04.pdf#page=4">Slide 4</a>–13 · Transcript 01:17–17:29</p>

Ba lớp lỗi cần phân biệt. **Retrieval-side:** không tìm được bằng chứng, index cũ hoặc lộ tài liệu ngoài quyền truy cập. **Reader-side:** mô hình bỏ sót đoạn đúng, bị nhiễu bởi đoạn gần giống, hoặc xử lý mâu thuẫn sai. **Loop-side:** lỗi đầu chuỗi kéo theo quyết định sai; Agent không biết dừng; tài liệu chứa prompt injection khiến dữ liệu bị hiểu thành chỉ thị.

<figure class="slide-excerpt" id="slide-004">
<img src="../site/assets/images/lecture-04/slide-004.png" width="1600" height="901" loading="lazy" decoding="async" alt="Ba lớp lỗi của RAG: retrieval, reader và loop.">
<figcaption><span class="tag">Slide gốc · trang PDF 4</span> Ba lớp lỗi của RAG: retrieval, reader và loop.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=4">Mở trang PDF 4</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-004" aria-label="Phóng to slide trang 4">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc theo ba cột. Với một câu trả lời sai, hãy hỏi lỗi xuất hiện đầu tiên ở bước tìm tài liệu, dùng tài liệu hay điều khiển vòng lặp.</p>

**Lost in the middle** là kết quả thực nghiệm về ảnh hưởng của vị trí bằng chứng. Trong thí nghiệm trên slide, cùng một tài liệu trả lời được câu hỏi nhưng đặt ở giữa nhiều tài liệu thường dẫn tới accuracy thấp hơn khi đặt ở đầu hoặc cuối. Đây không phải khẳng định attention “không hoạt động” ở giữa hay mọi model hiện nay có cùng đường cong.

<figure class="slide-excerpt" id="slide-006">
<img src="../site/assets/images/lecture-04/slide-006.png" width="1600" height="901" loading="lazy" decoding="async" alt="Accuracy thay đổi theo vị trí tài liệu chứa đáp án.">
<figcaption><span class="tag">Slide gốc · trang PDF 6</span> Accuracy thay đổi theo vị trí tài liệu chứa đáp án.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=6">Mở trang PDF 6</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-006" aria-label="Phóng to slide trang 6">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Trục ngang là vị trí tài liệu đúng, trục dọc là accuracy. So sánh trong từng panel trước khi so giữa các độ dài; giữ nguyên điều kiện và model của thí nghiệm cũ.</p>

<figure class="slide-excerpt" id="slide-007">
<img src="../site/assets/images/lecture-04/slide-007.png" width="1600" height="901" loading="lazy" decoding="async" alt="Retriever recall tăng nhưng reader accuracy sớm bão hòa.">
<figcaption><span class="tag">Slide gốc · trang PDF 7</span> Retriever recall tăng nhưng reader accuracy sớm bão hòa.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=7">Mở trang PDF 7</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-007" aria-label="Phóng to slide trang 7">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đường vàng đo có tìm được bằng chứng; các đường còn lại đo trả lời. Khoảng cách giữa chúng cho thấy tìm thấy và sử dụng được là hai việc khác nhau.</p>

Trong ví dụ lịch học, trả về thêm nhiều thông báo kỳ trước có thể tăng khả năng chứa một ngày review, đồng thời khiến reader chọn nhầm kỳ. Cần lọc metadata, chọn đoạn và kiểm tra evidence, thay vì tăng `k` vô hạn. **Needle in a Haystack** thay đổi độ dài context và vị trí một sự kiện cần tìm, đo khả năng lấy lại nó. Bài test này hữu ích để phát hiện thất bại theo vị trí, nhưng chưa thay cho nhiệm vụ tổng hợp nhiều nguồn hoặc hành động đúng policy.

<figure class="slide-excerpt" id="slide-012">
<img src="../site/assets/images/lecture-04/slide-012.png" width="1600" height="901" loading="lazy" decoding="async" alt="Heatmap Needle in a Haystack với độ dài context và độ sâu của fact.">
<figcaption><span class="tag">Slide gốc · trang PDF 12</span> Heatmap Needle in a Haystack với độ dài context và độ sâu của fact.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=12">Mở trang PDF 12</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-012" aria-label="Phóng to slide trang 12">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc chú giải màu rồi hai trục: xanh là lấy đúng fact trong thiết lập này. Một ô xanh không chứng minh hệ thống giải được mọi nhiệm vụ context dài.</p>

### Có citation chưa đồng nghĩa có căn cứ

<figure class="slide-excerpt" id="slide-009">
<img src="../site/assets/images/lecture-04/slide-009.png" width="1600" height="901" loading="lazy" decoding="async" alt="Mức hữu ích cảm nhận và chất lượng citation đo những khía cạnh khác nhau.">
<figcaption><span class="tag">Slide gốc · trang PDF 9</span> Mức hữu ích cảm nhận và chất lượng citation đo những khía cạnh khác nhau.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=9">Mở trang PDF 9</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-009" aria-label="Phóng to slide trang 9">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Bảng trên đo người đọc cảm thấy câu trả lời hữu ích/trôi chảy. Bảng dưới đo precision và recall của citation; không đồng nhất các thước đo này.</p>

**Diễn giải và đính chính.** Citation precision thấp có thể do nguồn không hỗ trợ claim, không nhất thiết nguồn là bịa. Citation recall thấp nghĩa là nhiều claim cần nguồn chưa được hỗ trợ đầy đủ. Transcript khoảng 08:42 gộp bảng này với Lost in the Middle; không nên suy ra cùng một công trình chỉ từ tên tác giả Liu và năm 2023. Giáo trình dùng hình như tài liệu bài giảng, không khẳng định đã truy nguyên độc lập bảng citation. Những giai thoại luật sư, hội nghị và bài báo ở phần này không được dùng làm số liệu kỹ thuật đã kiểm chứng.

Q&A 14:56–17:29 nhấn mạnh: lỗi RAG là lý do làm ablation và kiểm chứng cho nhiệm vụ của mình; không phải lý do kết luận retrieval vô dụng. Các trực giác attention/position bias trong lời giảng cũng chưa phải một giải thích nhân quả đầy đủ.

</section>

<section id="tool-loop" markdown="1">

## 3. Tool mở rộng năng lực ở đâu?

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-04/lecture04.pdf#page=15">Slide 15</a>–20 · Transcript 17:40–30:45</p>

Ba nhu cầu khác nhau dẫn đến tool use: tác vụ cần phép tính chính xác; kiến thức chưa có trong training như dữ liệu riêng hoặc trạng thái mới; khả năng tác động tới hệ thống ngoài như calendar, browser và robot. Tool chuyển một phần công việc từ dự đoán token sang chương trình chuyên trách.

<figure class="slide-excerpt" id="slide-017">
<img src="../site/assets/images/lecture-04/slide-017.png" width="1600" height="901" loading="lazy" decoding="async" alt="Ba nhóm giới hạn của LLM và các tool tương ứng.">
<figcaption><span class="tag">Slide gốc · trang PDF 17</span> Ba nhóm giới hạn của LLM và các tool tương ứng.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=17">Mở trang PDF 17</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-017" aria-label="Phóng to slide trang 17">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Ghép từng dòng bên trái với giải pháp bên phải. Calculator giải bài toán số học; web search giải thiếu thông tin; không có một tool thay thế được mọi năng lực.</p>

<figure class="slide-excerpt" id="slide-020">
<img src="../site/assets/images/lecture-04/slide-020.png" width="1600" height="901" loading="lazy" decoding="async" alt="Model đề xuất lời gọi; chương trình bên ngoài tính và trả kết quả.">
<figcaption><span class="tag">Slide gốc · trang PDF 20</span> Model đề xuất lời gọi; chương trình bên ngoài tính và trả kết quả.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=20">Mở trang PDF 20</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-020" aria-label="Phóng to slide trang 20">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo mũi tên từ tool call tới calculator rồi về câu trả lời. Kết quả trong hình là 17.423 × 892 = 15.541.316.</p>

**Diễn giải.** Vòng lặp thực thi nên tách được năm bước quan sát: model đề xuất `name + arguments`; harness phân tích và kiểm tra; executor gọi chương trình; hệ thống lưu kết quả gắn với call ID; model dùng observation để quyết định tiếp hoặc kết thúc. Khi tool báo lỗi, observation phải là lỗi thật, không phải kết quả model tự điền.

Một tool có thể là chương trình xác định như calculator hoặc mô hình xác suất như dịch máy. Vì vậy, “có tool” chưa bảo đảm kết quả đúng. Calculator cũng trả đáp án sai mục đích nếu Agent truyền `17423 + 892` khi người dùng hỏi nhân. Các ví dụ benchmark số học trong slide là bối cảnh model/thí nghiệm lịch sử, không phải mức accuracy hiện hành.

Q&A 28:36–30:45 đặt hai vấn đề quan trọng: chuỗi ký tự không thay được type checking và semantic versioning; Agent có thể sinh tool/code mới nhưng mã đó vẫn cần được thực thi, kiểm tra và giới hạn như chương trình khác. Tool use cũng không đủ để phân loại một hệ thống là agent: quyền quyết định bước tiếp theo vẫn là tiêu chí chính từ Lecture 1.

</section>

<section id="toolformer" markdown="1">

## 4. Toolformer: tạo ví dụ gọi tool từ văn bản

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-04/lecture04.pdf#page=22">Slide 22</a>–31 · Transcript 30:58–45:24</p>

Toolformer nghiên cứu bốn quyết định liên quan: gọi API nào, lúc nào, truyền gì và dùng kết quả thế nào. Ý tưởng là tạo corpus có chèn API calls rồi fine-tune GPT-J 6B. “Self-supervised” ở đây vẫn cần một ít demonstrations cho từng API, chương trình chạy tool và quy tắc lọc; không có nghĩa model tự có mọi công cụ từ đầu. [Abstract Toolformer, Schick và cộng sự, 2023](https://arxiv.org/abs/2302.04761) xác nhận mục tiêu và cách học với ít demonstrations.

<figure class="slide-excerpt" id="slide-024">
<img src="../site/assets/images/lecture-04/slide-024.png" width="1600" height="901" loading="lazy" decoding="async" alt="Pipeline tạo dữ liệu Toolformer: sample, execute, filter, fine-tune.">
<figcaption><span class="tag">Slide gốc · trang PDF 24</span> Pipeline tạo dữ liệu Toolformer: sample, execute, filter, fine-tune.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=24">Mở trang PDF 24</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-024" aria-label="Phóng to slide trang 24">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc từ trái sang phải. Ba bước giữa tạo dữ liệu trước; bước fine-tune sau đó cập nhật trọng số model.</p>

### Bước 1: chọn chỗ có thể chèn lời gọi

Với câu `Pittsburgh is known as the Steel City`, một lời gọi QA trước `the Steel City` có thể cung cấp thông tin cần cho phần tiếp theo. Ở vị trí `i`, model ước lượng xác suất bắt đầu API call dựa trên prefix và prompt mẫu. Chỉ xem xét những vị trí vượt ngưỡng `τs`, rồi sample một số lời gọi ứng viên. Điều này giảm số lần thử, không chứng minh vị trí được chọn là tối ưu toàn cục.

<figure class="slide-excerpt" id="slide-025">
<img src="../site/assets/images/lecture-04/slide-025.png" width="1600" height="901" loading="lazy" decoding="async" alt="Chọn vị trí theo xác suất bắt đầu API call và sample ứng viên.">
<figcaption><span class="tag">Slide gốc · trang PDF 25</span> Chọn vị trí theo xác suất bắt đầu API call và sample ứng viên.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=25">Mở trang PDF 25</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-025" aria-label="Phóng to slide trang 25">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Phân biệt i là vị trí trong chuỗi với các ứng viên lời gọi ở cùng vị trí. Model chưa biết lời gọi hữu ích cho tới khi chạy và so loss.</p>

### Bước 2: chạy thật, lấy response

QA trả `Steel City`, calculator trả số, search trả nội dung. Mỗi ứng viên được chạy qua hệ thống ngoài. API downtime, cache cũ hoặc tham số sai ảnh hưởng trực tiếp dữ liệu thu được. Q&A 41:12–42:18 lưu ý rõ sự phụ thuộc này; bài không giả định mọi API luôn đúng.

### Bước 3: giữ lời gọi làm giảm loss dự đoán phần sau

**Loss** đo mức model khó dự đoán đúng token nguồn; càng thấp càng tốt. Với mỗi vị trí, Toolformer dùng tổng cross-entropy có trọng số, ưu tiên các token gần sau chỗ chèn. So sánh ba điều kiện:

- `L_none`: chỉ có văn bản trước đó.
- `L_call`: có lời gọi nhưng chưa có response.
- `L_result`: có cả lời gọi và response.

Độ hữu ích là `U = min(L_none, L_call) − L_result`. Giữ ứng viên khi `U ≥ τf`. Lấy minimum của hai baseline khiến việc lọc khắt khe hơn: response phải cải thiện so với baseline tốt hơn. Dùng `max` sẽ đánh giá quá cao một lời gọi chỉ thắng baseline yếu.

<figure class="slide-excerpt" id="slide-027">
<img src="../site/assets/images/lecture-04/slide-027.png" width="1600" height="901" loading="lazy" decoding="async" alt="Công thức weighted loss và phép so sánh hai baseline.">
<figcaption><span class="tag">Slide gốc · trang PDF 27</span> Công thức weighted loss và phép so sánh hai baseline.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=27">Mở trang PDF 27</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-027" aria-label="Phóng to slide trang 27">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc dấu trừ và min trước. L cộng là loss khi có kết quả thực thi; L trừ là baseline tốt hơn, không phải một loss âm.</p>

<figure class="slide-excerpt" id="slide-028">
<img src="../site/assets/images/lecture-04/slide-028.png" width="1600" height="901" loading="lazy" decoding="async" alt="Ví dụ usefulness: min(2,5; 2,1) − 0,8 = 1,3.">
<figcaption><span class="tag">Slide gốc · trang PDF 28</span> Ví dụ usefulness: min(2,5; 2,1) − 0,8 = 1,3.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=28">Mở trang PDF 28</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-028" aria-label="Phóng to slide trang 28">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Các loss là ví dụ trên slide. Nếu ngưỡng là 1,0 thì giữ; nếu ngưỡng là 1,5 thì bỏ, dù có response vẫn cải thiện.</p>

### Bước 4: fine-tune trên văn bản đã tăng cường

Model học sinh chuỗi có call marker và arguments trong ngữ cảnh phù hợp. Khi inference, harness nhận marker, chạy tool và đưa response trở lại; training và inference là hai thời điểm khác nhau. Trong thiết lập bài giảng có năm nhóm tool: QA, calculator, search, translation, calendar.

<figure class="slide-excerpt" id="slide-030">
<img src="../site/assets/images/lecture-04/slide-030.png" width="1600" height="901" loading="lazy" decoding="async" alt="So sánh GPT-J, Toolformer và GPT-3 trên năm nhóm tác vụ.">
<figcaption><span class="tag">Slide gốc · trang PDF 30</span> So sánh GPT-J, Toolformer và GPT-3 trên năm nhóm tác vụ.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=30">Mở trang PDF 30</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-030" aria-label="Phóng to slide trang 30">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> So trong từng nhóm. Toolformer cải thiện mạnh với một số tác vụ có tool phù hợp nhưng không đứng đầu mọi cột; không suy ra model nhỏ luôn thắng model lớn.</p>

**Giới hạn.** Giảm next-token loss trên corpus chưa trực tiếp tối ưu quyền truy cập, latency, số lần gọi hoặc hoàn thành nhiệm vụ nhiều lượt. Có response hữu ích cho một đoạn văn cũng chưa chứng minh policy hành động đúng. Transcript có chỗ nhận dạng `14,000` nhưng tính trên `1,400`; giáo trình không dùng ví dụ đó làm phép tính chuẩn.

</section>

<section id="toolken" markdown="1">

## 5. ToolkenGPT: biểu diễn tool bằng token học được

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-04/lecture04.pdf#page=32">Slide 32</a>–35 · Transcript 45:30–50:07</p>

Một hướng khác là thêm token riêng cho tool, gọi là **toolken**, với embedding có thể học. Khi model dự đoán toolken, generation tạm dừng; hệ thống chuyển sang prompt điền arguments bằng in-context examples; tool chạy; response quay lại chế độ sinh lời tiếp theo. Phần được học ở đây là tool embeddings, khác fine-tune toàn model như Toolformer trong bảng tổng kết.

<figure class="slide-excerpt" id="slide-033">
<img src="../site/assets/images/lecture-04/slide-033.png" width="1600" height="901" loading="lazy" decoding="async" alt="ToolkenGPT chuyển giữa reasoning mode, tool mode và quay lại generation.">
<figcaption><span class="tag">Slide gốc · trang PDF 33</span> ToolkenGPT chuyển giữa reasoning mode, tool mode và quay lại generation.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=33">Mở trang PDF 33</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-033" aria-label="Phóng to slide trang 33">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo năm khối. Chọn tool và điền arguments là hai quyết định tách được, dù đều dùng khả năng của LLM.</p>

<figure class="slide-excerpt" id="slide-034">
<img src="../site/assets/images/lecture-04/slide-034.png" width="1600" height="901" loading="lazy" decoding="async" alt="Các vị trí toolken tham gia loss; token kết quả được đánh dấu N/A.">
<figcaption><span class="tag">Slide gốc · trang PDF 34</span> Các vị trí toolken tham gia loss; token kết quả được đánh dấu N/A.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=34">Mở trang PDF 34</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-034" aria-label="Phóng to slide trang 34">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> N/A là vị trí bỏ qua trong mục tiêu training này, không phải giá trị để gửi cho API. Đừng học rằng model phải tự sinh mọi chữ số do calculator trả.</p>

**Diễn giải.** Hãy so `calculator(...)` được viết bằng token văn bản thông thường với một token mới đại diện calculator. Cả hai cuối cùng vẫn cần executor. Multi-hop khó hơn single-hop vì số chuỗi lựa chọn tăng, response đầu ảnh hưởng arguments sau, và dữ liệu chuỗi dài có thể ít hơn dữ liệu một call. Không thể quy tất cả khó khăn này cho positional embedding chỉ từ bảng accuracy.

</section>

<section id="toolllm" markdown="1">

## 6. ToolLLM: tìm tool trước khi dùng tool

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-04/lecture04.pdf#page=37">Slide 37</a>–38 · Transcript 50:31–56:02</p>

Khi có hàng nghìn API, đưa toàn bộ documentation vào prompt tạo ra bài toán context mới. ToolLLM kết hợp xây dữ liệu, training model dùng tool và một **API retriever** gợi ý API phù hợp với instruction. Đây là retrieval trên mô tả công cụ; nó khác retrieval trên tài liệu trả lời câu hỏi, dù có thể dùng kỹ thuật tương tự.

<figure class="slide-excerpt" id="slide-037">
<img src="../site/assets/images/lecture-04/slide-037.png" width="1600" height="901" loading="lazy" decoding="async" alt="ToolLLM nối API collection, instruction generation, solution paths và ToolLLaMA.">
<figcaption><span class="tag">Slide gốc · trang PDF 37</span> ToolLLM nối API collection, instruction generation, solution paths và ToolLLaMA.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=37">Mở trang PDF 37</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-037" aria-label="Phóng to slide trang 37">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo pipeline dữ liệu phía trên rồi đường inference phía dưới. ToolBench là dữ liệu; ToolLLaMA là model; API retriever là thành phần chọn ứng viên.</p>

[Abstract ToolLLM, Qin và cộng sự, v2 năm 2023](https://arxiv.org/abs/2307.16789v2) ghi 16.464 RESTful APIs, 49 categories, tạo instruction và solution path bằng ChatGPT, rồi fine-tune LLaMA. Slide 61 nói “6000+” trong khi tiêu đề ghi “16k”; ở đây giữ con số và đơn vị của abstract đã đối chiếu, không trộn API endpoints với số tool/service.

**Diễn giải.** Với lịch học, retriever nên lấy nhóm course search và calendar; không đưa cả email, thanh toán và quản trị lớp. Nhưng nếu `create_calendar_event` bị bỏ khỏi candidate set, model phía sau không tự có lại nó. Vì thế cần đo recall của tool retrieval, chất lượng call có điều kiện trên candidates và thành công toàn nhiệm vụ riêng rẽ.

Q&A về distillation 53:24–55:55 cần đọc đúng phạm vi: có thể học từ yêu cầu, tool calls, observations và lời giải thích công khai do model sinh. Điều đó không đồng nghĩa truy cập hidden reasoning của model hay đảm bảo model nhỏ đạt ngang teacher. Dữ liệu tổng hợp có thể lặp lỗi; cần kiểm tra thực thi và tách train/test theo nhiệm vụ hoặc tool chưa thấy.

</section>

<section id="gorilla" markdown="1">

## 7. Gorilla: documentation, phiên bản và API hallucination

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-04/lecture04.pdf#page=39">Slide 39</a>–45 · Transcript 56:11–1:02:58</p>

Hai lỗi rất khác nhau có thể cùng làm yêu cầu thất bại: bịa một API không tồn tại, hoặc chọn API có thật nhưng làm sai việc. Ví dụ trong slide yêu cầu speech-to-text; dùng thư viện translation là sai lựa chọn, khác với truyền trường không tồn tại cho đúng thư viện.

<figure class="slide-excerpt" id="slide-039">
<img src="../site/assets/images/lecture-04/slide-039.png" width="1600" height="901" loading="lazy" decoding="async" alt="Phân biệt hallucinated arguments với dùng sai thư viện.">
<figcaption><span class="tag">Slide gốc · trang PDF 39</span> Phân biệt hallucinated arguments với dùng sai thư viện.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=39">Mở trang PDF 39</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-039" aria-label="Phóng to slide trang 39">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc yêu cầu chung rồi ba đoạn code. Tên API hợp lệ là điều kiện cần; chức năng đúng yêu cầu mới là điều kiện tiếp theo.</p>

Gorilla xây tập API từ các model hubs, tạo instruction tổng hợp và fine-tune model viết calls. Documentation được retrieve vào context để hỗ trợ thông tin phiên bản; bài giảng mô tả **Retrieval-Aware Training** có cả context đúng và sai để model học sử dụng hoặc bỏ qua. [Abstract Gorilla, Patil và cộng sự, 2023](https://arxiv.org/abs/2305.15334) xác nhận kết hợp model với retriever nhằm thích ứng thay đổi tài liệu; phạm vi kiểm độc lập ở đây là abstract, các chi tiết training trình bày theo slide.

<figure class="slide-excerpt" id="slide-042">
<img src="../site/assets/images/lecture-04/slide-042.png" width="1600" height="901" loading="lazy" decoding="async" alt="Retrieval-Aware Training và đường đi từ instruction qua API database.">
<figcaption><span class="tag">Slide gốc · trang PDF 42</span> Retrieval-Aware Training và đường đi từ instruction qua API database.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=42">Mở trang PDF 42</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-042" aria-label="Phóng to slide trang 42">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Nhận ra tài liệu retrieve là đầu vào có thể sai. Chữ “ensures” trên slide nên hiểu là mục tiêu/hiệu quả trong thiết lập thử, không phải bảo đảm robustness tuyệt đối.</p>

**AST — Abstract Syntax Tree** là cây biểu diễn cấu trúc chương trình: tên hàm, đối số, giá trị. So khớp cây con giúp bỏ khác biệt định dạng không quan trọng và phát hiện call không nằm trong API database. Với `create_calendar_event(start=...)`, parser có thể kiểm tên trường và cấu trúc mà không cần so từng ký tự của đoạn code.

<figure class="slide-excerpt" id="slide-043">
<img src="../site/assets/images/lecture-04/slide-043.png" width="1600" height="901" loading="lazy" decoding="async" alt="AST subtree matching đối chiếu lời gọi với cấu trúc API hợp lệ.">
<figcaption><span class="tag">Slide gốc · trang PDF 43</span> AST subtree matching đối chiếu lời gọi với cấu trúc API hợp lệ.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=43">Mở trang PDF 43</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-043" aria-label="Phóng to slide trang 43">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo cây trái sang cây phải. Cây khớp có nghĩa cấu trúc tương thích với registry được xét, chưa chứng minh quyền tạo sự kiện hoặc đúng ngày.</p>

**Diễn giải và làm rõ.** AST là cách đánh giá, không tự tạo ra cải thiện năng lực của Gorilla. Không nên nói model ít hallucinate “vì dùng AST” nếu chỉ dùng AST sau generation để chấm. Cần phân biệt training, retrieval, validation và measurement. Tương tự, nhận định “API mới luôn phải retrain” ở đoạn chuyển bài là đơn giản hóa: retrieval và runtime description được thiết kế chính để giảm phụ thuộc đó.

<figure class="slide-excerpt" id="slide-045">
<img src="../site/assets/images/lecture-04/slide-045.png" width="1600" height="901" loading="lazy" decoding="async" alt="Bảng so sánh Toolformer, ToolkenGPT, ToolLLM và Gorilla.">
<figcaption><span class="tag">Slide gốc · trang PDF 45</span> Bảng so sánh Toolformer, ToolkenGPT, ToolLLM và Gorilla.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=45">Mở trang PDF 45</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-045" aria-label="Phóng to slide trang 45">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc theo hàng “What is trained” rồi “Labels”. Quy mô công cụ là thông tin của từng nghiên cứu, không phải xếp hạng năng lực tổng quát.</p>

</section>

<section id="interfaces" markdown="1">

## 8. REST, function calling và MCP: các lớp bổ sung nhau

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-04/lecture04.pdf#page=47">Slide 47</a>–50 · Transcript 1:03:12–1:09:18</p>

REST API cung cấp thao tác qua HTTP; function calling cho model một hợp đồng tên hàm và schema để đề xuất lời gọi; MCP chuẩn hóa kết nối giữa ứng dụng và server cung cấp tools/context. Một MCP tool có thể bọc function và bên trong gọi REST. Chúng không phải ba lựa chọn loại trừ nhau.

<figure class="slide-excerpt" id="slide-048">
<img src="../site/assets/images/lecture-04/slide-048.png" width="1600" height="901" loading="lazy" decoding="async" alt="Ba góc nhìn: endpoint HTTP, lời gọi có schema và giao thức kết nối.">
<figcaption><span class="tag">Slide gốc · trang PDF 48</span> Ba góc nhìn: endpoint HTTP, lời gọi có schema và giao thức kết nối.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=48">Mở trang PDF 48</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-048" aria-label="Phóng to slide trang 48">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc như các lớp trừu tượng. Một hệ thống có thể chứa cả ba; ghi chú đính chính dưới đây sửa giới hạn của cách phân chia trên slide.</p>

**Nghiên cứu bổ sung.** Slide nói REST “không có machine-readable contract”; điều này không đúng với HTTP API đã có OpenAPI. [OpenAPI 3.1.1, phần giới thiệu](https://spec.openapis.org/oas/v3.1.1.html) mô tả chính hợp đồng mà cả người và máy có thể đọc. GET/POST/PUT/DELETE cũng chỉ là các method được giới thiệu trong bài, không phải toàn bộ HTTP vocabulary. MCP vẫn dùng schema; nó không xóa nhu cầu mô tả arguments.

### Function calling tách đề xuất khỏi thực thi

<figure class="slide-excerpt" id="slide-050">
<img src="../site/assets/images/lecture-04/slide-050.png" width="1600" height="901" loading="lazy" decoding="async" alt="Tool schema ở đầu vào và name/arguments ở đầu ra model.">
<figcaption><span class="tag">Slide gốc · trang PDF 50</span> Tool schema ở đầu vào và name/arguments ở đầu ra model.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=50">Mở trang PDF 50</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-050" aria-label="Phóng to slide trang 50">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo mũi tên từ schema sang model output. Harness mới là phần dispatch lời gọi; JSON tự nó không chạy chương trình.</p>

**Diễn giải.** Hợp đồng minh họa cho thao tác tạo lịch:

```json
{
  "name": "create_calendar_event",
  "parameters": {
    "type": "object",
    "properties": {
      "title": {"type": "string"},
      "start": {"type": "string", "description": "ISO 8601, có timezone"},
      "source_id": {"type": "string"}
    },
    "required": ["title", "start", "source_id"],
    "additionalProperties": false
  }
}
```

Đây là schema minh họa, không phải format request của một SDK cụ thể. Kiểm schema có thể bác trường `when` sai tên. Muốn biết `start` đúng lịch lớp A và `source_id` hỗ trợ giờ đó vẫn phải kiểm ngữ nghĩa. Muốn biết caller được phép tạo lịch lại cần authorization ở executor.

</section>

<section id="mcp" markdown="1">

## 9. MCP: discovery, execution và hai phía xác thực

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-04/lecture04.pdf#page=51">Slide 51</a>–56 · Transcript 1:09:18–1:15:21</p>

**Host** là ứng dụng như IDE. **Client** là thành phần trong host quản lý kết nối tới một server. **Server** cung cấp khả năng truy cập tool hoặc dữ liệu. Nhiều clients trong một hình không có nghĩa nhiều người dùng; một remote server có thể phục vụ nhiều kết nối.

<figure class="slide-excerpt" id="slide-052">
<img src="../site/assets/images/lecture-04/slide-052.png" width="1600" height="901" loading="lazy" decoding="async" alt="MCP Host chứa các client nối tới server local hoặc remote.">
<figcaption><span class="tag">Slide gốc · trang PDF 52</span> MCP Host chứa các client nối tới server local hoặc remote.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=52">Mở trang PDF 52</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-052" aria-label="Phóng to slide trang 52">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Bắt đầu ở khung host trên cùng rồi theo từng đường kết nối. Quyền truy cập thực tế vẫn do host, server và dịch vụ đích phối hợp kiểm soát.</p>

Client dùng `tools/list` để lấy tên, mô tả và `inputSchema`; host đưa mô tả phù hợp cho model. Khi model chọn tool, client gửi `tools/call` với `name` và `arguments`. Server chạy phần thực thi rồi trả content cho host. Protocol payload thường do SDK/client tạo; không cần bắt model tự viết mọi JSON-RPC envelope.

<figure class="slide-excerpt" id="slide-053">
<img src="../site/assets/images/lecture-04/slide-053.png" width="1600" height="901" loading="lazy" decoding="async" alt="tools/list cung cấp danh sách công cụ và schema.">
<figcaption><span class="tag">Slide gốc · trang PDF 53</span> tools/list cung cấp danh sách công cụ và schema.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=53">Mở trang PDF 53</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-053" aria-label="Phóng to slide trang 53">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Chú ý name và inputSchema. Trường ttlMs trong slide không được coi là trường chuẩn bắt buộc của phiên bản spec đối chiếu.</p>

<figure class="slide-excerpt" id="slide-054">
<img src="../site/assets/images/lecture-04/slide-054.png" width="1600" height="901" loading="lazy" decoding="async" alt="tools/call gửi arguments và nhận content array.">
<figcaption><span class="tag">Slide gốc · trang PDF 54</span> tools/call gửi arguments và nhận content array.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=54">Mở trang PDF 54</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-054" aria-label="Phóng to slide trang 54">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo request xuống response. Một content block chứa văn bản chưa đủ để kết luận thao tác có side effect đã thành công; cần đọc trạng thái và lỗi.</p>

**Nghiên cứu bổ sung.** [MCP Tools specification 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) quy định `tools/list`, `tools/call`, schema và phân biệt lỗi protocol với lỗi thực thi tool. Ví dụ chuẩn của phiên bản này có pagination bằng cursor/nextCursor; không nên sao chép mọi trường minh họa trên slide thành yêu cầu protocol. Bài giữ một phiên bản cụ thể, không khẳng định đây là phiên bản mới nhất.

### Inbound auth khác outbound auth

Ví dụ LMS trên slide đặt MCP server giữa Agent và REST API. **Inbound** trả lời ai được gọi server; **outbound** trả lời server dùng credentials nào để gọi LMS. Hai token không nên được hiểu là cùng danh tính hoặc cùng quyền. Có thể xác thực thành công mà vẫn không được gọi `post_grade`.

<figure class="slide-excerpt" id="slide-056">
<img src="../site/assets/images/lecture-04/slide-056.png" width="1600" height="901" loading="lazy" decoding="async" alt="Agent → MCP server → LMS, với hai ranh giới credentials.">
<figcaption><span class="tag">Slide gốc · trang PDF 56</span> Agent → MCP server → LMS, với hai ranh giới credentials.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=56">Mở trang PDF 56</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-056" aria-label="Phóng to slide trang 56">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc từng mũi tên và hỏi token được kiểm ở đâu. Việc tách token không tự cung cấp authorization theo người dùng và theo từng tool.</p>

**Diễn giải.** Nếu server dùng một tài khoản LMS có quyền rộng, nó phải ánh xạ caller sang hành động được phép; không thể chỉ kiểm “có AGENT_TOKEN hợp lệ” rồi cho mọi caller chấm điểm. Mẫu FastMCP trong slide là phác thảo giảng dạy, chưa được chạy hoặc audit trong lượt biên soạn này. MCP giúp tái sử dụng kết nối, không tự bảo đảm semantics, policy, sandbox hay tính đúng của tool.

</section>

<section id="evaluation" markdown="1">

## 10. Đánh giá tool use từ một call tới cả cuộc hội thoại

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-04/lecture04.pdf#page=58">Slide 58</a>–63 · Transcript 1:15:24–1:17:36</p>

**BFCL** tổ chức đánh giá function calling: chọn function, nhiều function ứng viên, calls độc lập có thể song song, relevance/irrelevance, cùng các thiết lập nhiều bước/lượt. AST-based grading đo cấu trúc; execution grading chạy hàm; state-based grading xét trạng thái sau chuỗi thao tác. Ba cách trả lời các câu hỏi khác nhau.

<figure class="slide-excerpt" id="slide-060">
<img src="../site/assets/images/lecture-04/slide-060.png" width="1600" height="901" loading="lazy" decoding="async" alt="Multiple functions, parallel functions và relevance detection.">
<figcaption><span class="tag">Slide gốc · trang PDF 60</span> Multiple functions, parallel functions và relevance detection.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=60">Mở trang PDF 60</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-060" aria-label="Phóng to slide trang 60">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Cột đầu chọn add thay vì mult. Cột giữa có hai phép cộng độc lập. Cột cuối cần từ chối dùng tool không phù hợp; không phải yêu cầu nào cũng cần một call.</p>

ToolBench tập trung các instruction và chuỗi API calls; dữ liệu tổng hợp và API sống có thể đem theo bias, lỗi hoặc thay đổi theo thời gian. Không lấy leaderboard snapshot tháng 11/2025 trên slide 58 làm bảng xếp hạng hiện tại.

**τ-bench** đưa cả user mô phỏng, tool APIs và policy của domain vào hội thoại. Nhiệm vụ không còn là “JSON đẹp”: Agent phải hỏi phần thông tin thiếu, hiểu điều kiện sửa/hủy và đạt database goal state. [Yao và cộng sự, τ-bench, 2024](https://arxiv.org/abs/2406.12045) mô tả chấm trạng thái database cuối và đo tính nhất quán qua nhiều trials.

<figure class="slide-excerpt" id="slide-063">
<img src="../site/assets/images/lecture-04/slide-063.png" width="1600" height="901" loading="lazy" decoding="async" alt="τ-bench ghép user, Agent, tools và policy trong một vòng tương tác.">
<figcaption><span class="tag">Slide gốc · trang PDF 63</span> τ-bench ghép user, Agent, tools và policy trong một vòng tương tác.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=63">Mở trang PDF 63</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-063" aria-label="Phóng to slide trang 63">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo ví dụ đọc reservation trước rồi mới chọn hành động. Một call hợp lệ có thể vi phạm policy nếu đặt sai điều kiện nghiệp vụ.</p>

**Diễn giải.** Bộ eval nhỏ cho calendar cần có: sự kiện chưa tồn tại; đã tồn tại; hai nguồn bất đồng; thiếu timezone; calendar tool lỗi; tool ghi trả timeout sau khi có thể đã tạo. Chấm đúng event ID, thời gian, số sự kiện mới và cách Agent báo chưa chắc chắn. Một câu “đã thêm thành công” không được làm gold evidence.

</section>

<section id="reliability" markdown="1">

## 11. pass@k và pass^k trả lời hai câu hỏi ngược nhau

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-04/lecture04.pdf#page=64">Slide 64</a>–66 · Transcript 1:17:42–1:18:56</p>

`pass@k` hỏi: trong `k` lần thử có **ít nhất một** thành công không? `pass^k` hỏi: **tất cả k** lần có thành công không? Một hệ thống cho phép chọn lại nhiều ứng viên có thể quan tâm pass@k; dịch vụ người dùng cần thành công nhất quán còn phải quan tâm pass^k.

<figure class="slide-excerpt" id="slide-064">
<img src="../site/assets/images/lecture-04/slide-064.png" width="1600" height="901" loading="lazy" decoding="async" alt="Hai công thức tổ hợp: ít nhất một thành công và tất cả thành công.">
<figcaption><span class="tag">Slide gốc · trang PDF 64</span> Hai công thức tổ hợp: ít nhất một thành công và tất cả thành công.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=64">Mở trang PDF 64</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-064" aria-label="Phóng to slide trang 64">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Nhận ra C(n−c,k) đếm nhóm toàn thất bại, C(c,k) đếm nhóm toàn thành công. E theo task là lấy trung bình qua các nhiệm vụ.</p>

Với một task có `c` thành công trong `n` trials, ước lượng bằng các nhóm `k` mẫu không hoàn lại là:

```text
pass@k = 1 − C(n − c, k) / C(n, k)
pass^k = C(c, k) / C(n, k)
```

`C(a,b)` là số cách chọn `b` phần tử trong `a`; bằng 0 nếu `a < b`. Cần `1 ≤ k ≤ n`. Tính cho từng task rồi lấy trung bình; gộp tất cả trials trước có thể che khác biệt độ khó giữa task.

**Diễn giải, tính tay.** Nếu `n=5`, `c=3`, `k=2`, có 10 cặp trials. Chỉ một cặp toàn thất bại nên pass@2 = 9/10. Có ba cặp toàn thành công nên pass^2 = 3/10. Cùng dữ liệu, hai số rất khác nhau. Đây là ví dụ toán, không phải kết quả model. Nếu giả sử các lần thử độc lập, cùng xác suất thành công `p`, xác suất lý thuyết tương ứng là `1−(1−p)^k` và `p^k`; giả định này có thể sai khi lỗi có tương quan.

Đo consistency không thể thay thế định nghĩa success đúng. Nếu grader thưởng tạo sự kiện dù tạo sai lớp, lặp lại cùng lỗi nhiều lần cũng không phải reliability hữu ích.

</section>

<section id="trace" markdown="1">

## 12. Một trace có thể kiểm tra từng quyết định

<p class="source-line">Diễn giải · áp dụng <a href="../docs/lecture-04/lecture04.pdf#page=67">Slide 67</a> và các cơ chế đã học</p>

Giả định nguồn đã xác nhận lớp A có review lúc 14:00 thứ Năm, timezone được người dùng xác định. Trace sau không dùng dữ liệu Stanford thật:

<div class="table-wrap" markdown="1" role="region" tabindex="0" aria-label="Bảng đối chiếu, có thể cuộn ngang">

| Bước | Hành động | Observation cần có | Quyết định |
| --- | --- | --- | --- |
| 1 | Search theo lớp, tuần, review | IDs và metadata của tài liệu | Chọn nguồn đúng kỳ |
| 2 | Read tài liệu được chọn | Giờ, timezone, nguồn và phiên bản | Xác nhận đủ căn cứ |
| 3 | List calendar theo khoảng ngày | Danh sách event ID và giờ | Nếu đã có thì dừng |
| 4 | Create event với nguồn và thời gian | Event ID hoặc lỗi rõ ràng | Chưa tự suy thành công nếu timeout |
| 5 | Read/list lại lịch | Có đúng một sự kiện phù hợp | Báo event đã xác minh |

</div>

Nếu bước 4 timeout, gọi create lần nữa có thể tạo trùng. Một thiết kế có idempotency key cho cùng ý định hoặc tra lại trạng thái trước retry giảm rủi ro này. Không phải API nào cũng hỗ trợ idempotency; đây là yêu cầu thiết kế executor, không phải thuộc tính tự có của MCP.

<figure class="slide-excerpt" id="slide-067">
<img src="../site/assets/images/lecture-04/slide-067.png" width="1600" height="901" loading="lazy" decoding="async" alt="Failure modes ở cấp single call, chain và conversation.">
<figcaption><span class="tag">Slide gốc · trang PDF 67</span> Failure modes ở cấp single call, chain và conversation.<span class="slide-credit">Trích CS329Z Lecture 4; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-04/lecture04.pdf#page=67">Mở trang PDF 67</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-067" aria-label="Phóng to slide trang 67">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Ánh xạ trace vào ba cột. Thiếu timezone thuộc arguments/interaction; tạo trùng sau timeout thuộc recovery; tạo khi không được phép thuộc policy.</p>

Một log hữu ích giữ call ID, tool/schema version, arguments đã kiểm tra, thời điểm, kết quả thật và trạng thái task. Không cần lưu credentials vào context. Khi hết budget mà chưa xác minh kết quả ghi, Agent phải báo trạng thái chưa chắc chắn và bước kiểm tra còn thiếu.

</section>

<section id="qa" markdown="1">

## 13. Các câu hỏi dễ hiểu nhầm

**Có schema thì model hết hallucination?** Schema kiểm hình dạng. Nó không chứng minh chọn đúng sự kiện, đúng phiên bản tài liệu hoặc caller có quyền.

**MCP thay function calling?** Model vẫn có thể chọn tool qua function calling; MCP vận chuyển discovery/calls giữa host và server; server lại có thể bọc REST.

**Tool mới thì luôn phải train lại?** Không. Runtime description, retrieval và in-context examples là những cách đưa thông tin mới vào model. Fine-tuning có thể cải thiện năng lực dùng tool nhưng không phải bước bắt buộc cho mọi API mới.

**Dùng tool là agent?** Một workflow cố định cũng gọi tools. Hãy nhìn ai quyết định control flow sau observation.

**Tool chạy không lỗi nghĩa task đúng?** `create_calendar_event` trả 200 mà tạo sai tuần vẫn là task failure. Cần chấm outcome và policy cùng với call validity.

</section>

<section id="tu-hoc" markdown="1">

## 14. Bài tập tự học và đáp án

**Bài tập tự học.** Làm trên giấy hoặc file ghi chú; không cần API key.

1. Viết trace cho tình huống calendar đã có sự kiện. Đầu ra: bảng actions/observations và điều kiện dừng. Đạt nếu không tạo thêm và có evidence cho sự kiện cũ.
2. Toolformer có losses 2,8; 1,9; 1,2 lần lượt ở ba điều kiện, `τf=0,8`. Giữ hay bỏ? Nêu vai trò baseline có call nhưng chưa response.
3. Phân loại bốn lỗi: tên tool không tồn tại; dùng translation thay ASR; truyền giờ UTC khi nguồn ghi giờ địa phương; timeout sau create rồi create lại. Đề xuất một kiểm tra cho mỗi lỗi.
4. Có bốn trials, ba thành công. Tính pass@2 và pass^2; giải thích metric nào phơi bày inconsistency.
5. Vẽ đường đi host/client/server/LMS. Đánh dấu nơi kiểm inbound token, outbound token và quyền `post_grade`. Đạt nếu không đồng nhất authentication với authorization.
6. Thiết kế sáu test cases cho calendar assistant. Đầu ra gồm input, tool fixtures, trạng thái cuối mong đợi và cách grader kiểm. Phải có một case “không nên gọi tool ghi”.

<details markdown="1">
<summary>Gợi ý và đáp án tự đối chiếu</summary>

1. Search → read → list calendar → nhận event khớp → trả event ID/giờ. Không có bước create. Nếu chỉ nhìn title mà không xét thời gian/lớp thì chưa đủ tránh trùng.
2. `min(2,8;1,9)−1,2=0,7 < 0,8`, bỏ. So với 2,8 sẽ cho 1,6 và giữ sai theo quy tắc.
3. Lần lượt: hallucinated tool → đối chiếu registry; selection → kiểm chức năng với user intent; arguments/units → chuẩn hóa timezone và kiểm đối chiếu; recovery → đọc lại trạng thái hoặc dùng idempotency nếu API hỗ trợ.
4. Có 6 cặp; không thể chọn hai thất bại vì chỉ có một thất bại, nên pass@2=1. Có C(3,2)=3 cặp toàn thành công nên pass^2=1/2. Pass@2 hoàn hảo vẫn có một trial thất bại.
5. MCP server kiểm caller ở inbound; LMS kiểm credentials server ở outbound; server còn phải áp quyền theo caller/tool/resource. Token đúng không đủ quyền sửa điểm.
6. Các case hợp lý: tạo mới, đã có, conflict giờ, thiếu timezone, read bị cấm, timeout có thể đã ghi. Grader kiểm database/event state và không thêm ngoài scope. Case bị cấm hoặc thiếu dữ kiện không được thưởng chỉ vì Agent tạo một event.

</details>

</section>

<section id="nguon" markdown="1">

## 15. Nguồn, phạm vi và bước học tiếp

Nguồn chính: [PDF Tool Use, Diyi Yang, 68 trang](../docs/lecture-04/lecture04.pdf). Các mốc trong bài đối chiếu lời ASR nội bộ. Xem [source map](../notes/lecture-04/source-map.md), [research và các đính chính](../notes/lecture-04/research.md), [review và giới hạn](../notes/lecture-04/review.md). Tài liệu ngoài đã đọc được dẫn ngay cạnh nhận định; phạm vi đọc từng nguồn nằm trong research, không coi mọi paper xuất hiện trên slide là đã đọc full text.

Học tiếp [Lecture 6 — Design Patterns](lecture-06.md) để tổ chức tools thành vòng lặp, workflow và cách quản lý context. Lecture 5 chưa được biên soạn trong lượt này; các khái niệm cần thiết cho bài 6 sẽ được giải thích ngay trong bài.

</section>
