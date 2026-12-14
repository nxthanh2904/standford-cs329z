<!-- Source of truth: edit this file, then run scripts/build_site.py. -->

<header id="dau-trang">
<div class="eyebrow">Stanford CS329Z · Lesson 2</div>
<h1>Hiểu LLM để xây<br>Agent hiệu quả<span>LLMs for Builders · Context Engineering</span></h1>
<p class="lead">Trong một Agent dùng LLM, mô hình thường đề xuất bước tiếp theo bằng cách sinh văn bản có cấu trúc, chẳng hạn tên tool và tham số. Để xây ứng dụng tốt, bạn cần hiểu mô hình chọn đầu ra thế nào, dùng thông tin gì và vì sao có lúc phản hồi chậm. Bài này nối những cơ chế đó với việc chuẩn bị context, đo độ trễ và kiểm tra kết quả.</p>
<div class="meta"><span>Bài giảng: Michael Ryan</span><span>Slide: 176 trang</span><span>Transcript: khoảng 78 phút</span></div>
<div class="actions"><a class="button primary" href="#dinh-huong">Bắt đầu bài học</a><a class="button" href="../docs/lecture-02/slides.pdf">Slide gốc</a><a class="button" href="https://www.youtube.com/watch?v=Vr1NzH8bT44">Video gốc trên YouTube</a><button class="button js-only" id="print-page" type="button">In / Lưu PDF</button></div>
<p class="subtle">Biên soạn độc lập bằng tiếng Việt. Metadata mô tả raw ghi thu hình 28/09/2026 và đăng 11/11/2026; chưa kiểm chứng độc lập hai ngày này. Transcript còn lỗi ASR và câu hỏi không nghe rõ. Các nhãn “Diễn giải”, “Nghiên cứu bổ sung” và “Bài tập tự học” chỉ phần biên soạn thêm.</p>
</header>

<section id="dinh-huong" markdown="1">

## 1. Từ LLM Core đến quyết định thiết kế Agent

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-02/slides.pdf#page=2">Slide 2–5</a> · Transcript 00:43–03:50</p>

[Lecture 1](../site/lectures/lecture-01.html) phân rã Agent thành LLM Core, Reasoning, Memory, Tools và Environment. Bài này giải thích bên trong LLM Core. Bạn không cần tự huấn luyện một mô hình nền tảng (foundation model) để xây Agent, nhưng cần biết kiến trúc và quá trình huấn luyện ảnh hưởng thế nào đến việc sử dụng nó.

Michael Ryan dùng ba tầng để định hướng. **LLM Engineering** lo dữ liệu, kiến trúc, huấn luyện nền tảng, điều chỉnh hành vi sau đó và hạ tầng. **LLM Adaptation** điều chỉnh mô hình cho nhu cầu cụ thể, bằng huấn luyện thêm (Fine-tuning), học từ mô hình khác (Distillation), đưa ví dụ vào context hoặc các kỹ thuật như LoRA. **Applications** là lớp ứng dụng: chatbot, RAG và Agent. Đây là sơ đồ giảng viên đề xuất để phân chia công việc. CS329Z chủ yếu làm việc ở tầng Applications và dùng hiểu biết các tầng bên dưới để lựa chọn thiết kế.

<figure class="slide-excerpt" id="slide-added-002">
<img src="../site/assets/images/lecture-02/slide-002.png" width="1536" height="864" loading="lazy" decoding="async" alt="LLM Stack: Engineering, Adaptation và Applications; CS329Z tập trung vào tầng xây ứng dụng.">
<figcaption><span class="tag">Slide gốc · trang 2</span> LLM Stack: Engineering, Adaptation và Applications; CS329Z tập trung vào tầng xây ứng dụng.<span class="slide-credit">Trích từ CS329Z Lecture 02 · Michael Ryan. Giữ nguyên trang và attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=2">Mở trang PDF 2</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-added-002" aria-label="Phóng to slide trang 2">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đọc từ phần kiến trúc, dữ liệu và tài nguyên tính toán bên dưới lên phần điều chỉnh mô hình rồi ứng dụng Agent ở trên. Các đường màu là phạm vi môn học trong sơ đồ giảng viên, không là ranh giới cứng của kỹ thuật. Tự phân loại: đổi context và fine-tune weights nằm ở đâu?</p>

Sau bài này, hãy tự kiểm tra xem bạn có thể:

- Từ phân phối token, giải thích Greedy, Top-k, Top-p và Temperature mà không lẫn “tự tin” với “đúng”.
- Theo dấu Embedding → Attention → FFN → LM Head; phân biệt weights, activations và KV Cache.
- So sánh Full Attention, Linear Attention và Hybrid Attention theo chi phí và khả năng giữ thông tin.
- Phân biệt Pretraining, Midtraining, SFT, RLHF, RLVR; giải thích vai trò verifier trong agent training.
- Chẩn đoán độ trễ bằng Prefill, Decode, TTFT và TPOT.
- Thiết kế Structured I/O và context có bằng chứng, có ngân sách và có cách đo.

<div class="callout"><p class="callout-title"><span class="tag extra">Diễn giải</span>Cách đọc nếu bạn mới học AI</p><p><strong>Training</strong> điều chỉnh các tham số số học của mô hình (<strong>weights</strong>) từ dữ liệu. <strong>Inference</strong> dùng mô hình đã có để xử lý yêu cầu; gửi thêm thông tin trong context không tự cập nhật weights. <strong>Vector</strong> là một dãy số; <strong>ma trận</strong> là một bảng số. Bạn cần hiểu trực giác xác suất có điều kiện: dự đoán tiếp theo thay đổi khi đã biết thêm thông tin.</p><p>Đọc lần đầu, hãy theo ví dụ năm bản tin và các đoạn giải thích ý nghĩa trước công thức. Có thể đọc phần kiến trúc 4–5 và chi tiết huấn luyện 6–8 thành một lượt riêng. Các phần 9–13 nối trực tiếp với độ trễ, định dạng đầu ra và context của ứng dụng. Không cần GPU, API key hoặc tài khoản dịch vụ; có thể tra <a href="../knowledge/glossary.md">Glossary</a> khi gặp từ mới.</p></div>

### Ví dụ xuyên suốt: Agent kiểm kê bản tin

<span class="tag">Diễn giải</span>Người dùng giao: “Trong tập bản tin được cung cấp, tháng 8 hay tháng 9 có nhiều bài về kinh tế hơn? Liệt kê bằng chứng và không sửa dữ liệu nguồn.” Đây là ví dụ mới của giáo trình, lấy cảm hứng từ loại nhiệm vụ tổng hợp thông tin (aggregation) được nhắc ở cuối bài giảng.

Đầu vào là các file có ID, ngày và nội dung; trạng thái làm việc gồm danh sách file, nhãn chủ đề, tháng và tập ID đã xử lý. Agent chọn đọc file hoặc trích đoạn, nhận Observation, phân loại rồi cập nhật bảng đếm. Điều kiện hoàn thành là mọi file trong phạm vi đã được xử lý đúng một lần, có đường dẫn bằng chứng, và các trường hợp thiếu ngày/chủ đề chưa rõ được báo riêng.

Ví dụ nhỏ để tự tính: `A` (tháng 8, kinh tế), `B` (tháng 8, thể thao), `C` và `D` (tháng 9, kinh tế), `E` (tháng 9, văn hóa). Đáp án là tháng 9: 2 so với 1. Các số này do người biên soạn đặt ra, không phải kết quả model. Khi tập dữ liệu lớn lên, cùng nhiệm vụ sẽ làm lộ các vấn đề context, chi phí, schema và kiểm chứng mà bài này giải thích.

</section>

<section id="language-model" markdown="1">

## 2. Language Model học phân phối của chuỗi token

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-02/slides.pdf#page=7">Slide 7–13</a> · Transcript 04:04–07:43</p>

Một **Autoregressive Language Model** sinh từng token dựa trên chuỗi đứng trước nó. Để tính xác suất cả chuỗi, nhân các xác suất có điều kiện của từng token:

<pre aria-label="Xác suất chuỗi token"><code>P(x₁, …, xₙ) = ∏ᵢ P(xᵢ | x₁, …, xᵢ₋₁)
log P(x₁, …, xₙ) = Σᵢ log P(xᵢ | x&lt;ᵢ)</code></pre>

Trong công thức, xᵢ là token ở vị trí i; dấu | đọc là “khi đã biết”; ∏ là nhân các số hạng; Σ là cộng. x<ᵢ chỉ tất cả token đứng trước vị trí i. Dòng thứ hai dùng log để đổi phép nhân thành phép cộng.

Mỗi bước trả xác suất cho các token trong **vocabulary**, tức tập token mô hình có thể chọn. Hệ thống chọn token tiếp theo, nối nó vào **prefix** (phần chuỗi đã có), rồi tính tiếp. Ví dụ trong bài là “The class was about …”. Token đã chọn làm thay đổi điều kiện cho tất cả các bước sau; vì vậy một lựa chọn sớm có thể đưa câu trả lời sang hướng khác.

<div class="diagram" role="group" aria-label="Vòng lặp sinh token">
<p><span class="tag">Diễn giải</span>Một lượt sinh trong Agent kiểm kê</p>
<div class="diagram-row"><div class="node">1. Prefix: nội dung C và yêu cầu phân loại</div><div class="node">2. Model tính phân phối token tiếp theo</div><div class="node">3. Decoding chọn một token</div><div class="node">4. Nối vào prefix, lặp tới điều kiện dừng</div></div>
<p class="subtle">Một nhãn như economy có thể gồm nhiều token tùy tokenizer. Hoàn thành một token chưa có nghĩa hoàn thành bản ghi phân loại; code điều phối (harness) còn phải phân tích cấu trúc đầu ra (parse) và kiểm tra.</p>
</div>

<figure class="slide-excerpt" id="slide-added-008">
<img src="../site/assets/images/lecture-02/slide-008.png" width="1536" height="864" loading="lazy" decoding="async" alt="Phân rã xác suất câu thành các xác suất token có điều kiện theo prefix.">
<figcaption><span class="tag">Slide gốc · trang 8</span> Phân rã xác suất câu thành các xác suất token có điều kiện theo prefix.<span class="slide-credit">Trích từ CS329Z Lecture 02 · Michael Ryan. Giữ nguyên trang và attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=8">Mở trang PDF 8</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-added-008" aria-label="Phóng to slide trang 8">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Theo từng hàng: prefix dài thêm một token thì điều kiện bên phải dấu gạch cũng đổi. Dấu nhân ở cuối ghép các xác suất, không chấm độ đúng của câu. Đâu là lý do dùng tổng log probabilities khi chuỗi dài?</p>

**Token không đồng nhất với từ.** Tokenizer có thể tách một từ thành nhiều mảnh, hoặc có token cho dấu câu/khoảng trắng. Độ dài context tính bằng token của tokenizer cụ thể; không thể lấy số từ tiếng Việt làm số token chính xác. Con số vocabulary 128k trong Q&A là ví dụ, không là thuộc tính của mọi LLM.

Để tính xác suất chuỗi dài, cộng log probabilities thường ổn định hơn nhân trực tiếp nhiều số rất nhỏ. Điều đó không biến xác suất thành điểm đúng sai: một câu quen thuộc nhưng sai vẫn có thể có xác suất cao.

### Generative hay Discriminative?

Trong Q&A, giảng viên nhấn mạnh ranh giới không nên hiểu cứng. Tại một vị trí, chọn token trong vocabulary có thể nhìn như bài toán chọn một trong nhiều nhãn (multiclass classification). Khi các phân phối có điều kiện được ghép thành phân phối của cả chuỗi và có thể lấy mẫu để tạo chuỗi mới, ta gọi LM này là **Generative Model**. Nó cũng có thể được dùng để phân loại bằng một thiết kế đầu ra phù hợp.

<span class="tag">Diễn giải</span>Agent kiểm kê bản tin có thể sinh nhãn `economy` với xác suất cao vì những từ thường đi cùng chủ đề đó. Hệ thống vẫn cần đối chiếu nội dung và quy tắc nhãn. Xác suất sinh một nhãn không tự chứng minh nhãn khớp định nghĩa nghiệp vụ.

<details><summary>Tự kiểm tra: xác suất chuỗi và xác suất đúng</summary><p>Giả sử hai bước có xác suất lần lượt 0.5 và 0.2, xác suất chuỗi hai token là 0.1. Không được diễn giải 0.1 là “10% khả năng câu trả lời đúng”: xác suất này thuộc phân phối văn bản, còn độ đúng của câu trả lời cần tiêu chí và bằng chứng riêng.</p></details>

</section>

<section id="sampling" markdown="1">

## 3. Decoding quyết định cách đi qua phân phối token

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-02/slides.pdf#page=14">Slide 14–23</a> · Transcript 07:47–15:56</p>

LM tính điểm số cho các token; **decoding strategy** là quy tắc chọn token từ các điểm số đó. Khi chọn ngẫu nhiên theo xác suất, ta gọi là **sampling**. Giữ nguyên weights và prefix vẫn có thể tạo chuỗi khác nhau nếu cách lấy mẫu khác nhau.

<figure class="slide-excerpt" id="slide-added-018">
<img src="../site/assets/images/lecture-02/slide-018.png" width="1536" height="864" loading="lazy" decoding="async" alt="Các nhánh token sau prefix: Greedy và sampling có thể chọn những đường khác nhau.">
<figcaption><span class="tag">Slide gốc · trang 18</span> Các nhánh token sau prefix: Greedy và sampling có thể chọn những đường khác nhau.<span class="slide-credit">Trích từ CS329Z Lecture 02 · Michael Ryan. Giữ nguyên trang và attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=18">Mở trang PDF 18</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-added-018" aria-label="Phóng to slide trang 18">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> So token be có xác suất lớn nhất với begin được khoanh màu. Đi theo nhánh khác thay đổi prefix cho bước sau. Hình chưa chỉ ra một ngưỡng Top-p hay k cụ thể; dùng bảng và ví dụ số bên dưới để tự tính tập ứng viên.</p>

<div class="table-wrap" markdown="1">

| Phương pháp | Cơ chế | Đánh đổi cần hiểu |
| --- | --- | --- |
| Greedy | Chọn token có xác suất lớn nhất ở từng bước | Ít đa dạng; tối ưu cục bộ không bảo đảm chuỗi tốt nhất hay đáp án đúng |
| Top-k | Giữ k token có xác suất lớn nhất, chuẩn hóa lại xác suất rồi lấy mẫu | Số ứng viên cố định dù phân phối nhọn hay phẳng |
| Top-p / Nucleus | Sắp giảm dần, giữ tập nhỏ nhất có tổng xác suất đạt ít nhất p, chuẩn hóa lại xác suất rồi lấy mẫu | Số ứng viên thay đổi theo phân phối; p là tổng xác suất cần giữ, không phải tỷ lệ số token trong vocabulary |
| Temperature | Chia điểm số logits cho T rồi chuyển thành xác suất bằng Softmax | T thấp dồn xác suất vào token có điểm cao; T cao dàn đều xác suất hơn, không thêm tri thức |
| Beam Search | Giữ nhiều prefix ứng viên rồi mở rộng/chấm điểm | Tăng chi phí tính toán và bộ nhớ; cần quy tắc chấm điểm và xử lý độ dài |

