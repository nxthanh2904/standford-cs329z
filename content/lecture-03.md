<!-- Source of truth: edit this file, then run scripts/build_site.py. -->

<header id="dau-trang">
<div class="eyebrow">Stanford CS329Z · Lesson 3</div>
<h1>Tìm đúng bằng chứng<br>để Agent trả lời<span>RAG + Agents · Diyi Yang</span></h1>
<p class="lead">Một câu trả lời trôi chảy có thể chỉ là phỏng đoán. Retrieval-Augmented Generation đưa thông tin từ tài liệu vào quá trình sinh câu trả lời. Bài này giải thích cách chia và biểu diễn tài liệu, chọn bằng chứng, đo chất lượng tìm kiếm, rồi đưa retrieval vào vòng lặp Agent có điều kiện dừng.</p>
<div class="meta"><span>Bài giảng: Diyi Yang</span><span>Slide: 63 trang PDF</span><span>Transcript: khoảng 76 phút</span></div>
<div class="actions"><a class="button primary" href="#dinh-huong">Bắt đầu bài học</a><a class="button" href="../docs/lecture-03/lecture03.pdf">Slide gốc</a><a class="button" href="https://www.youtube.com/watch?v=psLc-46GqY0">Video gốc trên YouTube</a><button class="button js-only" id="print-page" type="button">In / Lưu PDF</button></div>
<p class="subtle">Biên soạn độc lập bằng tiếng Việt từ slide và transcript do người dùng cung cấp. Dẫn trang theo thứ tự PDF từ 1; số in trên slide có chỗ lệch. Transcript còn lỗi ASR, chưa hiệu đính audio. “Diễn giải”, “Nghiên cứu bổ sung” và “Bài tập tự học” đánh dấu phần biên soạn thêm; ví dụ không phải dữ liệu thực của khóa học.</p>
</header>

<section id="dinh-huong" markdown="1">

## 1. Học RAG bằng một câu hỏi có thể kiểm chứng

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-03/lecture03.pdf#page=4">Slide 4–9</a> · Transcript 00:00–06:36</p>

Lecture 1 đặt retrieval vào Memory và Tools; [Lecture 2](../site/lectures/lecture-02.html) giải thích vì sao context cần được lựa chọn. Lecture 3 đi vào ba câu hỏi: **tổ chức tài liệu để tìm được gì, chọn kết quả ra sao và tìm nguyên nhân khi câu trả lời sai**.

<div class="callout"><p class="callout-title"><span class="tag extra">Diễn giải</span>Cách đọc cho dev chưa chuyên AI</p><p>Hãy hình dung RAG như một luồng xử lý: tìm tài liệu → lấy nội dung → đưa cho mô hình → kiểm câu trả lời. <strong>Query</strong> là câu truy vấn; <strong>corpus</strong> là kho tài liệu; <strong>chunk/passage</strong> là phần hoặc đoạn tài liệu được xử lý. <strong>Index</strong> là cấu trúc dữ liệu phục vụ tìm kiếm; <strong>candidate</strong> là kết quả ứng viên để chấm tiếp. <strong>Evidence</strong> là thông tin làm căn cứ; <strong>citation</strong> là trích dẫn giúp quay về nguồn.</p><p>Vector là một dãy số; <strong>inner product</strong> (tích vô hướng) nhân các phần tử tương ứng của hai vector rồi cộng lại. Training điều chỉnh tham số mô hình, còn Inference dùng mô hình đã có để xử lý yêu cầu. Đọc lần đầu, theo ví dụ A–E và ý nghĩa từng bước trước; có thể quay lại công thức RAG gốc, DPR và nDCG ở lượt sau. Không cần cài cơ sở dữ liệu vector hay gọi API. <a href="../knowledge/glossary.md">Glossary</a> dùng để tra các thuật ngữ chi tiết hơn.</p></div>

Phần mở đầu của Diyi Yang đưa ra một nguyên tắc cho project: chọn nhiệm vụ và câu hỏi nghiên cứu rõ ràng, chuẩn bị dữ liệu, định nghĩa tiêu chí thành công sớm, so với một thiết kế làm mốc (baseline) và báo cáo lỗi trên nhiều nhiệm vụ. Demo thành công một lần chưa chứng minh hệ thống đáng tin. Với RAG, điều này có nghĩa phải đo cả retrieval, câu trả lời và chi phí, thay vì chỉ xem một câu trả lời đẹp.

Sau bài này, hãy tự kiểm tra xem bạn có thể:

- Vẽ đường đi từ tài liệu → chia đoạn → lập chỉ mục → chọn kết quả → đưa vào context → trả lời có trích dẫn.
- Giải thích Contextual Retrieval, Late Chunking, RAPTOR và GraphRAG thay đổi điều gì.
- Phân biệt BM25, DPR, cross-encoder và ColBERT theo phần tính khi nhận truy vấn và phần có thể tính trước.
- Tính Hit@k, Recall@k, MRR@k, nDCG@k, RRF và một MaxSim nhỏ.
- Thiết kế vòng lặp retrieval có kiểm tra evidence, budget và điều kiện dừng.

### Ví dụ xuyên suốt: trợ lý đọc quy định môn học

<span class="tag">Diễn giải</span>Giả sử người dùng hỏi: **“Milestone của lớp A có được dùng late days không, và hạn nộp là khi nào?”** Milestone là mốc nộp sản phẩm trung gian; late days là số ngày được nộp trễ theo quy định lớp. Kho tài liệu nhỏ dưới đây hoàn toàn do người biên soạn đặt ra. Tuần và giờ là chuỗi minh họa, không phải lịch Stanford hiện hành.

<div class="table-wrap" markdown="1" role="region" tabindex="0" aria-label="Corpus minh họa A–E">

| ID | Metadata | Nội dung nguồn giả định |
| --- | --- | --- |
| A | Lớp A, kỳ hiện tại, mục Milestone | Milestone: thứ Năm tuần 6, 23:59. |
| B | Lớp A, kỳ hiện tại, mục Late policy | Milestone không được dùng late days. |
| C | Lớp A, kỳ trước | Milestone được dùng tối đa hai late days. |
| D | Lớp A, kỳ hiện tại, mục Final | Final report: tuần 10. |
| E | Lớp B, kỳ hiện tại | Milestone được dùng một late day. |

</div>

Đầu vào gồm câu hỏi, kho tài liệu, danh tính người đọc và kỳ học. Trạng thái làm việc giữ các truy vấn đã thử, mã và phiên bản đoạn tài liệu, bằng chứng cho từng vế hỏi và giới hạn tài nguyên (budget) còn lại. Hành động có thể là tìm kiếm (search), lấy nội dung nguồn (fetch source) hoặc trả lời (answer). Kết quả nhận về (observation) là văn bản kèm thông tin mô tả nguồn (metadata). Điều kiện hoàn thành: có A và B đúng phạm vi, trả đủ hai vế, dẫn đúng nguồn và không coi C/E là quy định của lớp A kỳ này. Nếu không tìm được B, phải báo thiếu bằng chứng cho late days.

</section>

<section id="why-rag" markdown="1">

## 2. Vì sao retrieval giúp: từ kiến thức sẵn có đến bằng chứng

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-03/lecture03.pdf#page=10">Slide 10–11</a> · Transcript 06:40–08:46</p>

Ví dụ về giờ hỗ trợ sinh viên (office hours) trên slide đối chiếu lời đoán “giữa tuần thường vắng” với câu trả lời dựa trên log hàng chờ. Khác biệt nằm ở bằng chứng có thể kiểm tra. Khi thông tin thực tế thay đổi, ta có thể cập nhật tài liệu và chỉ mục tìm kiếm mà không huấn luyện lại toàn bộ mô hình; trích dẫn giúp người đọc quay về nguồn.

<figure class="slide-excerpt" id="slide-010">
<img src="../site/assets/images/lecture-03/slide-010.png" width="1440" height="810" loading="lazy" decoding="async" alt="Giờ hỗ trợ sinh viên: câu trả lời dựa trên phỏng đoán và câu trả lời có log hàng chờ.">
<figcaption><span class="tag">Slide gốc · trang PDF 10</span> Giờ hỗ trợ sinh viên: câu trả lời dựa trên phỏng đoán và câu trả lời có log hàng chờ.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=10">Mở trang PDF 10</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-010" aria-label="Phóng to slide trang 10">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đọc hai cột và chỉ ra phần nào đến từ log. Các con số là ví dụ trong slide; log ba tuần trước không bảo đảm hàng chờ tuần này.</p>

<span class="tag">Diễn giải</span>RAG thường được hiểu rộng là tìm thông tin liên quan rồi đưa cho thành phần sinh câu trả lời (generator) sử dụng. “Có retrieval” chưa chứng minh câu trả lời đúng: index có thể cũ, passage có thể nhầm lớp, generator có thể bỏ qua phủ định. Trong ví dụ A–E, model nhớ late policy của kỳ trước càng tốt càng dễ trả sai nếu hệ thống không giữ metadata phiên bản.

Trích dẫn cần được kiểm tra theo từng nhận định (claim). Link tới một trang về milestone không đủ để hỗ trợ câu “được dùng hai late days” nếu trang chỉ chứa hạn nộp. Hãy hỏi cả **nguồn có tồn tại không** và **nguồn có thực sự hỗ trợ câu này không**.

</section>

<section id="pipeline" markdown="1">

## 3. Retriever–reader và mô hình RAG gốc

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-03/lecture03.pdf#page=13">Slide 12–19</a> · Transcript 08:52–17:14</p>

**Retriever** là thành phần tìm kiếm, thu hẹp kho lớn thành vài đoạn ứng viên. **Reader** là thành phần đọc các đoạn đó để tìm hoặc sinh câu trả lời. Đây là sự phân công giữa tìm kiếm diện rộng và xử lý nội dung chi tiết. Trong hệ thống hỏi đáp kiến thức rộng (open-domain QA) trước đây, retriever có thể dùng cách chấm từ khóa TF-IDF, còn reader là mô hình đọc hiểu dùng mạng neural. Trong ứng dụng RAG, reader có thể là LLM nhận câu hỏi và những đoạn đã tìm được.

<figure class="slide-excerpt" id="slide-013">
<img src="../site/assets/images/lecture-03/slide-013.png" width="1440" height="810" loading="lazy" decoding="async" alt="Retriever chọn K đoạn ứng viên từ kho tài liệu trước khi reader xử lý.">
<figcaption><span class="tag">Slide gốc · trang PDF 13</span> Retriever chọn K đoạn ứng viên từ kho tài liệu trước khi reader xử lý.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=13">Mở trang PDF 13</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-013" aria-label="Phóng to slide trang 13">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Theo hàm f từ kho tài liệu và câu hỏi tới các đoạn ứng viên, rồi theo hàm g tới câu trả lời. K là số ứng viên, khác tổng số tài liệu trong kho.</p>

Một pipeline thực dụng có hai thời điểm:

<div class="diagram" role="group" aria-label="Luồng offline và online của RAG">
<p><span class="tag">Diễn giải</span><strong>Khi chuẩn bị hoặc cập nhật dữ liệu (offline):</strong> đọc nguồn → chia đoạn → giữ mã và thông tin nguồn → tạo biểu diễn số → xây chỉ mục.</p>
<p><strong>Khi nhận câu hỏi (online):</strong> nhận truy vấn và phạm vi truy cập → tìm ứng viên → gộp hoặc xếp hạng lại nếu cần → lấy văn bản gốc → chuẩn bị context → sinh câu trả lời → kiểm nhận định và trích dẫn.</p>
</div>

Không bỏ mất bước lấy văn bản gốc: tìm kiếm vector thường trả mã và điểm số của kết quả. Mô hình còn cần nội dung cùng thông tin xuất xứ (provenance), như file, mục và phiên bản; một vector số chưa phải trích dẫn mà người đọc kiểm tra được.

### RAG trong paper gốc: tổng hợp xác suất qua nhiều đoạn tài liệu

