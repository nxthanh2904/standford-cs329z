<!-- Source of truth: edit this file, then run scripts/build_site.py. -->
<header id="dau-trang">
<div class="eyebrow">Stanford CS329Z · Lesson 6</div>
<h1>Thiết kế cách Agent làm việc<span>Agent Design Patterns and Scaffolds</span></h1>
<p class="lead">Một Agent tốt cần nhiều hơn model và bộ tools. Bài này giải thích cách chia công việc, tổ chức reasoning–action, giữ context vừa đủ và kết nối những quyết định đó trong một harness có thể kiểm tra.</p>
<div class="meta"><span>Slide: Diyi Yang, Michael Ryan, John Yang</span><span>86 trang PDF</span><span>Khoảng 77 phút lời giảng</span></div>
<div class="actions"><a class="button primary" href="#dinh-huong">Bắt đầu học</a><a class="button" href="../docs/lecture-06/lecture06.pdf">Slide gốc</a><button class="button js-only" id="print-page" type="button">In / Lưu PDF</button></div>
<p class="subtle">Biên soạn độc lập từ slide và transcript người dùng cung cấp, chưa hiệu đính audio. Trang tính theo PDF từ 1. “Diễn giải” đánh dấu ví dụ và thiết kế mới. Các nhận định về sản phẩm/model trong lời giảng thuộc bối cảnh bài học; không mặc nhiên là tính năng hoặc benchmark hiện hành.</p>
</header>

<section id="dinh-huong" markdown="1">

## 1. Pattern là một lựa chọn thiết kế có điều kiện

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-06/lecture06.pdf#page=3">Slide 3</a>–7 · Transcript 00:00–03:21</p>

**Design pattern** mô tả một cách tổ chức thường dùng cho một nhóm vấn đề. Nó giúp gọi tên lựa chọn và đánh đổi, không phải công thức cần lắp đủ. **Scaffold/harness** là phần chương trình bao quanh model: dựng context, cung cấp tools, thực thi calls, giữ trạng thái, xử lý lỗi và điều kiện dừng.

Đọc bài này sau [Lecture 2 về context](lecture-02.md) và [Lecture 4 về tools](lecture-04.md). Nếu chưa đọc Lecture 5, chỉ cần nắm: workflow có control flow do code định trước; Agent chọn bước tiếp theo dựa trên observations. Một hệ thống có thể chứa cả hai.

Sau bài học, bạn cần chọn và giải thích được năm workflow patterns; phân biệt ReAct, Reflexion, CodeAct và plan-then-execute; thiết kế event log khác input của model; chọn compaction/masking/isolation theo lỗi thực tế; phân tích Pi mà không nhầm tối giản với việc bỏ mọi ranh giới thực thi.

### Ví dụ xuyên suốt: sửa lỗi export CSV

**Diễn giải.** Người dùng yêu cầu sửa chức năng export CSV của một ứng dụng: tên có dấu phải giữ đúng, giá trị có dấu phẩy phải được quote, không thay API công khai. Ta giả định repo có code, tài liệu và test runner cục bộ. Agent được sửa bản làm việc, chưa có yêu cầu deploy.

Đầu vào là yêu cầu và repo. Trạng thái gồm commit nền, yêu cầu bất biến, file đã đọc/sửa, lỗi test trước và sau, giả thuyết đang xét và budget. Tool có read/search/edit/run tests. Hoàn thành khi bản sửa đáp ứng các case liên quan và regression checks phù hợp; hết budget thì bàn giao phần làm được cùng failure còn lại. Ví dụ này được dùng để so các pattern, không phải báo cáo một thử nghiệm đã chạy.

</section>

<section id="workflow-agent" markdown="1">

## 2. Ai nắm control flow?

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-06/lecture06.pdf#page=8">Slide 8</a>–12 · Transcript 03:29–06:41</p>

Một workflow có thể chứa branch, loop và nhiều LLM calls. Chẳng hạn chương trình luôn chạy classify ticket → retrieve policy → draft reply. Model có thể chọn nhãn nhưng các nhánh cho phép vẫn do code xác định. Agent linh hoạt hơn: sau khi đọc lỗi CSV, nó có thể tìm hàm serializer, chạy test để kiểm giả thuyết, đọc caller rồi mới sửa.

<figure class="slide-excerpt" id="slide-012">
<img src="../site/assets/images/lecture-06/slide-012.png" width="1600" height="900" loading="lazy" decoding="async" alt="Workflow và Agent khác nhau ở nguồn quyết định control flow.">
<figcaption><span class="tag">Slide gốc · trang PDF 12</span> Workflow và Agent khác nhau ở nguồn quyết định control flow.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=12">Mở trang PDF 12</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-012" aria-label="Phóng to slide trang 12">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc hàng Control Flow rồi Adaptation. “Có loop” hoặc “có tool” không tự đủ để nhận diện Agent.</p>

Tính dự đoán được của workflow giúp tái hiện, debug và kiểm tra từng bước. Agent phù hợp khi đường giải quyết chưa biết trước nhưng kéo theo khó khăn đo lường, loop thừa và chi phí biến động. **Diễn giải.** Có thể đặt một Agent điều tra lỗi bên trong workflow: nhận issue → Agent sửa → test gate → người dùng xem diff. Gate vẫn do code kiểm, không nhường toàn quyền cho model.

</section>

<section id="chaining-routing" markdown="1">

## 3. Prompt chaining và routing

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-06/lecture06.pdf#page=14">Slide 14</a>–17 · Transcript 06:47–10:31</p>

**Prompt chaining** chia nhiệm vụ thành các bước nối tiếp; output bước trước thành input bước sau. Một **gate** kiểm điều kiện rõ ràng trước khi đi tiếp. Ví dụ nhận bug report → trích input/expected/actual → kiểm đã đủ thông tin tái hiện → đề xuất test. Nếu thiếu input thì hỏi lại, không để bước sinh patch tự đoán.

<figure class="slide-excerpt" id="slide-016">
<img src="../site/assets/images/lecture-06/slide-016.png" width="1600" height="900" loading="lazy" decoding="async" alt="Prompt chaining có gate giữa các lời gọi.">
<figcaption><span class="tag">Slide gốc · trang PDF 16</span> Prompt chaining có gate giữa các lời gọi.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=16">Mở trang PDF 16</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-016" aria-label="Phóng to slide trang 16">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo đường Pass và Fail. Gate hữu ích khi nó kiểm điều kiện quan sát được, không chỉ hỏi model trước đó có tự tin không.</p>