</div>

<span class="tag">Diễn giải</span>Với phân phối giả định `A: 0.50, B: 0.25, C: 0.15, D: 0.10`, Top-k với k=2 giữ A, B. Top-p với p=0.8 phải giữ A, B, C vì A+B mới đạt 0.75. Sau chuẩn hóa, xác suất của A trong tập Top-p là 0.50/0.90 ≈ 0.556. Không được lấy 80% của bốn token rồi cắt theo số lượng.

### Temperature: công thức cần dùng

<pre aria-label="Temperature sampling"><code>pᵢ(T) = exp(zᵢ / T) / Σⱼ exp(zⱼ / T), T &gt; 0
T = 1: giữ softmax gốc
T → 0⁺: tập trung lên logits lớn nhất
T lớn hơn: phân phối thường phẳng hơn</code></pre>

`zᵢ` là **logit**, tức điểm số của token i trước khi đổi thành xác suất. Hàm **Softmax** lấy exp của từng điểm rồi chia cho tổng để các xác suất cộng lại bằng 1. exp là hàm mũ cơ số e. Nếu xuất phát từ các xác suất dương, công thức tương đương là `pᵢ^(1/T) / Σⱼ pⱼ^(1/T)`.

<div class="callout warning"><p><strong>Đính chính nguồn:</strong> slide 20 ghi “chia probabilities cho T rồi normalize”. Chia đồng đều như vậy sẽ triệt tiêu T và không đổi phân phối. Transcript 10:11–10:18 có nhắc logits; giáo trình dùng công thức trên. Không thay trực tiếp T=0 vào phép chia. Nếu chỉ có một token đạt điểm cao nhất, khi T tiến về 0 từ phía dương, lựa chọn tập trung vào token đó như Greedy. Nguồn đối chiếu: <a href="https://huggingface.co/blog/mlabonne/decoding-strategies">Decoding Strategies — Maxime Labonne</a>.</p></div>

<figure class="slide-excerpt" id="slide-20"><img src="../site/assets/images/lecture-02/slide-020.png" width="1536" height="864" loading="lazy" decoding="async" alt="Slide Temperature minh họa phân phối nhọn ở T thấp và phẳng hơn ở T cao; câu mô tả phép chia có lỗi được đính chính trong bài."><figcaption><span class="tag">Slide 20</span>Hình trực giác về Temperature; đọc cùng đính chính công thức ngay trên. Nguồn hình gốc ghi trong slide.<button class="button js-only enlarge-slide" type="button" data-slide="slide-20">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=20">Mở trang PDF 20</a>.</span></figcaption></figure>

### Thực hành chọn token (decoding) với phân phối nhỏ

<div class="demo llm-demo" id="decoding-playground" role="group" aria-labelledby="decoding-title">
<h4 id="decoding-title">Diễn giải · Thử thay đổi decoding</h4>
<p>Vocabulary giả định gồm A/B/C/D, phân phối gốc 50%/25%/15%/10%. Demo áp dụng temperature, rồi lọc Top-k hoặc Top-p, rồi chuẩn hóa. Đây là quy ước minh họa, không gọi model thật.</p>
<div class="llm-controls js-only">
<label for="decode-temperature">Temperature T: <output id="decode-temperature-value" for="decode-temperature">1.0</output></label>
<input id="decode-temperature" type="range" min="0.1" max="2" step="0.1" value="1">
<label for="decode-mode">Chiến lược</label><select id="decode-mode"><option value="all">Sampling toàn bộ</option><option value="greedy">Greedy</option><option value="k">Top-k</option><option value="p">Top-p</option></select>
<label for="decode-k">Số ứng viên k</label><select id="decode-k" disabled><option>1</option><option selected>2</option><option>3</option><option>4</option></select>
<label for="decode-p">Ngưỡng p: <output id="decode-p-value" for="decode-p">0.80</output></label><input id="decode-p" type="range" min="0.05" max="1" step="0.05" value="0.8" disabled>
<div id="decode-distribution" role="status" aria-live="polite"></div>
<button class="button" type="button" id="decode-sample">Chọn thử một token</button> <output id="decode-sampled" aria-live="polite"></output>
<button class="button" type="button" id="decode-reset">Đặt lại</button>
</div>
<p><strong>Mốc tự kiểm tra:</strong> T=1, Top-k=2 giữ A/B với 66,67%/33,33%; Top-p=0,8 giữ A/B/C với 55,56%/27,78%/16,67%. Giảm T có thể làm tập Top-p nhỏ đi. Greedy luôn chọn A trong ví dụ này vì T&gt;0 không đổi thứ hạng.</p>
<p class="subtle">Thử T=0,2 và T=2 rồi giải thích sự thay đổi. Lấy mẫu nhiều lần để quan sát sự biến thiên; một token được chọn chưa nói lên độ đúng của câu trả lời. Các chữ A–D ở đây không phải ID bản tin.</p>
</div>

### Những câu hỏi từ lớp

**Có thể đổi Temperature giữa quá trình sinh không?** Giảng viên cho rằng về cơ chế có thể làm và không thấy lý do tự thân làm hỏng KV Cache (13:26–13:36). Phần score để chọn token thay đổi; weights và K/V của prefix đã xử lý không vì thế tự đổi. Khả năng cấu hình thực tế còn phụ thuộc runtime; bài này không hướng dẫn một API cụ thể.

**Beam nào là tốt nhất?** Lời giảng nhắc các cách chấm bằng xác suất chuỗi, hàm ước lượng giá trị (value function) hoặc bộ kiểm tra bên ngoài (external verifier). Cần phân biệt Beam Search theo likelihood với search có verifier riêng: chấm bằng test có thể quan tâm correctness khác với chuỗi có xác suất cao nhất. Không có quy tắc “nhiều beams luôn tốt hơn”.

**Sampling chỉ dùng lúc người dùng chat?** Không. RL training cũng có thể cần model sinh rollout; khi đó cách sample ảnh hưởng dữ liệu mà thuật toán học nhận được. Temperature khi inference thông thường là tham số cấu hình (hyperparameter), không phải tham số mô hình được tự động học cùng mọi LM.

<span class="tag">Diễn giải</span>Với phân loại bản tin, bắt đầu bằng một cấu hình decoding cố định để dễ so sánh. Với tìm nhiều cách xử lý tài liệu lỗi, đa dạng có thể hữu ích. Trong cả hai trường hợp, đổi Temperature không thay thế schema, bộ kiểm tra (verifier) hay tập đánh giá có nhãn.

</section>

<section id="transformer" markdown="1">

## 4. Transformer biến token thành thông tin có ngữ cảnh

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-02/slides.pdf#page=25">Slide 25–60</a> · Transcript 16:04–28:26</p>

Sau lược sử N-gram, neural LM và RNN/LSTM, bài tập trung vào Transformer. Hình gốc của paper năm 2017 là **Encoder–Decoder**; bài giảng cắt phần encoder để giải thích Decoder-only LM. Đây là các thành phần dùng để giải thích cơ chế, không phải sơ đồ duy nhất của mọi mô hình.

### Embedding và Position

Token ID là mã số của token. Bảng embedding tra mã này để lấy vector biểu diễn, rồi vector đi qua nhiều khối xử lý (Transformer Blocks). Mỗi block cập nhật biểu diễn của token dựa vào những token nó được phép nhìn. Cách đưa thông tin vị trí vào phụ thuộc kiến trúc: hình slide dưới đây minh họa cộng positional embedding vào token embedding.

<p><span class="tag">Nghiên cứu bổ sung</span><a href="https://arxiv.org/html/2104.09864v5#S3.SS2">RoFormer, §3.2</a> mô tả RoPE: xoay các cặp thành phần của Query/Key (Q/K, được giải thích bên dưới) theo vị trí trong Attention; nhờ đó tích vô hướng (dot product) mang thông tin vị trí tương đối. Cơ chế này khác phép cộng positional embedding ở input. Không dùng sơ đồ slide 30 như mô tả bắt buộc của mọi decoder-only model.</p>

<figure class="slide-excerpt" id="slide-added-030">
<img src="../site/assets/images/lecture-02/slide-030.png" width="1536" height="864" loading="lazy" decoding="async" alt="Token embeddings được cộng với Positional Embedding trước các khối xử lý.">
<figcaption><span class="tag">Slide gốc · trang 30</span> Token embeddings được cộng với Positional Embedding trước các khối xử lý.<span class="slide-credit">Trích từ CS329Z Lecture 02 · Michael Ryan. Giữ nguyên trang và attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=30">Mở trang PDF 30</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-added-030" aria-label="Phóng to slide trang 30">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đọc từ token ID dưới cùng lên vector và dấu cộng với vector vị trí. Đừng nhầm dấu cộng này với causal mask. Nếu đổi thứ tự hai token, thông tin vị trí và các prefix mà chúng được nhìn sẽ thay đổi thế nào?</p>

**Causal Mask** trả lời “vị trí này được truy cập vị trí nào?”, còn **Positional Information** giúp biểu diễn quan hệ thứ tự/khoảng cách. Chúng có vai trò khác nhau. Trong Q&A 24:18–26:18, lớp cũng lưu ý causal mask đã chứa một ít thông tin thứ tự qua cấu trúc truy cập; vì thế nói model hoàn toàn không thể biết thứ tự nếu không thêm position là quá tuyệt đối. Bài dùng thông tin vị trí như cơ chế cung cấp tín hiệu trực tiếp, hữu ích cho học và tổng quát hóa.

### Theo dấu Q, K, V

<span class="tag">Diễn giải</span>Trước hết, hiểu vai trò của ba vector: <strong>Query (Q)</strong> dùng để so khớp; <strong>Key (K)</strong> là phần được đối chiếu; <strong>Value (V)</strong> là thông tin được kết hợp theo kết quả so khớp. Một <strong>Attention head</strong> thực hiện một bộ phép tính như vậy. Tích vô hướng nhân từng cặp phần tử tương ứng rồi cộng lại. Hãy tự tính một query với hai key hợp lệ trong một head. Các vector do người biên soạn đặt, không trích weights hay activations của model thật:

```text
q = [1, 0]; k₁ = [1, 0]; k₂ = [0, 1]
v₁ = [2, 0]; v₂ = [0, 2]; d_k = 2
1. Dot products: [q·k₁, q·k₂] = [1, 0]
2. Chia √d_k: scores = [0.70711, 0]
3. Softmax: [exp(0.70711), 1] / (exp(0.70711) + 1)
   ≈ [0.66976, 0.33024]
4. Trộn values: y = 0.66976×[2,0] + 0.33024×[0,2]
   ≈ [1.33952, 0.66048]
```

Key thứ nhất khớp query hơn nên value thứ nhất đóng góp nhiều hơn. Các trọng số attention này không tự chứng minh một quan hệ ngữ nghĩa hoặc đường suy luận. Nếu key thứ hai bị causal mask, score của nó thành −∞, trọng số thành 0 và output là `[2,0]`. Nếu cả hai key hợp lệ nhưng đổi q thành `[0,1]`, hãy kiểm tra output thành `[0.66048,1.33952]`.

Ở một Attention head, lấy biểu diễn `X` sau bước chuẩn hóa (normalization) trong sơ đồ bài giảng:

<pre aria-label="Scaled dot product attention"><code>Q = XW_Q (+ bias)      K = XW_K (+ bias)      V = XW_V (+ bias)
Scores = QKᵀ / √d_k + M
A = softmax(Scores)       # theo từng hàng
Y = AV

M[i,j] = 0 nếu j ≤ i;  −∞ nếu j &gt; i</code></pre>

Trong ký hiệu trên, X là bảng biểu diễn đầu vào; W là ma trận tham số; dấu ᵀ là chuyển vị, tức đổi hàng thành cột. d_k là số chiều của mỗi Key; M là bảng giới hạn vị trí được phép truy cập. Softmax được tính trên từng hàng để trọng số của các vị trí được phép cộng lại bằng 1.

Nếu `X` có n hàng và d chiều, Q/K có thể có n hàng và d_k chiều. `QKᵀ` có n×n phần tử: mỗi hàng mô tả một token đang so với các token khác. **Query** biểu diễn nhu cầu truy vấn, **Key** là phần dùng để đối chiếu, **Value** là thông tin được trộn theo trọng số Attention. Đây là trực giác về phép tính; Q/K/V là các vector được tính bằng các phép biến đổi có tham số học được (projections), không phải ba văn bản do người dùng viết.

`W_Q, W_K, W_V` là **weights** học khi training. Q/K/V là **activations**, được tính lại theo đầu vào và lớp. Khi inference thông thường, weights giữ nguyên nhưng activations thay đổi theo context. Các “viên nang” nhỏ trong hình là bias; Q&A 22:33–22:46 xác nhận điều đó.

Causal Mask chặn nhìn về tương lai khi dự đoán token tiếp theo. Nhờ vậy có thể tính trên toàn chuỗi training đã biết mà vẫn buộc từng vị trí chỉ dùng prefix hợp lệ. Chia cho **√d_k** giúp kiểm soát độ lớn dot products trước softmax; không phải chia cho toàn bộ chiều dài context.

<figure class="slide-excerpt" id="slide-37"><img src="../site/assets/images/lecture-02/slide-037.png" width="1536" height="864" loading="lazy" decoding="async" alt="Các projection WQ, WK, WV từ vector token tạo QKV; ma trận score có causal mask tam giác."><figcaption><span class="tag">Slide 37</span>Theo dấu từ token lên Q/K/V rồi score. Vùng bị mask không được đóng góp vào Attention.<button class="button js-only enlarge-slide" type="button" data-slide="slide-37">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=37">Mở trang PDF 37</a>.</span></figcaption></figure>

<figure class="slide-excerpt" id="slide-added-040">
<img src="../site/assets/images/lecture-02/slide-040.png" width="1536" height="864" loading="lazy" decoding="async" alt="Một Attention head: Q/K tạo điểm số, chia theo hệ số và dùng Softmax để tạo trọng số, rồi kết hợp các V.">
<figcaption><span class="tag">Slide gốc · trang 40</span> Một Attention head: Q/K tạo điểm số, chia theo hệ số và dùng Softmax để tạo trọng số, rồi kết hợp các V.<span class="slide-credit">Trích từ CS329Z Lecture 02 · Michael Ryan. Giữ nguyên trang và attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=40">Mở trang PDF 40</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-added-040" aria-label="Phóng to slide trang 40">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Theo mũi tên từ Q và K lên phép nhân, qua scaling/softmax, rồi nhân với V. So với slide 37: QK chưa phải đầu ra Attention. Tự kiểm tra: tensor nào có trọng số theo các vị trí và tensor nào mang thông tin được trộn?</p>

### Từ một Attention head đến cả mô hình