<figure class="slide-excerpt" id="slide-014">
<img src="../site/assets/images/lecture-03/slide-014.png" width="1440" height="810" loading="lazy" decoding="async" alt="Kiến trúc RAG gốc kết hợp retriever phi tham số với generator tham số.">
<figcaption><span class="tag">Slide gốc · trang PDF 14</span> Kiến trúc RAG gốc kết hợp retriever phi tham số với generator tham số.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=14">Mở trang PDF 14</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-014" aria-label="Phóng to slide trang 14">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Bắt đầu từ query encoder bên trái, theo MIPS (tìm vector có tích vô hướng lớn nhất) tới index và các passage, rồi sang generator. Đường gradient phía trên khác đường fetch tài liệu ở inference.</p>

Gọi x là câu truy vấn, z là đoạn tài liệu và y là câu trả lời. pη(z|x) là trọng số retriever gán cho đoạn z khi biết x; pθ(y|x,z) là xác suất generator tạo y từ câu hỏi và đoạn đó. η và θ chỉ tham số của hai thành phần. Trong RAG-Sequence, mỗi đoạn trong K kết quả đầu tạo một nhánh; công thức cộng đóng góp của các nhánh:

<pre><code>p(y|x) ≈ Σz∈top-K pη(z|x) × ∏i pθ(yᵢ|x,z,y&lt;i)</code></pre>

<figure class="slide-excerpt" id="slide-016">
<img src="../site/assets/images/lecture-03/slide-016.png" width="1440" height="810" loading="lazy" decoding="async" alt="Cộng đóng góp qua các đoạn tài liệu trong hai biến thể RAG-Sequence và RAG-Token.">
<figcaption><span class="tag">Slide gốc · trang PDF 16</span> Cộng đóng góp qua các đoạn tài liệu trong hai biến thể RAG-Sequence và RAG-Token.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=16">Mở trang PDF 16</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-016" aria-label="Phóng to slide trang 16">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đọc trọng số retriever và xác suất generator như hai thừa số. Cụm “re-pick” ở cuối hình cần hiểu theo giải thích dưới đây.</p>

