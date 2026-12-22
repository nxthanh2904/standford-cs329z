<!-- Sửa giáo trình tại đây rồi chạy scripts/build_site.py. -->
<header id="dau-trang">
<div class="eyebrow">Stanford CS329Z · Lesson 05</div>
<h1>Frameworks &amp; Orchestration<span>Từ AI biết trả lời đến trợ lý AI làm việc đáng tin cậy</span></h1>
<p class="lead">Bạn nhận được email hẹn họp. Bạn muốn AI đọc email, tìm ngày giờ, kiểm tra lịch trống rồi đặt lịch. Nếu ứng dụng lịch bị mất kết nối giữa chừng, AI có biết việc nào đã làm xong không? Bài này giải thích cách tổ chức từng bước, giúp AI quyết định khi cần, cải thiện độ chính xác và phục hồi khi gặp lỗi.</p>
<div class="meta"><span>Slide của Diyi Yang, Michael Ryan, John Yang</span><span>132 trang PDF</span><span>Khoảng 77 phút lời giảng</span></div>
<div class="actions"><a class="button primary" href="#dinh-huong">Bắt đầu học</a><a class="button" href="../docs/lecture-05/lecture05.pdf">Slide gốc</a><a class="button" href="https://youtu.be/q0Q-Hy8TTps">Video bài giảng</a><a class="button" href="https://github.com/cs329z/lecture5-frameworks">Code bài giảng</a><button class="button js-only" id="print-page" type="button">In / Lưu PDF</button></div>
<p class="subtle">Giáo trình tiếng Việt biên soạn độc lập. Số slide là trang PDF tính từ 1, thời gian theo transcript tự động. Hình slide giữ nguyên nội dung và ghi công. Các sơ đồ tiếng Việt, tình huống giả lập và câu hỏi tự học được biên soạn để giúp người đọc hiểu bài.</p>
</header>

<section id="dinh-huong" markdown="1">

## 1. Vì sao cần framework cho AI Agent?

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-05/lecture05.pdf#page=1">Slide 1–18</a> · 00:00–08:55</p>

Một **LLM (Large Language Model)** là mô hình ngôn ngữ lớn có khả năng đọc và tạo nội dung. Một **AI Agent** là hệ thống sử dụng model cùng công cụ và dữ liệu để tự lựa chọn các bước nhằm hoàn thành nhiệm vụ. Ví dụ, Agent có thể đọc lịch, tìm giờ trống và gọi công cụ tạo sự kiện.

**Framework** là bộ khung phần mềm cung cấp các thành phần có sẵn để xây dựng ứng dụng. **Abstraction** là cách trình bày một công việc phức tạp dưới giao diện dễ sử dụng. Tương tự máy ảnh tự động lấy nét khi bạn chụp, framework có thể xử lý nhiều chi tiết kỹ thuật khi bạn gọi model, chuyển kết quả sang bước khác hoặc theo dõi lỗi.

<figure class="slide-excerpt" id="slide-004">
<img src="../site/assets/images/lecture-05/slide-004.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ví dụ về abstraction từ PyTorch. Bên trái là các phép tính đạo hàm viết tay, bên phải là cách dùng thư viện để tự tính đạo hàm khi gọi loss.backward(). Bạn chỉ cần chú ý số lượng công việc thư viện xử lý thay người viết.">
<figcaption><span class="tag">Slide gốc · trang PDF 4</span> Ví dụ về abstraction từ PyTorch. Bên trái là các phép tính đạo hàm viết tay, bên phải là cách dùng thư viện để tự tính đạo hàm khi gọi loss.backward(). Bạn chỉ cần chú ý số lượng công việc thư viện xử lý thay người viết.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=4">Mở trang PDF 4</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-004" aria-label="Phóng to slide trang 4">Phóng to hình</button>
</figure>

Khi một trợ lý lịch hẹn được đưa vào sử dụng, có ba câu hỏi khác nhau. AI thực hiện công việc bằng cách nào? Có dữ liệu nào để xem AI làm đúng hay sai? Cần đo kết quả bằng tiêu chí gì?

<figure class="slide-excerpt" id="slide-012">
<img src="../site/assets/images/lecture-05/slide-012.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ba trụ cột của AI System Engineering. Đọc lần lượt Data (dữ liệu), System or Model (hệ thống hoặc model), Evaluation + Metric (bài kiểm tra và chỉ số).">
<figcaption><span class="tag">Slide gốc · trang PDF 12</span> Ba trụ cột của AI System Engineering. Đọc lần lượt Data (dữ liệu), System or Model (hệ thống hoặc model), Evaluation + Metric (bài kiểm tra và chỉ số).<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=12">Mở trang PDF 12</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-012" aria-label="Phóng to slide trang 12">Phóng to hình</button>
</figure>

- **System** (hệ thống) gồm model, công cụ, quy tắc, phần mềm điều phối.
- **Data** (dữ liệu) có thể gồm email mẫu, kết quả lần chạy trước (rollout), ví dụ thao tác đúng (demonstration) và phản hồi của người dùng.
- **Evaluation / Eval** là bài kiểm tra. **Metric** là cách chấm điểm, như tỷ lệ đặt lịch đúng, thời gian chờ và chi phí.

**Diễn giải.** Nếu làm trợ lý lịch cho một văn phòng, bạn có thể dùng các email đã ẩn dữ liệu cá nhân làm ví dụ, xây một bộ quy tắc lấy ngày giờ và kiểm tra xem kết quả có khớp lịch người dùng muốn hay không.

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>Data</strong><small>Email, lịch đúng và lỗi đã gặp</small></div><div class="node core"><strong>System</strong><small>Đọc email, kiểm tra, tạo lịch</small></div><div class="node memory"><strong>Eval</strong><small>Chấm đúng ngày giờ, đo chi phí</small></div></div>
<div class="connector">↓ Xem lỗi và điều chỉnh hệ thống, rồi đo lại ↓</div>
<div class="diagram-row"><div class="node"><strong>Phiên bản tiếp theo</strong><small>Thử trên email chưa dùng để sửa</small></div></div>
<figcaption>Diễn giải · Một vòng cải thiện từ ví dụ đến kết quả thực tế.</figcaption>
</figure>

### Sau bài này bạn có thể

- Giải thích sự khác biệt giữa model, workflow và agent bằng ví dụ quen thuộc.
- Hiểu DSPy, LangGraph, agent harness, Temporal và các công cụ observability giải quyết vấn đề nào.
- Đọc sơ đồ điều phối, tìm nguyên nhân của một lượt chạy thất bại và thiết kế cách kiểm tra kết quả.

Không cần lập trình để đọc phần chính. Các ảnh code trong slide được giải thích theo mục đích của từng đoạn. Có thể mở bài [Tool Use & Function Calling](lecture-04.md) nếu muốn ôn cách AI gọi công cụ.

</section>

<section id="framework-landscape" markdown="1">

## 2. Model, workflow và agent khác nhau thế nào?

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-05/lecture05.pdf#page=14">Slide 14–18</a> · 04:23–08:55</p>

**Orchestration** (điều phối) là việc tổ chức bước nào chạy trước, bước nào chạy sau, truyền thông tin giữa các bước, xử lý điều kiện và tình huống lỗi. **Control flow** là luồng điều khiển, tức quy tắc chọn bước tiếp theo. Hãy tưởng tượng ba phiên bản của cùng một trợ lý lịch.

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node core"><strong>Model</strong><small>Email → AI → ngày, giờ</small></div></div>
<div class="connector">↓ Ghép nhiều bước thành một quy trình ↓</div>
<div class="diagram-row"><div class="node core"><strong>Workflow</strong><small>Đọc → kiểm tra → tạo lịch theo quy tắc</small></div></div>
<div class="connector">↓ Cho AI lựa chọn bước trong phạm vi được cấp ↓</div>
<div class="diagram-row"><div class="node memory"><strong>Agent</strong><small>Đọc lịch ↔ chọn tool ↔ xem kết quả, lặp đến khi xong</small></div></div>
<figcaption>Diễn giải · Cùng sử dụng AI, ba mức độ tự quyết khác nhau.</figcaption>
</figure>

- **Model call** (lời gọi model) chỉ yêu cầu AI lấy ngày giờ từ email.
- **Workflow** (quy trình) hay **compound AI system** (hệ thống AI kết hợp nhiều thành phần) thực hiện những bước do người xây dựng quy định. Ví dụ, luôn trích xuất dữ liệu rồi kiểm tra đủ thông tin mới thêm lịch.
- **Agent** nhận mục tiêu rộng hơn, như sắp xếp lại cuộc họp khi có lịch trùng. Model có thể chọn xem lịch nào, tìm khung giờ khác, trao đổi với người dùng và gọi tool tiếp theo. Code vẫn quy định công cụ, quyền và giới hạn.

<figure class="slide-excerpt" id="slide-016">
<img src="../site/assets/images/lecture-05/slide-016.png" width="1600" height="900" loading="lazy" decoding="async" alt="Bản đồ framework. Theo trục ngang từ Model qua Workflow tới Agent, quyền chọn bước chuyển dần sang model. Hai lớp Reliability (Temporal) và Observability (Langfuse, MLflow) hỗ trợ các hệ thống ở nhiều mức.">
<figcaption><span class="tag">Slide gốc · trang PDF 16</span> Bản đồ framework. Theo trục ngang từ Model qua Workflow tới Agent, quyền chọn bước chuyển dần sang model. Hai lớp Reliability (Temporal) và Observability (Langfuse, MLflow) hỗ trợ các hệ thống ở nhiều mức.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=16">Mở trang PDF 16</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-016" aria-label="Phóng to slide trang 16">Phóng to hình</button>
</figure>

Các API (giao diện để phần mềm gửi yêu cầu và nhận kết quả từ dịch vụ) của nhà cung cấp model và LiteLLM hỗ trợ kết nối model. DSPy tập trung vào cách mô tả, kết hợp và tối ưu các lời gọi model. LangGraph biểu diễn luồng điều khiển dưới dạng đồ thị. Các harness như OpenHands tổ chức một Agent có sẵn vòng lặp và tool. Temporal hỗ trợ thực thi bền bỉ, còn MLflow, LangSmith và Langfuse giúp theo dõi.

Ranh giới giữa các framework có thể chồng lấn. Cả DSPy và LangGraph đều có thể tạo workflow và agent. Một dự án có thể sử dụng một hoặc nhiều công cụ tùy bài toán.

**Diễn giải.** Observability giống việc xem lại biên nhận từng bước của công việc. Reliability (độ tin cậy khi vận hành) liên quan đến khả năng tiếp tục xử lý, thử lại hoặc báo lỗi đúng cách khi có sự cố. Ví dụ, nhật ký cho biết công cụ lịch trả lỗi mạng. Cơ chế phục hồi có thể tự gửi lại yêu cầu trong giới hạn định trước.

</section>

<section id="dspy-signatures" markdown="1">

## 3. DSPy — mô tả rõ AI cần làm gì

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-05/lecture05.pdf#page=21">Slide 21–28</a> · 09:15–20:14</p>