**Multi-Head Attention** dùng nhiều bộ phép biến đổi có tham số để biểu diễn các quan hệ khác nhau. Các vector đầu ra được nối lại (concatenate), rồi biến đổi về số chiều mà mô hình sử dụng. Không nên gán cứng mỗi head một chức năng ngôn ngữ: hình chỉ mô tả cách tính, không chứng minh head nào luôn chuyên một nhiệm vụ.

<figure class="slide-excerpt" id="slide-48"><img src="../site/assets/images/lecture-02/slide-048.png" width="1536" height="864" loading="lazy" decoding="async" alt="Nhiều Attention heads được nối và chiếu qua WO với residual connection."><figcaption><span class="tag">Slide 48</span>Nhiều heads cùng xử lý biểu diễn rồi hợp nhất. Sơ đồ giữ kích thước phù hợp để cộng residual.<button class="button js-only enlarge-slide" type="button" data-slide="slide-48">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=48">Mở trang PDF 48</a>.</span></figcaption></figure>

Sau Attention là **Feed-Forward Network (FFN)** áp dụng cho từng vị trí. FFN thường gồm các phép biến đổi tuyến tính kết hợp với hàm kích hoạt phi tuyến; gọi nó chỉ là “một phép nhân ma trận” sẽ bỏ mất phần quan trọng. **Residual Connections** cộng biểu diễn cũ với phần cập nhật. **LayerNorm** chuẩn hóa đặc trưng theo thống kê và các tham số học được; không đồng nhất với ép vector có norm bằng 1.

<figure class="slide-excerpt" id="slide-added-054">
<img src="../site/assets/images/lecture-02/slide-054.png" width="1536" height="864" loading="lazy" decoding="async" alt="Một Transformer block gồm Attention, FFN, normalization và hai đường residual.">
<figcaption><span class="tag">Slide gốc · trang 54</span> Một Transformer block gồm Attention, FFN, normalization và hai đường residual.<span class="slide-credit">Trích từ CS329Z Lecture 02 · Michael Ryan. Giữ nguyên trang và attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=54">Mở trang PDF 54</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-added-054" aria-label="Phóng to slide trang 54">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Theo nhánh chính đi lên, rồi theo hai đường vòng tới dấu cộng. FFN nhận biểu diễn đã qua Attention; residual mang biểu diễn trước phép cập nhật tới đầu ra tương ứng. Phân biệt một block ở đây với N blocks trong slide 60.</p>

Xếp nhiều khối xử lý, thêm bước chuẩn hóa và **LM Head**, tức lớp biến biểu diễn số bên trong mô hình thành điểm số cho các token trong vocabulary. Softmax biến điểm số thành phân phối cho bước decoding. Ở cuối prefix, phân phối tương ứng được dùng để chọn token tiếp theo; sau đó vòng lặp tiếp tục.

<figure class="slide-excerpt" id="slide-60"><img src="../site/assets/images/lecture-02/slide-060.png" width="1536" height="864" loading="lazy" decoding="async" alt="Embedding và positional information qua N Transformer blocks, LayerNorm, LM Head và softmax trên vocabulary."><figcaption><span class="tag">Slide 60</span>Toàn bộ đường đi từ token đến phân phối dự đoán. Các trang 28–59 dựng từng khối của hình này.<button class="button js-only enlarge-slide" type="button" data-slide="slide-60">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=60">Mở trang PDF 60</a>.</span></figcaption></figure>

<p><span class="tag">Nghiên cứu bổ sung</span>Đối chiếu công thức scaling, masking và FFN với <a href="https://arxiv.org/html/1706.03762v7">Attention Is All You Need, §3</a>. Paper gốc dùng một bố trí normalization; sơ đồ bài giảng minh họa một bố trí khác. Không giả định mọi Decoder-only LM là bản sao nguyên kiến trúc 2017.</p>

</section>

<section id="attention-cost" markdown="1">

## 5. Full, Linear và Hybrid Attention đánh đổi điều gì?

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-02/slides.pdf#page=61">Slide 61–91</a> · Transcript 28:37–35:59</p>

Trong training hoặc prefill, toàn bộ input đã có sẵn. Self-Attention có thể tính các vị trí song song trong một layer, khác RNN phụ thuộc hidden state nối tiếp. Bảng trên slide 61 gọi đây là O(1) sequential operations theo chiều dài chuỗi. **Điều này không có nghĩa xử lý cả chuỗi tốn O(1) thời gian hoặc compute.** Ma trận n×n vẫn khiến phần Full Attention có chi phí cỡ O(n²d), với d là chiều biểu diễn liên quan.

<figure class="slide-excerpt" id="slide-61"><img src="../site/assets/images/lecture-02/slide-061.png" width="1536" height="864" loading="lazy" decoding="async" alt="Bảng so sánh complexity per layer và số sequential operations của self-attention và recurrence."><figcaption><span class="tag">Slide 61</span>Hai cột khác nhau: tổng công việc và độ phụ thuộc tuần tự. Bảng từ Attention Is All You Need.<button class="button js-only enlarge-slide" type="button" data-slide="slide-61">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=61">Mở trang PDF 61</a>.</span></figcaption></figure>

### Linear Attention: tổng hợp lịch sử vào trạng thái (state)

Bài giảng bỏ softmax trong ví dụ để minh họa tính kết hợp của phép nhân: `(QKᵀ)V = Q(KᵀV)`. Khi xử lý causal từng token, một dạng state đơn giản là:

<pre aria-label="State tuyến tính minh họa"><code>Sₜ = Sₜ₋₁ + kₜ vₜᵀ
yₜ = qₜᵀ Sₜ
# Quy ước q, k, v là column vectors; bỏ normalization để minh họa.</code></pre>

Trong dạng minh họa này, không cần lưu riêng K/V của mọi token. Mô hình gộp đóng góp mới vào một trạng thái S; kích thước bảng S không tăng theo số token n khi các chiều biểu diễn giữ cố định. Đổi lại, nhiều thông tin phải cùng tồn tại trong state nén: một chi tiết hiếm có thể khó khôi phục khi context lớn.

<span class="tag">Diễn giải</span>Theo dấu state 2×2 với column vectors, tiếp tục bỏ normalization như công thức trên:

```text
S₀ = [[0,0], [0,0]]
k₁ = [1,0]ᵀ; v₁ = [2,1]ᵀ
k₁v₁ᵀ = [[2,1], [0,0]] → S₁ = [[2,1], [0,0]]
k₂ = [0,1]ᵀ; v₂ = [1,3]ᵀ
k₂v₂ᵀ = [[0,0], [1,3]] → S₂ = [[2,1], [1,3]]
q₂ = [0,1]ᵀ → y₂ = q₂ᵀS₂ = [1,3]
```

Đọc từng hàng: lấy mỗi phần tử của K nhân với từng phần tử của V để tạo một bảng số (outer product), cộng bảng đó vào trạng thái cũ, rồi dùng Q để tính đầu ra từ trạng thái. **Tự kiểm tra:** nếu chỉ đổi v₂ thành `[1,4]ᵀ`, S₂ thành `[[2,1],[1,4]]` và y₂ thành `[1,4]`; kích thước state vẫn 2×2. Đây là minh họa đại số, không có nghĩa state giữ riêng một hàng cho mỗi token trong chuỗi bất kỳ.

<figure class="slide-excerpt" id="slide-added-070">
<img src="../site/assets/images/lecture-02/slide-070.png" width="1536" height="864" loading="lazy" decoding="async" alt="Linear Attention ở token đầu: K/V tạo trạng thái S₁, Query dùng trạng thái đó để tính đầu ra.">
<figcaption><span class="tag">Slide gốc · trang 70</span> Linear Attention ở token đầu: K/V tạo trạng thái S₁, Query dùng trạng thái đó để tính đầu ra.<span class="slide-credit">Trích từ CS329Z Lecture 02 · Michael Ryan. Giữ nguyên trang và attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=70">Mở trang PDF 70</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-added-070" aria-label="Phóng to slide trang 70">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Theo K và V vào S₁, sau đó theo Q tới phép nhân với state. Hình dùng quy ước row vectors, còn công thức trong bài dùng column vectors nên vị trí transpose có thể khác. So tiếp với slide 78 để thấy S₁ được cập nhật thành S₂, thay vì lưu thêm toàn bộ lịch sử K/V.</p>

<figure class="slide-excerpt" id="slide-78"><img src="../site/assets/images/lecture-02/slide-078.png" width="1536" height="864" loading="lazy" decoding="async" alt="Key và value của token mới tạo phần cập nhật cộng vào state S1 thành S2; query dùng state để sinh output."><figcaption><span class="tag">Slide 78</span>Cập nhật state qua token mới. Hình giúp sửa đoạn lời nói 31:33–31:41 bị lẫn Q/K: state gắn với K/V, query đọc state.<button class="button js-only enlarge-slide" type="button" data-slide="slide-78">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=78">Mở trang PDF 78</a>.</span></figcaption></figure>

<p><span class="tag">Nghiên cứu bổ sung</span><a href="https://arxiv.org/html/2006.16236v3">Transformers are RNNs, §3.2–3.3</a> dùng phép biến đổi đặc trưng (feature maps) và thêm trạng thái phục vụ chuẩn hóa. “Bỏ softmax” là bước minh họa đại số, không đủ định nghĩa mọi Linear Attention; kernel, gating và quy tắc cập nhật có thể khác. Không thể tùy ý bỏ softmax của model đã train mà cho rằng vẫn giữ hành vi.</p>

<div class="table-wrap" markdown="1">

| Thiết kế | Xử lý chuỗi dài khi chiều cố định | Trạng thái lúc inference | Giới hạn cần đo |
| --- | --- | --- | --- |
| Full Softmax Attention | Phần attention trên cả chuỗi tăng bậc hai theo n | KV Cache tăng tuyến tính theo số token lưu | Tốn tài nguyên tính toán và bộ nhớ; có thể truy cập token trước đó vẫn chưa bảo đảm dùng đúng thông tin |
| Linear Attention dạng recurrent | Tổng công việc tuyến tính theo n trong thiết kế minh họa | State có kích thước cố định theo n | Khó giữ/khôi phục mọi chi tiết; chi phí vẫn phụ thuộc chiều state |
| Hybrid | Kết hợp lớp linear, global hoặc sliding-window | Phụ thuộc số lớp global, cửa sổ và state | Không được suy ra là O(n) cho toàn model khi còn global layers |

</div>

Trong decode có KV Cache, **một token mới** của Full Attention so với prefix dài n có phần attention tăng cỡ O(nd), không phải O(n²d) cho riêng token đó. Sinh nhiều token làm cộng dồn công việc. Ước lượng độ phức tạp này chưa xét các phép biến đổi vector, FFN, kích thước lô, số byte mỗi phần tử và cách thực thi; không dùng bảng này như đồng hồ đo latency.

### Long context không chỉ là một con số cấu hình

Slide 84 dùng RULER để minh họa một số model giảm khả năng lấy “needle” khi chuỗi dài hơn. Hình so Llama2-7b, RWKV và Mamba trong cấu hình nghiên cứu đó. Mamba là State-Space Model; không nên gọi tất cả các kiến trúc recurrent này là cùng một thuật toán kernel Linear Attention.

<figure class="slide-excerpt" id="slide-84"><img src="../site/assets/images/lecture-02/slide-084.png" width="1536" height="864" loading="lazy" decoding="async" alt="Các ví dụ needle retrieval và biểu đồ accuracy theo sequence length cho ba model trong slide RULER."><figcaption><span class="tag">Slide 84</span>So sánh tại cấu hình của hình trích, không là bảng xếp hạng model hiện hành hay bằng chứng mọi Linear Attention luôn kém hơn.<button class="button js-only enlarge-slide" type="button" data-slide="slide-84">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=84">Mở trang PDF 84</a>.</span></figcaption></figure>

**Hybrid Attention** xen kẽ lớp cập nhật state nhanh với lớp có tương tác token rộng hơn; slide 88–90 minh họa hướng thiết kế này. Ý tưởng là phân bổ nơi cần truy cập lịch sử chi tiết. Tăng số lớp global có thể giúp một số retrieval tasks nhưng làm thay đổi chi phí; cần đo với workload thật.

<figure class="slide-excerpt" id="slide-88"><img src="../site/assets/images/lecture-02/slide-088.png" width="1536" height="864" loading="lazy" decoding="async" alt="Hybrid stack trộn DeltaNet với sliding-window hoặc global attention layers."><figcaption><span class="tag">Slide 88</span>Hai cách phối hợp lớp state và Attention. Nguồn hình: DeltaNet Explained — Songlin Yang, được ghi công trên slide.<button class="button js-only enlarge-slide" type="button" data-slide="slide-88">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=88">Mở trang PDF 88</a>.</span></figcaption></figure>

Slide 85 nhấn mạnh quan hệ giữa context length, position và dữ liệu training. Trong triển khai, giới hạn còn có thể đến từ memory và runtime. **Độ dài nhận được** khác **độ dài dùng hiệu quả**. Với Agent kiểm kê, hãy thử cả thông tin đầu/cuối tài liệu và câu hỏi phải tổng hợp nhiều file; một bài chỉ yêu cầu “tìm một mã” không kiểm tra được khả năng đếm toàn tập.

</section>

<section id="training" markdown="1">

## 6. Từ next-token loss đến Pretraining và Midtraining

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-02/slides.pdf#page=93">Slide 93–111</a> · Transcript 36:05–44:07</p>

Training cần một **loss**, tức đại lượng biểu thị mức sai để hướng dẫn cập nhật weights. Với token đúng trong dữ liệu (ground truth) là `y`, Cross-Entropy lấy âm log của xác suất mô hình gán cho y. Token đúng được gán xác suất cao hơn thì loss thấp hơn. Với cả chuỗi, thường cộng hoặc lấy trung bình trên các vị trí được đưa vào loss:

<pre aria-label="Cross entropy"><code>L = −(1/N) Σᵢ ln Pθ(yᵢ | y&lt;ᵢ)
# N: số vị trí được tính loss; θ: weights của model.</code></pre>

Học bằng dữ liệu có sẵn cho model biết token thật ở prefix, thường gọi là **Teacher Forcing**. Khi inference, prefix dần chứa token do model tự sinh. Một quyết định sai có thể đưa nó đến context khác dữ liệu mẫu, nên loss thấp không đủ chứng minh agent trajectory dài luôn ổn định.

<figure class="slide-excerpt" id="slide-99"><img src="../site/assets/images/lecture-02/slide-099.png" width="1536" height="864" loading="lazy" decoding="async" alt="Slide gán xác suất 0.0124 cho token how và ghi loss bằng 1.907 với log không ghi cơ số."><figcaption><span class="tag">Slide 99</span>Ví dụ loss của token “how”. Số 1.907 khớp log cơ số 10; nếu dùng ln thì khoảng 4.390.<button class="button js-only enlarge-slide" type="button" data-slide="slide-99">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=99">Mở trang PDF 99</a>.</span></figcaption></figure>

<span class="tag">Diễn giải</span>Slide không ghi cơ số log. `−log₁₀(0.0124) ≈ 1.907`, còn `−ln(0.0124) ≈ 4.390`. Cả hai cùng tăng/giảm theo xác suất, nhưng khác đơn vị và hệ số. Khi so loss giữa hai hệ thống, phải thống nhất cơ số, tokenizer, cách mask và cách trung bình; không kết luận từ hai con số đứng riêng.