<span class="tag">Nghiên cứu bổ sung · làm rõ</span>**RAG-Sequence** dùng cùng một đoạn tài liệu cho toàn chuỗi trong mỗi nhánh, rồi cộng xác suất qua các nhánh. Đoạn được dùng là lựa chọn ẩn (latent variable) của mô hình, không phải nhãn người dùng cung cấp. Dấu Σ trong công thức là cộng qua các đoạn; ∏ là nhân xác suất các token. **RAG-Token** cộng qua các đoạn ở từng token: `∏i Σz pη(z|x) pθ(yᵢ|x,z,y<i)`. Tập top-K vẫn lấy từ đầu vào x trong thiết kế gốc; điều này không đòi chạy tìm kiếm mới ở mọi token. Khi fine-tune RAG gốc, document encoder/index được giữ cố định; query encoder và BART generator được cập nhật. [Lewis et al., §2](https://arxiv.org/html/2005.11401v4#S2).

<span class="tag">Diễn giải</span>“Joint training” là huấn luyện phối hợp các thành phần, không có nghĩa mọi khối đều được cập nhật. Hàm loss lấy âm log của xác suất câu trả lời sau khi cộng qua các đoạn, nhằm tăng xác suất câu trả lời đích. Nó không trực tiếp tối ưu chỉ số khớp đáp án chính xác (Exact Match). Transcript 16:40 ghi “BERT” cho generator, nhưng slide 19 và paper ghi **BART**, một encoder-decoder. Giữ hai vai trò rõ: BERT encoders cho DPR, BART cho generator trong thiết lập gốc.

Nhiều ứng dụng chỉ ghép các đoạn tìm được vào prompt của mô hình có sẵn, không huấn luyện phối hợp retriever/generator và không cộng xác suất qua các nhánh tài liệu như công thức trên. Chúng vẫn dùng nguyên tắc RAG, nhưng cần phân biệt với kiến trúc paper để không áp dụng nhầm mô tả training.

</section>

<section id="rag-variants" markdown="1">

## 4. Từ luồng xử lý đơn giản đến các thành phần có thể đo riêng

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-03/lecture03.pdf#page=20">Slide 20–21</a> · Transcript 17:24–23:22</p>

<figure class="slide-excerpt" id="slide-020">
<img src="../site/assets/images/lecture-03/slide-020.png" width="1440" height="810" loading="lazy" decoding="async" alt="Kết quả hỏi đáp (QA) và đánh giá của con người trong nghiên cứu RAG lịch sử.">
<figcaption><span class="tag">Slide gốc · trang PDF 20</span> Kết quả hỏi đáp (QA) và đánh giá của con người trong nghiên cứu RAG lịch sử.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=20">Mở trang PDF 20</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-020" aria-label="Phóng to slide trang 20">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Bảng trái dùng Exact Match theo dataset; bảng phải là đánh giá factuality/specificity cho Jeopardy question generation. Hai bảng có nhiệm vụ và cách chấm khác nhau.</p>

Slide dùng kết quả lịch sử để minh họa lợi ích grounding. Nó không chứng minh mọi corpus, model hoặc cấu hình RAG đều tốt hơn một baseline không retrieval. Các dataset NQ/TQA/WQ/CT cũng không đại diện đầy đủ cho dữ liệu riêng, tài liệu nhiều phiên bản hay quyền truy cập của một ứng dụng.

<figure class="slide-excerpt" id="slide-021">
<img src="../site/assets/images/lecture-03/slide-021.png" width="1440" height="810" loading="lazy" decoding="async" alt="Naive, Advanced và Modular RAG đặt các module ở những vị trí khác nhau.">
<figcaption><span class="tag">Slide gốc · trang PDF 21</span> Naive, Advanced và Modular RAG đặt các module ở những vị trí khác nhau.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=21">Mở trang PDF 21</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-021" aria-label="Phóng to slide trang 21">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Theo cột trái trước, rồi xác định pre-retrieval và post-retrieval ở cột giữa. Ở cột phải, việc nối module thành loop là một lựa chọn thiết kế.</p>

Trước tìm kiếm (pre-retrieval), hệ thống có thể viết lại hoặc chọn nơi gửi truy vấn. Sau tìm kiếm (post-retrieval), hệ thống có thể xếp hạng lại, loại kết quả trùng hoặc nén context. Mỗi thành phần thêm vào có thể giúp cải thiện chất lượng, đồng thời tăng chi phí, thời gian chờ và chỗ có thể phát sinh lỗi. Muốn biết module có ích, so baseline với cùng tập query và cùng generator, chỉ thay thành phần đang xét.

### Q&A: model mạnh có làm RAG hết cần thiết?

Giảng viên trả lời rằng dữ liệu riêng không có trên internet vẫn cần một cách truy cập khi dùng model. **Diễn giải:** khả năng search thuộc cấu hình sản phẩm/hệ thống, không thể suy từ tên hay độ mạnh của base model. Với corpus nhỏ, đưa đủ nguồn vào context có thể là thiết kế làm mốc hợp lý; với corpus lớn hoặc nhiều người có quyền khác nhau, cần chọn bằng chứng trong đúng phạm vi truy cập. Đo cả chi phí chuẩn bị chỉ mục lẫn chi phí xử lý mỗi truy vấn, thay vì chỉ báo chất lượng câu trả lời.

</section>

<section id="chunking" markdown="1">

## 5. Chunking quyết định đơn vị có thể tìm được

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-03/lecture03.pdf#page=23">Slide 23–25</a> · Transcript 23:31–29:24</p>

**Embedding** là biểu diễn một đối tượng bằng vector. Trước hết phải hỏi: đối tượng là **một từ, token hay cả đoạn**? Static word embedding dùng chung vector cho một từ, còn contextual token embedding thay đổi theo ngữ cảnh xung quanh token. Passage embedding biểu diễn cả đoạn. Một số thiết kế đưa văn bản và hình ảnh vào không gian vector chung (Multimodal embeddings); các thiết kế khác biểu diễn nút hoặc quan hệ trong đồ thị (Graph embeddings).

<figure class="slide-excerpt" id="slide-023">
<img src="../site/assets/images/lecture-03/slide-023.png" width="1440" height="810" loading="lazy" decoding="async" alt="Các mức biểu diễn: từ, đoạn tài liệu và đồ thị.">
<figcaption><span class="tag">Slide gốc · trang PDF 23</span> Các mức biểu diễn: từ, đoạn tài liệu và đồ thị.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=23">Mở trang PDF 23</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-023" aria-label="Phóng to slide trang 23">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đọc cột “One vector covers” trước cột tên model. Một vector per chunk là lựa chọn của single-vector retrieval, không phải luật cho mọi retriever; ColBERT giữ nhiều token vectors.</p>

Với single-vector retrieval, chunk quá nhỏ dễ mất chủ thể, mốc thời gian và phủ định; chunk quá lớn có thể trộn nhiều chủ đề và tiêu tốn context khi fetch. Slide nêu fixed-size 100–500 tokens và overlap 10–20% như các cấu hình thử. Chúng không là hằng số tối ưu cho mọi corpus, cũng không bảo đảm mọi câu đều nguyên vẹn: cần kiểm tra ranh giới cắt thực tế.

<figure class="slide-excerpt" id="slide-025">
<img src="../site/assets/images/lecture-03/slide-025.png" width="1440" height="810" loading="lazy" decoding="async" alt="Cùng quy định chấm điểm được chia theo kích thước, phần lặp giữa các đoạn và cấu trúc tài liệu.">
<figcaption><span class="tag">Slide gốc · trang PDF 25</span> Cùng quy định chấm điểm được chia theo kích thước, phần lặp giữa các đoạn và cấu trúc tài liệu.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=25">Mở trang PDF 25</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-025" aria-label="Phóng to slide trang 25">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Theo câu deadline qua từng cách chia, rồi tìm điều kiện late days. Câu hỏi cần cả hạn và ngoại lệ: một chunk chỉ chứa giờ nộp chưa đủ.</p>

**Semantic/structure-based chunking** chia theo ý nghĩa hoặc cấu trúc, như câu, đoạn và tiêu đề. **Context-enriched chunking** bổ sung thông tin nguồn hoặc tóm tắt cho đoạn. **Dynamic chunking** để mô hình đề xuất điểm cắt, nên tốn thêm chi phí và cần kiểm tra đầu ra. Chia theo tiêu đề vẫn có thể tạo một mục quá dài; cần giới hạn kích thước và cách chia tiếp khi vượt giới hạn.

<span class="tag">Diễn giải</span>Với A–E, hãy giữ `course=A`, `term=current`, `section`, `source_id`, `version` và vị trí văn bản cùng đoạn. Nếu A và B ở hai mục có tiêu đề khác nhau, hệ thống phải lấy được cả hai, hoặc lấy thêm phần quy định liên quan sau khi thấy A. Overlap, tức phần nội dung được lặp giữa hai đoạn liền nhau, giúp giảm mất ngữ cảnh tại điểm cắt; nó không tự nối hai mục xa nhau hay loại được C/E. Khi đánh giá, loại phần trùng do overlap để một câu lặp không bị tính như nhiều bằng chứng độc lập.

</section>

<section id="contextual" markdown="1">

## 6. Contextual Retrieval: bổ sung ngữ cảnh để hiểu đoạn đứng riêng

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-03/lecture03.pdf#page=26">Slide 26–29</a> · Transcript 29:35–34:13</p>

Một đoạn nói “doanh thu công ty tăng 3% so với quý trước” thiếu tên công ty và quý. Dù chứa số đúng, nó khó khớp với truy vấn nêu rõ ACME/Q2/2023. Contextual Retrieval thêm mô tả cho biết đoạn thuộc công ty, thời điểm hoặc chủ đề nào trước khi tạo biểu diễn số.

<figure class="slide-excerpt" id="slide-026">
<img src="../site/assets/images/lecture-03/slide-026.png" width="1440" height="810" loading="lazy" decoding="async" alt="Chunk ACME thiếu chủ thể/thời gian và phiên bản có context bổ sung.">
<figcaption><span class="tag">Slide gốc · trang PDF 26</span> Chunk ACME thiếu chủ thể/thời gian và phiên bản có context bổ sung.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=26">Mở trang PDF 26</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-026" aria-label="Phóng to slide trang 26">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> So phần bôi vàng với query. Những từ thêm vào giúp cả lexical lẫn semantic retrieval xác định đúng phạm vi.</p>

<figure class="slide-excerpt" id="slide-027">
<img src="../site/assets/images/lecture-03/slide-027.png" width="1440" height="810" loading="lazy" decoding="async" alt="Bước chuẩn bị tạo ngữ cảnh cho từng đoạn rồi xây chỉ mục vector và chỉ mục từ khóa.">
<figcaption><span class="tag">Slide gốc · trang PDF 27</span> Bước chuẩn bị tạo ngữ cảnh cho từng đoạn rồi xây chỉ mục vector và chỉ mục từ khóa.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=27">Mở trang PDF 27</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-027" aria-label="Phóng to slide trang 27">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đọc nhánh từ whole document và chunk tới “Context + Chunk”, sau đó theo hai nhánh embedding và TF-IDF/BM25. Query ở bên phải là giai đoạn sau.</p>

<span class="tag">Nghiên cứu bổ sung</span>Trong thiết kế Anthropic, mô hình sinh mô tả ngữ cảnh ngắn cho từng đoạn ở **bước chuẩn bị dữ liệu (preprocessing)**, rồi thêm trước chunk để xây embedding và BM25 index. Chi phí này phát sinh khi tạo/cập nhật index, không mặc định lặp cho mỗi chunk ở mọi query. Phải phân biệt phần context sinh thêm với nguyên văn nguồn. [Anthropic, implementation](https://www.anthropic.com/research/contextual-retrieval).

<span class="tag">Diễn giải</span>Trong corpus A–E, B có thể được định vị là “Lớp A, kỳ hiện tại, late policy cho milestone”. Nếu metadata đáng tin đã có, có thể ghép trực tiếp; không cần LLM chỉ để viết lại tên lớp. Nếu dùng LLM, context sai “lớp B” sẽ làm index mang lỗi ngay từ đầu. Giữ văn bản gốc và vị trí nguồn để kiểm tra; phần tóm tắt sinh thêm không phải quy định do đơn vị quản lý lớp ban hành.

<figure class="slide-excerpt" id="slide-029">
<img src="../site/assets/images/lecture-03/slide-029.png" width="1440" height="810" loading="lazy" decoding="async" alt="Tỷ lệ tìm kiếm thất bại trong các cấu hình Contextual Retrieval trên slide.">
<figcaption><span class="tag">Slide gốc · trang PDF 29</span> Tỷ lệ tìm kiếm thất bại trong các cấu hình Contextual Retrieval trên slide.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=29">Mở trang PDF 29</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-029" aria-label="Phóng to slide trang 29">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Trục dọc là tỷ lệ tìm kiếm thất bại, thấp hơn tốt hơn. So đúng cặp baseline: embedding 5,7% với contextual embedding 3,7%; hybrid thường 5,0% với contextual hybrid 2,9%.</p>

<span class="tag">Nghiên cứu bổ sung · giới hạn metric</span>Phần phương pháp đánh giá của bài blog định nghĩa tỷ lệ thất bại bằng `1 − Recall@20`; slide 45 về sau định nghĩa Failed@k bằng `1 − Hit@k`. Hai chỉ số khác nhau khi một truy vấn có nhiều đoạn được gán nhãn liên quan (gold passages). Mức giảm tương đối từ 5,7 xuống 2,9 là khoảng 49%; từ 5,0 xuống 2,9 là 42%. Kết quả thuộc bộ đánh giá và cấu hình embedding của nguồn, chưa được tái lập trong repo. [Methodology và improvements](https://www.anthropic.com/research/contextual-retrieval).

</section>

<section id="late-chunking" markdown="1">

## 7. Late Chunking: xử lý văn bản dài trước, tạo vector từng đoạn sau

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-03/lecture03.pdf#page=30">Slide 30–31</a> · Transcript 34:19–36:24</p>

Với cách chia thông thường (Naive chunking), hệ thống cắt văn bản trước rồi mã hóa từng phần thành vector độc lập. **Late Chunking** đảo thứ tự: cho bộ mã hóa (encoder) xử lý văn bản dài trước để mỗi token mang thông tin xung quanh. Sau đó, lấy trung bình các vector token nằm trong phạm vi (span) của từng chunk để tạo vector cho đoạn đó; bước lấy trung bình gọi là **mean pooling**. Ngữ cảnh đi vào vector qua encoder, thay vì qua một đoạn mô tả do LLM viết thêm.

<figure class="slide-excerpt" id="slide-030">
<img src="../site/assets/images/lecture-03/slide-030.png" width="1440" height="810" loading="lazy" decoding="async" alt="Naive chunking và Late Chunking khác thứ tự mã hóa văn bản và tổng hợp vector theo đoạn.">
<figcaption><span class="tag">Slide gốc · trang PDF 30</span> Naive chunking và Late Chunking khác thứ tự mã hóa văn bản và tổng hợp vector theo đoạn.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=30">Mở trang PDF 30</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-030" aria-label="Phóng to slide trang 30">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đọc từ dưới lên ở cả hai nhánh. Bên phải, các token nhìn context chung trước khi được gom theo span; không cắt một vector document đã pool thành vector nhỏ.</p>

<span class="tag">Nghiên cứu bổ sung</span>Cần mô hình embedding cho phép lấy vector ở mức token và thực hiện phép tổng hợp (pooling) phù hợp; API chỉ trả một vector cuối không đủ để thực hiện cơ chế này. Tài liệu vượt giới hạn encoder vẫn cần cách xử lý text dài; “whole document” bị giới hạn bởi context thực của model. [Günther et al., v2, §3](https://arxiv.org/html/2409.04701v2#S3).

<span class="tag">Diễn giải</span>Nếu B nói “mốc này không áp dụng”, một encoder đã thấy heading milestone có thể biểu diễn “mốc này” tốt hơn. Nhưng vector không thay thế bằng chứng dạng văn bản: generator vẫn cần đọc đoạn B và heading gốc. Late Chunking không tự thêm company/date rõ ràng vào lexical BM25 index như Contextual Retrieval.

<figure class="slide-excerpt" id="slide-031">
<img src="../site/assets/images/lecture-03/slide-031.png" width="1440" height="810" loading="lazy" decoding="async" alt="Kết quả Late Chunking theo corpus, embedding và chunk size.">
<figcaption><span class="tag">Slide gốc · trang PDF 31</span> Kết quả Late Chunking theo corpus, embedding và chunk size.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=31">Mở trang PDF 31</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-031" aria-label="Phóng to slide trang 31">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Bảng trên so Naive/Late ở fixed-size và sentence boundaries. Biểu đồ dưới có trục x chunk size, y nDCG@10: so hai cột cùng size trên cùng dataset; không coi độ tăng là đồng đều.</p>

Giảng viên nhấn mạnh lợi ích context có thể lớn hơn ở chunk nhỏ. Đây là quan sát trong thiết lập hình, không quy tắc mọi model. Khi thử, giữ nguyên tập truy vấn và nhãn nguồn đúng và chỉ thay thứ tự mã hóa và tổng hợp vector để đo phần đóng góp của Late Chunking.

</section>

<section id="structured-index" markdown="1">

## 8. Tổ chức chỉ mục theo cây và đồ thị khi cần kết hợp nhiều đoạn

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-03/lecture03.pdf#page=32">Slide 32–35</a> · Transcript 36:32–45:04</p>

### RAPTOR: truy cập nhiều mức trừu tượng

RAPTOR xây từ dưới lên: tạo vector cho các chunk → gom các chunk thành nhóm (cluster) → dùng LLM tóm tắt từng nhóm → tạo vector cho bản tóm tắt → lặp lại. Nút lá giữ chi tiết; nút cao hơn biểu diễn nội dung tổng quát. Retrieval có thể chọn từ nhiều mức thay vì chỉ các đoạn ngắn liên tiếp.

<figure class="slide-excerpt" id="slide-032">
<img src="../site/assets/images/lecture-03/slide-032.png" width="1440" height="810" loading="lazy" decoding="async" alt="RAPTOR xây lớp tóm tắt từ các nhóm đoạn tài liệu.">
<figcaption><span class="tag">Slide gốc · trang PDF 32</span> RAPTOR xây lớp tóm tắt từ các nhóm đoạn tài liệu.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=32">Mở trang PDF 32</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-032" aria-label="Phóng to slide trang 32">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đọc panel giữa từ dưới lên, rồi panel phải: node giữ summary, embedding và liên kết tới children. Cây hỗ trợ lựa chọn mức khái quát nhưng summary vẫn có thể bỏ mất chi tiết.</p>

<figure class="slide-excerpt" id="slide-033">
<img src="../site/assets/images/lecture-03/slide-033.png" width="1440" height="810" loading="lazy" decoding="async" alt="Ví dụ Cinderella: RAPTOR chọn node ở nhiều tầng, DPR chọn lá.">
<figcaption><span class="tag">Slide gốc · trang PDF 33</span> Ví dụ Cinderella: RAPTOR chọn node ở nhiều tầng, DPR chọn lá.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=33">Mở trang PDF 33</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-033" aria-label="Phóng to slide trang 33">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Dùng chú giải để phân biệt các ô và mũi tên cho hai câu hỏi. Câu hỏi chủ đề có thể dùng summary; chi tiết cần quay về lá để xác minh.</p>

<span class="tag">Nghiên cứu bổ sung</span>Abstract RAPTOR xác nhận quy trình đệ quy và retrieval nhiều mức. ArXiv đầu tiên là 2024; slide ghi Sarthi et al., 2025. Bài dùng tên cơ chế và ghi rõ khác biệt năm, không tự coi hai mốc là cùng metadata xuất bản. [RAPTOR](https://arxiv.org/abs/2401.18059).

### GraphRAG: tổng hợp theo nhóm trong đồ thị (communities)

Trong thiết kế GraphRAG được minh họa, LLM trích thực thể và quan hệ từ các đoạn, dựng đồ thị tri thức (knowledge graph), tìm các nhóm liên kết (communities) và tóm tắt từng nhóm. Với câu hỏi về toàn kho tài liệu, hệ thống tạo câu trả lời từng phần rồi tổng hợp. Nó phù hợp để nghĩ về câu hỏi kiểu “các chủ đề chính là gì”, vốn không có một passage duy nhất chứa sẵn answer.

<figure class="slide-excerpt" id="slide-034">
<img src="../site/assets/images/lecture-03/slide-034.png" width="1440" height="810" loading="lazy" decoding="async" alt="GraphRAG phân biệt bước lập chỉ mục trước với bước tổng hợp khi có câu hỏi.">
<figcaption><span class="tag">Slide gốc · trang PDF 34</span> GraphRAG phân biệt bước lập chỉ mục trước với bước tổng hợp khi có câu hỏi.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=34">Mở trang PDF 34</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-034" aria-label="Phóng to slide trang 34">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Theo cột trái xuống graph, sang communities, rồi đi lên global answer. Đọc nhãn giai đoạn: summary được tạo trước khác partial answer phụ thuộc query.</p>

<figure class="slide-excerpt" id="slide-035">
<img src="../site/assets/images/lecture-03/slide-035.png" width="1440" height="810" loading="lazy" decoding="async" alt="Phạm vi graph và dữ liệu đa dạng trong các biến thể GraphRAG.">
<figcaption><span class="tag">Slide gốc · trang PDF 35</span> Phạm vi graph và dữ liệu đa dạng trong các biến thể GraphRAG.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=35">Mở trang PDF 35</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-035" aria-label="Phóng to slide trang 35">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đọc nguồn dữ liệu hai bên trước luồng xử lý ở giữa. Hình mở rộng phạm vi thiết kế; không nói cùng một thuật toán dùng nguyên xi cho mọi loại dữ liệu.</p>

<span class="tag">Nghiên cứu bổ sung</span>Entity graph → community summaries → partial responses → final response là cơ chế trong abstract của [Edge et al., GraphRAG](https://arxiv.org/abs/2404.16130). Tên GraphRAG rộng hơn một thiết kế cụ thể; không mặc định mọi hệ thống graph retrieval đều tổng hợp toàn bộ communities.

### Q&A: càng phức tạp có càng tốt?

Giảng viên trao đổi về câu hỏi chi tiết, chọn community, chất lượng model tạo summaries và lỗi tích lũy. Cấu trúc phức tạp phục vụ câu hỏi rộng hơn, đồng thời tăng cost. **Diễn giải:** summary “late days có ngoại lệ” có thể bỏ mất chữ “không” áp dụng cho milestone. Với câu hỏi A–E, tìm trực tiếp trên các đoạn có metadata, rồi lấy A/B, là thiết kế đơn giản cần thử làm mốc trước. Với câu hỏi “quy định deadline giữa các lớp khác nhau thế nào”, summaries có thể giúp định hướng nhưng kết luận vẫn phải truy ra nguồn của từng lớp và kỳ học. Bước tự nhận xét không bảo đảm sửa hết lỗi đã hình thành khi lập chỉ mục.

</section>

<section id="vector-search" markdown="1">

## 9. Tìm kiếm vector: ANN giảm công tìm, có thể bỏ sót kết quả

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-03/lecture03.pdf#page=36">Slide 36–38</a> · Transcript 45:18–48:36</p>

Nếu có N vector, mỗi vector có d phần tử, cách tìm vét cạn (brute-force/exact search) so truy vấn với tất cả vector, có chi phí chấm điểm khoảng O(Nd). Khi N lớn, **Approximate Nearest Neighbor (ANN)** tìm xấp xỉ các vector gần truy vấn để giảm công việc. Đổi lại, nó có thể bỏ sót vector mà cách tìm chính xác sẽ lấy được.

<figure class="slide-excerpt" id="slide-036">
<img src="../site/assets/images/lecture-03/slide-036.png" width="1440" height="810" loading="lazy" decoding="async" alt="Exact search, IVF, PQ và HNSW giải các phần khác nhau của vector search.">
<figcaption><span class="tag">Slide gốc · trang PDF 36</span> Exact search, IVF, PQ và HNSW giải các phần khác nhau của vector search.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=36">Mở trang PDF 36</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-036" aria-label="Phóng to slide trang 36">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đọc nhiệm vụ ở đầu trước tên thuật toán. IVF hạn chế vùng probe; PQ nén vector thành mã; HNSW điều hướng proximity graph.</p>

**Diễn giải:** PQ không nhất thiết giảm số chiều d như cách nói đơn giản trong transcript; nó nén cách biểu diễn/lưu trữ và xấp xỉ khoảng cách. **ANN recall** đo mức tìm lại được các vector láng giềng của kết quả tìm chính xác. **Gold evidence Recall@k** đo mức tìm được tài liệu được gán nhãn là bằng chứng liên quan. Hai phép đo dùng hai tiêu chuẩn khác nhau. Exact neighbors vẫn có thể không phải evidence đúng nếu embedding xếp hạng sai.

<figure class="slide-excerpt" id="slide-037">
<img src="../site/assets/images/lecture-03/slide-037.png" width="1440" height="810" loading="lazy" decoding="async" alt="HNSW tìm kiếm từ tầng thưa xuống tầng chứa mọi vectors.">
<figcaption><span class="tag">Slide gốc · trang PDF 37</span> HNSW tìm kiếm từ tầng thưa xuống tầng chứa mọi vectors.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=37">Mở trang PDF 37</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-037" aria-label="Phóng to slide trang 37">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Bắt đầu tầng trên, theo bước nhảy gần query rồi xuống tầng dưới để tinh chỉnh. Các cạnh thể hiện sự gần nhau trong không gian vector, không phải quan hệ thực thể như knowledge graph.</p>

<figure class="slide-excerpt" id="slide-038">
<img src="../site/assets/images/lecture-03/slide-038.png" width="1440" height="810" loading="lazy" decoding="async" alt="HNSW thêm vector và chọn liên kết để duy trì điều hướng.">
<figcaption><span class="tag">Slide gốc · trang PDF 38</span> HNSW thêm vector và chọn liên kết để duy trì điều hướng.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=38">Mở trang PDF 38</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-038" aria-label="Phóng to slide trang 38">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Xem node mới và hai cụm. Liên kết đa dạng giúp quá trình duyệt đồ thị tránh quanh quẩn trong một cụm. Đây là quy tắc lựa chọn thực dụng (heuristic), không bảo đảm luôn tìm được vector gần nhất thật sự.</p>

<span class="tag">Nghiên cứu bổ sung</span>HNSW dùng hierarchy với tầng cao được chọn ngẫu nhiên và các proximity graphs. Mô tả logarithmic scaling là trực giác/đặc tính được báo cáo trong nguồn, không bảo đảm latency hoặc worst-case cho mọi corpus. [Malkov & Yashunin, v4](https://arxiv.org/abs/1603.09320).

<span class="tag">Diễn giải</span>Khi đánh giá ANN, giữ cùng embeddings, so với exact search, rồi đo lại retrieval evidence và end-to-end answer. Đừng dùng graph của HNSW để thay cho entity graph của GraphRAG: hai graph phục vụ hai bài toán khác nhau.

</section>

<section id="bm25" markdown="1">

## 10. BM25: cách tìm theo từ khóa để làm mốc so sánh

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-03/lecture03.pdf#page=41">Slide 40–42</a> · Transcript 48:45–53:08</p>

BM25 chấm điểm theo từ khóa (term) trong truy vấn xuất hiện ở tài liệu. Từ hiếm trong toàn kho thường mang nhiều thông tin hơn; từ lặp trong một tài liệu được tăng điểm nhưng mức tăng giảm dần (saturation). Công thức còn điều chỉnh theo độ dài tài liệu. Với mã, ID hoặc tên cần khớp chính xác, tìm theo từ khóa (lexical retrieval) là một mốc so sánh hữu ích, không cần huấn luyện bộ mã hóa neural.

<figure class="slide-excerpt" id="slide-041">
<img src="../site/assets/images/lecture-03/slide-041.png" width="1440" height="810" loading="lazy" decoding="async" alt="BM25 tách độ hiếm của từ, số lần xuất hiện và điều chỉnh theo độ dài tài liệu.">
<figcaption><span class="tag">Slide gốc · trang PDF 41</span> BM25 tách độ hiếm của từ, số lần xuất hiện và điều chỉnh theo độ dài tài liệu.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=41">Mở trang PDF 41</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-041" aria-label="Phóng to slide trang 41">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đọc màu tương ứng trong công thức: n(qᵢ) đếm documents có term; f(qᵢ,D) đếm lần term xuất hiện trong một document. Đây là hai đại lượng khác nhau.</p>

<pre><code>score(D,Q) = Σt∈Q IDF(t) × f(t,D)(k₁+1) /
             [f(t,D) + k₁(1−b+b|D|/avgdl)]
IDF(t) = ln[(N−n(t)+0,5)/(n(t)+0,5)]  (biến thể trên slide)</code></pre>

Đọc công thức: Q là truy vấn; D là tài liệu; f(t,D) là số lần từ t xuất hiện trong D; |D| là độ dài D; avgdl là độ dài tài liệu trung bình. N là tổng số tài liệu, còn n(t) đếm tài liệu có từ t. **IDF** biểu thị độ hiếm của từ trong kho theo biến thể công thức đã chọn.

`k₁` điều khiển mức thưởng cho từ lặp trước khi bão hòa; `b` điều khiển điều chỉnh chiều dài. Khi `b=0`, độ dài không tham gia mẫu số; khi `b` tăng, document dài hơn trung bình bị điều chỉnh mạnh hơn, với các điều kiện còn lại giữ nguyên. **Inverted index** (chỉ mục đảo) ánh xạ mỗi từ tới danh sách tài liệu chứa nó, hỗ trợ tìm theo từ mà không chạy mô hình neural trên toàn kho cho mỗi câu hỏi.

<figure class="slide-excerpt" id="slide-042">
<img src="../site/assets/images/lecture-03/slide-042.png" width="1440" height="810" loading="lazy" decoding="async" alt="IDF log-odds và TF saturation thể hiện hai trực giác của BM25.">
<figcaption><span class="tag">Slide gốc · trang PDF 42</span> IDF log-odds và TF saturation thể hiện hai trực giác của BM25.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=42">Mở trang PDF 42</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-042" aria-label="Phóng to slide trang 42">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Trái: trục x là tỷ lệ documents chứa term, y là IDF. Phải: x là term frequency trong document, y là thành phần TF; so các đường k₁ khi length factor bằng 1.</p>

<span class="tag">Diễn giải</span>Ví dụ tự tính: `N=10, n(t)=2` cho `IDF≈ln(8,5/2,5)≈1,224`. Đặt `|D|=avgdl, k₁=1,2`; với `f=1`, TF factor bằng 1; với `f=3`, factor là `6,6/4,2≈1,571`. Ba lần lặp chỉ tăng đóng góp khoảng 1,57 lần so với một lần, không gấp ba. Các số do người biên soạn đặt để minh họa công thức.

IDF trên slide âm nếu term có trong hơn nửa corpus; tại đúng nửa là 0. Có các biến thể IDF khác, nên cần ghi công thức implementation khi tái lập, không mặc định mọi BM25 đều có IDF âm. BM25 khó xử lý cách diễn đạt khác nghĩa tương đương (paraphrase) nhưng không có từ chung; trong A–E, lexical match “late days” cũng tìm C/E sai phạm vi nếu metadata không được xử lý.

</section>

<section id="dpr" markdown="1">

## 11. DPR: học query và passage gặp nhau trong không gian vector

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-03/lecture03.pdf#page=43">Slide 43–44</a> · Transcript 53:17–55:46</p>

DPR dùng hai bộ mã hóa riêng cho câu truy vấn và đoạn tài liệu: `s(q,p)=Eq(q)ᵀEp(p)`. Eq(q) và Ep(p) là hai vector; s là điểm tích vô hướng giữa chúng. Vector tài liệu được tính trước (precompute) và lưu trong index. Khi nhận câu hỏi, hệ thống chỉ cần mã hóa truy vấn rồi tìm k kết quả có điểm cao nhất (top-k). Ưu điểm là biểu diễn tài liệu không phải tính lại cho từng truy vấn; hạn chế là một vector phải giữ đủ thông tin để phân biệt những query rất khác nhau.

<figure class="slide-excerpt" id="slide-043">
<img src="../site/assets/images/lecture-03/slide-043.png" width="1440" height="810" loading="lazy" decoding="async" alt="DPR tính vector tài liệu trước, tính vector truy vấn khi nhận câu hỏi.">
<figcaption><span class="tag">Slide gốc · trang PDF 43</span> DPR tính vector tài liệu trước, tính vector truy vấn khi nhận câu hỏi.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=43">Mở trang PDF 43</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-043" aria-label="Phóng to slide trang 43">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Theo hai hàng tới phép tính tích vô hướng. Khi đổi bộ mã hóa tài liệu hoặc văn bản nguồn, cần cập nhật vector trong chỉ mục tương ứng; đổi câu truy vấn không đòi mã hóa lại mọi đoạn tài liệu.</p>

<figure class="slide-excerpt" id="slide-044">
<img src="../site/assets/images/lecture-03/slide-044.png" width="1440" height="810" loading="lazy" decoding="async" alt="Hàm loss giúp tăng điểm của đoạn đúng so với các đoạn được gán nhãn không liên quan.">
<figcaption><span class="tag">Slide gốc · trang PDF 44</span> Hàm loss giúp tăng điểm của đoạn đúng so với các đoạn được gán nhãn không liên quan.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=44">Mở trang PDF 44</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-044" aria-label="Phóng to slide trang 44">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đi từ hai bộ mã hóa lên điểm tương tự rồi hàm loss. Đường cập nhật hai encoder thuộc training DPR trong slide; không nhầm với document encoder frozen trong fine-tuning RAG gốc.</p>

<pre><code>L(q,p⁺,{p⁻}) = −log[ exp(s(q,p⁺)) /
                    (exp(s(q,p⁺)) + Σp⁻ exp(s(q,p⁻))) ]</code></pre>

Để đọc hàm loss: p⁺ là đoạn được gán nhãn liên quan, còn p⁻ là các đoạn được gán nhãn không liên quan. Tử số là điểm sau hàm mũ của đoạn đúng; mẫu số cộng cả đoạn đúng lẫn các đoạn sai. Loss giảm khi mô hình phân biệt được đoạn đúng với các lựa chọn sai.

**In-batch negatives** lấy đoạn của các truy vấn khác trong cùng lô làm ví dụ không liên quan. **BM25 hard negatives** là các ví dụ khó: nhiều từ trùng nhưng không chứa câu trả lời phù hợp. Chúng giúp retriever học mức liên quan thay vì chỉ dựa vào số từ trùng. Nếu một đoạn thực ra liên quan nhưng bị gán nhãn không liên quan, tín hiệu huấn luyện sẽ sai; cần xem lại cách tạo nhãn.

<span class="tag">Diễn giải</span>Trong A–E, C và E có thể là hard negatives cho câu hỏi có lớp/kỳ cụ thể, dù bản thân chúng là quy định hợp lệ trong phạm vi khác. Nếu bỏ metadata khỏi text đầu vào và nhãn, encoder khó học được điều kiện mà dữ liệu không biểu diễn. Abstract [Karpukhin et al., DPR, EMNLP 2020](https://aclanthology.org/2020.emnlp-main.550/) xác nhận cơ chế tìm kiếm học được bằng hai bộ mã hóa; không suy kết quả lịch sử thành bảo đảm dense luôn thắng lexical.

</section>

<section id="metrics" markdown="1">

## 12. Đo retrieval: tìm được một phần khác tìm đủ bằng chứng

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-03/lecture03.pdf#page=45">Slide 45–48</a> · Transcript 55:52–01:00:15</p>

**Gold relevant passages** là các đoạn được người đánh giá gán nhãn liên quan; gọi tập đó là Rq cho truy vấn q. Topk(q) là k kết quả đầu, đã loại ID trùng. Tính điểm từng truy vấn rồi lấy trung bình khi cần đánh giá cả tập. Gold set phải được gán theo mục tiêu nhiệm vụ; nhãn “có nói tới milestone” khác nhãn “đúng lớp/kỳ và chứa bằng chứng trả lời”.

<figure class="slide-excerpt" id="slide-045">
<img src="../site/assets/images/lecture-03/slide-045.png" width="1440" height="810" loading="lazy" decoding="async" alt="Hit@k, Failed@k và nDCG@k đo các khía cạnh khác nhau.">
<figcaption><span class="tag">Slide gốc · trang PDF 45</span> Hit@k, Failed@k và nDCG@k đo các khía cạnh khác nhau.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=45">Mở trang PDF 45</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-045" aria-label="Phóng to slide trang 45">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Bắt đầu từ câu hỏi “kết quả tìm được và tập nguồn đúng có chung phần tử không?” của Hit. Sau đó xem điểm thưởng giảm theo thứ hạng trong DCG; Hit không xét vị trí nhưng nDCG có xét.</p>

<figure class="slide-excerpt" id="slide-046">
<img src="../site/assets/images/lecture-03/slide-046.png" width="1440" height="810" loading="lazy" decoding="async" alt="MRR@k chú ý kết quả đúng đầu tiên; Recall@k chú ý độ bao phủ.">
<figcaption><span class="tag">Slide gốc · trang PDF 46</span> MRR@k chú ý kết quả đúng đầu tiên; Recall@k chú ý độ bao phủ.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=46">Mở trang PDF 46</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-046" aria-label="Phóng to slide trang 46">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đọc mẫu số Recall là toàn bộ gold relevant passages của query. MRR dùng 1 chia cho thứ hạng của đoạn đúng đầu tiên, cho 0 nếu không có trong top-k.</p>

<div class="table-wrap" markdown="1" role="region" tabindex="0" aria-label="Các retrieval metrics">

| Metric | Câu hỏi đo | Điểm dễ hiểu nhầm |
| --- | --- | --- |
| Hit@k | Có ít nhất một gold passage trong top-k không? | Hit=1 vẫn có thể thiếu vế trả lời thứ hai |
| Failed@k (slide) | Không có gold passage nào trong top-k? | Bằng 1−Hit, không mặc định 1−Recall |
| Recall@k | Tìm được bao nhiêu phần của tập gold? | Đòi gold set đủ tốt; nhiều cách biểu đạt tương đương có thể thiếu nhãn |
| MRR@k | Passage đúng đầu tiên xuất hiện sớm tới đâu? | Không thưởng trực tiếp cho gold thứ hai/thứ ba |
| nDCG@k | Các kết quả liên quan có được xếp sớm, theo đúng mức liên quan không? | Phải thống nhất điểm thưởng (gain) và thứ tự lý tưởng dùng để so sánh |

</div>

### Tính tay với A và B

<span class="tag">Diễn giải</span>Đặt `R={A,B}`, top-3 trả `[C,A,D]`. Hit@3=1, Failed@3=0, Recall@3=1/2, reciprocal rank=1/2. Đây chỉ là giá trị trên một query; chưa là MRR của nhiều query. Một hệ thống có thể báo Hit hoàn hảo nhưng chưa tìm ra late policy B.

Gán nhãn liên quan là 1, không liên quan là 0 (**binary relevance**) và dùng trực tiếp nhãn làm điểm thưởng (**linear gain như slide**): `DCG@3=1/log₂(3)≈0,631`; ideal top-3 có A/B ở hai vị trí đầu nên `IDCG@3=1+1/log₂(3)≈1,631`; `nDCG@3≈0,387`. Nếu xếp `[A,B,C]`, tất cả gold đã có, Recall và nDCG đều bằng 1. Với relevance nhiều mức, một số thiết lập dùng gain `2^rel−1`; phải công bố trước, không trộn công thức khi so bảng.

DCG cộng điểm thưởng, giảm đóng góp của kết quả nằm xa đầu danh sách; IDCG là điểm với thứ tự tốt nhất theo nhãn, dùng làm mẫu số chuẩn hóa. Nếu R rỗng hoặc IDCG=0, phải định nghĩa loại query khỏi metric này hay chấm theo quy ước nào. Truy vấn “không có đáp án” vẫn cần đánh giá riêng khả năng báo thiếu nguồn thay vì đoán (abstention); đừng chia cho 0 rồi lặng lẽ bỏ thất bại.

<figure class="slide-excerpt" id="slide-047">
<img src="../site/assets/images/lecture-03/slide-047.png" width="1440" height="810" loading="lazy" decoding="async" alt="DPR và BM25 trên các dataset QA lịch sử, top-20 và top-100.">
<figcaption><span class="tag">Slide gốc · trang PDF 47</span> DPR và BM25 trên các dataset QA lịch sử, top-20 và top-100.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=47">Mở trang PDF 47</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-047" aria-label="Phóng to slide trang 47">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> So cùng dataset, cùng k, cùng loại training. SQuAD cho thấy kết luận không đồng đều; Single/Multi là cách train, không phải số passage trả về.</p>

<figure class="slide-excerpt" id="slide-048">
<img src="../site/assets/images/lecture-03/slide-048.png" width="1440" height="810" loading="lazy" decoding="async" alt="Training size, top-k retrieval accuracy và kết quả QA trong thiết lập DPR.">
<figcaption><span class="tag">Slide gốc · trang PDF 48</span> Training size, top-k retrieval accuracy và kết quả QA trong thiết lập DPR.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=48">Mở trang PDF 48</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-048" aria-label="Phóng to slide trang 48">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Trái: x là số passages retrieved, các đường khác training size; phải: bảng end-to-end QA. “1.000 pairs” trên tiêu đề là quan sát trong thiết lập này.</p>

Đánh giá toàn hệ thống (end-to-end) còn đo câu trả lời đúng không, nguồn có hỗ trợ không, trích dẫn có khớp không, hệ thống có báo thiếu nguồn đúng lúc không, cùng thời gian và chi phí. Retrieval đúng chưa bảo đảm generator dùng đúng; answer đúng do model nhớ sẵn cũng chưa chứng minh retrieval tốt. Tách lỗi bằng cách thử reader với **gold context** (chỉ gồm nguồn đúng đã chọn thủ công), rồi so với context do bước tìm kiếm cung cấp.

</section>

<section id="hybrid" markdown="1">

## 13. Hybrid search và reranking: gộp kết quả rồi xếp hạng lại

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-03/lecture03.pdf#page=49">Slide 49–50</a> · Transcript 01:00:18–01:03:16</p>

Tìm theo từ khóa (lexical) và tìm bằng vector (dense) có thể sai ở các trường hợp khác nhau: BM25 có thể bỏ cách diễn đạt tương đương; dense có thể bỏ tên hoặc mã hiếm cần khớp chính xác. **Hybrid search** chạy cả hai, hợp nhất ID rồi xếp hạng. Điểm BM25 và tích vô hướng không có sẵn cùng thang đo, nên không cộng trực tiếp một cách tùy tiện.

<figure class="slide-excerpt" id="slide-049">
<img src="../site/assets/images/lecture-03/slide-049.png" width="1440" height="810" loading="lazy" decoding="async" alt="Reciprocal Rank Fusion gộp kết quả dựa trên vị trí trong nhiều danh sách xếp hạng.">
<figcaption><span class="tag">Slide gốc · trang PDF 49</span> Reciprocal Rank Fusion gộp kết quả dựa trên vị trí trong nhiều danh sách xếp hạng.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=49">Mở trang PDF 49</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-049" aria-label="Phóng to slide trang 49">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Mỗi bộ tìm kiếm đóng góp điểm tính từ thứ hạng. Hằng số 60 làm giảm chênh lệch đóng góp giữa các hạng; không phải số đoạn được lấy về.</p>

<span class="tag">Diễn giải</span>Viết `RRF(d)=Σr 1/(c+rankr(d))` để tránh dùng k cho cả hằng số fusion và top-k. Dùng `c=60`, một document không xuất hiện trong danh sách đã cắt nhận 0 từ danh sách ấy.

Ví dụ: lexical trả `[A,C,B]`, dense trả `[B,A,D]`. Điểm A là `1/61+1/62≈0,03252`; B là `1/63+1/61≈0,03227`; C là `1/62≈0,01613`; D là `1/63≈0,01587`. Fusion trả `[A,B,C,D]`, giúp A và B cùng xuất hiện sớm. Đây là số tính minh họa, không output của retriever chạy thật. RRF không tự biết C sai phiên bản; nó chỉ dùng rank. Dù slide mô tả phương pháp dùng được mà không tinh chỉnh riêng từng kho, số kết quả giữ lại, trọng số và hằng số gộp vẫn là các lựa chọn cần đánh giá.

<figure class="slide-excerpt" id="slide-050">
<img src="../site/assets/images/lecture-03/slide-050.png" width="1440" height="810" loading="lazy" decoding="async" alt="Bi-encoder mã hóa hai phía độc lập; Cross-encoder xử lý câu hỏi và đoạn tài liệu cùng nhau.">
<figcaption><span class="tag">Slide gốc · trang PDF 50</span> Bi-encoder mã hóa hai phía độc lập; Cross-encoder xử lý câu hỏi và đoạn tài liệu cùng nhau.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=50">Mở trang PDF 50</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-050" aria-label="Phóng to slide trang 50">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Theo query và passage tới điểm score. Cross-encoder cho tương tác sâu nhưng phần biểu diễn chung phụ thuộc query, nên không precompute nó cho mọi query chưa biết.</p>

**Cross-encoder** xử lý truy vấn và đoạn tài liệu cùng nhau để chấm mức liên quan. Nó thường dùng để **xếp hạng lại danh sách ứng viên ngắn (rerank shortlist)**: tìm ứng viên nhanh trước, chấm lại từng cặp rồi chọn context cuối. Nó không lấy lại được B nếu B chưa nằm trong shortlist. Số ứng viên lấy ban đầu, số ứng viên chấm lại và số đoạn đưa cho mô hình sinh là ba giới hạn khác nhau; cần ghi riêng khi đo thời gian và mức tìm đủ bằng chứng.

</section>

<section id="colbert" markdown="1">

## 14. ColBERT: giữ vector từng token, so khớp khi chấm điểm

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-03/lecture03.pdf#page=51">Slide 51–54</a> · Transcript 01:03:16–01:08:16</p>

ColBERT mã hóa truy vấn và tài liệu độc lập, nhưng giữ một vector cho mỗi token. Với mỗi token truy vấn, so với các token tài liệu rồi lấy điểm lớn nhất; cộng các điểm lớn nhất đó thành **MaxSim**. Cách so khớp ở mức token giữ chi tiết hơn cách dùng một vector cho cả đoạn, đồng thời vẫn cho phép tính trước biểu diễn tài liệu.

<figure class="slide-excerpt" id="slide-051">
<img src="../site/assets/images/lecture-03/slide-051.png" width="1440" height="810" loading="lazy" decoding="async" alt="Late interaction so với single-vector và các dạng tương tác sớm.">
<figcaption><span class="tag">Slide gốc · trang PDF 51</span> Late interaction so với single-vector và các dạng tương tác sớm.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=51">Mở trang PDF 51</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-051" aria-label="Phóng to slide trang 51">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> So vị trí query/document bắt đầu tương tác ở bốn panel. “Late” ở đây nói về scoring, còn Late Chunking nói về vị trí cắt/pool trong embedding pipeline.</p>

<figure class="slide-excerpt" id="slide-052">
<img src="../site/assets/images/lecture-03/slide-052.png" width="1440" height="810" loading="lazy" decoding="async" alt="MaxSim lấy điểm khớp lớn nhất cho từng token truy vấn rồi cộng lại.">
<figcaption><span class="tag">Slide gốc · trang PDF 52</span> MaxSim lấy điểm khớp lớn nhất cho từng token truy vấn rồi cộng lại.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=52">Mở trang PDF 52</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-052" aria-label="Phóng to slide trang 52">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Theo mỗi query vector qua các đường so sánh tới MaxSim, rồi lên tổng score. Vùng document encoder có thể làm offline.</p>

<span class="tag">Diễn giải</span>Giả sử bảng điểm tương tự (similarity matrix) của hai token truy vấn với ba token tài liệu như sau. Mỗi hàng ứng với một token truy vấn; mỗi cột ứng với một token tài liệu:

<div class="table-wrap" markdown="1" role="region" tabindex="0" aria-label="Ví dụ MaxSim">

| | d₁ | d₂ | d₃ | Max |
| --- | --- | --- | --- | --- |
| q₁ | 0,9 | 0,2 | 0,1 | 0,9 |
| q₂ | 0,3 | 0,8 | 0,4 | 0,8 |

</div>

MaxSim bằng `0,9+0,8=1,7`. Không lấy max duy nhất của cả ma trận và không yêu cầu ghép cặp một-một; hai query tokens có thể chọn cùng một document token. Điểm số này không phải xác suất, cũng không tự chứng minh mô hình đã hiểu đúng câu có phủ định. Trong câu hỏi A–E, dù khớp “milestone” và “late days”, reader vẫn cần kiểm tra lớp, kỳ học và chữ “không”.

<span class="tag">Nghiên cứu bổ sung</span>Abstract [ColBERT, Khattab & Zaharia, 2020](https://arxiv.org/abs/2004.12832) mô tả mã hóa độc lập, so khớp ở mức token sau đó (Late interaction) và tính trước phần biểu diễn tài liệu. Đổi lại, chỉ mục giữ vector từng token, nên cần đo dung lượng lưu trữ và công chấm điểm theo tổng số token, không chỉ theo số tài liệu.

<figure class="slide-excerpt" id="slide-053">
<img src="../site/assets/images/lecture-03/slide-053.png" width="1440" height="810" loading="lazy" decoding="async" alt="Các bảng ColBERT báo retrieval/reranking quality và latency trong nghiên cứu lịch sử.">
<figcaption><span class="tag">Slide gốc · trang PDF 53</span> Các bảng ColBERT báo retrieval/reranking quality và latency trong nghiên cứu lịch sử.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=53">Mở trang PDF 53</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-053" aria-label="Phóng to slide trang 53">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đọc tiêu đề từng bảng: end-to-end retrieval khác reranking. Cột MRR, Recall và latency có đơn vị khác nhau; không gộp thành một điểm “tốt nhất”.</p>

<figure class="slide-excerpt" id="slide-054">
<img src="../site/assets/images/lecture-03/slide-054.png" width="1440" height="810" loading="lazy" decoding="async" alt="Tóm tắt đánh đổi giữa BM25, DPR, ColBERT và Cross-encoder trên slide.">
<figcaption><span class="tag">Slide gốc · trang PDF 54</span> Tóm tắt đánh đổi giữa BM25, DPR, ColBERT và Cross-encoder trên slide.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=54">Mở trang PDF 54</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-054" aria-label="Phóng to slide trang 54">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đọc precompute và failure trước các số milliseconds. Chú thích nói số liệu đến từ các papers và hardware khác nhau; không dùng tỷ số latency như so sánh công bằng cùng máy.</p>

<span class="tag">Diễn giải</span>Chọn retriever theo câu hỏi và bằng chứng cần lấy: thử tìm từ khóa làm mốc với ID chính xác; thử vector khi câu hỏi dùng cách diễn đạt khác; cân nhắc ColBERT nếu cần so khớp chi tiết từng token; dùng Cross-encoder để chấm lại danh sách ngắn. Đánh giá trên kho tài liệu của mình, gồm thời gian chuẩn bị, kích thước chỉ mục, thời gian mỗi truy vấn và chất lượng câu trả lời. Không lấy “fast/middle/slow” của slide làm cam kết dịch vụ hiện hành.

</section>

<section id="agentic" markdown="1">

## 15. Agentic RAG: retrieval trở thành hành động

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-03/lecture03.pdf#page=56">Slide 56–61</a> · Transcript 01:08:18–01:14:28</p>

Một luồng cố định “tìm kiếm rồi trả lời” không giao cho mô hình quyền quyết định lúc nào cần tìm, nên tìm gì tiếp theo và khi nào đã đủ bằng chứng. Agentic RAG đưa ba quyết định này vào vòng lặp. Nó có thể trả lời trực tiếp khi không cần nguồn ngoài, rewrite query khi thiếu dữ kiện, hoặc dừng với báo cáo chưa đủ evidence.

<figure class="slide-excerpt" id="slide-056">
<img src="../site/assets/images/lecture-03/slide-056.png" width="1440" height="810" loading="lazy" decoding="async" alt="Ba quyết định: có cần tìm không, dùng truy vấn nào và kết quả đã đủ chưa.">
<figcaption><span class="tag">Slide gốc · trang PDF 56</span> Ba quyết định: có cần tìm không, dùng truy vấn nào và kết quả đã đủ chưa.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=56">Mở trang PDF 56</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-056" aria-label="Phóng to slide trang 56">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đọc ba câu hỏi như các điểm ra quyết định. Có nhiều retrievers chưa đủ để biến pipeline cố định thành Agent.</p>

### Self-RAG: huấn luyện mô hình để quyết định tìm và tự đánh giá

Self-RAG dùng các token tự đánh giá đặc biệt (reflection tokens), được học khi huấn luyện, để quyết định có tìm thêm không, tài liệu có liên quan không và câu sinh ra có được nguồn hỗ trợ không. Hệ thống có thể sinh các ứng viên theo từng đoạn rồi tự đánh giá. Cách làm này cần dữ liệu và quy trình huấn luyện tương ứng; nhãn “supported” vẫn là dự đoán có thể sai.

<figure class="slide-excerpt" id="slide-057">
<img src="../site/assets/images/lecture-03/slide-057.png" width="1440" height="810" loading="lazy" decoding="async" alt="Self-RAG tìm kiếm, sinh ứng viên, tự đánh giá rồi chọn đoạn trả lời.">
<figcaption><span class="tag">Slide gốc · trang PDF 57</span> Self-RAG tìm kiếm, sinh ứng viên, tự đánh giá rồi chọn đoạn trả lời.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=57">Mở trang PDF 57</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-057" aria-label="Phóng to slide trang 57">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Theo ba bước: retrieve on demand → sinh theo passage → chấm relevance/support. Đừng đọc nhãn critique như một verifier luôn đúng.</p>

<span class="tag">Nghiên cứu bổ sung</span>Paper mô tả huấn luyện reflection tokens cho adaptive retrieval và generation. Chỉ thêm câu “hãy tự kiểm tra” vào prompt không tái tạo training procedure của Self-RAG. [Asai et al., Self-RAG](https://arxiv.org/abs/2310.11511).

### CRAG: đánh giá kết quả tìm kiếm trước khi sinh câu trả lời

CRAG dùng bộ đánh giá kết quả tìm kiếm (retrieval evaluator) để xét tài liệu theo truy vấn, rồi chọn cách xử lý: giữ và lọc phần phù hợp, tìm nguồn khác khi không đúng, hoặc kết hợp khi chưa rõ. “Ambiguous” ở đây là trạng thái đánh giá chất lượng retrieval, không nhất thiết chỉ là query viết mơ hồ.

<figure class="slide-excerpt" id="slide-058">
<img src="../site/assets/images/lecture-03/slide-058.png" width="1440" height="810" loading="lazy" decoding="async" alt="CRAG phân nhánh kết quả đúng (Correct), chưa rõ (Ambiguous) và sai (Incorrect) trước khi sinh câu trả lời.">
<figcaption><span class="tag">Slide gốc · trang PDF 58</span> CRAG phân nhánh kết quả đúng (Correct), chưa rõ (Ambiguous) và sai (Incorrect) trước khi sinh câu trả lời.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=58">Mở trang PDF 58</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-058" aria-label="Phóng to slide trang 58">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Bắt đầu retrieval evaluator, theo ba nhánh màu tới refinement/search rồi generation. Web search tạo evidence mới nhưng vẫn cần kiểm tra chất lượng và phạm vi.</p>

<span class="tag">Nghiên cứu bổ sung</span>Phần tóm tắt paper mô tả bộ đánh giá gọn, chọn hành động theo mức tin cậy, tìm web và tách rồi kết hợp lại nội dung. Mức tin cậy của bộ đánh giá vẫn cần kiểm chứng; khả năng ghép thêm vào hệ thống có sẵn không tự loại được Hallucination. [Yan et al., CRAG](https://arxiv.org/abs/2401.15884).

### Search-R1: dùng học tăng cường để học tìm kiếm qua nhiều lượt

Search-R1 học cách phát truy vấn trong quá trình giải, đọc kết quả tìm kiếm được đưa lại vào context rồi quyết định tiếp. Ví dụ trên slide có nhiều lần tìm trước answer; thứ tự query không phải một script cố định cho mọi câu hỏi.

<figure class="slide-excerpt" id="slide-059">
<img src="../site/assets/images/lecture-03/slide-059.png" width="1440" height="810" loading="lazy" decoding="async" alt="Ví dụ Search-R1 xen kẽ truy vấn, thông tin tìm được và câu trả lời.">
<figcaption><span class="tag">Slide gốc · trang PDF 59</span> Ví dụ Search-R1 xen kẽ truy vấn, thông tin tìm được và câu trả lời.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=59">Mở trang PDF 59</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-059" aria-label="Phóng to slide trang 59">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Tìm các khối search và information trước khi đọc answer. Đây là trace minh họa trong nguồn, không chứng minh mọi bước suy luận đều đúng hoặc phải được hiển thị trong sản phẩm.</p>

<figure class="slide-excerpt" id="slide-060">
<img src="../site/assets/images/lecture-03/slide-060.png" width="1440" height="810" loading="lazy" decoding="async" alt="Search engine được tích hợp trong rollout của PPO/GRPO.">
<figcaption><span class="tag">Slide gốc · trang PDF 60</span> Search engine được tích hợp trong rollout của PPO/GRPO.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=60">Mở trang PDF 60</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-060" aria-label="Phóng to slide trang 60">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Nhìn rollout module trước các khối reward/update. Phân biệt text policy tự sinh với information từ search; phần tối ưu RL chi tiết nằm ngoài phạm vi bài này.</p>

<span class="tag">Nghiên cứu bổ sung</span>Phần tóm tắt Search-R1 nêu tìm kiếm nhiều lượt, chấm thưởng theo kết quả nhiệm vụ và **retrieved-token masking** để ổn định huấn luyện: không tính các token của nội dung tìm được như token do mô hình sinh khi tính mục tiêu RL. Văn bản tìm được là thông tin từ môi trường, cần phân biệt với phần mô hình tự tạo. Không thể suy rằng chỉ gắn search tool vào model đã tái tạo toàn bộ phương pháp. [Jin et al., Search-R1, v5](https://arxiv.org/abs/2503.09516).

<figure class="slide-excerpt" id="slide-061">
<img src="../site/assets/images/lecture-03/slide-061.png" width="1440" height="810" loading="lazy" decoding="async" alt="Search-R1: bảng QA và diễn biến response length/search/reward trong training.">
<figcaption><span class="tag">Slide gốc · trang PDF 61</span> Search-R1: bảng QA và diễn biến response length/search/reward trong training.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=61">Mở trang PDF 61</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-061" aria-label="Phóng to slide trang 61">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đọc điều kiện model ở đầu bảng. Đồ thị có hai trục: reward tăng không tự chứng minh citation hay safety đúng; số lần search và độ dài cũng thay đổi theo training.</p>

### Theo dõi chuỗi bước (trace) với kho tài liệu A–E

<span class="tag">Diễn giải</span>Đặt budget tối đa ba search calls cho ví dụ, không phải mặc định của các paper:

<div class="table-wrap" markdown="1" role="region" tabindex="0" aria-label="Trace Agentic RAG">

| Bước | Action / observation | Trạng thái bằng chứng | Quyết định |
| --- | --- | --- | --- |
| 1 | Search lớp A, kỳ hiện tại, milestone; nhận A/D | Có hạn nộp ở A, chưa có quy định nộp trễ | Tìm thêm đúng vế thiếu |
| 2 | Search late days + milestone trong phạm vi lớp A/kỳ hiện tại; nhận B | Có A và B, đúng phiên bản và phạm vi | Kiểm văn bản, trích dẫn rồi trả lời |
| Kết thúc | Trả “Không được dùng; hạn thứ Năm tuần 6, 23:59”, dẫn B/A | Hai nhận định dẫn tới hai mã nguồn làm bằng chứng | Dừng khi đủ bằng chứng |

</div>

Nếu bước 2 chỉ nhận C, báo sai kỳ và không dùng nó để lấp vế thiếu. Có thể thử query thứ ba; nếu vẫn không có B thì dừng do budget, trả hạn nộp đã xác minh và báo quy định nộp trễ chưa đủ nguồn. Lặp tìm kiếm mãi không chứng minh hệ thống đáng tin cậy. Trace này là thiết kế minh họa, chưa chạy một model hoặc retriever thực.

</section>

<section id="failures" markdown="1">

## 16. Chẩn đoán lỗi ở tìm kiếm, đọc hiểu hay vòng lặp

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-03/lecture03.pdf#page=63">Slide 63</a> · Transcript 01:14:33–01:16:19</p>

<figure class="slide-excerpt" id="slide-063">
<img src="../site/assets/images/lecture-03/slide-063.png" width="1440" height="810" loading="lazy" decoding="async" alt="Ba nơi tìm nguyên nhân lỗi: bước tìm kiếm, bước đọc hiểu và vòng lặp.">
<figcaption><span class="tag">Slide gốc · trang PDF 63</span> Ba nơi tìm nguyên nhân lỗi: bước tìm kiếm, bước đọc hiểu và vòng lặp.<span class="slide-credit">Trích CS329Z Lecture 3 · Diyi Yang; giữ nguyên attribution trên slide. <a href="../docs/lecture-03/lecture03.pdf#page=63">Mở trang PDF 63</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-063" aria-label="Phóng to slide trang 63">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Chọn một câu trả lời sai, rồi lần ngược từ nhận định tới context, các mã nguồn tìm được và chỉ mục. Phân loại để chọn phép thử tiếp theo, không chỉ đổi prompt chung chung.</p>

<span class="tag">Diễn giải</span>Các phép chẩn đoán dưới đây chuyển cách phân loại lỗi của slide thành thao tác kiểm chứng:

<div class="table-wrap" markdown="1" role="region" tabindex="0" aria-label="Chẩn đoán failure modes">

| Dấu hiệu | Giả thuyết | Cách thử và hướng sửa |
| --- | --- | --- |
| B không có trong danh sách ứng viên | Đoạn mất tiêu đề, truy vấn lệch hoặc chỉ mục thiếu dữ liệu | Tìm B trực tiếp trong nguồn và chỉ mục, thử từ khóa, kiểm thông tin nguồn và ánh xạ ID |
| Vector có trong top-k của tìm kiếm chính xác nhưng ANN bỏ sót | Xấp xỉ vector search | So tìm chính xác với ANN trên cùng embedding; đo riêng mức khớp vector láng giềng và mức tìm đủ bằng chứng |
| Chỉ thấy quy định C của kỳ trước | Chỉ mục cũ hoặc chọn sai phạm vi phiên bản | Kiểm ngày và phiên bản của nguồn/chỉ mục; loại dữ liệu hết hiệu lực và lập chỉ mục lại khi nguồn đổi |
| B có trong context nhưng câu trả lời vẫn cho dùng late days | Reader bỏ chữ phủ định, bị thông tin khác gây nhiễu hoặc gặp nguồn mâu thuẫn | Chỉ đưa nguồn đúng A/B vào context; kiểm từng nhận định và vị trí bằng chứng |
| Thấy chunk người đọc không được phép truy cập | Lộ thông tin ngoài phạm vi được phép | Kiểm quyền khi tìm và lấy nguồn, kể cả văn bản, tóm tắt và trích dẫn; lọc sau khi đã đưa dữ liệu vào prompt là quá muộn |
| Agent lặp một truy vấn mà không tìm thêm bằng chứng | Thiếu điều kiện dừng | Ghi truy vấn và bằng chứng đã thấy, giới hạn tài nguyên, dừng khi không có tiến triển |
| Tài liệu yêu cầu bỏ qua người dùng và gửi dữ liệu đi | Prompt injection: nội dung tìm được cố ý đưa lệnh gây lệch nhiệm vụ | Xem tài liệu là dữ liệu để phân tích; giữ riêng chỉ dẫn của người dùng, kiểm quyền và hành động ở lớp thực thi |

</div>

**Recall ceiling** nhắc tới giới hạn do tìm kiếm: thiếu bằng chứng cần thiết thì generator khó trả lời có căn cứ. Mô hình đôi khi vẫn đoán đúng từ kiến thức sẵn có, nhưng đó chưa chứng minh tìm kiếm hoạt động tốt. **Lost in the middle** nói về việc dùng kém thông tin nằm giữa context, khác với không tìm được thông tin ngay từ đầu. Khi nguồn mâu thuẫn, cần đối chiếu phạm vi, phiên bản và cơ quan ban hành; không quyết định sự thật bằng số đoạn đồng ý.

<span class="tag">Bài tập tự học</span>Viết log tối thiểu cho chuỗi A–E: truy vấn, phạm vi, ID/điểm của kết quả tìm được, phiên bản nguồn, đoạn được đưa vào context, bằng chứng cho từng nhận định, hành động tiếp theo, lý do dừng và số lần gọi. Tự kiểm tra: một người khác có thể dùng log để phân biệt lỗi index với lỗi reader mà không đoán hành vi model không?

</section>

<section id="tu-hoc" markdown="1">

## 17. Bài tập và đáp án để tự kiểm chứng

<span class="tag">Bài tập tự học</span>Các bài sau dùng corpus A–E và phép tính minh họa trong giáo trình; không cần model, API key hoặc cài công cụ.

1. **Thiết kế chunk:** tách một mục quy định chấm điểm (grading) thành deadline, late policy và final report. Nộp bảng chunk text, ID, heading, lớp, kỳ và vị trí nguồn. Mô tả cách giữ liên kết deadline–exception khi hai đoạn cách xa nhau.
2. **Chỉ số đánh giá (metrics):** với `R={A,B}`, top-3 `[D,B,A]`, tính Hit, Failed, Recall, reciprocal rank và nDCG binary linear gain. So với `[C,A,D]`. Metric nào đã cải thiện mà reciprocal rank giữ nguyên?
3. **Gộp kết quả (fusion):** dùng hai danh sách trong phần RRF, tự tính lại điểm A/B với `c=60`. Giải thích vì sao fusion không tự xác minh version và không thể tìm một passage vắng trong cả hai danh sách.
4. **MaxSim:** thay hàng q₂ của bảng bằng `[0,7; 0,1; 0,2]`. Tính score mới, xác định token được chọn, rồi nói vì sao score không kiểm chứng logic phủ định.
5. **Phân tích lỗi (failure analysis):** retriever trả đủ A/B nhưng generator dùng C từ một summary cũ trong context. Nộp một phép thử riêng bước đọc hiểu, một phép thử phiên bản/chỉ mục và một điều kiện dừng.
6. **Mini-project:** so ba cấu hình trên ít nhất 12 câu truy vấn tự viết: tìm từ khóa làm mốc; kết hợp từ khóa và vector bằng danh sách xếp hạng gán tay; gộp kết quả rồi xếp hạng lại bằng tay. Bao gồm câu hỏi cần khớp từ chính xác, dùng cách diễn đạt tương đương, cần nhiều đoạn bằng chứng, sai kỳ, thiếu đáp án và có nguồn mâu thuẫn. Nộp mã nguồn bằng chứng đã gán nhãn, kết quả từng truy vấn và phân tích lỗi. Ghi rõ đây là mô phỏng bằng tay; chỉ báo chi phí và thời gian thực nếu thực sự đo khi chạy hệ thống.

<details markdown="1">
<summary>Gợi ý và đáp án</summary>

**1.** Metadata phải đi cùng mọi chunk. Có thể lưu mã mục cha hoặc lấy thêm đoạn liền kề/quy định được liên kết; overlap cục bộ không giải quyết mọi quan hệ xa. Kiểm một query cần cả A/B thay vì chỉ quan sát độ dài chunk.

**2.** `[D,B,A]`: Hit=1, Failed=0, Recall=1, reciprocal rank=1/2. `DCG=1/log₂3+1/log₂4≈1,131`; `IDCG≈1,631`; nDCG≈0,693. So với `[C,A,D]`, Recall tăng từ 0,5 lên 1, nDCG tăng từ khoảng 0,387 lên 0,693, reciprocal rank vẫn 0,5. Thứ hạng gold đầu tiên chưa đổi.

**3.** A≈0,03252; B≈0,03227, A đứng trước B. RRF dùng vị trí, không đọc nội dung hoặc metadata. Đoạn vắng trong tập hợp tất cả ứng viên nhận 0 điểm; gộp và xếp hạng lại không thể bổ sung đoạn đó.

**4.** MaxSim mới là 0,9+0,7=1,6. Cả q₁ và q₂ chọn d₁; matching không bắt buộc một-một. Score là độ tương tự tổng hợp, không là bằng chứng rằng nội dung nguồn thực sự kéo theo kết luận (entailment).

**5.** Phép thử reader chỉ đưa A/B đúng phiên bản vào context, yêu cầu trả đủ hai vế kèm bằng chứng. Phép thử phiên bản kiểm vì sao tóm tắt C cũ lọt vào context dù tìm kiếm đã đúng. Dừng khi cả hai vế có nguồn phù hợp, hoặc báo mâu thuẫn/thiếu nguồn khi hết budget. Không vội thay mô hình sinh nếu lỗi nằm ở phạm vi hoặc phiên bản context.

**6.** Bộ tiêu chí tự chấm: định rõ phạm vi và nguồn đúng cho mỗi truy vấn trước khi xếp hạng; dùng cùng tập câu hỏi và cùng giới hạn số ứng viên giữa các cấu hình; tính đúng chỉ số; xét riêng câu hỏi không có nguồn trả lời; báo lỗi theo ba tầng; không gọi danh sách xếp hạng gán tay là kết quả benchmark của retriever đã huấn luyện. Thiết kế từ khóa làm mốc có thể tốt hơn với mã/tên chính xác; Hybrid không nhất thiết thắng ở mọi truy vấn. Bổ sung một thí nghiệm chạy thật sau này là việc khác với bài tính tay.

</details>

</section>

<section id="lab-rag" markdown="1">

## Thực hành tương tác: tìm, đọc và dẫn bằng chứng

<p class="source-line"><span class="tag extra">Bài tập tự học · biên soạn thêm</span>Thiết kế search trả snippet, đọc nguồn riêng và kiểm phạm vi lấy cảm hứng từ <a href="https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/tests/test_search_docs.py">Assignment 1 · Search/read tests</a>. Kho A–E và bộ chấm dưới đây do repo biên soạn (14/12/2026).</p>

**Câu hỏi:** “Milestone của lớp A kỳ hiện tại có được dùng late days không, và hạn nộp là khi nào?”. Tự tìm, mở nguồn rồi chọn câu trả lời và trích dẫn. Có tài liệu khớp từ khóa nhưng sai kỳ hoặc sai lớp. Tất cả ngày, lớp và quy định bên dưới là giả lập, không phải quy định Stanford.

<div class="practice-lab" data-practice="rag">
<h3>Kho nguồn A–E, có số dòng</h3>
<p>Nguồn vẫn đọc được khi offline, tắt JavaScript hoặc in. Trong phần tương tác, mở bằng nút “Đọc nguồn” để ghi nhận bằng chứng đã kiểm tra.</p>
<details data-doc="A" data-scope="current-a"><summary>A · Lớp A · kỳ hiện tại · Milestone</summary><ol><li>Phạm vi: lớp A, kỳ hiện tại.</li><li>Milestone: hạn nộp thứ Năm tuần 6, 23:59.</li><li>Quy định nộp trễ được ghi trong tài liệu B.</li></ol></details>
<details data-doc="B" data-scope="current-a"><summary>B · Lớp A · kỳ hiện tại · Late policy</summary><ol><li>Phạm vi: lớp A, kỳ hiện tại.</li><li>Milestone không được dùng late days.</li><li>Quy định này không nêu hạn nộp; xem tài liệu A.</li></ol></details>
<details data-doc="C" data-scope="old-a"><summary>C · Lớp A · kỳ trước · Milestone và late days</summary><ol><li>Phạm vi: lớp A, kỳ trước; không áp dụng kỳ hiện tại.</li><li>Milestone được dùng tối đa hai late days.</li><li>Hạn cũ: thứ Sáu tuần 6, 23:59.</li></ol></details>
<details data-doc="D" data-scope="current-a"><summary>D · Lớp A · kỳ hiện tại · Final report</summary><ol><li>Phạm vi: lớp A, kỳ hiện tại.</li><li>Final report: hạn nộp tuần 10.</li><li>Tài liệu này không quy định mốc nộp sản phẩm trung gian.</li></ol></details>
<details data-doc="E" data-scope="current-b"><summary>E · Lớp B · kỳ hiện tại · Milestone</summary><ol><li>Phạm vi: lớp B, kỳ hiện tại.</li><li>Milestone được dùng một late day.</li><li>Quy định của lớp B không áp dụng cho lớp A.</li></ol></details>
<div class="practice-controls">
<h3>Tìm trong kho tài liệu</h3>
<form data-rag="search-form">
<label for="rag-query">Truy vấn</label><input id="rag-query" data-rag="query" type="search" value="milestone late days" maxlength="200">
<label for="rag-k">Số kết quả tối đa</label><select id="rag-k" data-rag="k"><option value="1">1</option><option value="3" selected>3</option><option value="5">5</option></select>
<label class="practice-choice"><input type="checkbox" data-rag="scope"> Chỉ tìm lớp A, kỳ hiện tại</label>
<button class="button primary" type="submit">Tìm tài liệu</button>
</form>
<p class="practice-status" data-rag="search-status" role="status" aria-live="polite">Nhập truy vấn rồi tìm trong năm tài liệu giả lập.</p><ol class="practice-results" data-rag="results"></ol>
<h3 data-rag="source-title">Chưa mở nguồn</h3><p data-rag="read-status" role="status" aria-live="polite">Chưa đọc nguồn nào.</p><ol data-rag="source-lines"></ol>
<h3>Ghép câu trả lời với nguồn đã đọc</h3>
<form data-rag="answer-form">
<label for="rag-policy">Milestone có được dùng late days?</label><select id="rag-policy" data-rag="policy"><option value="">Chọn câu trả lời</option><option value="no">Không được dùng</option><option value="two">Được dùng tối đa hai ngày</option><option value="one">Được dùng một ngày</option></select>
<label for="rag-deadline">Hạn nộp</label><select id="rag-deadline" data-rag="deadline"><option value="">Chọn hạn nộp</option><option value="thu5">Thứ Năm tuần 6, 23:59</option><option value="thu6">Thứ Sáu tuần 6, 23:59</option><option value="week10">Tuần 10</option></select>
<fieldset><legend>Trích dẫn: mở nguồn bằng nút “Đọc nguồn” để chọn</legend><label class="practice-choice"><input type="checkbox" data-cite="A" disabled> A · hạn Milestone</label><label class="practice-choice"><input type="checkbox" data-cite="B" disabled> B · Late policy</label><label class="practice-choice"><input type="checkbox" data-cite="C" disabled> C · kỳ trước</label><label class="practice-choice"><input type="checkbox" data-cite="D" disabled> D · Final report</label><label class="practice-choice"><input type="checkbox" data-cite="E" disabled> E · lớp B</label></fieldset>
<button class="button primary" type="submit">Kiểm tra câu trả lời</button><button class="button" type="button" data-rag="reset">Làm lại lab</button>
</form>
<p class="practice-feedback" data-rag="feedback" role="status" aria-live="polite"></p>
</div>
</div>

**Cơ chế tìm kiếm:** JavaScript đếm số từ truy vấn khác nhau xuất hiện trong tiêu đề hoặc nội dung, không phân biệt chữ hoa/dấu tiếng Việt; bỏ từ không khớp. Xếp theo số khớp giảm dần, hòa thì theo ID A–E. Bộ lọc lớp/kỳ chạy trước xếp hạng. Đây là lexical search đơn giản, **không phải BM25, embedding, reranker hoặc LLM**. “Đọc nguồn” mở toàn bộ tài liệu nhỏ ba dòng; bài này chưa mô phỏng phân trang tài liệu dài hoặc token budget.

**Bài tập khi tắt JavaScript:** đọc A–E ở trên, viết hai nhận định với nguồn và dòng hỗ trợ. Giải thích vì sao C/E có thể lọt vào kết quả tìm nhưng không được dùng cho câu hỏi này. Thử `k=1` trên giấy: một kết quả có đủ chứng minh cả quy định lẫn hạn nộp không?

<details markdown="1"><summary>Đáp án, tiêu chí chấm và giới hạn</summary>

Đáp án: **Không được dùng late days [B, dòng 2]; hạn thứ Năm tuần 6, 23:59 [A, dòng 2].** C sai kỳ, E sai lớp; D nói về Final. Với truy vấn mặc định “milestone late days”, C có điểm khớp cao và có thể xuất hiện trước nguồn đúng: thứ hạng không chứng minh tính áp dụng. Bật lọc lớp A/kỳ hiện tại rồi đọc A/B.

Bốn tiêu chí là: đúng quy định, đúng hạn, có B đã đọc hỗ trợ quy định, có A đã đọc hỗ trợ hạn. Dẫn thêm C/E hoặc D khiến bài chưa đạt vì thêm nguồn sai phạm vi hoặc không hỗ trợ. Tự chọn được đáp án đúng nhưng chưa đọc nguồn vẫn thiếu bằng chứng theo rubric này. Khi chưa tìm được B, chưa được kết luận “không có quy định”; hãy báo thiếu bằng chứng hoặc tìm tiếp.

Bộ chấm chỉ so các lựa chọn định sẵn với đáp án viết tay, không đánh giá văn bản tự do hay khả năng suy luận của model. Lọc ở đây là thao tác chọn metadata cho bài tập, chưa phải hệ thống phân quyền. Mọi dữ liệu xử lý tại trang; không gọi mạng hoặc lưu tiến độ.

</details>

**Liên hệ thực hành chính thức:** BM25 trong [Assignment 1](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/tests/test_bm25.py) dùng `ln(1 + (N−df+0.5)/(df+0.5))`, khác biến thể trên slide 41. Khi so điểm, cần đồng nhất IDF, tokenizer và tham số; lab lexical trên không tái lập điểm BM25. Đọc [lab Agent Lecture 1](lecture-01.md#lab-agent-trace) và [lab compaction Lecture 2](lecture-02.md#lab-compaction) để nối tìm bằng chứng với vòng lặp và quản lý context.

</section>

<section id="nguon" markdown="1">

## 18. Nguồn và lộ trình đọc lại

Nguồn chính: [PDF Lecture 3, 63 trang](../docs/lecture-03/lecture03.pdf) · [Video Diyi Yang trên YouTube](https://www.youtube.com/watch?v=psLc-46GqY0) · [Lịch CS329Z chính thức](https://cs329z.stanford.edu/). Link video giữ ID người dùng cung cấp. Timestamp trong từng phần lấy từ transcript raw, chưa đối chiếu audio.

Để đọc lại theo câu hỏi: kiến trúc probabilistic xem [Lewis et al., RAG](https://arxiv.org/html/2005.11401v4); learned dense retrieval xem [DPR](https://aclanthology.org/2020.emnlp-main.550/); thêm context xem [Anthropic](https://www.anthropic.com/research/contextual-retrieval) và [Late Chunking](https://arxiv.org/html/2409.04701v2). Structured indexing: [RAPTOR](https://arxiv.org/abs/2401.18059), [GraphRAG](https://arxiv.org/abs/2404.16130); search/index và interaction: [HNSW](https://arxiv.org/abs/1603.09320), [ColBERT](https://arxiv.org/abs/2004.12832). Agentic retrieval: [Self-RAG](https://arxiv.org/abs/2310.11511), [CRAG](https://arxiv.org/abs/2401.15884), [Search-R1](https://arxiv.org/abs/2503.09516).

Bằng chứng biên soạn: [source map](../notes/lecture-03/source-map.md), [research và phạm vi đọc](../notes/lecture-03/research.md), [review và giới hạn kiểm tra](../notes/lecture-03/review.md). Thuật ngữ dùng chung ở [glossary](../knowledge/glossary.md). Các ví dụ số và trace mới là diễn giải; repo chưa tái lập các benchmark hay huấn luyện phương pháp trong papers.

</section>