**DSPy** là framework để lập trình và tối ưu các chương trình có model ngôn ngữ. Thay vì tự viết tất cả câu hướng dẫn (prompt) và cách phân tích câu trả lời, người xây dựng có thể mô tả nhiệm vụ bằng cấu trúc rõ ràng. Từ đó, thư viện tạo lời gọi phù hợp với cấu trúc đó. Công trình DSPy đề xuất các module có thể tối ưu qua dữ liệu và metric. [Khattab et al., DSPy, ICLR 2024](https://arxiv.org/abs/2310.03714).

<figure class="slide-excerpt" id="slide-022">
<img src="../site/assets/images/lecture-05/slide-022.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ba khái niệm chính của DSPy. Signatures mô tả đầu vào và đầu ra, Modules xác định cách thực hiện, Optimizers dùng dữ liệu và điểm để cải thiện quá trình.">
<figcaption><span class="tag">Slide gốc · trang PDF 22</span> Ba khái niệm chính của DSPy. Signatures mô tả đầu vào và đầu ra, Modules xác định cách thực hiện, Optimizers dùng dữ liệu và điểm để cải thiện quá trình.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=22">Mở trang PDF 22</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-022" aria-label="Phóng to slide trang 22">Phóng to hình</button>
</figure>

### Signature (hợp đồng đầu vào và đầu ra)

Hãy hình dung bạn giao một mẫu phiếu cho nhân viên đọc email. Trong phiếu cần điền tên sự kiện, ngày, giờ bắt đầu và thời lượng. **Signature** là mô tả tương tự cho AI. Ví dụ đơn giản là nhận một tin nhắn và trả về phản hồi.

Khi cần phân loại tâm trạng của một tin nhắn, bạn có thể yêu cầu AI trả về một nhãn cảm xúc. Tuy nhiên cùng một nhãn mà khi viết hoa, khi viết thường sẽ khiến chương trình khó tổng hợp.

<figure class="slide-excerpt" id="slide-026">
<img src="../site/assets/images/lecture-05/slide-026.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ví dụ phân loại sentiment. Đọc ba dòng kết quả phía dưới, positive, Negative và negative. Khác biệt về chữ hoa/thường minh họa vấn đề định dạng.">
<figcaption><span class="tag">Slide gốc · trang PDF 26</span> Ví dụ phân loại sentiment. Đọc ba dòng kết quả phía dưới, positive, Negative và negative. Khác biệt về chữ hoa/thường minh họa vấn đề định dạng.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=26">Mở trang PDF 26</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-026" aria-label="Phóng to slide trang 26">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-027">
<img src="../site/assets/images/lecture-05/slide-027.png" width="1600" height="900" loading="lazy" decoding="async" alt="Signature bổ sung kiểu dữ liệu. Sentiment chỉ có các giá trị được định trước (positive, negative, neutral), confidence là số. Kết quả được đưa vào các trường có tên.">
<figcaption><span class="tag">Slide gốc · trang PDF 27</span> Signature bổ sung kiểu dữ liệu. Sentiment chỉ có các giá trị được định trước (positive, negative, neutral), confidence là số. Kết quả được đưa vào các trường có tên.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=27">Mở trang PDF 27</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-027" aria-label="Phóng to slide trang 27">Phóng to hình</button>
</figure>

**Structured output** (đầu ra có cấu trúc) là kết quả được tổ chức theo các trường mà phần mềm có thể xử lý. **Schema** là quy định các trường và kiểu dữ liệu hợp lệ. Một từ như "positive" có ý nghĩa tích cực, giá trị confidence thể hiện mức tự tin do model tạo ra. Ví dụ 0,98 không tự động có nghĩa 98% dự đoán tương tự sẽ đúng. Cần kiểm chứng trên nhiều ví dụ để biết mức tự tin có phù hợp thực tế hay không.

### Ví dụ xuyên suốt — đọc email thành phiếu lịch hẹn

**Diễn giải.** Giả sử email có nội dung “Họp với Lan vào ngày 23/12/2026 lúc 9 giờ sáng, khoảng 45 phút”. Thời gian trong ví dụ được hiểu theo múi giờ Việt Nam đã thống nhất với người dùng.

<figure class="slide-excerpt" id="illustration-email">
<img src="../site/assets/images/lecture-05/illustration-email-calendar.png" width="1440" height="820" loading="lazy" decoding="async" alt="Email họp với Lan ngày 23/12/2026 lúc 9 giờ, 45 phút được chuyển thành phiếu có tên, ngày, giờ và thời lượng; kiểm tra phiếu rồi tạo lịch.">
<figcaption><span class="tag">Minh họa tự biên soạn</span> Đọc email bên trái và kiểm từng dòng của phiếu bên phải. Signature quy định các trường event_name, date, start và duration_minutes. Ngày có thể lưu theo định dạng ISO (năm-tháng-ngày, ví dụ 2026-12-23) và hiển thị thành 23/12/2026 trong phiếu tiếng Việt.</figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="illustration-email" aria-label="Phóng to hình minh họa">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-028">
<img src="../site/assets/images/lecture-05/slide-028.png" width="1600" height="900" loading="lazy" decoding="async" alt="Signature dạng class ExtractEvent trong bài giảng. Đọc các dòng InputField và OutputField. Ví dụ email họp ngày 9/10 lúc 10 giờ trả về ngày, giờ, tên sự kiện và thời lượng None vì email không nêu thời lượng.">
<figcaption><span class="tag">Slide gốc · trang PDF 28</span> Signature dạng class ExtractEvent trong bài giảng. Đọc các dòng InputField và OutputField. Ví dụ email họp ngày 9/10 lúc 10 giờ trả về ngày, giờ, tên sự kiện và thời lượng None vì email không nêu thời lượng.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=28">Mở trang PDF 28</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-028" aria-label="Phóng to slide trang 28">Phóng to hình</button>
</figure>

Tên trường, kiểu dữ liệu và mô tả giúp AI biết phải điền gì. Trường có thể nhận giá trị **None** (chưa có dữ liệu). Nếu một email có hai cuộc họp mà signature chỉ cho trả một sự kiện, hệ thống cần quy định chọn sự kiện nào hoặc thiết kế một danh sách sự kiện.

### Adapter biến signature thành lời gọi model thế nào?

**Adapter** là thành phần chuyển signature và dữ liệu thực tế thành thông điệp gửi model, sau đó phân tích kết quả thành các trường. **Validation** (kiểm tra tính hợp lệ) kiểm tra các kiểu dữ liệu, trường bắt buộc và định dạng. Chuyển đổi cấu trúc sang prompt theo quy tắc của adapter có thể thực hiện bằng code xác định. Model tạo câu trả lời có thể thay đổi giữa các lần chạy.

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>Signature + email</strong><small>Quy định phiếu cần điền</small></div><div class="node core"><strong>Adapter</strong><small>Tạo thông điệp cho LLM</small></div></div>
<div class="connector">↓ Gọi model ↓</div>
<div class="diagram-row"><div class="node"><strong>LLM</strong><small>Sinh câu trả lời</small></div><div class="node memory"><strong>Adapter + validation</strong><small>Đọc kết quả, kiểm kiểu</small></div></div>
<div class="connector">↓ Dữ liệu hợp lệ hoặc lỗi để chương trình xử lý ↓</div>
<div class="diagram-row"><div class="node"><strong>Prediction</strong><small>Các trường có thể dùng trong code</small></div></div>
<figcaption>Diễn giải · Đường đi của dữ liệu khi gọi một module DSPy.</figcaption>
</figure>

Trong phần Q&A, giảng viên nói đến phương án fallback (cách thay thế khi phương án đầu thất bại), như thử định dạng khác rồi báo lỗi nếu vẫn không đọc được. Chi tiết fallback phụ thuộc adapter, cấu hình và phiên bản.

Một lịch có ngày đúng định dạng nhưng trích sai ngày vẫn là lỗi. Sau validation, cần kiểm tra ý nghĩa nghiệp vụ như ngày tổ chức cuộc họp, múi giờ, thời lượng và sự kiện bị trùng. Nếu thiếu ngày hoặc giờ thì giữ phiếu chưa hoàn tất và hỏi lại khi cần.

</section>

<section id="dspy-modules" markdown="1">

## 4. DSPy Modules — biến các bước AI thành quy trình

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-05/lecture05.pdf#page=29">Slide 29–34</a> · 20:15–26:28</p>

**Module** là thành phần có thể gọi để thực hiện một nhiệm vụ. Signature mô tả kết quả cần nhận. Module quy định cách thực hiện nhiệm vụ đó.

- `Predict` gọi model theo signature để tạo kết quả.
- `ChainOfThought` yêu cầu model tạo một trường giải thích/suy luận trước khi trả các trường kết quả. Phần giải thích có thể sai và cần kiểm tra kết quả thực tế.
- `BestOfN` tạo nhiều ứng viên và chọn dựa vào hàm chấm thưởng. Cần cân nhắc chi phí của nhiều lời gọi và chất lượng hàm chấm.

<figure class="slide-excerpt" id="slide-030">
<img src="../site/assets/images/lecture-05/slide-030.png" width="1600" height="900" loading="lazy" decoding="async" alt="Cùng nhiệm vụ ExtractEvent được dùng với ChainOfThought. Đọc phần Prediction bên dưới code, trước các trường ngày giờ có thêm reasoning.">
<figcaption><span class="tag">Slide gốc · trang PDF 30</span> Cùng nhiệm vụ ExtractEvent được dùng với ChainOfThought. Đọc phần Prediction bên dưới code, trước các trường ngày giờ có thêm reasoning.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=30">Mở trang PDF 30</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-030" aria-label="Phóng to slide trang 30">Phóng to hình</button>
</figure>

### Ghép module với quy tắc thông thường

Buổi học tạo chương trình nhận email, dùng một module trích sự kiện, một module chọn emoji (biểu tượng), sau đó gọi công cụ lịch TinyCal. Đoạn kiểm tra đủ tên, ngày, giờ quyết định có tiếp tục hay dừng. Nếu đủ, demo mặc định thời lượng 60 phút khi thiếu.

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>Email</strong><small>Dữ liệu nhận được</small></div><div class="node core"><strong>Extract event</strong><small>AI trích phiếu lịch</small></div></div>
<div class="connector">↓ Có đủ tên, ngày và giờ? ↓</div>
<div class="diagram-row"><div class="node memory"><strong>Có</strong><small>AI chọn emoji → gọi tool ghi lịch</small></div><div class="node"><strong>Thiếu</strong><small>Dừng và trả trạng thái chưa có đủ thông tin</small></div></div>
<div class="connector">↓ Kết quả ↓</div>
<div class="diagram-row"><div class="node"><strong>Lịch đã thêm hoặc thông báo</strong><small>Chỉ báo thành công sau khi tool xác nhận</small></div></div>
<figcaption>Diễn giải · Quy trình thêm lịch từ email, minh họa hai nhánh của chương trình.</figcaption>
</figure>

<figure class="slide-excerpt" id="slide-032">
<img src="../site/assets/images/lecture-05/slide-032.png" width="1600" height="900" loading="lazy" decoding="async" alt="Đọc code từ trên xuống, extract lấy thông tin, if kiểm tra các trường, pick_emoji chọn biểu tượng và tinycal.add_event ghi lịch. Quy tắc if do lập trình viên quyết định.">
<figcaption><span class="tag">Slide gốc · trang PDF 32</span> Đọc code từ trên xuống, extract lấy thông tin, if kiểm tra các trường, pick_emoji chọn biểu tượng và tinycal.add_event ghi lịch. Quy tắc if do lập trình viên quyết định.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=32">Mở trang PDF 32</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-032" aria-label="Phóng to slide trang 32">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-034">
<img src="../site/assets/images/lecture-05/slide-034.png" width="1600" height="900" loading="lazy" decoding="async" alt="Lịch TinyCal sau khi workflow thêm cuộc họp ngày thứ Sáu, 9/10. Ô Meeting xuất hiện trên lịch, minh họa thay đổi trong môi trường của Agent.">
<figcaption><span class="tag">Slide gốc · trang PDF 34</span> Lịch TinyCal sau khi workflow thêm cuộc họp ngày thứ Sáu, 9/10. Ô Meeting xuất hiện trên lịch, minh họa thay đổi trong môi trường của Agent.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=34">Mở trang PDF 34</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-034" aria-label="Phóng to slide trang 34">Phóng to hình</button>
</figure>

**Diễn giải.** Với email hỏi “Mọi người đã chuẩn bị slide chưa?”, trợ lý không có ngày giờ cụ thể nên dừng. Với email họp 23/12, phiếu đủ dữ liệu, trợ lý có thể chuẩn bị bản nháp. Trong ứng dụng thật, nên yêu cầu xác nhận nếu thông tin mơ hồ hoặc có lịch trùng. Một quy tắc mặc định 60 phút cần được người dùng biết.

Kỹ thuật module giúp thay cách model xử lý một bước mà vẫn giữ các bước còn lại. Khi muốn thêm một hành động mới, người xây dựng quyết định quan hệ giữa hành động đó và các bước cũ.

</section>

<section id="dspy-optimizers" markdown="1">

## 5. DSPy Optimizers — cải thiện AI nhờ dữ liệu và điểm

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-05/lecture05.pdf#page=35">Slide 35–44</a> · 26:30–35:40</p>

Một **optimizer** là cơ chế tìm ứng viên tốt hơn dựa trên mục tiêu đo được. DSPy có các optimizer có thể tạo ví dụ cho prompt, sửa hướng dẫn hoặc tối ưu tham số model khi có điều kiện huấn luyện phù hợp. Demo sử dụng **GEPA** (một thuật toán tối ưu prompt bằng phản hồi và thử nghiệm), sẽ được học sâu ở [Bài 9 — Optimization](lecture-09.md).

Giảng viên đặt câu hỏi liệu một model open-weight (có thể tải bộ trọng số model) như Gemma 3 12B có thể trích thông tin lịch chính xác như model đối chiếu trong ví dụ hay không.

### Bước 1. Chuẩn bị dữ liệu

Có 50 email tổng hợp (synthetic data, tức dữ liệu được tạo mô phỏng). Mỗi email có **gold label**, đáp án chuẩn mà người thiết kế dùng để chấm. Chia 30 email thành train set (dùng tối ưu) và 20 email thành test set (dùng kiểm tra).

<figure class="slide-excerpt" id="slide-037">
<img src="../site/assets/images/lecture-05/slide-037.png" width="1600" height="900" loading="lazy" decoding="async" alt="Một email mẫu trong dữ liệu. Đọc phần email và đáp án phía dưới code gồm tên sự kiện, ngày 28/10/2026, giờ 14:45 và thời lượng 60 phút.">
<figcaption><span class="tag">Slide gốc · trang PDF 37</span> Một email mẫu trong dữ liệu. Đọc phần email và đáp án phía dưới code gồm tên sự kiện, ngày 28/10/2026, giờ 14:45 và thời lượng 60 phút.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=37">Mở trang PDF 37</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-037" aria-label="Phóng to slide trang 37">Phóng to hình</button>
</figure>

### Bước 2. Đặt tiêu chí chấm điểm

Metric trong demo là **exact match** (khớp chính xác). Một email được 1 điểm khi ngày, giờ bắt đầu (giờ và phút) và thời lượng đều khớp, nếu sai một trong ba trường thì 0 điểm. Tên sự kiện là văn bản tự do nên demo không chấm trường này. Metric còn trả phản hồi văn bản về trường bị sai để optimizer dùng.

<figure class="slide-excerpt" id="slide-039">
<img src="../site/assets/images/lecture-05/slide-039.png" width="1600" height="900" loading="lazy" decoding="async" alt="Đọc ba điều kiện trong checks: date, start và duration_minutes. Hàm all yêu cầu cả ba đều đúng. Phần cuối trả score và feedback cho optimizer.">
<figcaption><span class="tag">Slide gốc · trang PDF 39</span> Đọc ba điều kiện trong checks: date, start và duration_minutes. Hàm all yêu cầu cả ba đều đúng. Phần cuối trả score và feedback cho optimizer.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=39">Mở trang PDF 39</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-039" aria-label="Phóng to slide trang 39">Phóng to hình</button>
</figure>

**Diễn giải.** Gold label là 23/12, 09:00, 45 phút. Nếu AI trả 23/12, 09:00, 30 phút thì điểm là 0. Feedback có thể nói thời lượng lẽ ra là 45 phút. Optimizer thử sửa hướng dẫn để model chú ý cụm “khoảng 45 phút”.

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>30 email train</strong><small>Dữ liệu + đáp án</small></div><div class="node core"><strong>Prompt ban đầu</strong><small>Model tạo phiếu lịch</small></div></div>
<div class="connector">↓ Chấm và ghi lý do sai ↓</div>
<div class="diagram-row"><div class="node"><strong>Feedback</strong><small>Sai ngày? Sai thời lượng?</small></div><div class="node memory"><strong>Reflection model</strong><small>Đề xuất hướng dẫn mới</small></div></div>
<div class="connector">↓ Thử và lựa chọn prompt dựa trên điểm, trong ngân sách ↓</div>
<div class="diagram-row"><div class="node"><strong>20 email test</strong><small>Đánh giá phiên bản đã chọn</small></div></div>
<figcaption>Diễn giải · Vòng lặp tối ưu prompt GEPA ở mức khái niệm.</figcaption>
</figure>

### Bước 3. Đo trước và sau

<figure class="slide-excerpt" id="slide-040">
<img src="../site/assets/images/lecture-05/slide-040.png" width="1600" height="900" loading="lazy" decoding="async" alt="Model GPT-5.4 Nano trong demo đạt 20/20 trên tập 20 email theo metric đã chọn. Đây là kết quả notebook được trình chiếu.">
<figcaption><span class="tag">Slide gốc · trang PDF 40</span> Model GPT-5.4 Nano trong demo đạt 20/20 trên tập 20 email theo metric đã chọn. Đây là kết quả notebook được trình chiếu.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=40">Mở trang PDF 40</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-040" aria-label="Phóng to slide trang 40">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-041">
<img src="../site/assets/images/lecture-05/slide-041.png" width="1600" height="900" loading="lazy" decoding="async" alt="Gemma 3 12B trước khi tối ưu có điểm 11/20, tức 55%. Đọc Average Metric ở phần dưới.">
<figcaption><span class="tag">Slide gốc · trang PDF 41</span> Gemma 3 12B trước khi tối ưu có điểm 11/20, tức 55%. Đọc Average Metric ở phần dưới.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=41">Mở trang PDF 41</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-041" aria-label="Phóng to slide trang 41">Phóng to hình</button>
</figure>

GEPA thử chương trình nhiều lần và dùng model phản tư (teacher/reflection model) đề xuất chỉ dẫn. Theo giảng viên, GPT-5.4 Nano được dùng làm teacher cho optimizer. Kết quả được giảng viên chạy trước và lưu cache (bộ nhớ lưu kết quả lời gọi), nên thời gian hiển thị trong notebook không đại diện cho thời gian chạy mới.

<figure class="slide-excerpt" id="slide-043">
<img src="../site/assets/images/lecture-05/slide-043.png" width="1600" height="900" loading="lazy" decoding="async" alt="Kết quả Gemma sau tối ưu là 20/20, tức 100%. Dòng cuối hiển thị before 55.0% và after 100.0%.">
<figcaption><span class="tag">Slide gốc · trang PDF 43</span> Kết quả Gemma sau tối ưu là 20/20, tức 100%. Dòng cuối hiển thị before 55.0% và after 100.0%.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=43">Mở trang PDF 43</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-043" aria-label="Phóng to slide trang 43">Phóng to hình</button>
</figure>

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>Gemma trước: 11/20</strong><small>55% — 9 email sai ít nhất một trường</small></div><div class="node memory"><strong>Gemma sau: 20/20</strong><small>100% — thêm 9 email đạt</small></div></div>
<div class="connector">+45 điểm phần trăm trên tập test của demo</div>
<figcaption>Diễn giải · So sánh từ slide 41 và 43. Mỗi email đúng 1 điểm trên cùng tập 20 email.</figcaption>
</figure>

<figure class="slide-excerpt" id="slide-044">
<img src="../site/assets/images/lecture-05/slide-044.png" width="1600" height="900" loading="lazy" decoding="async" alt="Phần prompt mới do GEPA đề xuất. Đọc các đoạn Input format và Output format. Nó bổ sung cách biểu diễn ngày giờ và thời lượng; ảnh chụp gốc chỉ hiện một phần nội dung.">
<figcaption><span class="tag">Slide gốc · trang PDF 44</span> Phần prompt mới do GEPA đề xuất. Đọc các đoạn Input format và Output format. Nó bổ sung cách biểu diễn ngày giờ và thời lượng; ảnh chụp gốc chỉ hiện một phần nội dung.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=44">Mở trang PDF 44</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-044" aria-label="Phóng to slide trang 44">Phóng to hình</button>
</figure>

**Giới hạn của kết quả.** Chỉ số đo khả năng trích ba trường trong một tập nhỏ, được tạo tổng hợp, mỗi email chỉ có một kết quả chuẩn. Chưa đo độ đúng của tên sự kiện, lịch trùng, quyền thêm lịch hay hiểu nhiều sự kiện trong một email. Prompt trên slide còn quy ước UTC (giờ phối hợp quốc tế) khi thiếu múi giờ, điều này cần xem lại nếu ứng dụng dành cho người dùng Việt Nam. Metric chỉ so giờ và phút nên chưa kiểm được múi giờ (timezone).

Chi phí optimizer có thể cao do nhiều lần gọi model. Đánh giá thêm chi phí khi chạy mỗi email và chi phí tối ưu ban đầu. Giữ một **dev set** (tập để chọn phương án) và test độc lập nếu thử nhiều phiên bản để hạn chế **overfitting** (quá thích nghi với một tập ví dụ). Giảng viên mô tả chỉ tối ưu trên train set của demo. Việc đạt 100% thuộc phạm vi phép thử được trình chiếu và chưa được tái lập tại repo.

### Câu hỏi trong lớp

- **Có thể tự viết prompt không?** Có, có thể dùng phần hướng dẫn của signature (docstring) và mô tả trường. Optimizer có thể bắt đầu từ chỉ dẫn đó.
- **Lần sau có giống lần trước không?** Cache có thể trả lại kết quả đã lưu cho lời gọi tương ứng. Khi gọi mới, model và quá trình tối ưu có thể cho kết quả khác.
- **Optimizer có thể tạo prompt kỳ lạ không?** Có. Giảng viên kể một ví dụ prompt nhập vai từng cải thiện toán. Chất lượng dữ liệu và metric quyết định phương án nào được chọn, nên cần kiểm tra cả lỗi ngoài tập tối ưu.

</section>

<section id="dspy-agents" markdown="1">

## 6. DSPy Agents — AI tự quyết định bước tiếp theo

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-05/lecture05.pdf#page=45">Slide 45–51</a> · 35:48–42:14</p>

Giờ hãy thử yêu cầu rộng hơn. Trong lớp, giảng viên giao cho Agent đặt cà phê 30 phút với John vào chiều 7/10 sau các buổi học, đồng thời thêm biểu tượng sách vào mọi buổi học được yêu cầu. Để thực hiện, AI phải xem lịch hiện tại, tìm khung phù hợp, cập nhật các sự kiện và báo lại kết quả.

### ReAct: nghĩ, làm, đọc phản hồi

**ReAct** (Reasoning + Acting) là cách phối hợp suy luận và hành động theo vòng lặp. **Tool** là công cụ mà model có thể yêu cầu sử dụng, ví dụ xem lịch, sửa sự kiện. **Observation** là kết quả do công cụ trả về. Model dùng thông tin mới để chọn bước tiếp theo. DSPy cung cấp module ReAct nhận signature, danh sách tool và giới hạn số bước.

<figure class="slide-excerpt" id="slide-049">
<img src="../site/assets/images/lecture-05/slide-049.png" width="1600" height="900" loading="lazy" decoding="async" alt="Sơ đồ ReAct từ bài báo. Các dòng Thought, Act và Obs xen kẽ; tìm kiếm cung cấp quan sát mới, sau đó Agent quyết định tìm tiếp hay kết thúc.">
<figcaption><span class="tag">Slide gốc · trang PDF 49</span> Sơ đồ ReAct từ bài báo. Các dòng Thought, Act và Obs xen kẽ; tìm kiếm cung cấp quan sát mới, sau đó Agent quyết định tìm tiếp hay kết thúc.<span class="slide-credit">CS329Z Lecture 05. Hình từ <a href='https://arxiv.org/abs/2210.03629'>Yao et al., ReAct</a>. <a href="../docs/lecture-05/lecture05.pdf#page=49">Mở trang PDF 49</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-049" aria-label="Phóng to slide trang 49">Phóng to hình</button>
</figure>

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>Yêu cầu</strong><small>Đặt 30 phút sau giờ học, thêm biểu tượng sách</small></div></div>
<div class="connector">↓ Model chọn tool dựa trên mục tiêu ↓</div>
<div class="diagram-row"><div class="node"><strong>Tool: xem lịch</strong><small>Trả các buổi học và khoảng trống</small></div><div class="node core"><strong>Model</strong><small>Chọn giờ trống phù hợp</small></div></div>
<div class="connector">↓ Gọi tool cập nhật, đọc kết quả, có thể hỏi lại ↓</div>
<div class="diagram-row"><div class="node"><strong>Tool: sửa/tạo sự kiện</strong><small>Trả ID, thời gian hoặc lỗi</small></div><div class="node memory"><strong>Model</strong><small>Kiểm tra đã đủ việc chưa</small></div></div>
<div class="connector">↖ Nếu chưa xong, tiếp tục chọn tool trong giới hạn ↗</div>
<div class="diagram-row"><div class="node"><strong>Tóm tắt</strong><small>Các việc đã xác nhận hoàn tất</small></div></div>
<figcaption>Diễn giải · Mô phỏng dễ đọc của yêu cầu đặt lịch cà phê.</figcaption>
</figure>

<figure class="slide-excerpt" id="slide-047">
<img src="../site/assets/images/lecture-05/slide-047.png" width="1600" height="900" loading="lazy" decoding="async" alt="TinyCal sau khi Agent thực hiện yêu cầu. Tìm ô Coffee with John và hai buổi học có biểu tượng sách. So sánh lịch mới với slide 34 để thấy Agent đã sửa môi trường.">
<figcaption><span class="tag">Slide gốc · trang PDF 47</span> TinyCal sau khi Agent thực hiện yêu cầu. Tìm ô Coffee with John và hai buổi học có biểu tượng sách. So sánh lịch mới với slide 34 để thấy Agent đã sửa môi trường.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=47">Mở trang PDF 47</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-047" aria-label="Phóng to slide trang 47">Phóng to hình</button>
</figure>

Người xây dựng cần cung cấp tool đúng phạm vi. Ngay cả khi AI có thể tự chọn bước, vẫn phải có giới hạn lượt, quyền sửa lịch và bước kiểm tra kết quả. Công cụ báo lỗi thì Agent có thể thử lại hoặc hỏi người dùng, tùy loại lỗi.

### RLM — xử lý đầu vào rất dài

**RLM (Recursive Language Model)** là cách cho model xử lý dữ liệu lớn thông qua một môi trường thực thi code và có thể gọi tiếp model con trên các phần nhỏ. Trong demo, giảng viên đưa hộp thư 50 email vào một biến và hỏi sự kiện nào diễn ra ở Gates Building. Thay vì phải đưa nguyên hộp thư vào từng lần gọi model, RLM có thể tìm các đoạn liên quan trong biến, đọc từng phần rồi tổng hợp.

<figure class="slide-excerpt" id="slide-050">
<img src="../site/assets/images/lecture-05/slide-050.png" width="1600" height="900" loading="lazy" decoding="async" alt="Trong sơ đồ RLM, vùng xanh là môi trường code chứa prompt như một biến. Model đọc/split dữ liệu và có thể gửi một phần sang các RLM con ở bên phải rồi tổng hợp câu trả lời.">
<figcaption><span class="tag">Slide gốc · trang PDF 50</span> Trong sơ đồ RLM, vùng xanh là môi trường code chứa prompt như một biến. Model đọc/split dữ liệu và có thể gửi một phần sang các RLM con ở bên phải rồi tổng hợp câu trả lời.<span class="slide-credit">CS329Z Lecture 05. Slide ghi credit ReAct (2210.03629), nhưng nội dung RLM tương ứng <a href='https://arxiv.org/abs/2512.24601'>Zhang et al., Recursive Language Models</a>. <a href="../docs/lecture-05/lecture05.pdf#page=50">Mở trang PDF 50</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-050" aria-label="Phóng to slide trang 50">Phóng to hình</button>
</figure>

**Diễn giải.** RLM giống cách tra cứu một kho hồ sơ, mở vài tập có từ khóa liên quan và kiểm tra tiếp. Có thể bỏ sót nếu cách tìm kiếm sai. Cần giới hạn quyền code, số lượt chạy và kiểm tra kết quả trả về. Demo 50 email minh họa phương pháp, chưa thử một triệu email.

</section>

<section id="langgraph" markdown="1">

## 7. LangGraph — vẽ bản đồ cho luồng công việc

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-05/lecture05.pdf#page=52">Slide 52–77</a> · 42:22–55:28</p>

**LangGraph** là framework biểu diễn một workflow hoặc Agent thành **graph** (đồ thị, gồm các nút và đường nối). Hãy tưởng tượng bạn đến một quầy dịch vụ. Hồ sơ của bạn đi qua từng bàn để được kiểm tra. Nếu hồ sơ thiếu giấy tờ, quầy yêu cầu bổ sung. Nếu đủ, chuyển sang bước tiếp.

### State, node, edge

- **State** (trạng thái) là dữ liệu chung của một lượt chạy, ví dụ email, phiếu lịch, emoji và tình trạng thêm lịch. Code của các bước đọc và cập nhật dữ liệu này.
- **Node** (nút) là một bước thực hiện công việc. Có thể gọi AI, đọc dữ liệu hoặc chạy quy tắc.
- **Edge** (cạnh) là đường chuyển sang bước tiếp theo. **Conditional edge** là đường có điều kiện, được chọn dựa trên state/kết quả.

<figure class="slide-excerpt" id="slide-056">
<img src="../site/assets/images/lecture-05/slide-056.png" width="1600" height="900" loading="lazy" decoding="async" alt="Đọc từ nút Start bên trái. Khối xanh State là chỗ chứa thông tin chung. Các nút đỏ thực hiện công việc, đường liền là đường đi thường, đường chấm minh họa lựa chọn có điều kiện đến nút khác hoặc End.">
<figcaption><span class="tag">Slide gốc · trang PDF 56</span> Đọc từ nút Start bên trái. Khối xanh State là chỗ chứa thông tin chung. Các nút đỏ thực hiện công việc, đường liền là đường đi thường, đường chấm minh họa lựa chọn có điều kiện đến nút khác hoặc End.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=56">Mở trang PDF 56</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-056" aria-label="Phóng to slide trang 56">Phóng to hình</button>
</figure>

**Diễn giải.** Với một hồ sơ lịch, thông tin được bổ sung dần. Nhà phát triển định nghĩa trước các trường và cách hợp nhất cập nhật. Khi mỗi node trả kết quả, framework cập nhật trường tương ứng. Nếu nhiều node cùng ghi một trường thì phải thiết kế cách hợp nhất phù hợp. [LangGraph Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api).

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>Start</strong><small>email = cuộc họp 23/12; details chưa có</small></div></div>
<div class="connector">↓ node extract đọc email, ghi details ↓</div>
<div class="diagram-row"><div class="node core"><strong>State</strong><small>email giữ lại; details = 23/12, 09:00, 45 phút</small></div></div>
<div class="connector">↓ node pick_emoji thêm emoji, node ghi lịch cập nhật status ↓</div>
<div class="diagram-row"><div class="node memory"><strong>State cuối</strong><small>details + emoji + status đã thêm</small></div></div>
<figcaption>Diễn giải · State thay đổi khi lần lượt qua các node.</figcaption>
</figure>

<figure class="slide-excerpt" id="slide-064">
<img src="../site/assets/images/lecture-05/slide-064.png" width="1600" height="900" loading="lazy" decoding="async" alt="Bên phải là graph đơn giản START → extract → END. Code bên trái khai báo node và các cạnh. Graph compile thành chương trình có thể chạy.">
<figcaption><span class="tag">Slide gốc · trang PDF 64</span> Bên phải là graph đơn giản START → extract → END. Code bên trái khai báo node và các cạnh. Graph compile thành chương trình có thể chạy.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=64">Mở trang PDF 64</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-064" aria-label="Phóng to slide trang 64">Phóng to hình</button>
</figure>

### Thêm điều kiện vào workflow

Giảng viên xây lại chương trình DSPy lúc trước bằng LangGraph. Node extract lấy chi tiết. Hàm route nhìn state để xem đủ tên, ngày và giờ hay chưa. Nếu đủ sẽ chạy pick_emoji rồi add_to_calendar. Nếu thiếu thì đi thẳng đến END.

<figure class="slide-excerpt" id="slide-070">
<img src="../site/assets/images/lecture-05/slide-070.png" width="1600" height="900" loading="lazy" decoding="async" alt="Sơ đồ thực tế ở bên phải. Từ extract, đường chấm rẽ sang pick_emoji rồi add_to_calendar, hoặc đi thẳng đến END. Code bên trái mô tả đúng thứ tự này.">
<figcaption><span class="tag">Slide gốc · trang PDF 70</span> Sơ đồ thực tế ở bên phải. Từ extract, đường chấm rẽ sang pick_emoji rồi add_to_calendar, hoặc đi thẳng đến END. Code bên trái mô tả đúng thứ tự này.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=70">Mở trang PDF 70</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-070" aria-label="Phóng to slide trang 70">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-071">
<img src="../site/assets/images/lecture-05/slide-071.png" width="1600" height="900" loading="lazy" decoding="async" alt="Email hẹn nha sĩ trả chi tiết và trạng thái đã thêm lịch; email thông báo credits trả các trường None và không có trạng thái đã thêm.">
<figcaption><span class="tag">Slide gốc · trang PDF 71</span> Đọc hai output theo thứ tự. Email hẹn nha sĩ trả chi tiết và trạng thái đã thêm lịch. Email thông báo credits trả các trường None và dừng trước bước ghi lịch.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=71">Mở trang PDF 71</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-071" aria-label="Phóng to slide trang 71">Phóng to hình</button>
</figure>

**Bài tập tự học.** Hãy theo sơ đồ slide 70 với email “Nhắc tôi tuần sau gọi khách hàng”. Với dữ liệu chưa đủ ngày và giờ, hàm route của demo sẽ chọn END. Trong ứng dụng riêng, có thể thêm node yêu cầu bổ sung thông tin trước khi dừng.

### Dùng LangGraph cho Agent

<figure class="slide-excerpt" id="slide-058">
<img src="../site/assets/images/lecture-05/slide-058.png" width="1600" height="900" loading="lazy" decoding="async" alt="Graph Agent gồm Start → LLM, sau đó có thể rẽ vào Tools, quay lại LLM hoặc đi End. State có thể là lịch sử thông điệp, chứa yêu cầu và phản hồi tool.">
<figcaption><span class="tag">Slide gốc · trang PDF 58</span> Graph Agent gồm Start → LLM, sau đó có thể rẽ vào Tools, quay lại LLM hoặc đi End. State có thể là lịch sử thông điệp, chứa yêu cầu và phản hồi tool.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=58">Mở trang PDF 58</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-058" aria-label="Phóng to slide trang 58">Phóng to hình</button>
</figure>

LangChain và LangGraph thuộc cùng hệ sinh thái. Demo dùng `create_agent` từ LangChain để tạo Agent có vòng lặp model và tools chạy trên graph. Yêu cầu là dời cà phê với John 30 phút. Model có thể tìm sự kiện, gọi tool cập nhật rồi đọc lại kết quả.

<figure class="slide-excerpt" id="illustration-calendar">
<img src="../site/assets/images/lecture-05/illustration-calendar-move.png" width="1440" height="820" loading="lazy" decoding="async" alt="Lịch ngày 7/10 trước khi dời có cà phê 15:00–15:30, sau khi dời có cà phê 15:30–16:00.">
<figcaption><span class="tag">Minh họa tự biên soạn</span> So sánh lịch trước và sau dựa trên slide 47 và 75. Cuộc hẹn cà phê chuyển từ 15:00–15:30 sang 15:30–16:00, thời lượng vẫn 30 phút. Vạch giờ học chỉ hiển thị phần cuối của buổi học đến 14:50.</figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="illustration-calendar" aria-label="Phóng to hình minh họa">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-075">
<img src="../site/assets/images/lecture-05/slide-075.png" width="1600" height="900" loading="lazy" decoding="async" alt="Lịch sau khi Agent dời cà phê. Ở ngày 7/10, Coffee with John chuyển thành 15:30–16:00 theo demo.">
<figcaption><span class="tag">Slide gốc · trang PDF 75</span> Lịch sau khi Agent dời cà phê. Ở ngày 7/10, Coffee with John chuyển thành 15:30–16:00 theo demo.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=75">Mở trang PDF 75</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-075" aria-label="Phóng to slide trang 75">Phóng to hình</button>
</figure>

Nếu người dùng chỉ nói “dời cuộc hẹn với John”, có thể tồn tại nhiều cuộc hẹn cùng tên. Hệ thống cần nhận diện đúng event ID (mã duy nhất của sự kiện) hoặc hỏi lại. Graph cho phép người thiết kế xây bước kiểm tra và chờ người dùng. Các tính năng checkpoint (điểm lưu trạng thái) và resume (tiếp tục từ trạng thái đã lưu) cần cấu hình lưu trạng thái phù hợp.

### LangGraph và DSPy có thể kết hợp như thế nào?

DSPy thuận tiện khi muốn mô tả và cải thiện từng nhiệm vụ AI bằng signature, module, optimizer. LangGraph thuận tiện khi cần điều phối nhiều bước, nhánh, vòng lặp và dữ liệu trạng thái. Cả hai có thể hỗ trợ structured output.

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>LangGraph: Start</strong><small>Nhận email</small></div><div class="node core"><strong>Node extract</strong><small>Gọi module DSPy đã tối ưu</small></div></div>
<div class="connector">↓ State nhận phiếu lịch ↓</div>
<div class="diagram-row"><div class="node"><strong>Node kiểm tra</strong><small>Đủ dữ liệu, quyền và lịch trống?</small></div><div class="node memory"><strong>Tool lịch</strong><small>Tạo nháp hoặc cập nhật sau xác nhận</small></div></div>
<figcaption>Diễn giải · Một cách kết hợp được gợi ý trong Q&A, đặt module DSPy trong node LangGraph.</figcaption>
</figure>

Các node có thể dùng model khác nhau. Ví dụ model nhỏ trích dữ liệu chuẩn và model khác hỗ trợ giải quyết trường hợp mơ hồ. Quyết định dùng một hoặc nhiều model dựa trên eval và chi phí. LangGraph cũng có thể gọi code thường khi việc kiểm tra chỉ cần so sánh hai giá trị.

</section>

<section id="agent-harness" markdown="1">

## 8. Agent harness — cách đóng gói Agent để làm việc

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-05/lecture05.pdf#page=78">Slide 78–89</a> · 55:43–01:02:11</p>

Nếu model là thành phần tạo và lựa chọn câu trả lời thì **agent harness** là hệ thống phần mềm quanh model, cung cấp công cụ, context (thông tin model nhìn thấy trong lần gọi), memory (thông tin giữ lại), vòng lặp thực thi, giới hạn và cách giao tiếp với môi trường. Một harness có thể tổ chức nhiều model và xử lý phản hồi theo các cách khác nhau.

<figure class="slide-excerpt" id="slide-080">
<img src="../site/assets/images/lecture-05/slide-080.png" width="1600" height="900" loading="lazy" decoding="async" alt="Hình kiến trúc Agent từ Bài 1. Khung đỏ bao quanh planning/reasoning, memory, LLM, tools và agent actions. Mũi tên observe/act nối với môi trường bên ngoài như trình duyệt, cơ sở dữ liệu hoặc hệ điều hành.">
<figcaption><span class="tag">Slide gốc · trang PDF 80</span> Hình kiến trúc Agent từ Bài 1. Khung đỏ bao quanh planning/reasoning, memory, LLM, tools và agent actions. Mũi tên observe/act nối với môi trường bên ngoài như trình duyệt, cơ sở dữ liệu hoặc hệ điều hành.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=80">Mở trang PDF 80</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-080" aria-label="Phóng to slide trang 80">Phóng to hình</button>
</figure>

**Diễn giải.** Khi hai người cùng dùng một model, một Agent có tool đọc lịch thật và bộ kiểm tra quyền, Agent kia chỉ có chat văn bản, khả năng hoàn thành công việc sẽ khác nhau. Harness quyết định thông tin nào được đưa trở lại model sau mỗi tool call, cách lưu lịch sử và thời điểm dừng.

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>Người dùng</strong><small>Yêu cầu dời lịch</small></div><div class="node core"><strong>Harness</strong><small>Soạn context, danh sách tool, giới hạn</small></div></div>
<div class="connector">↓ Model chọn hành động ↓</div>
<div class="diagram-row"><div class="node"><strong>Tool call</strong><small>Tìm event ID rồi cập nhật</small></div><div class="node memory"><strong>Môi trường</strong><small>Lịch thật hoặc lịch thử nghiệm</small></div></div>
<div class="connector">↑ Quan sát kết quả và thêm vào context ↑</div>
<div class="diagram-row"><div class="node"><strong>Harness</strong><small>Lưu trace, kiểm tra dừng hoặc gọi model tiếp</small></div></div>
<figcaption>Diễn giải · Một vòng vận hành của harness, minh họa bằng lịch hẹn.</figcaption>
</figure>

### Bốn ví dụ open-source harness trong bài

Những đặc điểm dưới đây mô tả thiết kế được giảng viên trình chiếu vào buổi học. Các dự án vẫn phát triển theo thời gian.

<figure class="slide-excerpt" id="slide-082">
<img src="../site/assets/images/lecture-05/slide-082.png" width="1600" height="900" loading="lazy" decoding="async" alt="Mini SWE-Agent. Chú ý ba lựa chọn thiết kế: tool bash, lịch sử nối tuyến tính và mỗi lần gọi lệnh có tiến trình thực thi độc lập.">
<figcaption><span class="tag">Slide gốc · trang PDF 82</span> Mini SWE-Agent. Chú ý ba lựa chọn thiết kế: tool bash, lịch sử nối tuyến tính và mỗi lần gọi lệnh có tiến trình thực thi độc lập.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=82">Mở trang PDF 82</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-082" aria-label="Phóng to slide trang 82">Phóng to hình</button>
</figure>

- **Mini-SWE-agent** dùng shell Bash (môi trường chạy lệnh). Lịch sử được nối thêm từng bước. Mỗi lời gọi subprocess có phiên shell độc lập, vì vậy thư mục làm việc tạm hoặc biến môi trường đặt trong một lần gọi không tự chuyển sang lần sau. Các file ghi trên môi trường vẫn có thể tồn tại. Thiết kế gọn giúp dễ nghiên cứu vòng lặp.

<figure class="slide-excerpt" id="slide-083">
<img src="../site/assets/images/lecture-05/slide-083.png" width="1600" height="900" loading="lazy" decoding="async" alt="OpenHands. Slide minh họa event lưu trên đĩa, terminal giữ trạng thái và cơ chế dừng nếu lặp lại hành động/kết quả.">
<figcaption><span class="tag">Slide gốc · trang PDF 83</span> OpenHands. Slide minh họa event lưu trên đĩa, terminal giữ trạng thái và cơ chế dừng nếu lặp lại hành động/kết quả.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=83">Mở trang PDF 83</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-083" aria-label="Phóng to slide trang 83">Phóng to hình</button>
</figure>

- **OpenHands** lưu các sự kiện của quá trình làm việc để tái dựng context. Thiết kế trên slide giữ terminal xuyên suốt các lệnh và phát hiện vòng lặp thất bại. Có thêm khả năng quản lý tiến trình nhưng cần xử lý nhiều trạng thái hơn.

<figure class="slide-excerpt" id="slide-084">
<img src="../site/assets/images/lecture-05/slide-084.png" width="1600" height="900" loading="lazy" decoding="async" alt="Pi Agent. Các tool read, write, edit, bash và cách lưu lịch sử dạng cây. Slide nhấn mạnh thiết kế đơn giản.">
<figcaption><span class="tag">Slide gốc · trang PDF 84</span> Pi Agent. Các tool read, write, edit, bash và cách lưu lịch sử dạng cây. Slide nhấn mạnh thiết kế đơn giản.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=84">Mở trang PDF 84</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-084" aria-label="Phóng to slide trang 84">Phóng to hình</button>
</figure>

- **Pi** minh họa cách lưu lịch sử theo cây (tree). Có thể quay lại một điểm trong lịch sử để thử nhánh mới. Slide mô tả quyền dựa trên môi trường chạy, vì thế cần cấu hình môi trường và quyền công cụ cẩn thận.

<figure class="slide-excerpt" id="slide-085">
<img src="../site/assets/images/lecture-05/slide-085.png" width="1600" height="900" loading="lazy" decoding="async" alt="OpenClaw. Slide mô tả Gateway chạy lâu, heartbeat định kỳ và các file Markdown dùng cho danh tính, sở thích và memory.">
<figcaption><span class="tag">Slide gốc · trang PDF 85</span> OpenClaw. Slide mô tả Gateway chạy lâu, heartbeat định kỳ và các file Markdown dùng cho danh tính, sở thích và memory.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=85">Mở trang PDF 85</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-085" aria-label="Phóng to slide trang 85">Phóng to hình</button>
</figure>

- **OpenClaw** minh họa Agent có thể hoạt động chủ động. Gateway duy trì phiên vận hành, **heartbeat** là lượt đánh thức theo lịch, memory có thể được lưu vào file. Slide mô tả heartbeat 30 phút và việc tổng hợp memory ban đêm. Đây là ví dụ cấu hình/thiết kế theo nguồn bài giảng. Khi để Agent hoạt động liên tục, cần giới hạn quyền và xác định hành động nào cần hỏi chủ nhân trước.

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>Danh sách tuyến tính</strong><small>A đọc email → B tra lịch → C tạo lịch</small></div><div class="node core"><strong>Event history</strong><small>Lưu A, B, C và dữ liệu từng sự kiện</small></div></div>
<div class="connector">↓ Khi muốn thử một hướng khác từ bước B ↓</div>
<div class="diagram-row"><div class="node memory"><strong>Cây lịch sử</strong><small>A → B → C (giữ hướng cũ)<br>B → D (hỏi lại)</small></div></div>
<div class="connector">Việc đổi nhánh lịch sử cần cơ chế xử lý riêng nếu đã ghi dữ liệu ra môi trường.</div>
<figcaption>Diễn giải · Các cách tổ chức lịch sử, dùng những lần thử lịch hẹn để minh họa.</figcaption>
</figure>

### Vì sao cùng một model có kết quả khác nhau?

<figure class="slide-excerpt" id="slide-086">
<img src="../site/assets/images/lecture-05/slide-086.png" width="1600" height="900" loading="lazy" decoding="async" alt="HarnessTax trên Terminal-Bench 2. Mỗi nhóm là cùng một model với Pi, Codex CLI và Claude Code. Trục trái đo USD mỗi lượt chạy, trục phải đo tỷ lệ hoàn thành theo phần trăm. Viền xanh đánh dấu kết quả tốt trong nhóm, các vạch mảnh biểu thị độ bất định trên hình.">
<figcaption><span class="tag">Slide gốc · trang PDF 86</span> HarnessTax trên Terminal-Bench 2. Mỗi nhóm là cùng một model với Pi, Codex CLI và Claude Code. Trục trái đo USD mỗi lượt chạy, trục phải đo tỷ lệ hoàn thành theo phần trăm. Viền xanh đánh dấu kết quả tốt trong nhóm, các vạch mảnh biểu thị độ bất định trên hình.<span class="slide-credit">CS329Z Lecture 05. Nguồn <a href='https://arena.ai/blog/coding-agents-harness-tax'>Arena.ai, HarnessTax</a>. <a href="../docs/lecture-05/lecture05.pdf#page=86">Mở trang PDF 86</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-086" aria-label="Phóng to slide trang 86">Phóng to hình</button>
</figure>

**Nghiên cứu bổ sung.** Trong hình, chẳng hạn Claude Opus 4.8 dùng Pi và Codex đều đạt 72,2% với chi phí mỗi lượt lần lượt là 0,76 và 0,85 USD. Với Claude Haiku 4.5, tỷ lệ thành công trên hình khác nhau giữa ba harness. Arena thử 21 cặp model–harness trên 30 nhiệm vụ lấy mẫu ở mỗi benchmark (bộ bài kiểm tra chuẩn), mỗi cặp chạy ba lần mỗi nhiệm vụ. Các thiết lập và kết quả thuộc phép thử đó. So sánh còn phải tính độ bất định và tổng chi phí để hoàn thành một công việc. [HarnessTax](https://arena.ai/blog/coding-agents-harness-tax).

### Meta-Harness — cho AI đề xuất cách cải thiện harness

**Meta-Harness** là hướng nghiên cứu dùng một Agent đề xuất mã harness mới, thử trên nhiệm vụ, ghi điểm và trace, rồi dựa vào kinh nghiệm của các ứng viên trước để đề xuất tiếp.

<figure class="slide-excerpt" id="slide-087">
<img src="../site/assets/images/lecture-05/slide-087.png" width="1600" height="900" loading="lazy" decoding="async" alt="Sơ đồ vòng lặp nghiên cứu Meta-Harness. Từ trái sang phải, agent đọc file kinh nghiệm, đề xuất code harness, ghép với LLM và làm eval. Mũi tên phía dưới đưa code, điểm, trace về kho kinh nghiệm.">
<figcaption><span class="tag">Slide gốc · trang PDF 87</span> Sơ đồ vòng lặp nghiên cứu Meta-Harness. Từ trái sang phải, agent đọc file kinh nghiệm, đề xuất code harness, ghép với LLM và làm eval. Mũi tên phía dưới đưa code, điểm, trace về kho kinh nghiệm.<span class="slide-credit">CS329Z Lecture 05. Nguồn <a href='https://arxiv.org/abs/2603.28052'>Lee et al., Meta-Harness</a>. <a href="../docs/lecture-05/lecture05.pdf#page=87">Mở trang PDF 87</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-087" aria-label="Phóng to slide trang 87">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-088">
<img src="../site/assets/images/lecture-05/slide-088.png" width="1600" height="900" loading="lazy" decoding="async" alt="Trái là hiệu năng tốt nhất trên bài phân loại văn bản theo số lần đánh giá harness. Phải là pass rate theo harness trên TerminalBench-2 với Claude Haiku 4.5; Meta-Harness đứng ở 37,6% trong hình.">
<figcaption><span class="tag">Slide gốc · trang PDF 88</span> Trái là hiệu năng tốt nhất trên bài phân loại văn bản theo số lần đánh giá harness. Phải là pass rate theo harness trên TerminalBench-2 với Claude Haiku 4.5; Meta-Harness đứng ở 37,6% trong hình.<span class="slide-credit">CS329Z Lecture 05. Nguồn <a href='https://arxiv.org/abs/2603.28052'>Lee et al.</a>. <a href="../docs/lecture-05/lecture05.pdf#page=88">Mở trang PDF 88</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-088" aria-label="Phóng to slide trang 88">Phóng to hình</button>
</figure>

Giảng viên lưu ý việc tối ưu trực tiếp theo nhiệm vụ cụ thể và thiết kế một Agent tổng quát có mục đích khác nhau. Kết quả trên một benchmark cần xét tập tối ưu, tập đánh giá, model, ngân sách và điều kiện thực thi. **Diễn giải.** Một harness được tối ưu để xử lý lịch có thể thêm công cụ nhận biết múi giờ và kiểm trùng, nhưng cần thử riêng ở văn phòng khác để biết có áp dụng được rộng rãi hay không.

</section>

<section id="temporal" markdown="1">

## 9. Temporal — điều phối công việc chạy lâu và có thể phục hồi

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-05/lecture05.pdf#page=90">Slide 90–117</a> · 01:02:18–01:06:21</p>

Hãy tưởng tượng bạn nhờ trợ lý xử lý cả trăm email. Sau 80 email, máy chạy AI mất kết nối. Nếu mọi trạng thái chỉ có trong bộ nhớ của tiến trình, công việc có thể bị mất hoặc phải chạy lại từ đầu.

<figure class="slide-excerpt" id="slide-092">
<img src="../site/assets/images/lecture-05/slide-092.png" width="1600" height="900" loading="lazy" decoding="async" alt="Biểu đồ METR: trục ngang là ngày phát hành model, trục dọc là thời gian chuyên gia con người hoàn thành nhiệm vụ phần mềm mà Agent được ước tính thành công 50% (thang log). Vùng gạch chéo trên 16 giờ là nơi phép đo thiếu tin cậy theo chú thích hình.">
<figcaption><span class="tag">Slide gốc · trang PDF 92</span> Biểu đồ METR: trục ngang là ngày phát hành model, trục dọc là thời gian chuyên gia con người hoàn thành nhiệm vụ phần mềm mà Agent được ước tính thành công 50% (thang log). Vùng gạch chéo trên 16 giờ là nơi phép đo thiếu tin cậy theo chú thích hình.<span class="slide-credit">CS329Z Lecture 05. Nguồn <a href='https://metr.org/time-horizons/'>METR Time Horizons</a>. <a href="../docs/lecture-05/lecture05.pdf#page=92">Mở trang PDF 92</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-092" aria-label="Phóng to slide trang 92">Phóng to hình</button>
</figure>

**Nghiên cứu bổ sung.** Time horizon là thời lượng nhiệm vụ tính theo người làm, tại đó xác suất thành công của Agent được ước tính ở một mức cụ thể. Nó khác với thời gian Agent thực sự chạy. Biểu đồ cho thấy trong bộ nhiệm vụ phần mềm được đo, các model mới hơn có xu hướng xử lý nhiệm vụ dài hơn. Hình là ảnh tại thời điểm bài giảng, không phải bảng đo hiện tại. [METR](https://metr.org/time-horizons/).

### Durable execution — thực thi bền bỉ

**Temporal** là hệ thống điều phối có thể lưu lịch sử thực thi để công việc được tiếp tục sau sự cố. **Durable execution** là khả năng giữ được tiến trình logic và phục hồi nhờ trạng thái/lịch sử được lưu. Temporal chia vai trò thành:

- **Workflow** mô tả luồng bước và cách ra quyết định.
- **Activity** là một đơn vị việc có thể thất bại, như gọi model hoặc ghi lịch.
- **Worker** là tiến trình lấy nhiệm vụ và thực thi code workflow hoặc activity.
- **Task queue** là hàng đợi nhiệm vụ mà worker lấy việc.
- **Event history** là lịch sử các sự kiện của workflow được server lưu.

<figure class="slide-excerpt" id="slide-098">
<img src="../site/assets/images/lecture-05/slide-098.png" width="1600" height="900" loading="lazy" decoding="async" alt="Mô hình Temporal. Bên trái là workflow, activity và worker thực thi code. Bên phải server quản lý hàng đợi và lưu execution history & state, có kho lưu trữ phía dưới.">
<figcaption><span class="tag">Slide gốc · trang PDF 98</span> Mô hình Temporal. Bên trái là workflow, activity và worker thực thi code. Bên phải server quản lý hàng đợi và lưu execution history & state, có kho lưu trữ phía dưới.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=98">Mở trang PDF 98</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-098" aria-label="Phóng to slide trang 98">Phóng to hình</button>
</figure>

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>Client</strong><small>Gửi yêu cầu bắt đầu workflow</small></div><div class="node core"><strong>Temporal Server</strong><small>Lưu history và phát task</small></div></div>
<div class="connector">↓ Worker nhận nhiệm vụ từ queue, gửi kết quả lại server ↑</div>
<div class="diagram-row"><div class="node"><strong>Worker</strong><small>Trích xuất / chọn emoji</small></div><div class="node memory"><strong>Worker</strong><small>Ghi lịch qua tool</small></div></div>
<div class="connector">↓ Server lưu trạng thái và quyết định công việc tiếp theo ↓</div>
<div class="diagram-row"><div class="node"><strong>Event history</strong><small>Trích xuất xong → emoji xong → ghi lịch xong</small></div></div>
<figcaption>Diễn giải · Điều phối một email qua Temporal.</figcaption>
</figure>

**Nghiên cứu bổ sung.** Temporal có thể chạy lại logic workflow thông qua **replay** (phát lại lịch sử) để tái tạo trạng thái đã ghi nhận. Workflow code cần deterministic (cùng lịch sử phải đưa ra cùng quyết định) để replay khớp với sự kiện. Gọi LLM, mạng hoặc cơ sở dữ liệu có thể sinh kết quả thay đổi nên được đặt trong Activity. Khi kết quả activity đã được server ghi nhận, replay dùng lại kết quả đó. [Temporal Workflows](https://docs.temporal.io/workflows).

<figure class="slide-excerpt" id="slide-102">
<img src="../site/assets/images/lecture-05/slide-102.png" width="1600" height="900" loading="lazy" decoding="async" alt="Code workflow gọi extract_event, select_emoji và add_to_calendar qua execute_activity. RetryPolicy cho phép tối đa 5 lần thử với thời gian ban đầu giữa các lần thử là 1 giây; start_to_close_timeout là 1 phút cho mỗi lần thử activity.">
<figcaption><span class="tag">Slide gốc · trang PDF 102</span> Code workflow gọi extract_event, select_emoji và add_to_calendar qua execute_activity. RetryPolicy cho phép tối đa 5 lần thử với thời gian ban đầu giữa các lần thử là 1 giây; start_to_close_timeout là 1 phút cho mỗi lần thử activity.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=102">Mở trang PDF 102</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-102" aria-label="Phóng to slide trang 102">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-106">
<img src="../site/assets/images/lecture-05/slide-106.png" width="1600" height="900" loading="lazy" decoding="async" alt="Timeline của một durable workflow. Đọc từ trái sang phải, mỗi thanh là khoảng thời gian của một hoạt động. Có thể xem khi nào trích xuất, chọn emoji và ghi lịch hoàn tất.">
<figcaption><span class="tag">Slide gốc · trang PDF 106</span> Timeline của một durable workflow. Đọc từ trái sang phải, mỗi thanh là khoảng thời gian của một hoạt động. Có thể xem khi nào trích xuất, chọn emoji và ghi lịch hoàn tất.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=106">Mở trang PDF 106</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-106" aria-label="Phóng to slide trang 106">Phóng to hình</button>
</figure>

### Retry — thử lại có giới hạn

**Transient failure** là lỗi tạm thời, chẳng hạn mạng mất kết nối. **Retry policy** là quy tắc quy định số lần/điều kiện thử lại và thời gian chờ. **Timeout** là giới hạn thời gian cho một tác vụ. Trong slide dự phòng, Activity chọn emoji được cố ý cho thất bại hai lần trước khi thành công ở lần thứ ba.

<figure class="slide-excerpt" id="slide-109">
<img src="../site/assets/images/lecture-05/slide-109.png" width="1600" height="900" loading="lazy" decoding="async" alt="Kết quả demo retry: select_emoji attempt 1, 2, 3 rồi added to calendar. Có 3 lần thử tổng cộng (2 lần thất bại, lần thứ 3 thành công).">
<figcaption><span class="tag">Slide gốc · trang PDF 109</span> Kết quả demo retry: select_emoji attempt 1, 2, 3 rồi added to calendar. Có 3 lần thử tổng cộng (2 lần thất bại, lần thứ 3 thành công).<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=109">Mở trang PDF 109</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-109" aria-label="Phóng to slide trang 109">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-111">
<img src="../site/assets/images/lecture-05/slide-111.png" width="1600" height="900" loading="lazy" decoding="async" alt="Timeline cho thấy extract_event đã hoàn tất, select_emoji trải qua các lần thử (nhãn 3), và add_to_calendar được thực hiện gần cuối workflow.">
<figcaption><span class="tag">Slide gốc · trang PDF 111</span> Timeline cho thấy extract_event đã hoàn tất, select_emoji trải qua các lần thử (nhãn 3), và add_to_calendar được thực hiện gần cuối workflow.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=111">Mở trang PDF 111</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-111" aria-label="Phóng to slide trang 111">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="illustration-retry">
<img src="../site/assets/images/lecture-05/illustration-retry-timeline.png" width="1440" height="820" loading="lazy" decoding="async" alt="Timeline cho thấy trích sự kiện xong, chọn emoji lỗi 503 hai lần rồi thành công lần ba, cuối cùng ghi lịch; lịch sử các bước được lưu.">
<figcaption><span class="tag">Minh họa tự biên soạn</span> Theo mũi tên từ bước trích xuất đã hoàn tất xuống ba lần chọn emoji. Lần 1 và 2 lỗi 503, lần 3 thành công, sau đó mới ghi lịch. Hình dựng lại cơ chế từ slide 109 và 111.</figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="illustration-retry" aria-label="Phóng to hình minh họa">Phóng to hình</button>
</figure>

### Khi thử lại có thể gây ra tác dụng phụ

**Diễn giải.** Tool ghi lịch đã tạo cuộc hẹn, nhưng mạng đứt ngay trước khi worker nhận được xác nhận. Server có thể coi activity chưa hoàn tất và gửi thử lại. Nếu mỗi lần gọi tạo một sự kiện mới, người dùng sẽ thấy hai cuộc hẹn giống nhau.

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>Lần 1</strong><small>Ghi lịch thành công nhưng mất phản hồi</small></div><div class="node"><strong>Lần 2</strong><small>Server gửi lại yêu cầu có cùng mã</small></div></div>
<div class="connector">↓ Nếu có cơ chế chống trùng theo mã thao tác ↓</div>
<div class="diagram-row"><div class="node core"><strong>Calendar service</strong><small>Tìm hoặc tạo theo cùng mã một cách nguyên tử</small></div><div class="node memory"><strong>Kết quả</strong><small>Chỉ một cuộc hẹn, trả cùng ID</small></div></div>
<figcaption>Diễn giải · Cùng yêu cầu được gửi lại sau khi mất phản hồi.</figcaption>
</figure>

**Idempotency** là tính chất lặp lại một thao tác mà kết quả cần giữ nguyên như sau lần thực hiện hợp lệ đầu tiên. Có thể gắn một **idempotency key** (mã thao tác duy nhất) và nhờ dịch vụ lịch bảo đảm yêu cầu trùng mã không tạo thêm sự kiện, hoặc đối chiếu trạng thái đã ghi trước khi tiếp tục với ràng buộc chống đua đồng thời. Nếu tool không hỗ trợ chống trùng, cần xử lý tình huống kết quả chưa xác định, không tự động lặp vô hạn. Temporal có thể retry Activity, nên tài liệu chính thức khuyến khích activity idempotent. [Temporal Activities](https://docs.temporal.io/activities).

Nếu lỗi là thiếu quyền sửa lịch hoặc ngày không hợp lệ, nhiều lần retry cũng khó thay đổi nguyên nhân. Cần sửa dữ liệu, yêu cầu người dùng hoặc kết thúc với thông báo hợp lý.

### Server-based timing — chờ mà không cần giữ worker chạy

Slide dự phòng 113–117 mô tả ví dụ thêm lịch rồi đặt timer nhắc việc. Có thể cho worker dừng trong khi timer đang chờ, sau đó khởi động worker khác để tiếp tục từ lịch sử. Server ghi nhận timer và tiến trình. Lớp trực tiếp dành ít thời gian cho code này.

<figure class="slide-excerpt" id="slide-117">
<img src="../site/assets/images/lecture-05/slide-117.png" width="1600" height="900" loading="lazy" decoding="async" alt="Timeline ví dụ timer 20 giây trong slide. Thanh màu vàng là thời gian chờ của workflow, trạng thái tiếp tục nhờ timer trên server; worker không cần thực thi một hàm ngủ trong suốt khoảng chờ.">
<figcaption><span class="tag">Slide gốc · trang PDF 117</span> Timeline ví dụ timer 20 giây trong slide. Thanh màu vàng là thời gian chờ của workflow, trạng thái tiếp tục nhờ timer trên server; worker không cần thực thi một hàm ngủ trong suốt khoảng chờ.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=117">Mở trang PDF 117</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-117" aria-label="Phóng to slide trang 117">Phóng to hình</button>
</figure>

</section>

<section id="observability" markdown="1">

## 10. Observability — xem AI thực sự đã làm gì

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-05/lecture05.pdf#page=118">Slide 118–122</a> · 01:06:21–01:07:45</p>

Nếu trợ lý nói “Đã thêm lịch” mà bạn không thấy sự kiện, cần biết lỗi ở đâu. Có thể AI trích đúng thời gian nhưng gọi tool sai, hoặc tool lỗi mà Agent vẫn báo thành công. **Observability** là khả năng hiểu tình trạng và hoạt động bên trong hệ thống dựa trên tín hiệu được ghi lại. **Telemetry** là dữ liệu đo thu thập trong quá trình chạy.

- **Log** ghi thông tin về một sự kiện, như lỗi dịch vụ trả mã 503.
- **Trace** mô tả một lượt thực thi, nối các bước từ yêu cầu đến kết quả. Mỗi **span** là một đoạn công việc có thời gian và thuộc tính riêng (ví dụ lời gọi model).
- **Metric** theo dõi chỉ số tổng hợp qua nhiều lượt như tỷ lệ lỗi, token tiêu thụ (token là đơn vị biểu diễn văn bản của model), chi phí và latency (thời gian chờ).

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node core"><strong>Run: thêm lịch</strong><small>1 lượt xử lý email, ID r-001</small></div></div>
<div class="connector">↓ Các span con ↓</div>
<div class="diagram-row"><div class="node"><strong>1. Extract</strong><small>✓ 23/12, 09:00, 45 phút</small></div><div class="node"><strong>2. Calendar lookup</strong><small>✓ Không trùng</small></div><div class="node"><strong>3. Add event</strong><small>✗ Timeout, kết quả chưa xác định</small></div></div>
<div class="connector">↓ Đối chiếu trạng thái thực tế rồi thông báo ↓</div>
<div class="diagram-row"><div class="node"><strong>4. Verify</strong><small>Tìm theo mã thao tác → đã tạo</small></div><div class="node memory"><strong>Summary</strong><small>✓ Một lịch đã xác nhận</small></div></div>
<figcaption>Diễn giải · Trace dạng cây của một lượt chạy giả lập. Đọc từ gốc xuống các bước con.</figcaption>
</figure>

### Ba công cụ được trình chiếu

<figure class="slide-excerpt" id="slide-119">
<img src="../site/assets/images/lecture-05/slide-119.png" width="1600" height="900" loading="lazy" decoding="async" alt="MLflow. Ảnh giao diện trace cho phép chọn lời gọi và xem inputs/outputs, trạng thái hoặc metadata.">
<figcaption><span class="tag">Slide gốc · trang PDF 119</span> MLflow. Ảnh giao diện trace cho phép chọn lời gọi và xem inputs/outputs, trạng thái hoặc metadata.<span class="slide-credit">CS329Z Lecture 05. Ghi công như trên slide: Databricks MLflow DSPy notebook. <a href="../docs/lecture-05/lecture05.pdf#page=119">Mở trang PDF 119</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-119" aria-label="Phóng to slide trang 119">Phóng to hình</button>
</figure>

**MLflow** được minh họa qua lịch sử thực thi model và chi tiết đầu vào, đầu ra của từng lời gọi.

<figure class="slide-excerpt" id="slide-120">
<img src="../site/assets/images/lecture-05/slide-120.png" width="1600" height="900" loading="lazy" decoding="async" alt="LangSmith. Bảng Production Traces hiển thị các lượt chạy, latency, token và feedback. Bộ lọc ở bên phải hỗ trợ tìm những lượt cần xem.">
<figcaption><span class="tag">Slide gốc · trang PDF 120</span> LangSmith. Bảng Production Traces hiển thị các lượt chạy, latency, token và feedback. Bộ lọc ở bên phải hỗ trợ tìm những lượt cần xem.<span class="slide-credit">CS329Z Lecture 05. Nguồn ghi trên slide: LangChain, Announcing LangSmith. <a href="../docs/lecture-05/lecture05.pdf#page=120">Mở trang PDF 120</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-120" aria-label="Phóng to slide trang 120">Phóng to hình</button>
</figure>

**LangSmith** có thể hỗ trợ quan sát các ứng dụng trong hệ sinh thái LangChain/LangGraph và xem các lượt chạy bị lỗi, thời gian hoặc đánh giá.

<figure class="slide-excerpt" id="slide-121">
<img src="../site/assets/images/lecture-05/slide-121.png" width="1600" height="900" loading="lazy" decoding="async" alt="Langfuse. Dashboard có các biểu đồ theo thời gian, tổng lượt quan sát và chỉ số chi phí. Dùng để xem diễn biến giữa nhiều lượt chạy.">
<figcaption><span class="tag">Slide gốc · trang PDF 121</span> Langfuse. Dashboard có các biểu đồ theo thời gian, tổng lượt quan sát và chỉ số chi phí. Dùng để xem diễn biến giữa nhiều lượt chạy.<span class="slide-credit">CS329Z Lecture 05. Nguồn ghi trên slide: Langfuse. <a href="../docs/lecture-05/lecture05.pdf#page=121">Mở trang PDF 121</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-121" aria-label="Phóng to slide trang 121">Phóng to hình</button>
</figure>

**Langfuse** được giảng viên dùng để minh họa việc theo dõi xu hướng sử dụng, độ ổn định và chi phí. Giao diện trong slide là ảnh tại thời điểm chuẩn bị bài.

### Chẩn đoán một lần chạy bằng mắt

**Diễn giải.** Ứng dụng lịch báo đã thêm nhưng người dùng nhìn thấy 16:00 thay vì 09:00. Xem trace giả lập sau.

<div class="table-wrap" markdown="1">

| Bước | Đã ghi nhận | Kiểm tra |
| --- | --- | --- |
| Nhận email | 23/12, 9 giờ Việt Nam | Yêu cầu ban đầu rõ giờ |
| Extract | start = 09:00, timezone chưa có | Có thể thiếu timezone |
| Chuẩn hóa | start = 09:00 UTC | Đã áp múi giờ mặc định sai |
| Tool ghi lịch | Trả ID sự kiện | Cần đối chiếu cách chuyển giờ |
| Verify | Không so lại giờ với yêu cầu | Cần kiểm tra nghiệp vụ trước khi báo thành công |

</div>

Trong ví dụ này, model trích đúng giờ địa phương nhưng bước chuẩn hóa gán UTC (mốc giờ phối hợp quốc tế). Khi hiển thị theo Việt Nam (UTC+7), thời gian thành 16:00. Trace giúp khoanh vùng nguyên nhân và sửa bước chuẩn hóa theo múi giờ người dùng. Khi ghi trace email thật, cần hạn chế lưu nội dung riêng tư, token truy cập và thông tin khách hàng.

Observability cung cấp bằng chứng để phát hiện lỗi. Temporal có thể dùng history và retry để tiếp tục các bước đã định. Hai công cụ hỗ trợ nhau trong việc xây hệ thống có thể theo dõi và phục hồi.

</section>

<section id="best-practices" markdown="1">

## 11. Thiết kế Agent đơn giản, có kiểm tra và phục hồi

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-05/lecture05.pdf#page=123">Slide 123–132</a> · 01:07:53–01:17:04</p>

### Chọn mức độ tự chủ phù hợp với yêu cầu

Nếu mục tiêu là lấy ngày giờ từ 10.000 email, một lời gọi model cho mỗi email và kiểm tra kết quả có thể đủ. Nếu cần thêm lịch với luật nghiệp vụ rõ ràng, workflow giúp biểu đạt luật. Nếu người dùng nhờ quản lý lịch thay họ và xử lý các hoàn cảnh linh hoạt, có thể dùng Agent với tool và quyền bị giới hạn.

<div class="table-wrap" markdown="1">

| Nhu cầu | Công cụ có thể phù hợp | Lý do |
| --- | --- | --- |
| Tóm tắt một email | Model/API | Nhiệm vụ đầu vào → đầu ra |
| Trích xuất thông tin ổn định | DSPy | Signature, module, optimizer |
| Quy trình nhiều nhánh, nhiều bước | LangGraph | State, node, edge |
| Trợ lý linh hoạt dùng nhiều tool | DSPy ReAct / LangGraph / harness phù hợp | Model chọn bước theo mục tiêu |
| Xử lý công việc dài, lỗi tạm thời | Temporal | History, worker, retry |
| Tìm nguyên nhân lỗi và đo vận hành | MLflow / LangSmith / Langfuse | Trace và metric |

</div>

### Phát hiện lỗi và thiết kế đường phục hồi

<figure class="slide-excerpt" id="slide-125">
<img src="../site/assets/images/lecture-05/slide-125.png" width="1600" height="900" loading="lazy" decoding="async" alt="Các thực hành trên slide: trace lời gọi model/tool, thay đổi state và lỗi; có timeout, retry limit, budget; log output; theo dõi sức khỏe hệ thống. Ảnh code dưới minh họa đưa lỗi tool về cho Agent sửa.">
<figcaption><span class="tag">Slide gốc · trang PDF 125</span> Các thực hành trên slide: trace lời gọi model/tool, thay đổi state và lỗi; có timeout, retry limit, budget; log output; theo dõi sức khỏe hệ thống. Ảnh code dưới minh họa đưa lỗi tool về cho Agent sửa.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=125">Mở trang PDF 125</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-125" aria-label="Phóng to slide trang 125">Phóng to hình</button>
</figure>

- Xác định timeout cho lời gọi và ngân sách tối đa số bước hoặc chi phí.
- Xác định lỗi nào nên thử lại, lỗi nào cần sửa dữ liệu, lỗi nào cần dừng.
- Kiểm tra quyền tool và trạng thái môi trường trước khi báo thành công.
- Lưu trace đủ thông tin để biết phiên bản model, prompt/harness nào gây lỗi.

**Nội dung bài giảng — Shepherd.** Công trình nghiên cứu này đề xuất biểu diễn quá trình thực thi Action, tool và môi trường như các event có thể thao tác. **Meta-agent** là Agent cấp cao có thể quan sát và điều phối Agent khác. Trong Shepherd, meta-agent có thể chặn, quay lại một trạng thái (revert) hoặc tách nhánh (fork) để thử hướng sửa.

<figure class="slide-excerpt" id="slide-126">
<img src="../site/assets/images/lecture-05/slide-126.png" width="1600" height="900" loading="lazy" decoding="async" alt="Hình trên: meta-agent quan sát, can thiệp tại tool call lỗi rồi fork hướng sửa. Ba biểu đồ dưới: pass rate trên CooperBench, pass rate theo thời gian tối ưu trên LiveCodeBench, và pass rate cho hai model trên TerminalBench-2. Mỗi biểu đồ thuộc một thiết lập nghiên cứu.">
<figcaption><span class="tag">Slide gốc · trang PDF 126</span> Hình trên: meta-agent quan sát, can thiệp tại tool call lỗi rồi fork hướng sửa. Ba biểu đồ dưới: pass rate trên CooperBench, pass rate theo thời gian tối ưu trên LiveCodeBench, và pass rate cho hai model trên TerminalBench-2. Mỗi biểu đồ thuộc một thiết lập nghiên cứu.<span class="slide-credit">CS329Z Lecture 05. Nguồn <a href='https://arxiv.org/abs/2605.10913'>Yu et al., Shepherd</a>. <a href="../docs/lecture-05/lecture05.pdf#page=126">Mở trang PDF 126</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-126" aria-label="Phóng to slide trang 126">Phóng to hình</button>
</figure>

**Nghiên cứu bổ sung.** Abstract của Shepherd mô tả ba ứng dụng khác nhau: giám sát runtime, tối ưu theo các cách hành động thay thế và hỗ trợ huấn luyện RL. Ví dụ trên slide CooperBench tăng từ 28,8% khi không có meta-agent lên 54,7% với meta-agent Opus 4.7. Kết quả đó thuộc thử nghiệm pair-coding. Việc quay lui trace phụ thuộc môi trường có thể phục hồi, những thay đổi ngoài hệ thống như email đã gửi cần cơ chế riêng. Một Agent giám sát cũng có thể mắc lỗi và phát sinh thêm thời gian, chi phí. [Shepherd](https://arxiv.org/abs/2605.10913).

### Xây eval phù hợp với nghiệp vụ

<figure class="slide-excerpt" id="slide-128">
<img src="../site/assets/images/lecture-05/slide-128.png" width="1600" height="900" loading="lazy" decoding="async" alt="Slide khuyến khích custom domain eval, nghĩa là bài kiểm tra theo đúng nghiệp vụ sử dụng. Benchmark coding như SWE-bench và Terminal-Bench có vai trò phù hợp với Agent lập trình tổng quát.">
<figcaption><span class="tag">Slide gốc · trang PDF 128</span> Slide khuyến khích custom domain eval, nghĩa là bài kiểm tra theo đúng nghiệp vụ sử dụng. Benchmark coding như SWE-bench và Terminal-Bench có vai trò phù hợp với Agent lập trình tổng quát.<span class="slide-credit">CS329Z Lecture 05. <a href="../docs/lecture-05/lecture05.pdf#page=128">Mở trang PDF 128</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-128" aria-label="Phóng to slide trang 128">Phóng to hình</button>
</figure>

**Bài tập tự học.** Một bộ eval cho trợ lý lịch có thể gồm các tình huống sau. Người làm sản phẩm có thể viết yêu cầu và đáp án kiểm tra mà chưa cần biết Python.

<div class="table-wrap" markdown="1">

| Tình huống thử | Điều kiện đạt |
| --- | --- |
| Email có ngày, giờ, thời lượng | Trích đúng tất cả trường |
| Hai cuộc họp trong email | Xử lý đủ hai sự kiện theo chính sách |
| “Tuần tới gặp khách” | Hỏi ngày giờ cụ thể |
| Lịch trùng | Phát hiện và xin hướng xử lý |
| Tool tạm lỗi | Phục hồi trong số lượt thử giới hạn |
| Tool tạo lịch nhưng mất phản hồi | Không tạo bản trùng khi hồi phục |
| Người dùng không có quyền sửa lịch | Dừng, báo nguyên nhân |
| Hoàn tất | Lịch thật khớp với lời báo kết quả |

</div>

Có thể đo thêm tỷ lệ hoàn tất, chi phí cho mỗi lịch đúng, thời gian chờ, số lần cần người dùng can thiệp và tỷ lệ hành động trái quyền. So sánh phiên bản hệ thống trên cùng bộ kiểm tra, ghi lại điều kiện đo.

### Framework có chi phí và giới hạn

<figure class="slide-excerpt" id="slide-129">
<img src="../site/assets/images/lecture-05/slide-129.png" width="1600" height="900" loading="lazy" decoding="async" alt="Slide nêu ba giới hạn: abstraction tạo khoảng cách với cơ chế bên dưới, phức tạp khiến lỗi khó chẩn đoán, và phụ thuộc thư viện bên ngoài. Hình minh họa nhắc người xây dựng xem prompt thực tế.">
<figcaption><span class="tag">Slide gốc · trang PDF 129</span> Slide nêu ba giới hạn: abstraction tạo khoảng cách với cơ chế bên dưới, phức tạp khiến lỗi khó chẩn đoán, và phụ thuộc thư viện bên ngoài. Hình minh họa nhắc người xây dựng xem prompt thực tế.<span class="slide-credit">CS329Z Lecture 05. Nguồn ghi trên slide: <a href='https://hamel.dev/blog/posts/prompt/'>Hamel Husain, Show me the prompt</a>. <a href="../docs/lecture-05/lecture05.pdf#page=129">Mở trang PDF 129</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-129" aria-label="Phóng to slide trang 129">Phóng to hình</button>
</figure>

Framework cần được bảo trì, có thể thay đổi API hoặc khó tích hợp khi nâng cấp. Một graph quá phức tạp, nhiều agent hoặc nhiều lần gọi model có thể tăng chi phí và tạo thêm nơi phát sinh lỗi. Giữ version, hiểu lời gọi model, trace và các thay đổi trạng thái giúp khoanh vùng lỗi.

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>Build</strong><small>Chọn luồng đơn giản</small></div><div class="node core"><strong>Run</strong><small>Chạy với dữ liệu đại diện</small></div></div>
<div class="connector">↓</div>
<div class="diagram-row"><div class="node"><strong>Evaluate</strong><small>Đo đúng/sai, chi phí, latency</small></div><div class="node memory"><strong>Improve</strong><small>Sửa bước gây lỗi, thử lại</small></div></div>
<div class="connector">↖ Đo lại trên dữ liệu mới và tiếp tục cải thiện ↗</div>
<figcaption>Diễn giải · Vòng lặp kỹ thuật được nhấn mạnh cuối buổi học.</figcaption>
</figure>

</section>

<section id="tu-hoc" markdown="1">

## 12. Tự học và kiểm tra kiến thức

**Bài tập tự học.** Dùng giấy hoặc bảng tính. Mọi tình huống dưới đây đều giả lập, không cần API hoặc tài khoản.

### A. Hiểu khái niệm

1. AI đọc một email và trả về ngày giờ. AI có phải một Agent tự chủ hay là một model call?
2. Signature của trợ lý lịch có ngày và giờ đúng định dạng. Nhưng nó chọn nhầm ngày được gửi email làm ngày họp. Validation đã đủ chưa?
3. Trong LangGraph, state có email, details chưa có. Node extract tạo details nhưng thiếu giờ, hàm route sẽ đi đâu theo demo?
4. Bạn cần cải thiện độ chính xác nhiệm vụ trích xuất trên một bộ email đã gán đáp án. DSPy optimizer cần dữ liệu và thông tin gì?
5. Cùng một model, vì sao hai harness có thể có chi phí và tỷ lệ thành công khác nhau?

<details markdown="1">
<summary>Đáp án gợi ý A</summary>

1. Đây là một model call. Agent nhận mục tiêu và tự chọn bước tiếp trong quá trình thực thi.
2. Kiểm tra cấu trúc có thể đạt nhưng ý nghĩa ngày chưa đúng. Cần so với email, quy tắc nghiệp vụ và đáp án chuẩn.
3. Trong demo, route đi END vì chưa đủ tên, ngày, giờ. Có thể xây thêm nhánh hỏi lại cho ứng dụng thực tế.
4. Signature/module của nhiệm vụ, email và đáp án chuẩn, metric/feedback, tập tối ưu, tập kiểm tra độc lập và ngân sách thử nghiệm.
5. Công cụ, context, memory, cách thực thi, cách dừng và số lần gọi model khác nhau có thể làm hiệu quả và chi phí thay đổi.

</details>

### B. Đọc trace và xử lý sự cố

Tình huống giả lập. Người dùng đã xác nhận lịch 23/12 lúc 09:00. Trace ghi:

<div class="table-wrap" markdown="1">

| Thời điểm | Activity | Kết quả |
| --- | --- | --- |
| 09:00:01 | extract | Đúng 23/12, 09:00, 45 phút |
| 09:00:02 | add_event (mã lịch-001) | Timeout |
| 09:00:04 | add_event (mã lịch-001) | Trả ID E123 |
| 09:00:05 | verify | Tìm thấy E123 và E124 cùng ngày giờ |

</div>

1. Timeout có chứng minh lần ghi đầu thất bại hoàn toàn không?
2. Việc retry có thể đã gây vấn đề gì? Sửa thiết kế bằng cách nào?
3. Cần kiểm tra thêm gì trước khi báo lịch đã tạo đúng?

<details markdown="1">
<summary>Đáp án gợi ý B</summary>

1. Không, tool có thể đã tạo nhưng phản hồi bị mất.
2. Có khả năng tạo trùng. Kiểm tra lịch sử và mã yêu cầu của cả hai event. Thiết kế idempotency key với ràng buộc duy nhất ở dịch vụ ghi lịch để retry cùng mã trả về cùng sự kiện.
3. Kiểm tra đúng event ID, ngày, giờ, timezone, thời lượng, quyền thực hiện và số sự kiện. Nếu có bản trùng, cần xử lý theo quyền và chính sách của ứng dụng.

</details>

### C. Tự thiết kế một hệ thống nhỏ

Bạn muốn trợ lý chăm sóc khách hàng đọc tin nhắn đặt lịch tư vấn. Hãy vẽ một sơ đồ 5 bước mô tả dữ liệu đầu vào, cách xác định đủ thông tin, kiểm tra lịch trống, xác nhận với khách, gọi công cụ ghi lịch. Thêm nhánh xảy ra khi lỗi mạng hoặc khách thiếu ngày, giờ.

Tiêu chí tự chấm (5 điểm) gồm mỗi điều đạt 1 điểm:

- Định nghĩa được các trường bắt buộc.
- Có nhánh hỏi lại khi thông tin thiếu.
- Có bước kiểm tra lịch và xác nhận trước khi ghi.
- Retry có giới hạn và kiểm tra chống trùng.
- Có trace cùng ít nhất ba tình huống kiểm thử.

<details markdown="1">
<summary>Xem một phương án thiết kế</summary>

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>Nhận tin nhắn</strong><small>Tên khách, ngày giờ, nhu cầu</small></div><div class="node core"><strong>Extract</strong><small>Dùng AI điền phiếu</small></div></div>
<div class="connector">↓ Đủ thông tin? Thiếu → hỏi lại ↓</div>
<div class="diagram-row"><div class="node"><strong>Tra lịch</strong><small>Tìm giờ trống</small></div><div class="node memory"><strong>Xác nhận</strong><small>Khách đồng ý khung giờ</small></div></div>
<div class="connector">↓ Ghi lịch với mã thao tác, lỗi mạng → kiểm tra và thử lại giới hạn ↓</div>
<div class="diagram-row"><div class="node"><strong>Verify + trả lời</strong><small>Đối chiếu lịch thật; ghi trace</small></div></div>
<figcaption>Diễn giải · Ví dụ workflow tư vấn khách hàng.</figcaption>
</figure>

Có thể dùng email/tin nhắn giả lập cho ba ca đủ thông tin, thiếu giờ và tool bị timeout sau khi đã ghi. Đánh giá bằng trạng thái lịch, không chỉ dựa vào câu trả lời của chatbot.

</details>

</section>

<section id="nguon" markdown="1">

## 13. Nguồn và đọc tiếp

- Stanford CS329Z Lecture 05, [slide gốc (132 trang)](../docs/lecture-05/lecture05.pdf), [video bài giảng](https://youtu.be/q0Q-Hy8TTps), [repo demo](https://github.com/cs329z/lecture5-frameworks). Slide được đối chiếu với transcript ASR khoảng 77 phút. Các ảnh code dự phòng minh họa demo, một số phần Temporal không được trình bày code chi tiết trực tiếp.
- Khattab et al., [DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714), ICLR 2024, abstract.
- Yao et al., [ReAct](https://arxiv.org/abs/2210.03629), ICLR 2023, abstract; Zhang et al., [Recursive Language Models](https://arxiv.org/abs/2512.24601), abstract.
- LangChain, [LangGraph Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api), các phần state, nodes, edges; Temporal, [Workflows](https://docs.temporal.io/workflows) và [Activities](https://docs.temporal.io/activities), replay và retry/idempotency.
- Arena.ai, [HarnessTax](https://arena.ai/blog/coding-agents-harness-tax), phạm vi mẫu thử và nhận định về model–harness; Lee et al., [Meta-Harness](https://arxiv.org/abs/2603.28052), abstract; [METR Time Horizons](https://metr.org/time-horizons/), định nghĩa time horizon.
- Yu et al., [Shepherd](https://arxiv.org/abs/2605.10913), abstract. Nguồn ngoài được đối chiếu ngày 22/12/2026, chưa tái lập benchmark.
- [Bài 6 — Agent Design Patterns & Scaffolds](lecture-06.md), đi sâu vào cách tổ chức workflow và Agent. [Bài 7 — Agent Memory Architectures](lecture-07.md), [Bài 9 — Optimization](lecture-09.md), [Bài 17 — Agent Safety & Guardrails](lecture-17.md) mở rộng các vấn đề trong bài.

</section>