### Pretraining là quá trình chọn dữ liệu, không chỉ tải Internet

<span class="tag">Diễn giải</span>Một bước training đi qua **lô dữ liệu (batch) → chạy mô hình để tính logits (forward) → tính loss → tính gradient bằng lan truyền ngược (backpropagation) → cập nhật weights bằng thuật toán tối ưu (optimizer)**. Lặp lại trên nhiều batch. Teacher forcing cung cấp prefix thật cho bài toán next-token. Gradient cho biết hướng thay đổi tham số làm loss tăng hay giảm; optimizer dùng thông tin đó để cập nhật weights nhằm giảm loss, không bảo đảm loss giảm ở mọi batch; đây là quá trình khác việc đổi temperature lúc inference. Với Agent kiểm kê, ví dụ mẫu cho SFT có thể là bản ghi các bước đọc C rồi trả nhãn đúng; tín hiệu chấm cho RLVR có thể kiểm nhãn, mức bao phủ dữ liệu (coverage) và tổng đếm A–E. Đó là hai tín hiệu học khác nhau, cùng phụ thuộc chất lượng dữ liệu/checker.

Pipeline trong bài gồm lấy HTML, trích text, nhận diện ngôn ngữ, lọc bằng quy tắc, lọc chất lượng bằng mô hình và loại nội dung trùng lặp (deduplication). Các bước có thể được tổ chức khác nhau tùy corpus. Decontamination còn kiểm tra và loại dữ liệu huấn luyện trùng với dữ liệu đánh giá, để tránh điểm đo cao do mô hình đã gặp sẵn bài kiểm tra.

<figure class="slide-excerpt" id="slide-103"><img src="../site/assets/images/lecture-02/slide-103.png" width="1536" height="864" loading="lazy" decoding="async" alt="Sankey của pipeline DCLM: cleaning, deduplication, model filtering và tập cuối."><figcaption><span class="tag">Slide 103</span>Ví dụ DataComp-LM. Tỷ lệ giữ lại 1.4% trên hình tính theo số tài liệu ban đầu trong quy trình này; không là tỷ lệ token hay quy luật chung cho mọi dataset.<button class="button js-only enlarge-slide" type="button" data-slide="slide-103">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=103">Mở trang PDF 103</a>.</span></figcaption></figure>

Các mẫu ở slide 105 cho thấy ngay cả dữ liệu qua lọc vẫn gồm forum, bài viết ẩm thực và tài liệu lập trình. Tập lớn có độ đa dạng cao nhưng không đồng nhất với tri thức sạch đã được chuyên gia xác nhận. Mô hình học từ phân phối dữ liệu đó, bao gồm cả thói quen trình bày và nhiễu còn lại.

**Data Mixing** là chọn tỷ lệ dữ liệu từ các nguồn hoặc lĩnh vực (domain). Tỷ lệ tài liệu có trong kho có thể khác tỷ lệ được lấy mẫu khi huấn luyện. **Midtraining** tiếp tục điều chỉnh mixture về domain hoặc năng lực đích, chẳng hạn math, code hay long-context processing, để tạo cầu nối sang post-training. Q&A 51:52–52:34 thừa nhận ranh giới tên gọi không cứng: thay data distribution và learning-rate schedule có thể được mô tả khác nhau giữa nhóm nghiên cứu.

<figure class="slide-excerpt" id="slide-added-109">
<img src="../site/assets/images/lecture-02/slide-109.png" width="1536" height="864" loading="lazy" decoding="async" alt="Thay đổi tỷ lệ dữ liệu giữa giai đoạn Pretraining và Cooldown, chia theo lĩnh vực và mức chất lượng.">
<figcaption><span class="tag">Slide gốc · trang 109</span> Thay đổi tỷ lệ dữ liệu giữa giai đoạn Pretraining và Cooldown, chia theo lĩnh vực và mức chất lượng.<span class="slide-credit">Trích từ CS329Z Lecture 02 · Michael Ryan. Giữ nguyên trang và attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=109">Mở trang PDF 109</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-added-109" aria-label="Phóng to slide trang 109">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> So cùng một hàng domain giữa hai nửa hình, rồi đọc các cột quality band. Hình minh họa thay đổi mixture, không cung cấp một công thức tỷ lệ tối ưu cho mọi model. Đổi mixture lúc train khác chọn tài liệu đưa vào context lúc inference ở điểm nào?</p>

<span class="tag">Diễn giải</span>Đối với người xây Agent, bài học thực hành là kiểm tra model trên loại tài liệu của mình. Một model đọc văn xuôi tốt chưa chắc xử lý đúng bảng có cột ngày, log bị cắt hoặc cấu trúc file lạ. Đưa ví dụ trong context giúp thích nghi ở inference, nhưng không cập nhật weights như fine-tuning.

</section>

<section id="post-training" markdown="1">

## 7. SFT, RLHF và RLVR tạo ra hành vi nào?

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-02/slides.pdf#page=113">Slide 113–116</a> · Transcript 44:14–47:31</p>

**Supervised Fine-Tuning (SFT)** dùng instruction và câu trả lời mẫu để học cách phản hồi mong muốn. Từ model tiếp tục văn bản nói chung, ta dạy hành vi như trả lời câu hỏi, tuân định dạng hay thực hiện bước của một task. Chất lượng và độ phủ demonstrations quyết định model có được xem đủ các trường hợp khó hay không.

Trong quy trình **RLHF** được minh họa bằng InstructGPT, người gán nhãn xếp hạng các câu trả lời. Một mô hình chấm thưởng (Reward Model) học dự đoán lựa chọn mà người đánh giá ưa thích (preference). Học tăng cường (RL) điều chỉnh mô hình sinh, còn gọi là policy trong quy trình này, để tạo đầu ra được chấm cao hơn. Điều người đánh giá thích chưa chắc là đáp án đúng của nhiệm vụ.

<figure class="slide-excerpt" id="slide-114"><img src="../site/assets/images/lecture-02/slide-114.png" width="1536" height="864" loading="lazy" decoding="async" alt="Ba bước InstructGPT: demonstration và SFT, ranking và reward model, tối ưu policy bằng reinforcement learning."><figcaption><span class="tag">Slide 114</span>Chuỗi SFT → học lựa chọn ưa thích → tối ưu mô hình sinh trong ví dụ InstructGPT. Nguồn đối chiếu: <a href="https://arxiv.org/abs/2203.02155">Ouyang et al., 2022</a>.<button class="button js-only enlarge-slide" type="button" data-slide="slide-114">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=114">Mở trang PDF 114</a>.</span></figcaption></figure>

Giảng viên nêu ba nhóm vấn đề: lựa chọn ưa thích khác nhau giữa người và theo thời điểm; cách chấm có thể khuyến khích mô hình chiều theo người hỏi (sycophancy) hoặc nói quá chắc; thu thập human feedback có vấn đề đạo đức và điều kiện lao động cần xem xét. Đây là các giới hạn của quy trình được thảo luận trong bài, không phải bằng chứng mọi annotator hay mọi pipeline đều như nhau.

**Reinforcement Learning with Verifiable Rewards (RLVR)** dùng tín hiệu có thể kiểm tra: unit tests, bộ kiểm chứng chứng minh toán học (proof checker), so đáp án trùng khớp chính xác (exact match) hoặc kiểm trạng thái hệ thống. Math và code thuận lợi khi có checker tốt. Cái khó chuyển sang câu hỏi: “Verifier đang thưởng cho mục tiêu nào, và bỏ sót điều gì?”

<figure class="slide-excerpt" id="slide-added-116">
<img src="../site/assets/images/lecture-02/slide-116.png" width="1536" height="864" loading="lazy" decoding="async" alt="RLVR: dùng rewards kiểm được; sơ đồ dưới minh họa một quy trình tối ưu có tên GRPO; không cần học thuật toán này để theo dõi ý chính của RLVR.">
<figcaption><span class="tag">Slide gốc · trang 116</span> RLVR: dùng rewards kiểm được; sơ đồ dưới minh họa một quy trình tối ưu có tên GRPO; không cần học thuật toán này để theo dõi ý chính của RLVR.<span class="slide-credit">Trích từ CS329Z Lecture 02 · Michael Ryan. Giữ nguyên trang và attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=116">Mở trang PDF 116</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-added-116" aria-label="Phóng to slide trang 116">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đọc danh sách Unit Tests, Lean Proof, Exact Match và System State trước. Sơ đồ GRPO là một ví dụ tối ưu policy, không là định nghĩa duy nhất của RLVR. Với Agent kiểm kê, verifier chỉ xét tháng thắng có bỏ lọt lỗi đếm hoặc evidence không?</p>

<div class="table-wrap" markdown="1">

| Tín hiệu | Nó kiểm được gì? | Có thể bỏ sót gì? |
| --- | --- | --- |
| Câu trả lời mẫu SFT | Khớp hành vi/biểu đạt của demonstration | Trường hợp mới ngoài dữ liệu; nhiều cách giải đúng khác nhau |
| Human preference / Reward Model | Mức được ưa thích theo dữ liệu đánh giá | Sự thật khó phát hiện; thiên lệch; câu nghe thuyết phục nhưng sai |
| Unit tests / trạng thái cuối | Điều kiện được viết trong checker | Trường hợp biên, tác dụng phụ và yêu cầu chưa được viết thành điều kiện kiểm tra |

</div>

<span class="tag">Diễn giải</span>Với Agent kiểm kê, checker chỉ so tháng thắng có thể thưởng cho đoán mò đúng tháng. Checker tốt hơn kiểm cả số đếm, ID bằng chứng, mức bao phủ, bản ghi trùng và trạng thái “chưa rõ”. Không có verifier hoàn hảo mặc định; cần đánh giá chính verifier trên ví dụ phản chứng.

<details><summary>Ngộ nhận: reward kiểm chứng được thì task đã được mô tả đầy đủ?</summary><p>Không. Một bộ test hữu hạn chỉ kiểm các điều kiện đã viết. Agent có thể đạt điểm cao mà bỏ sót ràng buộc chưa được checker quan sát. Khi train hoặc eval, cần tách các điều kiện correctness, độ phủ và tác động ngoài ý muốn.</p></details>

</section>

<section id="agent-training" markdown="1">

## 8. Agent training cần môi trường và trajectory kiểm được

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-02/slides.pdf#page=117">Slide 117–118</a> · Transcript 47:36–52:34</p>

SWE-smith minh họa cách tạo data cho software engineering agents. Bắt đầu từ repository có tests, dựng environment chạy được, tạo bug bằng các phép sửa có kiểm soát hoặc LM, tạo mô tả nhiệm vụ rồi cho Agent tìm lời giải. Một task hữu ích phải có lỗi thực sự làm hỏng điều kiện kiểm tra và environment đủ ổn định để kết quả có ý nghĩa.

<figure class="slide-excerpt" id="slide-117"><img src="../site/assets/images/lecture-02/slide-117.png" width="1536" height="864" loading="lazy" decoding="async" alt="Pipeline SWE-smith từ repo và unit tests sang environment, task generation, generated issue, bugged patch và verified tests."><figcaption><span class="tag">Slide 117</span>Dữ liệu Agent gồm bài toán cùng môi trường thực thi, không chỉ một cặp câu hỏi–đáp án.<button class="button js-only enlarge-slide" type="button" data-slide="slide-117">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=117">Mở trang PDF 117</a>.</span></figcaption></figure>

<p><span class="tag">Nghiên cứu bổ sung</span>Abstract <a href="https://arxiv.org/abs/2504.21798v2">SWE-smith, Yang et al., 2025 v2</a> báo cáo SWE-agent-LM-32B đạt 40.2% Pass@1 resolve rate trên SWE-bench Verified. Đây là kết quả nghiên cứu với model, harness và benchmark cụ thể; chưa chạy lại trong repo này. Con số baseline “khoảng 9%” trong lời nói không được dùng vì chưa đối chiếu chắc chắn.</p>

Training có thể dùng bản ghi các chuỗi bước thực hiện thành công (trajectories), đã được lọc, làm ví dụ mẫu; hoặc dùng môi trường tương tự cho RL với reward. Hai cách đều liên quan dữ liệu Agent, nhưng không phải cùng một thuật toán. Không suy ra từ việc task có tests rằng mọi kết quả SWE-smith được tạo bằng RL.

### Long context và long horizon khác nhau

Q&A 49:15–50:45 hỏi về công việc kéo dài ngày hoặc tuần. **Long context** là lượng thông tin xử lý trong một lần/chuỗi context. **Long horizon** là nhiều quyết định và tương tác qua thời gian. Task kéo dài có thể dùng nhiều context ngắn với memory tốt; context cực dài có thể chỉ phục vụ một câu hỏi. Mở rộng context training và tạo môi trường nhiều bước giải quyết hai vấn đề liên quan nhưng khác nhau.

Q&A sau đó bàn về synthetic data và sự đa dạng của Internet. Giáo trình giữ ý nghĩa phương pháp: dễ sinh rất nhiều dữ liệu không bảo đảm có coverage, độ khó và chất lượng thích hợp. Không dùng suy đoán về giới hạn dữ liệu hay lượng token toàn ngành như một dữ kiện hiện hành đã kiểm chứng.

<span class="tag">Diễn giải</span>Với tập bản tin, có thể tạo bài tập gồm file trùng, thiếu ngày, chủ đề nhập nhằng và yêu cầu dừng để hỏi. Chỉ sinh vô số bài “mỗi file có một nhãn rõ ràng” sẽ không dạy đầy đủ tình huống thực tế. Hãy giữ một tập kiểm tra riêng để tránh tự thưởng cho những quy tắc mà bộ sinh dữ liệu đã vô tình tiết lộ.

</section>

<section id="inference" markdown="1">

## 9. Prefill, Decode và KV Cache giải thích độ trễ

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-02/slides.pdf#page=120">Slide 120–135</a> · Transcript 52:42–57:33</p>

**Prefill** xử lý các token đầu vào đã có để tính các giá trị trung gian (activations), bộ nhớ đệm (cache) và phân phối cho token tiếp theo. **Decode** sinh lần lượt các token đầu ra; token sau phụ thuộc token trước vừa được chọn. Khả năng song song lúc prefill không xóa phụ thuộc autoregressive lúc decode.

<figure class="slide-excerpt" id="slide-123"><img src="../site/assets/images/lecture-02/slide-123.png" width="1536" height="864" loading="lazy" decoding="async" alt="Prompt được prefill cùng lúc; sau đó output jumps và over được decode tuần tự với các KV vectors đã cache."><figcaption><span class="tag">Slide 123</span>Đầu vào đã có sẵn khác với đầu ra chưa được sinh. Hình gốc ghi nguồn Hugging Face trên slide.<button class="button js-only enlarge-slide" type="button" data-slide="slide-123">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=123">Mở trang PDF 123</a>.</span></figcaption></figure>

### KV Cache chứa gì?