Lợi ích đến từ mỗi bước có mục tiêu hẹp và có thể đánh giá. Đổi lại có thêm latency, ranh giới truyền dữ liệu và khả năng lỗi đầu chuỗi lan đi. Không nên tách một việc đơn giản thành năm calls chỉ để có nhiều khối trong sơ đồ.

**Routing** phân loại input và chuyển sang model, prompt hoặc workflow thích hợp. Ticket “CSV bị lỗi dấu phẩy” có thể đi tới luồng serializer; “không có quyền export” tới kiểm authorization. Router cũng có thể phân phối theo độ khó, nhưng kết quả “dễ” sai có thể đưa vấn đề khó sang model thiếu năng lực.

<figure class="slide-excerpt" id="slide-017">
<img src="../site/assets/images/lecture-06/slide-017.png" width="1600" height="900" loading="lazy" decoding="async" alt="Router chọn một nhánh phù hợp thay vì chạy mọi nhánh.">
<figcaption><span class="tag">Slide gốc · trang PDF 17</span> Router chọn một nhánh phù hợp thay vì chạy mọi nhánh.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=17">Mở trang PDF 17</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-017" aria-label="Phóng to slide trang 17">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Nhìn điểm rẽ sau Router. Cần đo độ đúng routing và chất lượng toàn pipeline; downstream tốt không cứu được một nhánh chọn sai hoàn toàn.</p>

**Diễn giải.** Router cần đầu ra “chưa chắc” hoặc fallback. Eval có thể dùng bảng nhầm lẫn theo loại bug và các case kết hợp. Nếu bug vừa mất dấu vừa sai authorization, phân loại một nhãn cứng có thể bỏ một phần yêu cầu. Vì vậy routing là chính sách điều khiển, không chỉ là tên classifier.

</section>

<section id="parallel-workers" markdown="1">

## 4. Parallelization và orchestrator–workers

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-06/lecture06.pdf#page=18">Slide 18</a>–19 · Transcript 10:37–13:16</p>

**Parallelization** có hai hình thức đáng phân biệt. **Sectioning** chia các phần độc lập: kiểm Unicode và kiểm CSV quoting có thể điều tra riêng. **Voting** giải cùng vấn đề nhiều lần rồi tổng hợp đáp án. Sectioning tạo tính bổ sung; voting tìm sự nhất quán giữa các mẫu.

<figure class="slide-excerpt" id="slide-018">
<img src="../site/assets/images/lecture-06/slide-018.png" width="1600" height="900" loading="lazy" decoding="async" alt="Các nhánh độc lập hội tụ ở aggregator.">
<figcaption><span class="tag">Slide gốc · trang PDF 18</span> Các nhánh độc lập hội tụ ở aggregator.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=18">Mở trang PDF 18</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-018" aria-label="Phóng to slide trang 18">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Hỏi mỗi nhánh làm một phần khác hay cùng trả lời một câu. Aggregator phải giữ được bất đồng có ý nghĩa, không chỉ ghép văn bản.</p>

**Diễn giải.** Nếu các nhánh chạy lần lượt mất 4, 6 và 3 giây, lý tưởng chạy song song mất khoảng 6 giây cộng thời gian tổng hợp, thay vì 13 giây. Đây là số giả định. Token tổng có thể tăng dù wall-clock time giảm. Khi branches cùng sửa một hàm, chúng không còn độc lập; chạy song song có thể tốn thêm công tích hợp.

**Orchestrator–workers** dùng LLM phân rã công việc động và giao các phần cho workers. Số hoặc loại subtasks được quyết định theo input. Khác với ba nhánh cố định của sectioning, orchestrator có thể phát hiện cần kiểm thêm code path cho export nhiều ngôn ngữ.

<figure class="slide-excerpt" id="slide-019">
<img src="../site/assets/images/lecture-06/slide-019.png" width="1600" height="900" loading="lazy" decoding="async" alt="Orchestrator tạo nhiệm vụ và synthesizer tích hợp kết quả.">
<figcaption><span class="tag">Slide gốc · trang PDF 19</span> Orchestrator tạo nhiệm vụ và synthesizer tích hợp kết quả.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=19">Mở trang PDF 19</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-019" aria-label="Phóng to slide trang 19">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo hai phía của workers: chia việc ở đầu và tổng hợp ở cuối đều có thể thành bottleneck. Nhiều workers không tự làm chất lượng tăng.</p>

Worker có thể chỉ là một LLM call, hoặc có vòng lặp tool riêng. Khi mỗi worker là Agent có context và mục tiêu riêng, ta tiến tới thiết kế multi-agent ở [Lecture 8](lecture-08.md). Ranh giới thuật ngữ không hoàn toàn cứng; điều cần ghi rõ là worker được quyền làm gì, nhận context nào và trả artifact nào.

</section>

<section id="evaluator" markdown="1">

## 5. Evaluator–optimizer cần feedback đáng tin

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-06/lecture06.pdf#page=20">Slide 20</a>–21 · Transcript 13:23–14:51</p>

Generator sinh output; evaluator đánh giá và gửi feedback; generator sửa cho tới khi đạt hoặc hết giới hạn. Ba điều kiện thực tế: có tiêu chí diễn đạt rõ; evaluator có khả năng đánh giá tiêu chí ấy; generator có thể dùng feedback để cải thiện.

<figure class="slide-excerpt" id="slide-020">
<img src="../site/assets/images/lecture-06/slide-020.png" width="1600" height="900" loading="lazy" decoding="async" alt="Vòng generator–evaluator có nhánh accept và rejected + feedback.">
<figcaption><span class="tag">Slide gốc · trang PDF 20</span> Vòng generator–evaluator có nhánh accept và rejected + feedback.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=20">Mở trang PDF 20</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-020" aria-label="Phóng to slide trang 20">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Xác định tín hiệu khiến loop dừng. Thêm evaluator không hữu ích nếu nó chỉ nói “hãy làm tốt hơn” mà không chỉ lỗi có thể sửa.</p>

**Diễn giải.** Với CSV, feedback `test_quote_comma: expected "a,b", got a,b` hữu ích hơn “code có vẻ chưa hoàn chỉnh”. Có thể dùng test runner như evaluator cho hành vi xác định; người đọc thật cho tiêu chí dễ dùng; model cho nhận xét cấu trúc. Không nên gom mọi loại chất lượng vào một điểm model tự cho.

Cần số vòng tối đa, phát hiện không tiến bộ và lưu candidate tốt nhất đã được xác minh. Nếu feedback nhiễu, loop có thể sửa đáp án đúng thành sai. Một model đóng cả hai vai không tạo ra hai nguồn bằng chứng độc lập; dùng model khác cũng chưa xóa lỗi tương quan.