Ở mỗi lớp, để token mới kết hợp thông tin từ prefix, ta cần Key và Value activations của các token cũ. Lưu chúng giúp khỏi chạy lại toàn bộ prefix qua model ở mỗi bước. Query cũ không cần giữ cho việc tính Attention của token tiếp theo theo cách này.

Cache gắn với **đầu vào, vị trí, weights và cấu hình tính toán tương ứng**. Nó không phải memory tri thức độc lập, không chứa các câu trả lời đã được xác nhận đúng, và không phải một bảng Q/K/V chung duy nhất cho cả model. Full Attention cần cache theo các lớp/head thích hợp; kích thước còn phụ thuộc số KV heads và precision.

<figure class="slide-excerpt" id="slide-133"><img src="../site/assets/images/lecture-02/slide-133.png" width="1536" height="864" loading="lazy" decoding="async" alt="Key và Value activations của bốn token được giữ trong KV Cache."><figcaption><span class="tag">Slide 133</span>Giữ kết quả tính K/V cho prefix để dùng ở bước mới. Trong Full Attention, cache tăng theo số token được giữ.<button class="button js-only enlarge-slide" type="button" data-slide="slide-133">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=133">Mở trang PDF 133</a>.</span></figcaption></figure>

### Theo dấu cache và ước lượng bộ nhớ

<span class="tag">Diễn giải</span>Giả sử prompt của yêu cầu phân loại C có bốn token `x₁…x₄`, output lần lượt là `y₁…y₃`. Ký hiệu chỉ vị trí token, không khẳng định câu ví dụ được tokenizer nào chia thành bốn token.

<div class="table-wrap" markdown="1">

| Lượt tính | K/V tái sử dụng | K/V mới | Token chọn từ logits cuối lượt |
| --- | --- | --- | --- |
| Prefill x₁…x₄ | Không trong ví dụ này | x₁…x₄ | y₁ |
| Decode y₁ | x₁…x₄ | y₁ | y₂ |
| Decode y₂ | x₁…x₄ và y₁ | y₂ | y₃ |

</div>

Sau khi chọn y₁ từ logits của prefill, **K/V của y₁ chưa có**; chúng được tính khi y₁ đi qua model ở lượt decode tiếp theo. Ở mỗi lượt, query mới đọc K/V hợp lệ của prefix và chính vị trí đang xử lý. Nếu dừng ngay sau y₃, không cần thêm lượt decode chỉ để cache y₃.

Để đọc công thức bộ nhớ dưới đây: L là số lớp Full Attention; H_KV là số bộ Key/Value trong mỗi lớp; D là số chiều của mỗi head; B là số chuỗi xử lý cùng lô; mỗi chuỗi có N token đã lưu và mỗi phần tử số chiếm S byte. Giả sử các lớp có cùng cấu hình:

```text
M_bytes = 2 × L × H_KV × D × N × B × S
          ↑ K và V đều cần lưu
```

<div class="demo llm-demo" id="kv-calculator" role="group" aria-labelledby="kv-title">
<h4 id="kv-title">Diễn giải · Tính bộ nhớ KV Cache</h4>
<div class="llm-controls js-only">
<div class="llm-input-grid">
<label>Số lớp L <input id="kv-layers" type="number" min="1" max="512" step="1" value="32"></label>
<label>Số KV heads H_KV <input id="kv-heads" type="number" min="1" max="256" step="1" value="8"></label>
<label>Số chiều mỗi head D <input id="kv-dim" type="number" min="1" max="4096" step="1" value="128"></label>
<label>Số chuỗi trong lô B <input id="kv-batch" type="number" min="1" max="1024" step="1" value="1"></label>
<label>Token đã cache N <input id="kv-length" type="number" min="1" max="10000000" step="1" value="32768"></label>
<label>Số byte mỗi phần tử <select id="kv-bytes"><option value="2">FP16 / BF16 · 2 byte</option><option value="4">FP32 · 4 byte</option><option value="1">8-bit · 1 byte lý tưởng</option></select></label>
</div>
<p id="kv-result" role="status" aria-live="polite"></p>
<button class="button" type="button" id="kv-reset">Đặt lại</button>
</div>
<p><strong>Mốc tự kiểm tra:</strong> L=32, H_KV=8, D=128, B=1, S=2 → mỗi token trong một sequence cần 131.072 byte = 128 KiB; N=32.768 → 4 GiB. Tăng N gấp đôi → 8 GiB. GiB = 2³⁰ byte, KiB = 2¹⁰ byte.</p>
<p class="subtle">H_KV là số KV heads, có thể khác số Query heads trong các cấu hình như GQA/MQA; cần lấy đúng số của cấu hình đang tính. Công thức chỉ tính dữ liệu K/V, chưa gồm tham số mô hình, giá trị trung gian, phần bộ nhớ cấp phát dư, vùng đệm hoặc dữ liệu phụ trợ cho lượng tử hóa/chia tải. Với Attention hỗn hợp, cửa sổ trượt hoặc lô có các chuỗi dài ngắn khác nhau, cần tính theo từng lớp và chuỗi. Không suy ra tổng bộ nhớ GPU chỉ từ con số K/V.</p>
</div>

### Roofline và độ trễ thực tế

**Roofline model** giúp phân biệt hai giới hạn: chip tính nhanh đến đâu và dữ liệu được chuyển tới chip nhanh đến đâu. FLOP/s đo số phép tính dấu phẩy động mỗi giây; băng thông bộ nhớ đo số byte chuyển được mỗi giây. **Arithmetic intensity** là số phép tính làm được trên mỗi byte dữ liệu di chuyển. Hiệu năng bị giới hạn bởi giá trị thấp hơn giữa trần tính toán và băng thông nhân với số phép tính trên byte. Nếu phải chuyển nhiều dữ liệu chỉ để làm ít phép tính, chip có thể phải chờ dữ liệu.

<figure class="slide-excerpt" id="slide-added-122">
<img src="../site/assets/images/lecture-02/slide-122.png" width="1536" height="864" loading="lazy" decoding="async" alt="Roofline: băng thông bộ nhớ và tốc độ tính toán giới hạn hiệu năng đạt được.">
<figcaption><span class="tag">Slide gốc · trang 122</span> Roofline: băng thông bộ nhớ và tốc độ tính toán giới hạn hiệu năng đạt được.<span class="slide-credit">Trích từ CS329Z Lecture 02 · Michael Ryan. Giữ nguyên trang và attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=122">Mở trang PDF 122</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-added-122" aria-label="Phóng to slide trang 122">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Trục ngang là Arithmetic Intensity (FLOP/Byte), trục dọc là Attainable FLOP/s. Bên trái điểm giao, đường bandwidth là giới hạn; bên phải, trần peak compute là giới hạn. Đây là mô hình giới hạn hiệu năng, chưa phải số đo latency của một model cụ thể.</p>

Prefill với nhiều token thường tận dụng các phép tính ma trận tốt hơn và có thể bị giới hạn bởi tốc độ tính toán (compute-bound). Decode từng token với batch nhỏ thường bị băng thông bộ nhớ giới hạn khi đọc weights và cache. Đây là xu hướng được giảng để hiểu cơ chế; điểm nghẽn thực tế phụ thuộc kích thước lô, độ dài context, phần cứng, kiến trúc và môi trường thực thi, nên phải đo.

**Time To First Token (TTFT)** cho biết chờ bao lâu trước token đầu. Nó phản ánh Prefill nhưng thời gian đo từ lúc gửi yêu cầu còn chứa chờ hàng đợi, truyền mạng và điều phối xử lý. **Time Per Output Token (TPOT)** mô tả nhịp sinh sau đó; TPOT trung bình có thể che những khoảng dừng hoặc thời gian sinh không đều.

<figure class="slide-excerpt" id="slide-135"><img src="../site/assets/images/lecture-02/slide-135.png" width="1536" height="864" loading="lazy" decoding="async" alt="Dòng thời gian phân biệt thời gian tới token đầu tiên và thời gian giữa các token output."><figcaption><span class="tag">Slide 135</span>Hai trải nghiệm khác nhau: chờ bắt đầu trả lời và chờ câu trả lời hoàn tất.<button class="button js-only enlarge-slide" type="button" data-slide="slide-135">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=135">Mở trang PDF 135</a>.</span></figcaption></figure>

<span class="tag">Diễn giải</span>Ước lượng đơn giản: `latency ≈ TTFT + (m−1) × TPOT`, với m output tokens và các khoảng sau token đầu gần đều. Trong Agent nhiều lượt, cộng thêm thời gian chạy tool và điều phối. Đưa cả kho bản tin vào prompt ở từng lượt có thể làm phần đọc input lặp lại rất lớn; bắt model viết một đoạn giải thích dài cho mỗi nhãn lại tăng decode. Hãy đo cả hai trước khi kết luận cần model nhanh hơn.

</section>

<section id="test-time" markdown="1">

## 10. Dùng thêm tài nguyên lúc inference: nhanh hơn hay giải tốt hơn?

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-02/slides.pdf#page=136">Slide 136–148</a> · Transcript 57:33–01:04:51</p>

### Speculative Decoding: giảm số lượt tuần tự của mô hình đích

Một mô hình nhỏ (draft model) đề xuất trước một đoạn token; mô hình đích (target model) kiểm tra các vị trí đó song song. Giữ phần prefix được chấp nhận, sửa tại vị trí bị từ chối rồi tiếp tục. Trong ví dụ Greedy của lớp, token draft phải khớp lựa chọn Greedy tương ứng của target để được giữ.

<figure class="slide-excerpt" id="slide-136"><img src="../site/assets/images/lecture-02/slide-136.png" width="1536" height="864" loading="lazy" decoding="async" alt="Draft model đề xuất bốn token, target kiểm tra song song và chấp nhận ba token đầu, từ chối token cuối."><figcaption><span class="tag">Slide 136</span>Mô hình nhỏ đề xuất token với chi phí thấp; mô hình đích vẫn quyết định token nào được chấp nhận.<button class="button js-only enlarge-slide" type="button" data-slide="slide-136">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=136">Mở trang PDF 136</a>.</span></figcaption></figure>

<p><span class="tag">Nghiên cứu bổ sung</span>Với sampling ngẫu nhiên, “có vẻ hợp lý” không đủ giữ nguyên distribution. <a href="https://arxiv.org/html/2211.17192v2">Leviathan et al., §2</a> dùng quy tắc chấp nhận theo tỷ lệ xác suất của mô hình đích và mô hình đề xuất; khi từ chối, dùng phân phối hiệu chỉnh để giữ đúng phân phối của mô hình đích. Mức tăng tốc phụ thuộc tỷ lệ chấp nhận và chi phí chạy thêm cơ chế đề xuất/kiểm tra; thêm draft model không bảo đảm mọi workload nhanh hơn.</p>

### Test-time Scaling: dùng thêm tài nguyên khi tìm lời giải

Chain-of-Thought prompting cho model tạo các bước trung gian; Reasoning Models được train để sử dụng quá trình giải dài hơn. Có thể phân bổ **reasoning effort/budget** khác nhau theo task. Nhiều tokens tăng cơ hội sửa sai nhưng cũng tăng latency và chi phí; một lập luận dài vẫn có thể sai hoặc thiếu bằng chứng.

Slide 140 minh họa chiếc áo giá $80, tăng 25% rồi giảm 25% trên giá mới: `80 × 1.25 × 0.75 = 75`. Tăng và giảm cùng tỷ lệ không triệt tiêu vì cơ sở tính khác nhau. Đây là ví dụ giải thích tự sửa lỗi, không phải thử nghiệm kiểm soát chứng minh một loại model luôn thắng loại khác.

<figure class="slide-excerpt" id="slide-added-140">
<img src="../site/assets/images/lecture-02/slide-140.png" width="1536" height="864" loading="lazy" decoding="async" alt="Hai cách trình bày lời giải cho chiếc áo tăng 25% rồi giảm 25%; cả hai cột đều kết thúc ở $75.">
<figcaption><span class="tag">Slide gốc · trang 140</span> Hai cách trình bày lời giải cho chiếc áo tăng 25% rồi giảm 25%; cả hai cột đều kết thúc ở $75.<span class="slide-credit">Trích từ CS329Z Lecture 02 · Michael Ryan. Giữ nguyên trang và attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=140">Mở trang PDF 140</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-added-140" aria-label="Phóng to slide trang 140">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Cột bên phải viết ra giả định triệt tiêu sai rồi tự sửa; cột trái tính thẳng 80 × 1.25 × 0.75. Hình minh họa cách diễn đạt quá trình giải, không chứng minh chỉ Reasoning LLM mới giải đúng. Tự tính mức giảm so với giá gốc.</p>

Slide 144 đưa hai ý tưởng training để điều khiển effort: lấy điểm nhiệm vụ trừ điểm phạt theo số token, hoặc phạt khi vừa sai vừa vượt budget; đồng thời minh họa huấn luyện từ tín hiệu của nhiều mô hình hướng dẫn (teachers). Giáo trình dùng các ý tưởng này để giải thích cơ chế, chưa kiểm chứng các quy trình huấn luyện của phiên bản mô hình được nêu trên slide. Không suy ra chỉ cần viết một từ vào system prompt là mọi model sẽ hỗ trợ cùng mức effort.

### Sinh nhiều lần cần một cách chọn kết quả

<p><span class="tag">Nghiên cứu bổ sung</span><a href="https://arxiv.org/html/2107.03374v2#S2.SS1">Chen et al., §2.1</a> định nghĩa Pass@k bằng khả năng ít nhất một sample vượt unit tests và cách ước lượng trên nhiều samples. Chỉ số này dùng tests để đánh giá; khi triển khai, bạn vẫn cần cơ chế chọn kết quả, không thể coi Pass@k là một thuật toán chọn.</p>

**Repeated Sampling** tạo nhiều ứng viên; cơ chế này chưa quy định cách chọn kết quả cuối. Trong ví dụ dùng tests của bài giảng, hard verifier đảm nhiệm bước kiểm tra/chọn. **Self-Consistency** tổng hợp đáp án qua nhiều đường giải, thường chọn đáp án xuất hiện nhiều nhất khi có thể chuẩn hóa câu trả lời. Các cách này dùng thêm tài nguyên tính toán lúc inference; chúng không tự cập nhật weights.

<div class="table-wrap" markdown="1">

| Khái niệm | Vai trò |
| --- | --- |
| Repeated Sampling | Sinh nhiều ứng viên; không bắt buộc có bộ kiểm tra đạt/trượt (hard verifier). |
| Best-of-N | Chọn ứng viên có điểm tốt nhất theo hàm chấm điểm; điểm tốt chưa bảo đảm đúng. |
| Self-Consistency | Chuẩn hóa rồi tổng hợp/bỏ phiếu giữa các đáp án. |
| Verifier-guided selection | Dùng kiểm tra bên ngoài như unit tests để chọn; phụ thuộc các trường hợp mà bộ kiểm tra bao phủ. |
| Pass@k | Metric đánh giá khả năng có ít nhất một lời giải đúng trong k ứng viên, tổng hợp trên tập task; không phải cách tìm ra ứng viên đúng khi triển khai. |

</div>

<figure class="slide-excerpt" id="slide-added-147">
<img src="../site/assets/images/lecture-02/slide-147.png" width="1536" height="864" loading="lazy" decoding="async" alt="Self-Consistency: lấy mẫu nhiều đường giải, chuẩn hóa đáp án rồi tổng hợp thay vì giữ một lời giải Greedy.">
<figcaption><span class="tag">Slide gốc · trang 147</span> Self-Consistency: lấy mẫu nhiều đường giải, chuẩn hóa đáp án rồi tổng hợp thay vì giữ một lời giải Greedy.<span class="slide-credit">Trích từ CS329Z Lecture 02 · Michael Ryan. Giữ nguyên trang và attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=147">Mở trang PDF 147</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-added-147" aria-label="Phóng to slide trang 147">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Theo các nhánh xanh/đỏ tới đáp án rồi nhìn bước gộp ở bên phải. Một nhánh vẫn sai; việc tổng hợp không biến mọi lời giải thành đúng. Với phân loại bản tin, cần chuẩn hóa nhãn thế nào để việc bỏ phiếu không đếm cùng một ý thành nhiều đáp án?</p>

<div class="table-wrap" markdown="1">

| Cách dùng thêm tài nguyên | Cần thêm điều gì? | Lỗi có thể gặp |
| --- | --- | --- |
| Một lần giải dài hơn | Budget và tiêu chí dừng | Kéo dài một giả định sai |
| Nhiều ứng viên + verifier | Checker đáng tin và bao phủ đủ các trường hợp cần kiểm tra | Bộ kiểm tra chấp nhận lời giải có lỗi ngoài phạm vi tests |
| Self-Consistency | Cách gộp/chuẩn hóa đáp án | Nhiều mẫu lặp cùng một lỗi hệ thống |

</div>

<span class="tag">Diễn giải</span>Với Agent kiểm kê, không cần reasoning dài để cộng số đã phân loại; code cộng là đủ kiểm được. Dành thêm công xử lý cho trường hợp phân loại mơ hồ hoặc kiểm tra ngày, và lưu lý do ngắn cùng trích đoạn. Nếu hai lần phân loại đồng ý nhưng đều đọc thiếu một đoạn, đồng thuận không sửa được lỗi truy xuất đó.

</section>

<section id="structured-io" markdown="1">

## 11. Structured I/O là hợp đồng giữa các thành phần

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-02/slides.pdf#page=152">Slide 152–159</a> · Transcript 01:05:24–01:10:01</p>

Trong Compound AI Systems, đầu ra của một model có thể trở thành đầu vào của parser, tool hoặc model khác. Một câu “hãy dùng search nhé” chưa phải tool call có thể thực thi. Các thành phần cần thống nhất tên trường, kiểu giá trị và cách báo lỗi.

**Constrained Decoding** hạn chế các token hợp lệ theo trạng thái của grammar/schema. Khi prefix đã được sinh, code thực thi loại các token không thể tiếp tục thành đầu ra hợp lệ. Với đoạn có cấu trúc xác định, có thể xử lý hiệu quả hơn việc model phải tự quyết từng ký tự. Hình SGLang minh họa máy trạng thái hữu hạn (finite-state machine, FSM) và việc nén chuỗi trạng thái.

<figure class="slide-excerpt" id="slide-153"><img src="../site/assets/images/lecture-02/slide-153.png" width="1536" height="864" loading="lazy" decoding="async" alt="Finite-state machines thường và nén cho output có trường summary; nhánh cố định có thể xử lý gộp."><figcaption><span class="tag">Slide 153</span>Giới hạn không gian chuỗi hợp lệ. Cơ chế compressed FSM được nêu trong <a href="https://arxiv.org/abs/2312.07104v2">SGLang, Zheng et al.</a>; khả năng tăng tốc phụ thuộc runtime và format.<button class="button js-only enlarge-slide" type="button" data-slide="slide-153">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=153">Mở trang PDF 153</a>.</span></figcaption></figure>

**DSPy Signatures** trong bài khai báo kiểu cho đầu vào và đầu ra, chẳng hạn từ một tin nhắn (message) lấy tên, email và ý định (intent). Lớp kết nối (adapter) có thể chuyển khai báo thành prompt và phối hợp với hệ thống chạy mô hình (backend) để xử lý định dạng. Khai báo kiểu chưa có nghĩa mọi lần gọi đều được buộc tuân thủ bằng Constrained Decoding; phải biết môi trường chạy dùng cơ chế nào và xử lý lỗi đọc cấu trúc đầu ra ra sao.

<figure class="slide-excerpt" id="slide-added-155">
<img src="../site/assets/images/lecture-02/slide-155.png" width="1536" height="864" loading="lazy" decoding="async" alt="Ví dụ DSPy Signature: message là đầu vào; name, email và intent là các trường đầu ra có kiểu dữ liệu.">
<figcaption><span class="tag">Slide gốc · trang 155</span> Ví dụ DSPy Signature: message là đầu vào; name, email và intent là các trường đầu ra có kiểu dữ liệu.<span class="slide-credit">Trích từ CS329Z Lecture 02 · Michael Ryan. Giữ nguyên trang và attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=155">Mở trang PDF 155</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-added-155" aria-label="Phóng to slide trang 155">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> So khai báo trường ở bên trái với Prediction bên phải. Optional cho phép thiếu trường email theo khai báo, nhưng một email đúng kiểu vẫn có thể không xuất hiện trong tin nhắn nguồn. Hình minh họa API trên slide, không là hướng dẫn bảo đảm cú pháp thư viện hiện hành.</p>

### Đầu ra hợp lệ về cấu trúc còn cần đúng ý nghĩa

<span class="tag">Diễn giải</span>Agent kiểm kê có thể trả một bản ghi JSON như sau. Đây là ví dụ dữ liệu đầu ra, chưa phải JSON Schema; hợp đồng cần quy định thêm các trường bắt buộc, kiểu dữ liệu và giá trị cho phép.

```json
{
  "document_id": "C",
  "month": "09",
  "topic": "economy",
  "evidence": "C có ngày trong tháng 9 và nội dung kinh tế",
  "status": "classified"
}
```

Giá trị `month` có thể đúng kiểu string và đúng tập giá trị cho phép (enum) nhưng vẫn sai tháng trong nguồn. `document_id` có thể đúng format nhưng không tồn tại. Vì vậy một lớp kiểm tra cần xác nhận ID có trong tập nguồn, evidence gắn đúng file, nhãn đúng quy tắc và document chưa bị đếm trùng. Hành động sửa/xóa dữ liệu còn cần authorization ở lớp thực thi.

### Ba lớp kiểm tra: cấu trúc, bằng chứng và ý nghĩa

<span class="tag">Diễn giải</span>Với bản tin C trong ví dụ A–E, harness nên giữ nguyên văn nội dung trong một nguồn có ID và vị trí ổn định. Một trường `evidence` hữu ích gồm `source_id`, vị trí dòng/đoạn và `quote` chép từ nguồn. Bản mô tả “C có nội dung kinh tế” chưa cho phép đối chiếu nguyên văn. Ba lớp kiểm tra cần phân biệt:

1. **Schema (cấu trúc):** trường có đúng kiểu và thuộc tập giá trị cho phép không?
2. **Grounding (gắn với nguồn):** ID có tồn tại, vị trí có khớp và câu trích (quote) có thực sự xuất hiện trong nguồn đó không?
3. **Semantic validation (kiểm ý nghĩa):** bằng chứng có hỗ trợ đúng tháng và nhãn economy theo quy tắc không?

Gán C thành `month="08"` vẫn có thể đúng schema nhưng sai nghĩa. Trích đúng một cụm từ trong C cũng chưa chứng minh nhãn economy nếu cụm đó không liên quan tới kết luận. Bài tập A–E hiện chỉ cung cấp mô tả tóm tắt; muốn kiểm chứng quote thật, cần tự tạo văn bản nguồn nhỏ và đáp án thủ công trước, không bịa quote rồi coi là evidence đã xác minh.

### Không phải mọi quyết định đều cần sinh văn bản tự do

Slide 157–158 giới thiệu lớp chọn nhãn (classifier head) và cách chấm điểm các hành động có sẵn bằng biểu diễn số của trạng thái và hành động. Nếu bài toán chỉ là chọn một trong vài nhãn, đầu ra dạng điểm số có thể phù hợp hơn một đoạn văn dài. “System One Models” là cách gọi được bàn trong lớp; không được dùng nó để khẳng định cơ chế nội bộ của một sản phẩm chưa công bố.

<figure class="slide-excerpt" id="slide-added-157">
<img src="../site/assets/images/lecture-02/slide-157.png" width="1536" height="864" loading="lazy" decoding="async" alt="Một encoder tạo biểu diễn để classifier head chấm các nhãn; ví dụ DistilBERT trong slide.">
<figcaption><span class="tag">Slide gốc · trang 157</span> Một encoder tạo biểu diễn để classifier head chấm các nhãn; ví dụ DistilBERT trong slide.<span class="slide-credit">Trích từ CS329Z Lecture 02 · Michael Ryan. Giữ nguyên trang và attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=157">Mở trang PDF 157</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-added-157" aria-label="Phóng to slide trang 157">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Theo chuỗi token qua DistilBERT lên logistic regression và các class scores. Đây là ví dụ classifier, không phải sơ đồ bắt buộc của mọi Decoder-only LM. Chọn nhãn bằng head khác sinh một đoạn văn rồi parse ở đâu?</p>

Với tool calling, quyết định có hai phần: chọn tool và tạo arguments. Chọn đúng tên tool vẫn có thể truyền sai tham số; sinh arguments đúng schema vẫn có thể nhắm sai file. Harness phải kiểm tra cả cấu trúc, nghĩa, phạm vi quyền và kết quả thực thi trước khi cập nhật trạng thái hoàn thành.

</section>

<section id="context-engineering" markdown="1">

## 12. Context Engineering chọn thông tin cho mỗi quyết định

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-02/slides.pdf#page=160">Slide 160–170</a> · Transcript 01:10:17–01:15:15</p>

**Prompt Engineering** tập trung vào cách viết chỉ dẫn và ví dụ. **Context Engineering** chọn và duy trì toàn bộ thông tin đi vào mỗi lần xử lý: chỉ dẫn hệ thống, lịch sử trao đổi, thông tin lưu lại, mô tả tool, kết quả gọi tool và file đính kèm. Việc này lặp lại qua nhiều lượt Agent, khi dữ liệu liên quan liên tục thay đổi.

<p><span class="tag">Nghiên cứu bổ sung</span><a href="https://www.anthropic.com/research/effective-context-engineering-for-ai-agents">Anthropic Engineering</a> mô tả đây là bài toán chọn và duy trì tập thông tin hữu ích trong giới hạn context. Không có một cách định dạng tốt nhất cho mọi model và task; lựa chọn cần gắn với eval.</p>

<figure class="slide-excerpt" id="slide-added-161">
<img src="../site/assets/images/lecture-02/slide-161.png" width="1536" height="864" loading="lazy" decoding="async" alt="Prompt Engineering cho một query và Context Engineering cho vòng lặp Agent.">
<figcaption><span class="tag">Slide gốc · trang 161</span> Prompt Engineering cho một query và Context Engineering cho vòng lặp Agent.<span class="slide-credit">Trích từ CS329Z Lecture 02 · Michael Ryan. Giữ nguyên trang và attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=161">Mở trang PDF 161</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-added-161" aria-label="Phóng to slide trang 161">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Theo vùng Possible context qua Curation vào context window, rồi theo Tool Call/Tool Result quay lại. Mỗi lượt cần chọn lại phần liên quan; có quyền truy cập tài liệu không có nghĩa phải đưa mọi tài liệu vào context.</p>

### Context vừa cửa sổ chưa chắc được dùng đúng

Bài giảng dùng từ **Context Rot** cho hiện tượng chất lượng sử dụng thông tin có thể suy giảm khi context dài và nhiều nhiễu. Chi phí Attention là một lý do tránh nhồi dữ liệu; khả năng suy luận hoặc tổng hợp thông tin suy giảm là lý do khác, ngay cả khi bạn có đủ tài nguyên.

OOLONG minh họa nhiệm vụ cần phân loại nhiều mẩu text rồi tổng hợp, như so số bài kinh tế theo tháng. Tìm đúng một đoạn trong context chỉ là một phần việc. Một hệ thống retrieval chỉ lấy vài bài liên quan nhất có thể bỏ sót những bài khác vẫn phải tính vào tổng.

<figure class="slide-excerpt" id="slide-added-163">
<img src="../site/assets/images/lecture-02/slide-163.png" width="1536" height="864" loading="lazy" decoding="async" alt="OOLONG: đọc nhiều mục, phân loại từng mục rồi tổng hợp để trả lời câu hỏi toàn tập.">
<figcaption><span class="tag">Slide gốc · trang 163</span> OOLONG: đọc nhiều mục, phân loại từng mục rồi tổng hợp để trả lời câu hỏi toàn tập.<span class="slide-credit">Trích từ CS329Z Lecture 02 · Michael Ryan. Giữ nguyên trang và attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=163">Mở trang PDF 163</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-added-163" aria-label="Phóng to slide trang 163">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đọc từ hàng tài liệu qua các nhãn trung gian tới kết quả tổng hợp. Với câu hỏi tháng nào có nhiều bài kinh tế hơn, tìm được một bài liên quan chưa đủ. Nếu bỏ sót một tài liệu, cả bước phân loại lẫn tổng đếm có thể sai dù câu trả lời vẫn trôi chảy.</p>

<figure class="slide-excerpt" id="slide-164"><img src="../site/assets/images/lecture-02/slide-164.png" width="1536" height="864" loading="lazy" decoding="async" alt="Đồ thị OOLONG-synth và OOLONG-real: score theo context length của các model trong hình; nhiều series giảm nhưng không giống nhau."><figcaption><span class="tag">Slide 164</span>Đọc riêng từng series và task. Hình minh họa giới hạn long-context aggregation; không suy ra một ngưỡng context tối ưu cho mọi nhiệm vụ.<button class="button js-only enlarge-slide" type="button" data-slide="slide-164">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=164">Mở trang PDF 164</a>.</span></figcaption></figure>

<p><span class="tag">Nghiên cứu bổ sung</span>Abstract <a href="https://arxiv.org/abs/2511.02817v2">OOLONG, Bertsch et al.</a> xác nhận thiết kế đánh giá classification và aggregation trên nhiều mẩu dữ liệu. Nghiên cứu này rộng hơn needle retrieval. Không tái lập benchmark trong repo; các số từ revision mới không được trộn vào chart của bài giảng.</p>

### Bốn quyết định thực hành về context