**Nghiên cứu bổ sung.** [Building effective agents, Anthropic, 2024](https://www.anthropic.com/research/building-effective-agents) là nguồn taxonomy năm workflow trong slide, khuyến khích dùng patterns theo bài toán. Tài liệu này có lịch sử cập nhật; bài học dùng taxonomy, không coi danh sách framework ở trang hiện tại là khuyến nghị phải cài.

</section>

<section id="storm" markdown="1">

## 6. STORM: ghép patterns để nghiên cứu trước khi viết

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-06/lecture06.pdf#page=22">Slide 22</a>–25 · Transcript 14:57–25:11</p>

STORM tổ chức giai đoạn trước khi viết bài dài: xem bài liên quan, tạo các góc nhìn, cho writer đặt câu hỏi tới expert trả lời dựa trên nguồn, gom đối thoại và nguồn để xây outline. Một nhánh có thể sinh draft outline trực tiếp, rồi được refine bằng nghiên cứu đã thu thập.

<figure class="slide-excerpt" id="slide-024">
<img src="../site/assets/images/lecture-06/slide-024.png" width="1600" height="900" loading="lazy" decoding="async" alt="STORM được chú giải bằng các workflow patterns.">
<figcaption><span class="tag">Slide gốc · trang PDF 24</span> STORM được chú giải bằng các workflow patterns.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=24">Mở trang PDF 24</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-024" aria-label="Phóng to slide trang 24">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc Topic → perspectives → question/answer grounded bằng search → outline. Chữ “Approximately” nhắc rằng vòng hỏi đáp không hoàn toàn đồng nhất evaluator–optimizer.</p>

Các góc nhìn có thể được tạo động, gần orchestrator–workers. Các cuộc khảo sát theo góc nhìn chạy độc lập, gần parallelization. Chuyển từ topic sang research rồi outline là chaining. Vòng hỏi–đáp chỉ tương tự evaluator–optimizer ở chỗ có feedback; mục tiêu trực tiếp là thu thông tin, không nhất thiết sửa một output theo rubric.

**Diễn giải.** Nếu viết hướng dẫn CSV, góc nhìn có thể là người dùng bảng tính, tác giả thư viện và người vận hành hệ thống. Ba góc nhìn cần nguồn và câu hỏi khác nhau. Tuy vậy nhiều góc nhìn dùng cùng một trang sai không tạo ra bằng chứng độc lập. Q&A trong transcript đặt câu hỏi về độ sâu không đều giữa các cuộc hội thoại và năng lực model tổng hợp; đó là giới hạn thật của thiết kế.

[Abstract STORM, Shao và cộng sự, v2 năm 2024](https://arxiv.org/abs/2402.14207v2) nhấn mạnh research đa góc nhìn và outline trước viết, đồng thời nêu source bias và liên hệ quá mức giữa facts. Bài học không tái lập FreshWiki hoặc xác nhận các điểm số trên slide.

</section>

<section id="archon" markdown="1">

## 7. Archon: tìm kiếm kiến trúc thay vì chọn bằng trực giác

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-06/lecture06.pdf#page=26">Slide 26</a>–30 · Transcript 25:13–33:30</p>

Archon coi workflow là một không gian cấu hình: có model nào, inference budget bao nhiêu, nhiệm vụ đánh giá là gì, ghép các khối theo cách nào. Bộ tìm kiếm đề xuất kiến trúc, đo trên tập nhiệm vụ mục tiêu rồi lặp để chọn cấu hình tốt trong budget.

<figure class="slide-excerpt" id="slide-026">
<img src="../site/assets/images/lecture-06/slide-026.png" width="1600" height="900" loading="lazy" decoding="async" alt="Đầu vào benchmark, budget, models và techniques; đầu ra workflow.">
<figcaption><span class="tag">Slide gốc · trang PDF 26</span> Đầu vào benchmark, budget, models và techniques; đầu ra workflow.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=26">Mở trang PDF 26</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-026" aria-label="Phóng to slide trang 26">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Phân biệt vòng tối ưu kiến trúc bên ngoài với workflow chạy cho một query bên trong. Chi phí tìm kiến trúc cũng là compute.</p>

Các khối gồm generator tạo candidates; critic nêu điểm mạnh/yếu; ranker sắp xếp; fuser kết hợp; verifier đánh giá và sửa; unit-test generator/evaluator tạo và chấm tiêu chí. Từ “unit test” trong hệ này có thể là yêu cầu đánh giá ngôn ngữ, không nhất thiết một test thực thi được như `pytest`.

<figure class="slide-excerpt" id="slide-028">
<img src="../site/assets/images/lecture-06/slide-028.png" width="1600" height="900" loading="lazy" decoding="async" alt="Một kiến trúc Archon kết hợp nhiều generators, critic, ranker, fusers và verifier.">
<figcaption><span class="tag">Slide gốc · trang PDF 28</span> Một kiến trúc Archon kết hợp nhiều generators, critic, ranker, fusers và verifier.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=28">Mở trang PDF 28</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-028" aria-label="Phóng to slide trang 28">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc từ trái sang phải. Năm samples mỗi generator tăng độ đa dạng ứng viên nhưng cũng tăng chi phí; fusion sau ranking không nhất thiết gom theo model gốc.</p>

**Diễn giải.** Nếu optimize CSV assistant trên 20 bugs quen thuộc rồi chỉ báo điểm trên chính 20 bugs ấy, có thể overfit kiến trúc. Cần tập validation cho search và test giữ riêng; ghi cả cost, latency, success, số calls và những task thất bại. Có thêm budget không bảo đảm hệ tối ưu cho mọi domain.

[Abstract Archon, Saad-Falcon và cộng sự, v6 năm 2025](https://arxiv.org/abs/2409.15254v6) xác nhận mục tiêu chọn model/techniques theo compute budget và benchmarks. Không dùng model cũ trên slide làm bảng xếp hạng hiện hành. Như lời giảng 32:37, sơ đồ không phải khuyến cáo mọi bài toán số học phải dùng pipeline phức tạp này.

</section>

<section id="react" markdown="1">

## 8. ReAct: observations làm thay đổi hành động tiếp theo

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-06/lecture06.pdf#page=31">Slide 31</a>–36 · Transcript 33:42–37:38</p>

**ReAct** kết hợp reasoning và action trong một trajectory có observations. Reasoning chỉ ra cần kiểm gì; action lấy thông tin hay tác động môi trường; observation cung cấp dữ liệu để sửa quyết định. Điểm quan trọng là mô hình có thể đổi hướng sau feedback thật.

<figure class="slide-excerpt" id="slide-034">
<img src="../site/assets/images/lecture-06/slide-034.png" width="1600" height="900" loading="lazy" decoding="async" alt="So sánh trả lời thẳng, reasoning-only, action-only và ReAct.">
<figcaption><span class="tag">Slide gốc · trang PDF 34</span> So sánh trả lời thẳng, reasoning-only, action-only và ReAct.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=34">Mở trang PDF 34</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-034" aria-label="Phóng to slide trang 34">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo cột ReAct: kết quả search chưa đủ thì đổi query cụ thể hơn. Không chép đáp án cuối mà bỏ qua observation làm thay đổi hướng tìm.</p>

**Diễn giải.** Với CSV: đọc failing fixture → nghi vấn quote dấu phẩy → xem serializer → phát hiện tự nối chuỗi → sửa dùng quy tắc escape → chạy test → thấy Unicode còn lỗi → kiểm encoding. Không nên viết một chuỗi “đã hiểu/đã sửa/đã test” rồi coi đó là observation; log test runner mới là bằng chứng thực thi.

<figure class="slide-excerpt" id="slide-035">
<img src="../site/assets/images/lecture-06/slide-035.png" width="1600" height="900" loading="lazy" decoding="async" alt="Kết quả prompting và fine-tuning ReAct trong thiết lập HotpotQA lịch sử.">
<figcaption><span class="tag">Slide gốc · trang PDF 35</span> Kết quả prompting và fine-tuning ReAct trong thiết lập HotpotQA lịch sử.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=35">Mở trang PDF 35</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-035" aria-label="Phóng to slide trang 35">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc hai panel riêng. Chất lượng phụ thuộc model và cách huấn luyện; một trace mẫu đẹp không chứng minh prompting luôn thắng.</p>

Reasoning trong mô tả phương pháp không yêu cầu sản phẩm phải hiển thị hidden reasoning của model. Để debug hệ thống, có thể ghi mục tiêu bước, tool calls, evidence và quyết định ngắn gọn. Điều kiện dừng của harness cần bao gồm budget và failure, dù model có quyền đề xuất kết thúc.

</section>

<section id="reflexion" markdown="1">

## 9. Reflexion và CRITIC: sửa sai dựa trên feedback nào?

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-06/lecture06.pdf#page=37">Slide 37</a>–42 · Transcript 37:47–45:18</p>

**Reflexion** bổ sung một vòng qua nhiều lần thử. Actor tạo trajectory; evaluator đánh giá; self-reflection tạo bài học bằng ngôn ngữ; kinh nghiệm đó vào context cho lần sau. Đây là cập nhật thông tin đầu vào, không mặc nhiên là gradient training hay cập nhật model weights.

<figure class="slide-excerpt" id="slide-038">
<img src="../site/assets/images/lecture-06/slide-038.png" width="1600" height="900" loading="lazy" decoding="async" alt="Actor, evaluator và self-reflection tạo memory cho lần thử sau.">
<figcaption><span class="tag">Slide gốc · trang PDF 38</span> Actor, evaluator và self-reflection tạo memory cho lần thử sau.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=38">Mở trang PDF 38</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-038" aria-label="Phóng to slide trang 38">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Bắt đầu ở actor phía dưới, đi qua environment feedback rồi experience. Phân biệt trajectory gốc với phần phản tư được suy ra.</p>

Ví dụ coding trong lời giảng kiểm chuỗi dấu ngoặc: chỉ so tổng số mở/đóng bỏ sót trường hợp thứ tự sai. Test thất bại chỉ ra lỗi; reflection hữu ích là quy tắc “kiểm balance ở từng prefix, không chỉ tổng cuối”. Chỉ chép lại toàn bộ code thất bại thường kém cô đọng và khó tái sử dụng hơn một bài học có căn cứ.

<figure class="slide-excerpt" id="slide-040">
<img src="../site/assets/images/lecture-06/slide-040.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ablation phân biệt nhớ trajectory với nhớ thêm reflection.">
<figcaption><span class="tag">Slide gốc · trang PDF 40</span> Ablation phân biệt nhớ trajectory với nhớ thêm reflection.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=40">Mở trang PDF 40</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-040" aria-label="Phóng to slide trang 40">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Trục ngang là số lần thử, không phải training epochs. Sự cải thiện thuộc task và thiết lập nghiên cứu, không bảo đảm mọi self-reflection loop đều tốt.</p>

### Tự phản biện có thể làm kết quả tệ hơn

<figure class="slide-excerpt" id="slide-041">
<img src="../site/assets/images/lecture-06/slide-041.png" width="1600" height="900" loading="lazy" decoding="async" alt="Kết quả lịch sử về intrinsic self-correction và giới hạn.">
<figcaption><span class="tag">Slide gốc · trang PDF 41</span> Kết quả lịch sử về intrinsic self-correction và giới hạn.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=41">Mở trang PDF 41</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-041" aria-label="Phóng to slide trang 41">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Phân biệt model tự phê bình không có dữ liệu mới với việc dùng unit tests hoặc nguồn ngoài. Không biến tiêu đề paper thành định luật cho mọi model tương lai.</p>

Nếu evaluator không có evidence mới, nó có thể bị thuyết phục bởi cùng lập luận sai. Lời giảng nhắc reasoning models có thể đã học một số hành vi self-correction; đó là lý do làm ablation, không phải lý do mặc định bỏ hoặc thêm reflection trong mọi harness.

**CRITIC** cho verifier dùng tools như search hoặc code interpreter để kiểm output rồi sửa. Tín hiệu bên ngoài giúp đánh giá thoát khỏi vòng tự đồng ý. Tuy vậy tool sai hoặc test thiếu vẫn làm verifier sai.

<figure class="slide-excerpt" id="slide-042">
<img src="../site/assets/images/lecture-06/slide-042.png" width="1600" height="900" loading="lazy" decoding="async" alt="CRITIC nối critic với external tools để kiểm và sửa output.">
<figcaption><span class="tag">Slide gốc · trang PDF 42</span> CRITIC nối critic với external tools để kiểm và sửa output.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=42">Mở trang PDF 42</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-042" aria-label="Phóng to slide trang 42">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo nhánh Verify tới tools. Dòng attribution trên slide trùng liên kết của paper self-correction ở trang trước; không dùng liên kết đó để khẳng định đã truy nguyên paper CRITIC.</p>

**Diễn giải.** Với CSV, so ba cấu hình trên cùng tập bugs: Agent sửa một lần; Agent tự critique không tools; Agent đọc test failures rồi sửa. Giữ model, task, tổng budget có thể so sánh và chấm bằng tests giữ riêng. Nếu tự critique tốn thêm tokens mà success không tăng, chưa có lý do kỹ thuật để giữ nó.

</section>

<section id="codeact" markdown="1">

## 10. CodeAct: dùng code làm hành động

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-06/lecture06.pdf#page=43">Slide 43</a>–46 · Transcript 45:29–49:08</p>

Một action không nhất thiết chỉ là một function call đơn lẻ. CodeAct để model viết code có vòng lặp, biến và lời gọi các functions được cung cấp. Chương trình có thể phối hợp nhiều bước mà không gọi lại LLM giữa mọi phép toán.

<figure class="slide-excerpt" id="slide-044">
<img src="../site/assets/images/lecture-06/slide-044.png" width="1600" height="900" loading="lazy" decoding="async" alt="Cùng một nhiệm vụ được thực hiện bằng nhiều text/JSON actions.">
<figcaption><span class="tag">Slide gốc · trang PDF 44</span> Cùng một nhiệm vụ được thực hiện bằng nhiều text/JSON actions.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=44">Mở trang PDF 44</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-044" aria-label="Phóng to slide trang 44">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc các lần lookup, convert, tax. Mỗi bước cần model quay lại tạo action tiếp theo làm số turns tăng.</p>

<figure class="slide-excerpt" id="slide-045">
<img src="../site/assets/images/lecture-06/slide-045.png" width="1600" height="900" loading="lazy" decoding="async" alt="Code action dùng loop và min để tổ chức cả phép so sánh.">
<figcaption><span class="tag">Slide gốc · trang PDF 45</span> Code action dùng loop và min để tổ chức cả phép so sánh.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=45">Mở trang PDF 45</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-045" aria-label="Phóng to slide trang 45">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đối chiếu cùng input với hình trước. Một lượt thực thi code có thể gọi nhiều functions; ít model turns không đồng nghĩa ít external operations.</p>

**Diễn giải.** Có thể sinh script duyệt các fixtures CSV, parse lại output rồi so trường. Code thuận lợi khi thao tác lặp, biến đổi dữ liệu và kết quả có thể kiểm tự động. Khi môi trường bất ngờ trả dạng khác, Agent vẫn cần đọc observation và sửa chương trình; CodeAct không loại bỏ vòng ReAct ở cấp cao hơn.

<figure class="slide-excerpt" id="slide-046">
<img src="../site/assets/images/lecture-06/slide-046.png" width="1600" height="900" loading="lazy" decoding="async" alt="Success rate và số interaction turns của code/text/JSON actions.">
<figcaption><span class="tag">Slide gốc · trang PDF 46</span> Success rate và số interaction turns của code/text/JSON actions.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=46">Mở trang PDF 46</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-046" aria-label="Phóng to slide trang 46">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc hai trục với hai đơn vị khác nhau. Ít turns chưa đủ tính tổng latency, số API calls, sandbox startup hoặc chi phí model.</p>

Sinh code tạo không gian hành động rộng hơn một schema hẹp. Executor cần xác định file/network/process nào được dùng, timeout, tài nguyên và cách thu lỗi. Những kiểm soát này thuộc harness/môi trường; code đúng cú pháp không chứng minh chỉ làm việc được giao. Không chạy đoạn code mẫu từ tài liệu chỉ vì model giải thích nó có vẻ hợp lý.

</section>

<section id="planning" markdown="1">

## 11. Plan-then-execute: biết dependency trước khi chạy

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-06/lecture06.pdf#page=47">Slide 47</a>–54 · Transcript 49:12–55:32</p>

**ReWOO — Reasoning WithOut Observation** tách planner, worker và solver. Planner tạo kế hoạch với tham chiếu tới kết quả tương lai như `E1`, `E2`; worker chạy và thay tham chiếu bằng output thật; solver dùng các evidence để trả lời. “Without Observation” nói về giai đoạn lập kế hoạch, không có nghĩa toàn hệ thống không bao giờ đọc kết quả.

<figure class="slide-excerpt" id="slide-048">
<img src="../site/assets/images/lecture-06/slide-048.png" width="1600" height="900" loading="lazy" decoding="async" alt="Planner viết steps và biến evidence trước; worker chạy; solver tổng hợp.">
<figcaption><span class="tag">Slide gốc · trang PDF 48</span> Planner viết steps và biến evidence trước; worker chạy; solver tổng hợp.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=48">Mở trang PDF 48</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-048" aria-label="Phóng to slide trang 48">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo E1 sang các bước phụ thuộc. Bước lookup bằng LLM vẫn có thể tồn tại trong kế hoạch; không nên hiểu rằng execution luôn hoàn toàn không có LLM.</p>

**LLMCompiler** biểu diễn tasks thành DAG — đồ thị có hướng không có chu trình. Các nút sẵn sàng khi dependency đã có output; các nhánh độc lập chạy song song. Khi kết quả không đủ, vòng điều khiển có thể replan. Không phải mọi nút DAG được phép chạy cùng lúc.

<figure class="slide-excerpt" id="slide-050">
<img src="../site/assets/images/lecture-06/slide-050.png" width="1600" height="900" loading="lazy" decoding="async" alt="Planner, task fetching unit và executor trong LLMCompiler.">
<figcaption><span class="tag">Slide gốc · trang PDF 50</span> Planner, task fetching unit và executor trong LLMCompiler.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=50">Mở trang PDF 50</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-050" aria-label="Phóng to slide trang 50">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Hai search độc lập có thể bắt đầu cùng lúc, nhưng phép toán dùng kết quả cả hai phải chờ. Replanning là vòng ngoài của một kế hoạch.</p>

**Diễn giải.** Trong CSV assistant, “đọc tài liệu API” và “chạy test hiện có” có thể độc lập; “sửa hàm dựa trên failure” phải chờ. Nếu nhiệm vụ là tìm file chưa biết ở đâu, kế hoạch chi tiết quá sớm có thể sai. ReAct thích hợp cho exploration; plan-then-execute thích hợp cho dependency tương đối rõ. Có thể khám phá trước rồi compile phần lặp thành script.

Chi phí cần tính cả planning, replay context và bước thất bại. Chú giải performance trong slide là các thiết lập lịch sử. Nhận định các hướng này bị code generation “superseded” trong lời giảng là quan điểm về thực hành, không phải bằng chứng rằng DAG scheduling hết giá trị.

</section>

<section id="context" markdown="1">

## 12. Context engineering: tập trung và giữ liên tục

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-06/lecture06.pdf#page=55">Slide 55</a>–61 · Transcript 55:48–59:04</p>

Prompt engineering chủ yếu viết chỉ thị cho một call. Context engineering chọn toàn bộ thông tin model nhìn thấy ở mỗi call: chỉ thị, tools, tài liệu, memory và lịch sử. Hai nguyên tắc trong bài là **focus** — giữ thứ cần cho bước hiện tại; **continuity** — bảo toàn mục tiêu, giới hạn, quyết định và tiến độ.

<figure class="slide-excerpt" id="slide-057">
<img src="../site/assets/images/lecture-06/slide-057.png" width="1600" height="900" loading="lazy" decoding="async" alt="Nhiều nguồn context phải được chọn vào cửa sổ hữu hạn.">
<figcaption><span class="tag">Slide gốc · trang PDF 57</span> Nhiều nguồn context phải được chọn vào cửa sổ hữu hạn.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=57">Mở trang PDF 57</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-057" aria-label="Phóng to slide trang 57">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc các loại dữ liệu ở bên phải. Có chỗ trong context không có nghĩa mọi dữ liệu đều có ích hoặc cùng mức tin cậy.</p>

**Diễn giải.** Tóm tắt “đang sửa CSV” ngắn nhưng không đủ giữ “không thay API công khai”. Ngược lại 2.000 dòng log test lặp có thể không thêm thông tin cần thiết. Tối ưu không phải làm context ngắn nhất, mà giữ thông tin giúp hành động đúng trong budget.

Chỉnh prefix thường xuyên có thể giảm KV/prompt-cache reuse. Không phải mọi thay đổi làm mất toàn bộ cache: phạm vi ảnh hưởng phụ thuộc vị trí thay đổi và cơ chế serving. Vì vậy cần đo chi phí thực tế, giữ phần ổn định khi phù hợp, không hy sinh yêu cầu quan trọng chỉ để bảo toàn cache.

</section>

<section id="event-log" markdown="1">

## 13. Persistent event log và memory offloading

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-06/lecture06.pdf#page=62">Slide 62</a>–64 · Transcript 59:11–1:03:17</p>

**Event log** giữ lịch sử sự kiện hệ thống; **model context** là một bản dựng có chọn lọc từ log. Hai thứ này không cần giống nhau. OpenHands trong bài lưu messages/actions/observations rồi lọc, nhóm và chuyển chúng thành input của model ở mỗi lượt.

<figure class="slide-excerpt" id="slide-062">
<img src="../site/assets/images/lecture-06/slide-062.png" width="1600" height="900" loading="lazy" decoding="async" alt="OpenHands đặt event stream giữa người dùng, Agent và runtime.">
<figcaption><span class="tag">Slide gốc · trang PDF 62</span> OpenHands đặt event stream giữa người dùng, Agent và runtime.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=62">Mở trang PDF 62</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-062" aria-label="Phóng to slide trang 62">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo action từ Agent tới runtime rồi observation quay về stream. Event stream là lớp ghi nhận, không tự bảo đảm tool execution thành công.</p>

<figure class="slide-excerpt" id="slide-063">
<img src="../site/assets/images/lecture-06/slide-063.png" width="1600" height="900" loading="lazy" decoding="async" alt="Event list → filter → group → messages → LLM input.">
<figcaption><span class="tag">Slide gốc · trang PDF 63</span> Event list → filter → group → messages → LLM input.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=63">Mở trang PDF 63</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-063" aria-label="Phóng to slide trang 63">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Nhìn đoạn chuyển đổi trước LLM input: có thể mask/tóm tắt ở bản dựng mà không sửa sự kiện gốc.</p>

**Diễn giải.** Log cho CSV có thể giữ event `test_failed` với artifact ID của output đầy đủ. Context hiện tại chỉ chứa tên test, expected/actual và đường dẫn log. Khi cần, Agent đọc lại artifact. Append-only hữu ích cho audit và replay; log vẫn cần chính sách retention và xử lý dữ liệu nhạy cảm, không phải nghĩa vụ lưu mọi thứ mãi mãi.

**Memory offloading** ghi facts, procedures hoặc tiến độ ra nơi lưu bền để có thể bỏ khỏi active context. Để hữu ích, phải có cách tìm và đọc lại. Ghi file rồi không lưu tên/metadata cho retrieval có thể chỉ chuyển việc quên sang chỗ khác.

<figure class="slide-excerpt" id="slide-064">
<img src="../site/assets/images/lecture-06/slide-064.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ví dụ MemGPT lưu thông tin ngoài context rồi tra lại khi cần.">
<figcaption><span class="tag">Slide gốc · trang PDF 64</span> Ví dụ MemGPT lưu thông tin ngoài context rồi tra lại khi cần.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=64">Mở trang PDF 64</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-064" aria-label="Phóng to slide trang 64">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo thao tác ghi và search ở hai phía. Fact lưu lại phải có nguồn và cập nhật khi hoàn cảnh thay đổi.</p>

</section>

<section id="compaction" markdown="1">

## 14. Compaction và observation masking thay đổi gì?

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-06/lecture06.pdf#page=65">Slide 65</a>–68 · Transcript 1:03:25–1:07:24</p>

**Compaction** dùng bản tóm tắt thay cho một phần lịch sử. Các turns gần có thể giữ nguyên; turns cũ được nén. Chất lượng summary quyết định continuity. Có thể compaction bằng một call đơn giản hoặc một quá trình dùng tools để kiểm trạng thái; phương án sau cũng có cost/latency riêng.

<figure class="slide-excerpt" id="slide-065">
<img src="../site/assets/images/lecture-06/slide-065.png" width="1600" height="900" loading="lazy" decoding="async" alt="Summary thay nhiều reasoning–action–observation turns cũ.">
<figcaption><span class="tag">Slide gốc · trang PDF 65</span> Summary thay nhiều reasoning–action–observation turns cũ.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=65">Mở trang PDF 65</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-065" aria-label="Phóng to slide trang 65">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> So hai cột và chỉ ra phần nào còn verbatim. Tóm tắt không được biến “test chưa chạy” thành “test đã đạt”.</p>

**Diễn giải.** Summary tốt cho CSV giữ: yêu cầu bất biến; file/hàm đã sửa; tests đã chạy kèm kết quả; failures còn lại; giả thuyết bị bác; artifact IDs để đọc thêm. Ghi riêng “dự định thêm test” và “đã chạy test” để model sau không kế thừa một sự chắc chắn giả.

**Observation masking** bỏ hoặc rút gọn output tool cũ trong context dựng lại, giữ cấu trúc action và các observation gần. Nó có thể làm hoàn toàn bằng code, tránh thêm call tóm tắt. Nhưng nếu output cũ chứa evidence duy nhất thì cần giữ bản đầy đủ ở log và một handle truy lại.

<figure class="slide-excerpt" id="slide-067">
<img src="../site/assets/images/lecture-06/slide-067.png" width="1600" height="900" loading="lazy" decoding="async" alt="So raw history, masking observations và LLM summary.">
<figcaption><span class="tag">Slide gốc · trang PDF 67</span> So raw history, masking observations và LLM summary.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=67">Mở trang PDF 67</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-067" aria-label="Phóng to slide trang 67">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Trong cột giữa, phần observations bị thay bởi mask; không phải mọi message đều bị xóa. Khi API yêu cầu tool-call/result pairing, bản dựng vẫn phải hợp lệ.</p>

<figure class="slide-excerpt" id="slide-068">
<img src="../site/assets/images/lecture-06/slide-068.png" width="1600" height="900" loading="lazy" decoding="async" alt="Trade-off solve rate và instance cost giữa các chiến lược.">
<figcaption><span class="tag">Slide gốc · trang PDF 68</span> Trade-off solve rate và instance cost giữa các chiến lược.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=68">Mở trang PDF 68</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-068" aria-label="Phóng to slide trang 68">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Trục ngang là cost, trục dọc là solve rate; so trong từng model. Một điểm tốt trong plot không chứng minh masking tối ưu cho mọi loại Agent.</p>

**Nghiên cứu bổ sung.** [The Complexity Trap, Lindenbauer và cộng sự, v3 năm 2025](https://arxiv.org/abs/2508.21433v3) so masking và summarization trong SWE-agent/SWE-bench Verified, có probe OpenHands. Phạm vi này hẹp hơn mọi nhiệm vụ coding, math và chatbot; bài giảng có đoạn mô tả rộng hơn. Kết luận nên là thử baseline masking đơn giản trước khi mặc định thêm summarizer, rồi đo trên task của mình.

</section>

<section id="isolation" markdown="1">

## 15. Context isolation và progressive disclosure

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-06/lecture06.pdf#page=69">Slide 69</a>–75 · Transcript 1:07:30–1:11:16</p>

**Context isolation** cho một subtask cửa sổ context riêng. Một worker có thể đọc nhiều log Unicode rồi chỉ trả về nguyên nhân, evidence và đề xuất thay đổi. Main Agent không phải mang toàn bộ log đó trong mọi call.

<figure class="slide-excerpt" id="slide-069">
<img src="../site/assets/images/lecture-06/slide-069.png" width="1600" height="900" loading="lazy" decoding="async" alt="Các Agent có context riêng và báo cáo về kế hoạch chung.">
<figcaption><span class="tag">Slide gốc · trang PDF 69</span> Các Agent có context riêng và báo cáo về kế hoạch chung.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=69">Mở trang PDF 69</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-069" aria-label="Phóng to slide trang 69">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Nhìn hai vùng nét đứt. Isolation giảm context lẫn nhau nhưng có thể làm handoff mất chi tiết; cần artifact và evidence thay vì chỉ kết luận.</p>

**Progressive disclosure** chỉ đưa mô tả ngắn của khả năng/skill ở đầu; tải chỉ dẫn chi tiết khi cần. Ví dụ catalog nói có skill “kiểm CSV compatibility”; Agent đọc skill khi xử lý file CSV. Không cần nạp toàn bộ hướng dẫn PDF, spreadsheet, database và UI cùng lúc.

<figure class="slide-excerpt" id="slide-070">
<img src="../site/assets/images/lecture-06/slide-070.png" width="1600" height="900" loading="lazy" decoding="async" alt="Skill metadata được thấy trước, nội dung chi tiết được tải theo nhu cầu.">
<figcaption><span class="tag">Slide gốc · trang PDF 70</span> Skill metadata được thấy trước, nội dung chi tiết được tải theo nhu cầu.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=70">Mở trang PDF 70</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-070" aria-label="Phóng to slide trang 70">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Phân biệt phần name/description với hướng dẫn dài bên dưới. Metadata phải đủ để biết khi nào cần đọc skill.</p>

Q&A 1:09:47–1:10:12 phân biệt **skill** với **tool**: skill cung cấp kiến thức/quy trình vào context; tool thực thi một khả năng qua interface. Skill có thể chỉ cách dùng nhiều tools hoặc kèm script, nhưng đọc skill chưa làm script chạy. Các patterns tương thích: event log → mask old outputs → offload facts → compact history → đọc skill đúng lúc.

**Diễn giải.** Một report worker hữu ích gồm `finding`, `evidence_ids`, `scope`, `uncertainties`, `suggested_next_step`. Chỉ gửi “Unicode đã ổn” không cho main Agent biết có kiểm round-trip qua spreadsheet chưa. Isolation cần cân bằng mức cô đọng với khả năng kiểm lại.

</section>

<section id="pi" markdown="1">

## 16. Case study Pi: ít thành phần, quyết định vẫn rõ ràng

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-06/lecture06.pdf#page=76">Slide 76</a>–83 · Transcript 1:12:07–1:16:23</p>

Pi được bài giảng dùng làm ví dụ minimal harness có thể mở rộng: loop ReAct, một nhóm tools mặc định nhỏ, session dạng cây, chuyển event history thành input, progressive disclosure qua skills và compaction. Model có thể dùng bash để viết script lớn, nên interface nhỏ không đồng nghĩa năng lực hành động nhỏ.

<figure class="slide-excerpt" id="slide-079">
<img src="../site/assets/images/lecture-06/slide-079.png" width="1600" height="900" loading="lazy" decoding="async" alt="Các tools trong Pi và nhóm được bật mặc định theo mô tả bài giảng.">
<figcaption><span class="tag">Slide gốc · trang PDF 79</span> Các tools trong Pi và nhóm được bật mặc định theo mô tả bài giảng.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=79">Mở trang PDF 79</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-079" aria-label="Phóng to slide trang 79">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc bảng và phần chú thích riêng. Danh sách có cả tools tùy chọn; không suy ra tất cả đều được bật ở mọi cấu hình hoặc phiên bản.</p>

<figure class="slide-excerpt" id="slide-080">
<img src="../site/assets/images/lecture-06/slide-080.png" width="1600" height="900" loading="lazy" decoding="async" alt="Session tree cho phép tiếp tục từ một nhánh hội thoại trước.">
<figcaption><span class="tag">Slide gốc · trang PDF 80</span> Session tree cho phép tiếp tục từ một nhánh hội thoại trước.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=80">Mở trang PDF 80</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-080" aria-label="Phóng to slide trang 80">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo nút rẽ. Quay lại context cũ không tự rollback các thay đổi file hoặc side effects đã xảy ra.</p>

<figure class="slide-excerpt" id="slide-081">
<img src="../site/assets/images/lecture-06/slide-081.png" width="1600" height="900" loading="lazy" decoding="async" alt="Pi kết hợp event conversion, skills và compaction.">
<figcaption><span class="tag">Slide gốc · trang PDF 81</span> Pi kết hợp event conversion, skills và compaction.<span class="slide-credit">Trích CS329Z Lecture 6; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-06/lecture06.pdf#page=81">Mở trang PDF 81</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-081" aria-label="Phóng to slide trang 81">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc cấu trúc system → summary → messages được giữ. Một harness tối giản vẫn có nhiều quyết định quản lý context.</p>

Slide 82 và lời giảng mô tả Pi chạy với quyền process, không có permission prompts mặc định trong thiết lập được nói tới. Đây là thuộc tính cần hiểu của case study, không phải gợi ý đưa tài khoản có quyền rộng vào mọi môi trường. Môi trường thực thi, extensions và quyền OS vẫn quyết định action nào có thể xảy ra.

**Nghiên cứu bổ sung.** [Trang Pi đã đối chiếu](https://pi.dev/) mô tả minimal harness, session trees, compaction, skills và extensions. Không có version/commit đi kèm PDF; vì vậy chi tiết tools/permissions trong bài được gắn với slide và transcript, không tuyên bố đã audit phiên bản Pi hiện hành. Không cài hay chạy Pi trong lượt biên soạn này.

Q&A cuối bài gợi ý model mạnh có thể cần scaffold đơn giản, model yếu có thể hưởng lợi từ scaffold chặt hơn. Đây là giả thuyết thiết kế cần đo: harness không thể tùy ý bù mọi thiếu hụt năng lực, và model mạnh cũng cần kiểm tra thực thi phù hợp.

</section>

<section id="decision" markdown="1">

## 17. Chọn pattern bằng failure cụ thể

<p class="source-line">Diễn giải · tổng hợp các patterns của bài</p>

<div class="table-wrap" markdown="1" role="region" tabindex="0" aria-label="Bảng đối chiếu, có thể cuộn ngang">

| Triệu chứng ở CSV assistant | Thay đổi đáng thử | Bằng chứng để quyết định |
| --- | --- | --- |
| Một prompt vừa phân tích vừa sửa bỏ sót yêu cầu | Chaining với gate trích requirements | Recall yêu cầu và success trên bugs giữ riêng |
| Điều tra Unicode/quoting độc lập quá lâu | Sectioning hoặc workers | Wall-clock, token tổng, thời gian tích hợp |
| Cứ tự nói code đúng dù test fail | External verifier, feedback cụ thể | Tests thật, số vòng tới khi sửa đúng |
| Log dài che mất giới hạn API | Masking + summary giữ constraints | Constraint adherence sau nhiều turns |
| Cùng thao tác fixture lặp nhiều lần | Code action | Số model turns, số operations và kết quả |
| Worker trả kết luận không kiểm được | Artifact contract + evidence IDs | Main Agent có tái kiểm được nhận định không |

</div>

Một baseline hữu ích là single Agent với read/search/edit/test, context gọn và giới hạn rõ. Sau đó thay một thành phần ở mỗi ablation. Ghi success, lỗi mới, latency, token/cost và số lượt recovery. Không lấy một demo chạy được làm bằng chứng mọi patterns vừa thêm đều đóng góp.

</section>

<section id="tu-hoc" markdown="1">

## 18. Bài tập tự học

1. Vẽ workflow xử lý ticket CSV có chaining, routing và một gate. Đầu ra: sơ đồ có input/output từng bước và một nhánh thiếu dữ kiện.
2. Hai nhánh mất 5 và 8 giây, tổng hợp mất 2 giây. Tính latency tuần tự và song song lý tưởng. Nêu hai lý do thực tế không đạt số lý tưởng.
3. Viết reflection cho lỗi chỉ so tổng số dấu ngoặc. Đầu ra phải có counterexample và quy tắc kiểm được, không chỉ “cẩn thận hơn”.
4. Lập DAG cho read docs, run tests, sửa, run regression. Đánh dấu nút nào được chạy song song và lúc nào cần replan.
5. Một context có yêu cầu API, 500 dòng log, hai kết luận chưa kiểm và patch hiện tại. Viết bản compact tối đa 150 từ, phân biệt facts với plans và giữ handle đọc log.
6. Thiết kế ablation so summarization với observation masking. Nêu biến cần giữ cố định, metrics và một failure case riêng cho mỗi cách.

<details markdown="1">
<summary>Đáp án và rubric tự kiểm</summary>

1. Trích requirements → gate đủ input/expected/actual → router chọn serializer hoặc permission workflow. Gate fail trả yêu cầu thông tin; không tự tạo input giả rồi sửa code như đã tái hiện.
2. Tuần tự `5+8+2=15` giây; song song `max(5,8)+2=10` giây. Shared rate limits, resource contention, startup và integration đều có thể làm chậm.
3. Counterexample `)(` có số mở bằng số đóng nhưng không hợp lệ. Duyệt prefix, tăng/giảm balance; không cho balance âm, cuối cùng phải bằng 0. Chạy cả case đúng và sai để xác nhận.
4. Read docs và test trước sửa có thể độc lập. Sửa phụ thuộc observations; regression chờ patch. Replan nếu tests bộc lộ code path khác hoặc docs không khớp API đang dùng.
5. Summary phải giữ “không thay API”, file/hàm hiện tại, test nào đã chạy và kết quả, hai kết luận là giả thuyết, nơi đọc lại log. Không viết “đã sửa xong” nếu chỉ có patch chưa test.
6. Giữ model, task split, tools, giới hạn, seed/repeats và định nghĩa success; tính cả summarization cost. Failure compaction: mất constraint hoặc đổi trạng thái chưa làm thành đã làm. Failure masking: bỏ observation duy nhất cần cho bước sau. Đo cả solve rate và constraint adherence, không chỉ context length.

</details>

</section>

<section id="nguon" markdown="1">

## 19. Nguồn và nối sang Memory

Nguồn chính: [PDF 86 trang](../docs/lecture-06/lecture06.pdf), credit trên slide Diyi Yang, Michael Ryan, John Yang. Xem [source map](../notes/lecture-06/source-map.md), [research](../notes/lecture-06/research.md), [review](../notes/lecture-06/review.md). Paper được trình bày theo bài giảng trừ khi có nhãn đối chiếu bổ sung; không coi một URL trên slide là bằng chứng đã đọc full text.

[Lecture 7](lecture-07.md) đi sâu vào câu hỏi chưa giải quyết hết ở đây: lưu gì ngoài context, ghi/đọc lúc nào, cập nhật memories ra sao và đo tác dụng qua nhiều sessions.

</section>