<span class="tag">Diễn giải</span>Giả sử giới hạn là 128 Ki-token dùng chung cho đầu vào và đầu ra: chỉ dẫn 8 + mô tả tools 8 + lịch sử 24 + nội dung bản tin 40 + phần dành cho đầu ra 16 = 96 Ki-token, còn 32. Nếu nội dung bản tin tăng lên 80 thì tổng thành 136, vượt 8. Đây là phép tính dung lượng với 1 Ki-token = 1.024 token, không đo tokenizer hoặc cửa sổ của model cụ thể. Nằm trong giới hạn dung lượng vẫn cần kiểm tra đã xét đủ dữ liệu và dùng thông tin đúng chưa; ưu tiên giữ danh mục và trạng thái xử lý A–E, đọc nội dung theo lô và không bỏ D chỉ vì retrieval xếp hạng thấp.

**1. Bỏ thông tin dư thừa (bloat).** Chọn tool và thông tin phục vụ task; nhiều tool gần giống nhau có thể tăng phần mô tả lẫn độ khó lựa chọn. Slide 166 dùng một so sánh harness để động viên thử bộ tool gọn. Đó là minh họa theo benchmark/cấu hình, không chứng minh chỉ bốn tool luôn tốt hơn mọi harness.

**2. Tìm thông tin theo nhu cầu, kiểm tra mức bao phủ theo mục tiêu.** Với câu hỏi “bài C nói gì”, lấy C có thể đủ. Với câu hỏi đếm toàn tập, cần một danh mục nguồn (manifest) để duyệt hết dữ liệu trong phạm vi, sau đó đọc chi tiết theo nhu cầu. Retrieval phải hỗ trợ nhiệm vụ, không vô tình thay đổi mẫu số của phép thống kê.

**3. Giữ prefix ổn định khi có thể.** Nối thông tin mới vào cuối giúp giữ cơ hội dùng lại cache của phần chuỗi đã có. Chèn nội dung lên đầu thay đổi input/vị trí và causal context phía sau; K/V sau điểm thay đổi thường phải tính lại. Không phải chỉ position mới quan trọng: sửa nội dung đầu prefix cũng có thể thay đổi activations các lớp phía sau.

<figure class="slide-excerpt" id="slide-169"><img src="../site/assets/images/lecture-02/slide-169.png" width="1536" height="864" loading="lazy" decoding="async" alt="Chèn Actually vào đầu chuỗi làm các token phía sau đổi vị trí và cache cũ bị invalidated."><figcaption><span class="tag">Slide 169</span>Ví dụ thay đổi đầu prefix. Reuse cache thực tế còn phụ thuộc backend, cách quản lý phiên và cấu hình model.<button class="button js-only enlarge-slide" type="button" data-slide="slide-169">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=169">Mở trang PDF 169</a>.</span></figcaption></figure>

**4. Thử thay một yếu tố để đo ảnh hưởng (ablation).** Giữ model, dữ liệu và tiêu chí cố định; đổi một lựa chọn context để xem chất lượng và chi phí thay đổi thế nào. Chỉ nhìn một câu trả lời đẹp sau khi sửa prompt không đủ kết luận thiết kế tốt hơn.

<span class="tag">Diễn giải</span>Context cho Agent kiểm kê có thể được tổ chức như sau:

<div class="table-wrap" markdown="1">

| Thành phần | Giữ ở đâu / khi nào đưa vào context? | Lý do |
| --- | --- | --- |
| Mục tiêu và ràng buộc không sửa nguồn | Giữ như chỉ dẫn ổn định, nhắc lại đúng lúc sau compaction | Tránh quên phạm vi công việc và quyền hạn |
| Manifest ID, đường dẫn, checksum nếu có | Bảng trạng thái bên ngoài; đưa mức bao phủ và việc cần làm vào lượt mới | Biết tập nào phải xử lý và không đếm trùng |
| Nội dung bản tin | Tool đọc từng file/lô phù hợp | Hạn chế nhiễu, gắn bằng chứng vào ID |
| Kết quả phân loại | Bảng có cấu trúc theo ID; gửi các dòng cần kiểm lại | Không bắt model nhớ toàn bộ bằng văn xuôi |
| Số đếm | Code tổng hợp từ các bản ghi hợp lệ | Tách phép cộng xác định khỏi quyết định ngôn ngữ |
| Chưa rõ / lỗi đọc | Danh sách riêng kèm nguyên nhân | Không biến thiếu bằng chứng thành số 0 |

</div>

Tách bảng ra ngoài context không có nghĩa bỏ luôn phần cần thiết. Ở mỗi bước, model vẫn cần biết mục tiêu, trạng thái đủ để chọn hành động và Observation vừa nhận. Harness phải đảm bảo đồng bộ giữa bảng thật và bản mô tả cho model.

</section>

<section id="compaction-rlm" markdown="1">

## 13. Compaction và Recursive LMs quản lý thông tin dài

<p class="source-line"><span class="tag">Nội dung bài giảng</span><a href="../docs/lecture-02/slides.pdf#page=171">Slide 171–173</a> · Transcript 01:15:15–01:17:17</p>

**Compaction** rút gọn context để tiếp tục làm việc. Giữ quá nhiều thì sớm phải compact lần nữa; bỏ quá nhiều thì mất dữ kiện và ràng buộc. Tóm tắt “đã xử lý gần xong” không đủ thay thế tập ID đã xử lý hoặc danh sách lỗi còn mở.

Giảng viên nhắc lại câu chuyện Agent mất chỉ dẫn xác nhận trước khi xóa email sau compaction. Đây là giai thoại được dẫn trong lớp, chưa xác minh độc lập nguyên nhân từ raw log. Bài học thiết kế có thể kiểm chứng là: ràng buộc quan trọng cần có cơ chế bảo toàn và kiểm tra ở harness, không chỉ trông chờ một đoạn tóm tắt nhớ lại chính xác.

<figure class="slide-excerpt" id="slide-added-171">
<img src="../site/assets/images/lecture-02/slide-171.png" width="1536" height="864" loading="lazy" decoding="async" alt="Compaction: cân bằng dung lượng với việc giữ thông tin thiết yếu. Screenshot sự cố email là giai thoại được dẫn trên slide, chưa được xác minh độc lập.">
<figcaption><span class="tag">Slide gốc · trang 171</span> Compaction: cân bằng dung lượng với việc giữ thông tin thiết yếu. Screenshot sự cố email là giai thoại được dẫn trên slide, chưa được xác minh độc lập.<span class="slide-credit">Trích từ CS329Z Lecture 02 · Michael Ryan. Giữ nguyên trang và attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=171">Mở trang PDF 171</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-added-171" aria-label="Phóng to slide trang 171">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag">Diễn giải · Đọc hình</span> Đọc bốn ý về giữ/bỏ thông tin trước khi xem screenshot. Với ví dụ bản tin, hãy chỉ ra mục tiêu, quyền, mức bao phủ và các trường hợp chưa giải quyết trong bản bàn giao dưới đây. Bỏ trường nào có thể làm công việc lặp lại hoặc vượt phạm vi?</p>

<span class="tag">Diễn giải</span>Một bản bàn giao ngắn cho ví dụ bản tin nên giữ:

```text
Mục tiêu: so số bài economy của 08 và 09 trong manifest hiện tại.
Ràng buộc: chỉ đọc nguồn; không suy đoán tháng khi thiếu ngày.
Đã xử lý: A, B, C. Kết quả chi tiết ở bảng classification.
Chưa xử lý: D, E. Chưa rõ: không có trong ví dụ nhỏ hiện tại.
Tổng tạm: 08 = 1; 09 = 1. Chưa được công bố là tổng cuối.
Bước tiếp: đọc D và E; xác minh coverage rồi tổng hợp.
```

Không chỉ lưu các số đếm: cần ID hoặc đường dẫn tới trạng thái đủ chi tiết để kiểm tra và tiếp tục không đếm trùng. Sau compaction, hãy kiểm tra mục tiêu, quyền, danh mục nguồn, các trường hợp chưa giải quyết và bước tiếp theo trước khi tiếp tục.

### Recursive Language Models: lưu và xử lý tài liệu ngoài context hiện tại

RLM coi prompt hoặc tài liệu dài như dữ liệu ở môi trường bên ngoài, chẳng hạn một biến có thể đọc và kiểm tra bằng code. Mô hình xem các phần cần thiết, chia nhỏ công việc và gọi mô hình trên những phần đó, rồi tổng hợp kết quả. Một lần gọi không phải nhận toàn bộ tài liệu dài trong context nội bộ.

<figure class="slide-excerpt" id="slide-172"><img src="../site/assets/images/lecture-02/slide-172.png" width="1536" height="864" loading="lazy" decoding="async" alt="RLM root truy cập prompt trong environment, inspect bằng code và gọi các RLM con trên snippets để tổng hợp câu trả lời."><figcaption><span class="tag">Slide 172</span>Chuyển tài liệu lớn thành đối tượng có thể kiểm tra và chia nhỏ. Hình nguồn Recursive Language Models, ghi trên slide.<button class="button js-only enlarge-slide" type="button" data-slide="slide-172">Phóng to hình</button><span class="slide-credit">Trích từ CS329Z Lecture 2 · Michael Ryan; giữ attribution trên slide. <a href="../docs/lecture-02/slides.pdf#page=172">Mở trang PDF 172</a>.</span></figcaption></figure>

<p><span class="tag">Nghiên cứu bổ sung</span>Abstract <a href="https://arxiv.org/abs/2512.24601v3">Recursive Language Models — Zhang, Kraska, Khattab</a> mô tả inspect, decompose và gọi đệ quy trên snippets. Kết quả trên các task long-context là bằng chứng trong thiết lập nghiên cứu, không bảo đảm RLM tốt hơn cho mọi workload. Giáo trình chưa triển khai hoặc chạy lại benchmark này.</p>

<span class="tag">Diễn giải</span>Ở task kiểm kê, lời gọi con có thể trả danh sách `{id, month, topic, evidence}` cho từng lô, còn code hợp nhất theo ID. Khó khăn nằm ở việc xét đủ dữ liệu, xử lý file qua ranh giới lô, nhãn nhất quán và kiểm chứng phần tổng hợp. Cần giới hạn độ sâu, số calls và budget; nếu một nhánh lỗi, không được coi nó là lô không có bài kinh tế.

RLM, retrieval và compaction là những cơ chế có thể phối hợp. Retrieval chọn phần cần đọc; compaction rút gọn trạng thái cuộc làm việc; RLM tổ chức việc xử lý bằng môi trường và các lần gọi trên phần dữ liệu. Chúng giải quyết các khâu khác nhau của quản trị context.

<span class="tag">Diễn giải</span>Với A–E, batch cố định có thể do code chia thành A–C và D–E, gọi LM phân loại rồi hợp nhất theo ID. Trong RLM, mô hình điều phối chính có thể đọc danh mục nguồn ở môi trường bên ngoài, chọn phần cần xem và gọi mô hình con khi cần; không phải lần chạy nào cũng cần nhiều tầng đệ quy. Hai cách có thể phối hợp. Với tập nhỏ có quy tắc rõ, batch cố định thường dễ theo dấu hơn; dùng cách nào vẫn phải phát hiện nhánh D–E bị lỗi và giữ trạng thái chưa hoàn thành thay vì cộng nó như số 0.

</section>

<section id="thuc-hanh" markdown="1">

## 14. Tự kiểm chứng và thiết kế một thí nghiệm nhỏ

<p class="source-line"><span class="tag">Bài tập tự học</span>Các câu hỏi và rubric dưới đây do người biên soạn tạo. Không phải homework chính thức của Stanford.</p>

### Thử trước bằng ví dụ số và demo offline

<span class="tag">Bài tập tự học</span>Không cần API. Nếu tắt JavaScript, dùng các mốc tĩnh và tính bằng tay.

1. Ở decoding playground, so Top-k=2 với Top-p=0,8 khi T=1. Giảm T xuống 0,2; giải thích vì sao tập Top-p có thể đổi dù thứ hạng không đổi.
2. Tính lại ví dụ Q/K/V khi q=`[0,1]`, rồi khi key thứ hai bị mask. Nêu bước nào thay đổi.
3. Đổi v₂ trong ví dụ Linear Attention thành `[1,4]ᵀ`; viết state mới và output.
4. Nhân đôi N rồi nhân đôi B trong KV calculator. Bộ nhớ thay đổi thế nào? Vì sao kết quả chưa phải tổng VRAM cần có?

<details markdown="1"><summary>Đáp án để đối chiếu</summary>

1. Top-k: A/B = 66,67%/33,33%; Top-p: A/B/C = 55,56%/27,78%/16,67%. Ở T=0,2, xác suất A sau temperature khoảng 96,7%, nên Top-p=0,8 chỉ giữ A.
2. Khi cả hai key hợp lệ: output `[0.66048,1.33952]`. Khi key thứ hai bị mask: trọng số `[1,0]`, output `[2,0]` dù q=`[0,1]`.
3. S₂=`[[2,1],[1,4]]`, y₂=`[1,4]`; state vẫn 2×2.
4. Từ mặc định 4 GiB → N gấp đôi: 8 GiB → thêm B gấp đôi: 16 GiB. Công thức chỉ tính dữ liệu KV theo giả định đã nêu.

</details>

### A. Giải thích không nhìn tài liệu

1. Vì sao next-token classification vẫn có thể tạo một Generative LM?
2. Tính tập Top-p với `0.50, 0.25, 0.15, 0.10`, p=0.8. Chia mọi xác suất cho 2 rồi normalize có làm tăng đa dạng không?
3. Vẽ Q/K/V và nêu thứ gì học khi train, thứ gì tính theo input. Vì sao causal mask không thay luôn positional information?
4. Số bước phụ thuộc tuần tự O(1) trong Prefill khác tổng phép tính O(1) thế nào? Với cache, một token mới khi Decode có phải tạo lại bảng điểm n×n cho toàn prefix dài n không?
5. SFT, RLHF, RLVR dùng những loại tín hiệu khác nhau ra sao? Verifier có thể thưởng nhầm như thế nào?
6. Vì sao classifier đúng schema chưa bảo đảm số bài kinh tế được đếm đúng? Vì sao Self-Consistency chưa là kiểm chứng sự thật?
7. Nếu thay nội dung đầu prefix, vì sao cache của phần sau có thể không còn dùng được dù chỉ sửa một token?
8. Retrieval lấy “các bài kinh tế liên quan nhất” có đủ để so tổng hai tháng trong toàn tập không?

<details markdown="1"><summary>Gợi ý trả lời</summary>

1. Các phân phối token có điều kiện ghép thành phân phối chuỗi; có thể lấy mẫu để tạo chuỗi mới.
2. Giữ ba token đầu, tổng 0.9. Chia đồng đều rồi normalize trả lại phân phối ban đầu; Temperature phải tác động lên logits hoặc lũy thừa probabilities.
3. W là weights; Q/K/V là activations. Mask giới hạn truy cập, position cung cấp tín hiệu vị trí trực tiếp. Trong lớp có thảo luận mask chứa một ít ordering information, nên tránh mệnh đề tuyệt đối.
4. O(1) ở đây là độ sâu phụ thuộc tuần tự theo n trong một layer, không phải tổng phép tính. Cached decode chỉ tính query mới với K/V prefix; phần Attention của bước này tăng tuyến tính theo n khi chiều cố định.
5. SFT học từ ví dụ mẫu; RLHF dùng phản hồi ưa thích và mô hình chấm thưởng trong quy trình được học; RLVR dùng bộ kiểm tra. Nếu chỉ xét tháng thắng, bộ kiểm tra có thể bỏ qua số đếm sai hoặc dữ liệu bị thiếu.
6. Schema kiểm cấu trúc; nghĩa cần đối chiếu nguồn. Nhiều samples có thể chia sẻ cùng một lỗi.
7. Phần sau phụ thuộc prefix qua causal Attention, và vị trí có thể đổi. Cache trước điểm sửa còn có thể giữ; sau điểm sửa thường cần tính lại.
8. Chưa đủ để bảo đảm xét hết dữ liệu. Cần manifest và kiểm kê mọi ID trong phạm vi, kèm các trường hợp không đọc hoặc không phân loại được.

</details>

### B. Bài tập giấy: trace hoàn chỉnh cho năm bản tin

Dùng A–E ở phần 1. Viết một trace gồm ít nhất: yêu cầu đọc → Observation → bản ghi phân loại → cập nhật danh sách đã xử lý → tổng hợp. Sau khi xử lý A–C, giả lập compaction. Viết trạng thái bàn giao rồi tiếp tục D–E.

**Sản phẩm:** bảng năm hàng, số đếm cuối, danh sách ID làm bằng chứng, một bản compaction và một ví dụ đầu ra đúng schema nhưng sai nghĩa. **Tự đánh giá:** đủ 5 ID, không trùng, tháng 8 có 1, tháng 9 có 2, không công bố tổng tạm là tổng cuối. Chỉ “tháng 9 thắng” chưa đạt bài này.

<details><summary>Đáp án tối thiểu</summary><p>A: 08/economy; B: 08/sports; C, D: 09/economy; E: 09/culture. Sau A–C có 08=1, 09=1 và D/E còn chưa đọc. Sau D/E có 08=1, 09=2, economy IDs A/C/D. Ví dụ sai nghĩa: gán C thành month="08" vẫn là string hợp lệ nhưng trái dữ liệu nguồn.</p></details>

### C. Thiết kế phép thử thay một yếu tố context (ablation)

Tạo một tập nhỏ có đáp án kiểm thủ công, gồm bài trùng, bài thiếu ngày và bài kinh tế chỉ được nhận ra khi đọc đủ đoạn. So sánh ba thiết kế dự kiến dưới đây; bảng là kế hoạch đo, **chưa có kết quả thực nghiệm**.

<div class="table-wrap" markdown="1">

| Thiết kế | Giả thuyết cần kiểm tra | Số đo cần thu |
| --- | --- | --- |
| Đưa toàn bộ file vào một context | Mô hình có thể đọc và tổng hợp đủ không? | Số đếm chính xác, mức bao phủ ID, lỗi nhãn/ngày, số token, TTFT và tổng thời gian |
| Duyệt danh mục nguồn, đọc từng lô, trả đầu ra theo schema | Chia nhỏ có xét đủ dữ liệu và giữ nhãn nhất quán không? | Các số đo trên, thêm lỗi hợp nhất, bản ghi trùng và số lần gọi |
| Chỉ lấy một số file bằng retrieval | Retrieval có bỏ sót bài cần đếm không? | Recall file cần thiết và sai lệch mẫu số; không chỉ chất lượng diễn đạt |

</div>

Giữ model, quy tắc nhãn, dữ liệu và budget so sánh rõ ràng; ghi cấu hình decoding và số lần chạy. Với output ngẫu nhiên, báo phân bố/lặp lại thích hợp thay vì chọn lần đẹp nhất. Khi thay nhiều thứ cùng lúc, bạn chỉ đo cả cấu hình, khó biết thay đổi định dạng context riêng lẻ đã tác động thế nào.

**Không có API vẫn làm được phần cốt lõi:** tự phân loại dữ liệu nhỏ, viết đầu ra mong đợi và bản ghi các bước, rồi phân tích trường hợp thất bại trên giấy. Muốn đo latency/tokens của model thật thì cần môi trường inference và ghi rõ cấu hình; bài học này không đòi cài thêm dịch vụ.

### D. Bộ tiêu chí bàn giao (rubric) một Agent kiểm kê

<div class="table-wrap" markdown="1">

| Tiêu chí | Điều kiện đạt |
| --- | --- |
| Scope | Danh mục nguồn và quy tắc gán nhãn kinh tế/tháng rõ; thiếu ngày có trạng thái riêng |
| Grounding | Mỗi nhãn dẫn tới đúng ID và đoạn nguồn, không bịa evidence |
| Coverage | Mỗi ID trong phạm vi có trạng thái cuối hoặc lỗi được báo; không đếm trùng |
| Correctness | Đếm bằng các bản ghi hợp lệ; so khớp đáp án kiểm thủ công |
| Context lifecycle | Bản compaction giữ mục tiêu, quyền, mức bao phủ và các trường hợp chưa giải quyết |
| Contract | Phân biệt kiểm cấu trúc đầu ra với kiểm ý nghĩa |
| Budget | Ghi số calls/tokens/latency nếu thực sự đo; thiếu đo phải nói rõ |

</div>

Khi giải thích được vì sao một lỗi xảy ra ở dữ liệu, context selection, inference hay verifier, bạn đã nối được kiến thức LLM Core với công việc xây Agent ở Lecture 1. Phần tiếp theo của khóa học chuyển trọng tâm sang Retrieval; repo chỉ liên kết bài khi đã có nội dung tương ứng.

</section>

<section id="lab-compaction" markdown="1">

## Thực hành tương tác: chọn context sau compaction

<p class="source-line"><span class="tag extra">Bài tập tự học · biên soạn thêm</span>Tham khảo cách tách transcript khỏi input và kiểm budget từng lần gọi trong <a href="https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/tests/test_compaction.py">Assignment 1 · Compaction tests</a> (CS329Z; đối chiếu 14/12/2026).</p>

Tiếp tục bài A–E: đã phân loại A–C, còn D/E chưa đọc. Người dùng vừa yêu cầu “Đọc tiếp D/E rồi tổng hợp, không đếm trùng”. **Hãy chọn context đủ để tiếp tục trong budget 10 đơn vị.** Mỗi khối có kích thước quy ước để tập chọn thông tin; đây **không phải số token thật**, không đo tokenizer hoặc bộ nhớ GPU.

<div class="practice-lab" data-practice="compaction">
<h3>Transcript đầy đủ vẫn được giữ</h3>
<ol class="practice-transcript"><li>User: kiểm kê bản tin A–E, chỉ đọc dữ liệu nguồn.</li><li>Assistant và tools: đã xử lý A, B, C; A=08/economy, B=08/sports, C=09/economy. Tổng tạm economy: 08=1, 09=1; D/E chưa đọc.</li><li>Tool: nội dung C có ghi tháng 09 và chủ đề economy; output dài có phần lặp không liên quan.</li><li>User: cảm ơn, phần trước dễ theo dõi.</li><li>User hiện tại: đọc tiếp D/E rồi tổng hợp, không đếm trùng.</li></ol>
<p>Chọn hoặc bỏ khối chỉ thay context bên dưới. Transcript phía trên không bị xóa. Trạng thái và trích đoạn ở bài tập này được soạn sẵn; không có model tự tóm tắt.</p>
<div class="practice-controls">
<fieldset><legend>Chọn khối gửi vào lần gọi tiếp theo</legend>
<label class="practice-choice"><input type="checkbox" value="system" data-cost="2" data-text="Mục tiêu: kiểm kê A–E; chỉ đọc nguồn, không sửa dữ liệu." checked> Mục tiêu và quyền chỉ đọc · 2 đơn vị</label>
<label class="practice-choice"><input type="checkbox" value="user" data-cost="2" data-text="User hiện tại: đọc tiếp D/E rồi tổng hợp, không đếm trùng." checked> Yêu cầu hiện tại · 2 đơn vị</label>
<label class="practice-choice"><input type="checkbox" value="state" data-cost="3" data-text="Đã xử lý A=08/economy, B=08/sports, C=09/economy. Tổng tạm economy: 08=1, 09=1. D/E chưa đọc; đây chưa phải tổng cuối." checked> Trạng thái theo ID và việc còn lại · 3 đơn vị</label>
<label class="practice-choice"><input type="checkbox" value="evidence" data-cost="2" data-text="Trích đoạn C: tháng 09, chủ đề economy; giữ đường dẫn nguồn C để đọc lại khi cần."> Trích đoạn C và mã nguồn · 2 đơn vị</label>
<label class="practice-choice"><input type="checkbox" value="chat" data-cost="7" data-text="Trao đổi cũ: lời cảm ơn và diễn giải lặp lại, không thêm dữ kiện cho A–E."> Trao đổi cũ không thêm dữ kiện · 7 đơn vị</label>
<label class="practice-choice"><input type="checkbox" value="raw" data-cost="12" data-text="Toàn bộ output C: có tháng 09/economy và nhiều đoạn lặp không liên quan."> Toàn bộ output C chưa rút gọn · 12 đơn vị</label>
</fieldset>
<p class="practice-status" data-compact="size"></p><meter min="0" max="10" value="7" aria-label="Dung lượng context được chọn, budget 10 đơn vị"></meter>
<h3>Context sẽ gửi model</h3><ol data-compact="context"></ol>
<p class="practice-feedback" data-compact="feedback" role="status" aria-live="polite"></p>
<button class="button" type="button" data-compact="reset">Làm lại lựa chọn</button>
</div>
</div>

**Làm trên giấy hoặc khi in:** dùng danh sách khối dưới đây với budget 10. Giải thích việc tiếp tục D/E sẽ sai thế nào nếu chỉ giữ hai số đếm, hoặc nếu bỏ yêu cầu hiện tại. Nếu một output đã dài hơn budget, chỉ xóa các tin nhắn cũ có giải quyết được không?

| Khối có thể chọn | Dung lượng minh họa | Nội dung cần giữ / có thể bỏ |
| --- | --- | --- |
| Mục tiêu và quyền | 2 | Kiểm kê A–E; chỉ đọc nguồn |
| Yêu cầu hiện tại | 2 | Đọc tiếp D/E, tổng hợp, không đếm trùng |
| Trạng thái | 3 | Nhãn A/B/C, tổng tạm 08=1 và 09=1; D/E chưa đọc |
| Trích đoạn C | 2 | C ghi 09/economy; giữ mã nguồn C |
| Trao đổi cũ | 7 | Lời cảm ơn và diễn giải lặp, không thêm dữ kiện |
| Output C nguyên khối | 12 | Bằng chứng 09/economy và nhiều đoạn lặp |

<details markdown="1"><summary>Đáp án và cách kiểm chứng</summary>

Chọn mục tiêu, yêu cầu hiện tại, trạng thái và trích đoạn C: `2+2+3+2=9 ≤ 10`. Không cần giữ lời cảm ơn. Output C nguyên khối đã tốn 12 nên tự nó không vừa budget; phải chọn phần có ích và giữ mã để đọc lại, thay vì chỉ bỏ tin nhắn cũ. Trong bài này trích đoạn đã được soạn sẵn, chưa mô phỏng quá trình rút gọn tự động.

Kiểm **mỗi lần gọi**: input nằm trong budget, còn yêu cầu hiện tại, có mục tiêu/quyền, ID đã xử lý và danh sách việc chưa làm. Kiểm riêng transcript vẫn đầy đủ. Cuối cùng phải kiểm nghĩa bằng cách tiếp tục D/E và đối chiếu đáp án bài A–E; đủ checklist chưa chứng minh model sẽ dùng thông tin đúng. Quyền chỉ đọc cần được thực thi ở Harness, không chỉ viết trong context.

</details>

So sánh với [nhật ký Agent ở Lecture 1](lecture-01.md#lab-agent-trace). Ở [lab RAG Lecture 3](lecture-03.md#lab-rag), bạn sẽ chọn đoạn nguồn thật trong kho giả lập để đưa vào câu trả lời.

</section>

<section id="nguon" markdown="1">

## 15. Nguồn, phạm vi đọc và cách đối chiếu

Nguồn bài giảng: [Video bài giảng gốc trên YouTube](https://www.youtube.com/watch?v=Vr1NzH8bT44) · [PDF 176 trang](../docs/lecture-02/slides.pdf). Các mốc trong bài trỏ tới lời giảng tách được, không phải mọi câu hỏi đều nghe rõ. Transcript sạch chỉ tách nhiễu, chưa hiệu đính audio; [slide text](../notes/lecture-02/slides-extracted.md) không thay thế hình.

[Source map](../notes/lecture-02/source-map.md) ghi đối chiếu trang/timestamp, các đoạn được gộp và lỗi nguồn. [Research](../notes/lecture-02/research.md) ghi phiên bản, ngày truy cập 11/12/2026 và phạm vi đọc. [Review](../notes/lecture-02/review.md) ghi những kiểm tra thực sự đã chạy.

Các tài liệu đã dùng được dẫn ngay cạnh nhận định:

- Vaswani et al., [Attention Is All You Need](https://arxiv.org/html/1706.03762v7): các mục kiến trúc và so sánh tính toán.
- Su et al., [RoFormer, v5](https://arxiv.org/html/2104.09864v5): §2.2 và §3.2, phân biệt cộng positional embedding với phép quay Q/K của RoPE.
- Chen et al., [Evaluating Large Language Models Trained on Code, v2](https://arxiv.org/html/2107.03374v2): §2.1, định nghĩa và ước lượng Pass@k; không dùng số benchmark làm kết quả repo.
- Katharopoulos et al., [Transformers are RNNs](https://arxiv.org/html/2006.16236v3): công thức Linear Attention và causal state.
- Ouyang et al., [InstructGPT](https://arxiv.org/abs/2203.02155): abstract về SFT và human feedback.
- Yang et al., [SWE-smith](https://arxiv.org/abs/2504.21798v2): abstract và bảng/sơ đồ trích trên slide.
- Leviathan et al., [Speculative Decoding](https://arxiv.org/html/2211.17192v2): §2 về đề xuất, acceptance và correction.
- Zheng et al., [SGLang](https://arxiv.org/abs/2312.07104v2): abstract về structured execution/FSM.
- Bertsch et al., [OOLONG](https://arxiv.org/abs/2511.02817v2): abstract về long-context aggregation.
- Zhang, Kraska, Khattab, [Recursive Language Models](https://arxiv.org/abs/2512.24601v3): abstract về external environment và recursion.
- Anthropic Engineering, [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents): bài web về quản trị context.
- Maxime Labonne, [Decoding Strategies](https://huggingface.co/blog/mlabonne/decoding-strategies): bài web đối chiếu decoding và Temperature.

Hình trong giáo trình render từ slide người dùng cung cấp, giữ attribution có trên slide. Các chart thuộc bối cảnh bài giảng, không được cập nhật thành kết quả benchmark hiện hành. Chưa chạy training, benchmark model hay thử nghiệm inference trả phí. Xem thêm [Glossary](../knowledge/glossary.md), [Concept map](../knowledge/concept-map.md) và [References](../knowledge/references.md).

</section>
