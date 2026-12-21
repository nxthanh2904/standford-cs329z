<!-- Sửa nội dung tại đây rồi chạy scripts/build_site.py. -->
<header id="dau-trang">
<div class="eyebrow">Stanford CS329Z · Lesson 09</div>
<h1>Optimization<span>Làm thế nào để hệ thống AI ngày càng làm việc tốt hơn?</span></h1>
<p class="lead">Một trợ lý AI biết đọc email vẫn có thể đặt lịch nhầm ngày, bỏ sót cuộc họp thứ hai hoặc tự đoán giờ hẹn. Bài này giải thích cách biến những lần làm sai thành dữ liệu để cải thiện hệ thống, từ việc sửa hướng dẫn cho AI đến huấn luyện lại model và để Agent tự thử nghiệm.</p>
<div class="meta"><span>Slide của Diyi Yang, Michael Ryan, John Yang</span><span>125 trang PDF</span><span>Khoảng 80 phút lời giảng</span></div>
<div class="actions"><a class="button primary" href="#dinh-huong">Bắt đầu học</a><a class="button" href="../docs/lecture-09/lecture09.pdf">Slide gốc</a><a class="button" href="https://youtu.be/e_m99aR7_3Q">Video bài giảng</a><button class="button js-only" id="print-page" type="button">In / Lưu PDF</button></div>
<p class="subtle">Giáo trình tiếng Việt biên soạn độc lập. Số slide là số trang PDF từ 1; mốc thời gian theo transcript tự động. Hình gốc giữ nguyên chữ và attribution. Phần Diễn giải, câu hỏi và tình huống giả lập được biên soạn cho người tự học.</p>
</header>

<section id="dinh-huong" markdown="1">

## 1. Tại sao phải tối ưu AI?

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-09/lecture09.pdf#page=3">Slide 3–11</a> · 01:27–10:26</p>

Không cần biết lập trình hay toán cao cấp để bắt đầu bài này. Bạn chỉ cần hình dung một **AI Agent** là hệ thống dùng AI để quyết định những bước thực hiện một công việc, có thể gọi công cụ và kiểm tra phản hồi. Một **LLM (Large Language Model)** là mô hình ngôn ngữ lớn nhận văn bản và tạo nội dung. Agent có thể dùng một hoặc nhiều LLM.

**Optimization** là quá trình tìm cách thay đổi hệ thống để đạt kết quả tốt hơn theo tiêu chí đo được. Ví dụ, trong 100 email, trợ lý đọc đúng 70 email. Bạn thử cách hướng dẫn mới, đo lại và tìm xem có đọc đúng được nhiều hơn không. Bạn cũng có thể muốn giảm thời gian chờ hoặc chi phí cho mỗi email.

### Bài trắc nghiệm mở đầu

Giảng viên hỏi lớp câu hướng dẫn nào giúp một model giải toán chính xác nhất. Hãy đoán trước khi xem hình.

- A. Hãy suy nghĩ từng bước.
- B. Hít một hơi sâu rồi giải từng bước.
- C. Kết hợp khả năng tính toán và suy nghĩ rõ ràng để tìm đáp án.

<figure class="slide-excerpt" id="slide-003">
<img src="../site/assets/images/lecture-09/slide-003.png" width="1600" height="900" loading="lazy" decoding="async" alt="Trong thí nghiệm được trình chiếu, A đạt 71,8%, B đạt 80,2%, C đạt 74,5%. Đọc ba tỷ lệ bên cạnh từng lời nhắc.">
<figcaption><span class="tag">Slide gốc · trang PDF 3</span> Trong thí nghiệm được trình chiếu, A đạt 71,8%, B đạt 80,2%, C đạt 74,5%. Đọc ba tỷ lệ bên cạnh từng lời nhắc.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=3">Mở trang PDF 3</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-003" aria-label="Phóng to slide trang 3">Phóng to hình</button>
</figure>

Đây là kết quả lịch sử từ OPRO trên GSM8K với PaLM 2-L làm scorer. Cách viết B hiệu quả hơn trong thí nghiệm, chênh A 8,4 điểm phần trăm. Một LLM tạo các câu trả lời khác nhau tùy model, dữ liệu và thiết lập. Vì thế, muốn biết cách nào phù hợp công việc của mình, hãy có phép thử phù hợp.

### Ba trụ cột của việc tối ưu

<figure class="slide-excerpt" id="slide-008">
<img src="../site/assets/images/lecture-09/slide-008.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ba khối là Data (dữ liệu), System or Model (thứ cần sửa) và Evaluation + Metric (phép thử cùng cách tính điểm).">
<figcaption><span class="tag">Slide gốc · trang PDF 8</span> Ba khối là Data (dữ liệu), System or Model (thứ cần sửa) và Evaluation + Metric (phép thử cùng cách tính điểm).<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=8">Mở trang PDF 8</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-008" aria-label="Phóng to slide trang 8">Phóng to hình</button>
</figure>

**Data** cung cấp các tình huống để hệ thống học hoặc thử. **Eval (evaluation)** là một bài kiểm tra, còn **metric** là chỉ số dùng để chấm, chẳng hạn phần trăm email được xử lý đúng. **Baseline** là kết quả ban đầu để so sánh. **Rollout** là một lần chạy hệ thống từ yêu cầu đến khi kết thúc, còn **trace** là bản ghi những bước đã diễn ra.

**Diễn giải.** Hãy tưởng tượng một nhân viên có công việc nhập lịch từ email. Ta cần đưa cho họ những email mẫu, mô tả công việc cần làm và cách đánh giá lịch đã nhập. Với AI cũng vậy.

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>Data</strong><small>Email thật đã ẩn thông tin riêng tư</small></div><div class="node core"><strong>System</strong><small>AI đọc email, tạo bản nháp lịch</small></div><div class="node memory"><strong>Eval</strong><small>Đối chiếu ngày, giờ, số sự kiện</small></div></div>
<div class="connector">↓ Thử phiên bản mới, ghi điểm, giữ kết quả tốt hơn ↓</div>
<div class="diagram-row"><div class="node"><strong>Baseline</strong><small>7/10 email đúng</small></div><div class="node memory"><strong>Ứng viên</strong><small>9/10 email đúng trên cùng tập thử</small></div></div>
<figcaption>Diễn giải · Data → System → Eval. Số 7/10 và 9/10 là kết quả giả lập để đọc sơ đồ.</figcaption>
</figure>

### Last-mile adaptation

Một model tổng quát có thể đọc hiểu email rất tốt. Ứng dụng lịch của công ty vẫn cần đúng định dạng ngày giờ, đúng múi giờ, nhận ra yêu cầu hủy lịch và biết hỏi lại khi thông tin thiếu. **Last-mile adaptation** là phần điều chỉnh để AI đáp ứng yêu cầu thực tế của một tổ chức hoặc nhiệm vụ.

<figure class="slide-excerpt" id="slide-009">
<img src="../site/assets/images/lecture-09/slide-009.png" width="1600" height="900" loading="lazy" decoding="async" alt="Hình giao hàng minh họa chặng cuối từ kho đến từng nhà. Với AI, chặng cuối là những quy tắc riêng của ứng dụng.">
<figcaption><span class="tag">Slide gốc · trang PDF 9</span> Hình giao hàng minh họa chặng cuối từ kho đến từng nhà. Với AI, chặng cuối là những quy tắc riêng của ứng dụng.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=9">Mở trang PDF 9</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-009" aria-label="Phóng to slide trang 9">Phóng to hình</button>
</figure>

Các ví dụ thật và phản hồi giúp biểu đạt yêu cầu khó viết hết trong một prompt. Bài giảng dùng ví dụ email ở bài trước. Sau đây là tình huống mở rộng để người học theo dõi xuyên suốt.

### Tình huống xuyên suốt — trợ lý lịch hẹn

**Diễn giải.** Ngày hiện tại của tình huống giả lập là 21/12/2026, múi giờ Việt Nam. AI chỉ tạo bản nháp để người dùng kiểm tra.

<div class="table-wrap" markdown="1">

| Email mẫu | Kết quả cần có | Lỗi thường gặp cần kiểm |
| --- | --- | --- |
| Mai họp với Lan lúc 9h | 2026-12-22, 09:00, Asia/Ho_Chi_Minh | Đọc nhầm ngày tương đối |
| Thứ Tư họp 9h, 14h gặp khách | Hai sự kiện ngày 23/12 | Bỏ mất lịch thứ hai |
| Dời lịch sang tuần sau nhé | Yêu cầu ngày và giờ cụ thể | Tự điền thời gian |
| Hủy cuộc họp 9h ngày mai | Nhận biết ý định hủy, cần xác định lịch | Tạo thêm sự kiện mới |

</div>

Một **exact match** kiểm xem kết quả có khớp hoàn toàn đáp án chuẩn theo cách chuẩn hóa đã định. Chấm mỗi email đạt 1 điểm nếu lấy đủ sự kiện, đúng ngày giờ và đúng loại hành động, nếu sai một yêu cầu bắt buộc thì 0 điểm. Có thể thêm kiểm tra từng lỗi, thời gian xử lý, chi phí và yêu cầu xác nhận trước khi thay đổi lịch thật.

Chia dữ liệu thành ba nhóm trước khi thử:

- **Train set** – email và đáp án để tạo ví dụ hoặc huấn luyện.
- **Dev set (validation set)** – email dùng chọn giữa các phương án.
- **Test set** – email độc lập dùng đánh giá phương án đã chọn. Giữ riêng đến cuối.

Nếu liên tục sửa prompt theo 10 email mà bạn dùng báo cáo thành tích, hệ thống có thể chỉ làm tốt đúng 10 email đó. Đây là **overfitting**, tức thích nghi quá sát dữ liệu đã dùng để cải thiện.

<figure class="slide-excerpt" id="slide-011">
<img src="../site/assets/images/lecture-09/slide-011.png" width="1600" height="900" loading="lazy" decoding="async" alt="Năm lợi ích kỳ vọng của optimization là giảm lỗi lặp, phù hợp nghiệp vụ, giảm chi phí hoặc độ trễ, học từ kinh nghiệm và thích nghi khi hệ thống đổi.">
<figcaption><span class="tag">Slide gốc · trang PDF 11</span> Năm lợi ích kỳ vọng của optimization là giảm lỗi lặp, phù hợp nghiệp vụ, giảm chi phí hoặc độ trễ, học từ kinh nghiệm và thích nghi khi hệ thống đổi.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=11">Mở trang PDF 11</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-011" aria-label="Phóng to slide trang 11">Phóng to hình</button>
</figure>

### Ba hướng cải thiện trong bài

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>Context optimization</strong><small>Đổi hướng dẫn và ví dụ AI nhận</small></div><div class="node core"><strong>Weight optimization</strong><small>Huấn luyện tham số bên trong model</small></div><div class="node memory"><strong>Optimization with Agents</strong><small>Agent đề xuất, chạy và chọn thay đổi cho hệ thống</small></div></div>
<figcaption>Diễn giải · Ba vị trí cải thiện. Context là thông tin model nhận ở mỗi lần làm việc. Weights là các tham số số học đã học bên trong model. Agent có thể tự điều phối việc tối ưu hai vị trí này hoặc sửa cách chương trình vận hành.</figcaption>
</figure>

Sau bài này, bạn có thể nhận ra một nhiệm vụ đã đủ dữ liệu và eval chưa, phân biệt cách tối ưu context và weights, hiểu vai trò của MIPROv2, GEPA, SFT, PPO, GRPO và on-policy distillation, rồi chọn cách tiếp cận dựa trên lỗi và nguồn lực.

</section>

<section id="few-shot" markdown="1">

## 2. Few-shot optimization — chọn ví dụ để AI làm theo

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-09/lecture09.pdf#page=14">Slide 14–22</a> · 10:27–21:45</p>

### Few-shot prompting

**Prompt** là phần hướng dẫn và dữ liệu đưa vào model. **Few-shot prompting** thêm một vài ví dụ đầu vào–đầu ra vào prompt để model hiểu quy tắc. Khi gọi model, các ví dụ nằm trong context và weights được giữ nguyên. **Demonstration** là một ví dụ minh họa cách thực hiện nhiệm vụ.

<figure class="slide-excerpt" id="slide-014">
<img src="../site/assets/images/lecture-09/slide-014.png" width="1600" height="900" loading="lazy" decoding="async" alt="Mẫu dịch Anh–Pháp gồm phần mô tả nhiệm vụ, ba cặp từ đã dịch và một từ mới cần dịch. Model dựa vào quy luật từ các ví dụ.">
<figcaption><span class="tag">Slide gốc · trang PDF 14</span> Mẫu dịch Anh–Pháp gồm phần mô tả nhiệm vụ, ba cặp từ đã dịch và một từ mới cần dịch. Model dựa vào quy luật từ các ví dụ.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=14">Mở trang PDF 14</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-014" aria-label="Phóng to slide trang 14">Phóng to hình</button>
</figure>

**Diễn giải.** Với trợ lý lịch, vài ví dụ có thể giúp AI hiểu rằng từ “mai” phụ thuộc ngày hiện tại và một email có thể chứa nhiều cuộc hẹn.

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>Ví dụ 1</strong><small>Mai 9h họp → 22/12, 09:00</small></div><div class="node"><strong>Ví dụ 2</strong><small>Chưa có giờ → Hỏi lại</small></div></div>
<div class="connector">↓ Hai ví dụ + chỉ dẫn + email mới ↓</div>
<div class="diagram-row"><div class="node core"><strong>Email mới</strong><small>Mai gặp Lan, chưa chốt giờ</small></div><div class="node memory"><strong>Bản nháp cần có</strong><small>22/12, chưa có giờ. Hỏi lại.</small></div></div>
<figcaption>Diễn giải · Ví dụ cung cấp cả format và hành vi khi thiếu thông tin. Ngày gốc giả lập là 21/12/2026.</figcaption>
</figure>

### Thứ tự các ví dụ có ảnh hưởng không?

Nghiên cứu *Fantastically Ordered Prompts and Where to Find Them* (Lu và cộng sự, 2022) thử hoán đổi thứ tự ví dụ để phân loại văn bản. Các ví dụ giống nhau nhưng sắp xếp khác nhau có thể cho kết quả rất khác trên GPT-3 trong nghiên cứu.

<figure class="slide-excerpt" id="slide-015">
<img src="../site/assets/images/lecture-09/slide-015.png" width="1600" height="900" loading="lazy" decoding="async" alt="Từ trái sang phải, các ví dụ Train 1–4 được xếp thành các thứ tự khác nhau, đưa qua model và tạo probing set để đánh giá.">
<figcaption><span class="tag">Slide gốc · trang PDF 15</span> Từ trái sang phải, các ví dụ Train 1–4 được xếp thành các thứ tự khác nhau, đưa qua model và tạo probing set để đánh giá.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=15">Mở trang PDF 15</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-015" aria-label="Phóng to slide trang 15">Phóng to hình</button>
</figure>

**Probing set** ở đây là tập câu dùng để thăm dò hành vi của model. Phương pháp tạo câu thăm dò từ model và dùng thống kê về dự đoán thay cho nhãn đúng của tập thăm dò. Hai cách tính được trình bày là global entropy và local entropy.

<figure class="slide-excerpt" id="slide-016">
<img src="../site/assets/images/lecture-09/slide-016.png" width="1600" height="900" loading="lazy" decoding="async" alt="Global entropy cao ở bên trái vì các nhãn 0/1 xuất hiện cân bằng. Bên phải luôn trả 0, phân bố dự đoán ít đa dạng.">
<figcaption><span class="tag">Slide gốc · trang PDF 16</span> Global entropy cao ở bên trái vì các nhãn 0/1 xuất hiện cân bằng. Bên phải luôn trả 0, phân bố dự đoán ít đa dạng.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=16">Mở trang PDF 16</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-016" aria-label="Phóng to slide trang 16">Phóng to hình</button>
</figure>

**Global entropy** đo mức đa dạng của nhãn dự đoán trên cả tập. Nếu bốn dự đoán là 0,1,0,1 thì có hai loại nhãn với tỷ lệ bằng nhau. Nếu cả bốn đều 0, entropy bằng 0. Một prompt khiến model chỉ chọn một nhãn có thể đang bỏ qua khác biệt giữa các đầu vào. Tuy nhiên, trong dữ liệu thực có nhiều ca thuộc cùng một loại, một phân bố lệch vẫn có thể đúng.

<figure class="slide-excerpt" id="slide-017">
<img src="../site/assets/images/lecture-09/slide-017.png" width="1600" height="900" loading="lazy" decoding="async" alt="Local entropy xem phân bố xác suất hai nhãn của một câu rồi lấy trung bình trên các câu thăm dò. Hai cột gần bằng nhau nghĩa là model đang phân vân.">
<figcaption><span class="tag">Slide gốc · trang PDF 17</span> Local entropy xem phân bố xác suất hai nhãn của một câu rồi lấy trung bình trên các câu thăm dò. Hai cột gần bằng nhau nghĩa là model đang phân vân.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=17">Mở trang PDF 17</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-017" aria-label="Phóng to slide trang 17">Phóng to hình</button>
</figure>

**Local entropy** xem model có do dự giữa các lựa chọn hay không. **Logprob** là logarit của xác suất, cách biểu diễn xác suất mà model gán cho token hoặc nhãn. Xác suất 50%–50% tạo entropy cao hơn 99%–1%. Chọn thứ tự bằng entropy là một heuristic (quy tắc tìm gần đúng) trong nghiên cứu. Điểm entropy cao không chứng minh nhãn đúng.

<figure class="slide-excerpt" id="slide-018">
<img src="../site/assets/images/lecture-09/slide-018.png" width="1600" height="900" loading="lazy" decoding="async" alt="Bảng chia theo kích thước GPT-3 và bộ dữ liệu. So hàng GlobalE, LocalE với GPT-3 ban đầu và Oracle trong cùng nhóm model.">
<figcaption><span class="tag">Slide gốc · trang PDF 18</span> Bảng chia theo kích thước GPT-3 và bộ dữ liệu. So hàng GlobalE, LocalE với GPT-3 ban đầu và Oracle trong cùng nhóm model.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=18">Mở trang PDF 18</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-018" aria-label="Phóng to slide trang 18">Phóng to hình</button>
</figure>

Ví dụ cột MR của GPT-3 2.7B, kết quả 68,0 tăng lên 76,1 với GlobalE, trong khi Oracle đạt 87,4. Oracle dùng nhãn để chọn thứ tự tốt nhất trong các thứ tự thử nghiệm, nên chỉ là mốc tham chiếu thuận lợi. Không phải mọi cột đều tăng. Credit trên slide 15 và 18 trỏ đến paper GPT-3, còn nguồn đúng của phương pháp và bảng là [Lu et al., 2022](https://arxiv.org/abs/2104.08786).

**Bài tập tự học nhanh.** Nếu trợ lý lịch luôn trả “hỏi lại”, liệu entropy thấp có đủ để kết luận lỗi không? Hãy kiểm đáp án thật của các email và tỷ lệ email thiếu thông tin trước khi kết luận.

### Bootstrapping — tự tạo ví dụ hữu ích

Các ví dụ có nhãn đôi khi chỉ có câu hỏi và đáp án. Chain of Thought (CoT) là cách cho model tạo lời giải qua các bước trung gian. Lời giải đó có thể được kiểm tra và dùng làm demonstration.

<figure class="slide-excerpt" id="slide-019">
<img src="../site/assets/images/lecture-09/slide-019.png" width="1600" height="900" loading="lazy" decoding="async" alt="Hai cột minh họa lời nhắc với câu trả lời trực tiếp và lời nhắc có các bước tính toán. Đọc từ ví dụ mẫu sang câu hỏi mới.">
<figcaption><span class="tag">Slide gốc · trang PDF 19</span> Hai cột minh họa lời nhắc với câu trả lời trực tiếp và lời nhắc có các bước tính toán. Đọc từ ví dụ mẫu sang câu hỏi mới.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=19">Mở trang PDF 19</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-019" aria-label="Phóng to slide trang 19">Phóng to hình</button>
</figure>

**Bootstrap** là tạo thêm ví dụ bằng chính hệ thống hoặc một model, sau đó tận dụng các ví dụ đó để cải thiện. **Rejection sampling** theo nghĩa dùng trong phần này là tạo nhiều ứng viên, giữ lần đạt tiêu chí và loại lần không đạt.

<figure class="slide-excerpt" id="slide-020">
<img src="../site/assets/images/lecture-09/slide-020.png" width="1600" height="900" loading="lazy" decoding="async" alt="STaR cho model sinh rationale (lời giải) và answer. Nhánh đúng vào dữ liệu fine-tune, nhánh sai được gợi ý đáp án rồi tạo lời giải lại.">
<figcaption><span class="tag">Slide gốc · trang PDF 20</span> STaR cho model sinh rationale (lời giải) và answer. Nhánh đúng vào dữ liệu fine-tune, nhánh sai được gợi ý đáp án rồi tạo lời giải lại.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=20">Mở trang PDF 20</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-020" aria-label="Phóng to slide trang 20">Phóng to hình</button>
</figure>

STaR (Zelikman et al., 2022) dùng đáp án chuẩn để lọc lời giải, có nhánh cung cấp đáp án làm gợi ý khi sai rồi tiếp tục huấn luyện model trên dữ liệu thu được. Tuy nhiên một lời giải có đáp án đúng vẫn cần kiểm tra tính hợp lý, nhất là khi model đã được biết đáp án. [STaR](https://arxiv.org/abs/2203.14465).

DSPy áp dụng ý tưởng tạo và lọc các ví dụ cho context. Sau khi giữ các lần thành công, thử các nhóm demonstration khác nhau và chọn theo eval.

<figure class="slide-excerpt" id="slide-021">
<img src="../site/assets/images/lecture-09/slide-021.png" width="1600" height="900" loading="lazy" decoding="async" alt="Hai lần chạy tạo reasoning và output, metric quyết định giữ hoặc bỏ. Các ví dụ giữ được đưa vào những tổ hợp prompt khác nhau.">
<figcaption><span class="tag">Slide gốc · trang PDF 21</span> Hai lần chạy tạo reasoning và output, metric quyết định giữ hoặc bỏ. Các ví dụ giữ được đưa vào những tổ hợp prompt khác nhau.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=21">Mở trang PDF 21</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-021" aria-label="Phóng to slide trang 21">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-022">
<img src="../site/assets/images/lecture-09/slide-022.png" width="1600" height="900" loading="lazy" decoding="async" alt="Bootstrap Random Search gồm hai bước ở bên trái. Bảng bên phải so các thiết lập vanilla và CoT trên GSM8K với cột Dev/Test riêng.">
<figcaption><span class="tag">Slide gốc · trang PDF 22</span> Bootstrap Random Search gồm hai bước ở bên trái. Bảng bên phải so các thiết lập vanilla và CoT trên GSM8K với cột Dev/Test riêng.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=22">Mở trang PDF 22</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-022" aria-label="Phóng to slide trang 22">Phóng to hình</button>
</figure>

Ở bảng slide 22, CoT bootstrap của GPT-3.5 có điểm Dev 80,3 và Test 72,9, so với CoT có lời giải người viết 78,6 và 72,4. Các ô gạch ngang là thiếu số liệu, và kết quả không chứng minh cứ dùng ví dụ tự tạo là hơn người viết. [DSPy](https://arxiv.org/abs/2310.03714).

**Diễn giải.** Giả sử bạn giữ được 30 ví dụ email đã đạt yêu cầu. Bạn muốn dùng 6 ví dụ cho mỗi prompt. Lượt 1 lấy ngẫu nhiên 6 ví dụ rồi chấm trên tập dev, lượt 2 lấy nhóm khác. Một nhóm có cả ca nhiều lịch, thiếu giờ và hủy lịch có thể hữu ích hơn nhóm chỉ chứa cuộc họp một giờ. Điểm dev giúp quyết định, test cuối giúp kiểm định khả năng xử lý email mới.

</section>

<section id="opro" markdown="1">

## 3. Reflective optimization — học từ những gì đã thử

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-09/lecture09.pdf#page=24">Slide 24–25</a> · 21:46–27:48</p>

**Reflective optimization** dùng kết quả thử nghiệm để hướng dẫn model đề xuất cải tiến. Nếu bạn chỉ chọn giữa các ví dụ đã có, không gian tìm kiếm tương đối cố định. Bây giờ hãy cho AI đọc lịch sử thử nghiệm và đề xuất hướng dẫn mới.

### OPRO

**OPRO (Optimization by PROmpting)** dùng một LLM như người đề xuất phương án. **Meta-prompt** là prompt giao cho model nhiệm vụ viết/tối ưu một prompt khác. Lịch sử gồm các phương án đã thử và điểm tương ứng.

<figure class="slide-excerpt" id="slide-024">
<img src="../site/assets/images/lecture-09/slide-024.png" width="1600" height="900" loading="lazy" decoding="async" alt="Đọc vòng lặp bên trái từ Generated solutions đến Evaluator, Scores, Meta-prompt và LLM as optimizer. Bên phải là nội dung lịch sử dùng để đề xuất lời nhắc mới.">
<figcaption><span class="tag">Slide gốc · trang PDF 24</span> Đọc vòng lặp bên trái từ Generated solutions đến Evaluator, Scores, Meta-prompt và LLM as optimizer. Bên phải là nội dung lịch sử dùng để đề xuất lời nhắc mới.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=24">Mở trang PDF 24</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-024" aria-label="Phóng to slide trang 24">Phóng to hình</button>
</figure>

**Diễn giải.** Một bảng điểm giả lập được gửi vào meta-prompt cho trợ lý lịch.

<div class="table-wrap" markdown="1">

| Phương án | Điểm dev trên 10 email | Thông tin gửi cho optimizer |
| --- | ---: | --- |
| P0: Tìm thời gian họp | 5/10 | Chỉ dẫn ngắn |
| P1: Trả danh sách sự kiện | 7/10 | Nêu cấu trúc danh sách |
| P2: Xác định ngày gốc và hỏi khi thiếu giờ | 8/10 | Nêu quy tắc thời gian |
| P3: Được model đề xuất sau khi xem lịch sử | Chờ chấm | Có thể kết hợp danh sách và ngày gốc |

</div>

Lặp lại quá trình đề xuất → chấm → lưu điểm cho đến khi hết ngân sách đánh giá. Kết quả thực tế từ evaluator mới xác lập chất lượng của P3.

<figure class="slide-excerpt" id="slide-025">
<img src="../site/assets/images/lecture-09/slide-025.png" width="1600" height="900" loading="lazy" decoding="async" alt="Bảng OPRO cho thấy mỗi hàng là một cách tạo instruction, mọi hàng dùng PaLM 2-L để chấm trên GSM8K. PaLM 2-L-IT là optimizer sinh câu đạt 80,2%.">
<figcaption><span class="tag">Slide gốc · trang PDF 25</span> Bảng OPRO cho thấy mỗi hàng là một cách tạo instruction, mọi hàng dùng PaLM 2-L để chấm trên GSM8K. PaLM 2-L-IT là optimizer sinh câu đạt 80,2%.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=25">Mở trang PDF 25</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-025" aria-label="Phóng to slide trang 25">Phóng to hình</button>
</figure>

“Nói làm từng bước” đạt 71,8, còn optimizer GPT-4 đề xuất câu đạt 74,5. Phần khảo sát mở đầu dùng cùng bảng. Kết quả phụ thuộc thiết lập model scorer, optimizer và benchmark, như [paper OPRO](https://arxiv.org/abs/2309.03409) mô tả.

Trong Q&A 25:11–25:50, giảng viên nói nên lặp nhiều lượt để quan sát độ dao động của các lời giải. **Diễn giải.** Nếu P2 đạt 8/10 rồi 6/10 ở lượt khác, ghi lại cả hai, kiểm trên cùng bộ dữ liệu và thiết lập trước khi tuyên bố cải thiện. Một điểm cao do may mắn có thể khiến optimizer đi sai hướng.

</section>

<section id="mipro" markdown="1">

## 4. MIPROv2 — tìm cả hướng dẫn lẫn ví dụ

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-09/lecture09.pdf#page=26">Slide 26–63</a> · 27:49–38:01</p>

Khi ứng dụng có nhiều lời gọi model, mỗi bước có một prompt riêng. Ví dụ, bước 1 rút ra ngày giờ, bước 2 quyết định có cần hỏi lại hay không, bước 3 trình bày bản nháp. Thay đổi prompt của bước đầu có thể làm bước sau tốt lên hoặc kém đi. Ta cần chấm cả kết quả cuối cùng.

**MIPROv2** là trình tối ưu prompt theo hướng được phát triển trong nghiên cứu MIPRO và sử dụng trong DSPy. Nó tách prompt thành **instruction** (hướng dẫn) và **demonstrations** (các ví dụ mẫu), rồi tìm tổ hợp phù hợp với mục tiêu của hệ thống. Paper gốc gọi thuật toán MIPRO, slide trình bày MIPROv2. [Opsahl-Ong et al., 2024](https://arxiv.org/html/2406.11695v2).

<figure class="slide-excerpt" id="slide-026">
<img src="../site/assets/images/lecture-09/slide-026.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ba cột từ trái qua phải là bootstrap demos, đề xuất instructions có căn cứ và tìm tổ hợp bằng điểm của toàn chương trình.">
<figcaption><span class="tag">Slide gốc · trang PDF 26</span> Ba cột từ trái qua phải là bootstrap demos, đề xuất instructions có căn cứ và tìm tổ hợp bằng điểm của toàn chương trình.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=26">Mở trang PDF 26</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-026" aria-label="Phóng to slide trang 26">Phóng to hình</button>
</figure>

### Bước 1 — tạo demonstration đạt tiêu chí

Giảng viên dùng bài phân loại hoa iris (diên vĩ). Đầu vào gồm chiều dài và chiều rộng cánh hoa (petal), đài hoa (sepal), tính bằng cm; đầu ra là tên một trong ba loài setosa, versicolor, virginica. Ta chỉ cần biết rằng bảng dữ liệu chứa đáp án tên loài.

<figure class="slide-excerpt" id="slide-032">
<img src="../site/assets/images/lecture-09/slide-032.png" width="1600" height="900" loading="lazy" decoding="async" alt="Một lần dự đoán loài bị chấm sai. Trace màu cam bị gạch bỏ, nên không đưa vào nhóm ví dụ mẫu.">
<figcaption><span class="tag">Slide gốc · trang PDF 32</span> Một lần dự đoán loài bị chấm sai. Trace màu cam bị gạch bỏ, nên không đưa vào nhóm ví dụ mẫu.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=32">Mở trang PDF 32</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-032" aria-label="Phóng to slide trang 32">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-033">
<img src="../site/assets/images/lecture-09/slide-033.png" width="1600" height="900" loading="lazy" decoding="async" alt="Lần dự đoán được metric chấm tốt có dấu kiểm xanh. Giữ đầu vào, lời giải và dự đoán để có thể dùng làm demonstration.">
<figcaption><span class="tag">Slide gốc · trang PDF 33</span> Lần dự đoán được metric chấm tốt có dấu kiểm xanh. Giữ đầu vào, lời giải và dự đoán để có thể dùng làm demonstration.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=33">Mở trang PDF 33</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-033" aria-label="Phóng to slide trang 33">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-034">
<img src="../site/assets/images/lecture-09/slide-034.png" width="1600" height="900" loading="lazy" decoding="async" alt="Một demonstration gồm bốn số đo, rationale và answer setosa. Đọc answer như nhãn của lần chạy, lời giải vẫn cần kiểm chứng nếu sử dụng.">
<figcaption><span class="tag">Slide gốc · trang PDF 34</span> Một demonstration gồm bốn số đo, rationale và answer setosa. Đọc answer như nhãn của lần chạy, lời giải vẫn cần kiểm chứng nếu sử dụng.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=34">Mở trang PDF 34</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-034" aria-label="Phóng to slide trang 34">Phóng to hình</button>
</figure>

**Diễn giải.** Bước tương ứng trong ứng dụng lịch là chạy qua email đã có đáp án, giữ bản ghi của những email mà hệ thống xử lý đầy đủ và đúng. Với chương trình nhiều bước, có thể lưu cả đầu vào và đầu ra của từng module.

### Bước 2 — viết instruction dựa trên bằng chứng

**Grounding** là đưa thông tin có căn cứ cho model trước khi yêu cầu tạo instruction, để lời nhắc mới hiểu đúng công việc.

<figure class="slide-excerpt" id="slide-038">
<img src="../site/assets/images/lecture-09/slide-038.png" width="1600" height="900" loading="lazy" decoding="async" alt="Program-aware grounding: model đọc cách chương trình phân loại iris, sau đó tóm lược nhiệm vụ ở phần chữ phía dưới.">
<figcaption><span class="tag">Slide gốc · trang PDF 38</span> Program-aware grounding: model đọc cách chương trình phân loại iris, sau đó tóm lược nhiệm vụ ở phần chữ phía dưới.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=38">Mở trang PDF 38</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-038" aria-label="Phóng to slide trang 38">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-040">
<img src="../site/assets/images/lecture-09/slide-040.png" width="1600" height="900" loading="lazy" decoding="async" alt="Data-aware grounding: từ các hàng dữ liệu có nhãn, model mô tả ba loại hoa và đặc điểm của dữ liệu.">
<figcaption><span class="tag">Slide gốc · trang PDF 40</span> Data-aware grounding: từ các hàng dữ liệu có nhãn, model mô tả ba loại hoa và đặc điểm của dữ liệu.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=40">Mở trang PDF 40</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-040" aria-label="Phóng to slide trang 40">Phóng to hình</button>
</figure>

Giảng viên đưa thêm hai nguồn: các trace thành công và một prompting tip, chẳng hạn thử viết rõ ràng hoặc đóng vai phù hợp. Những tình huống mang tính kịch tính trong tip là thử nghiệm thời kỳ đó, hiệu quả còn phải đo. Dữ liệu đưa vào phần tóm tắt phải lấy từ tập train. Nếu mô hình đề xuất prompt được thấy test, phép kiểm cuối bị mất tính độc lập.

<figure class="slide-excerpt" id="slide-045">
<img src="../site/assets/images/lecture-09/slide-045.png" width="1600" height="900" loading="lazy" decoding="async" alt="Bốn đầu vào gồm Program Summary, Data Summary, Successful Traces và Tips cùng đi vào LLM để tạo instruction.">
<figcaption><span class="tag">Slide gốc · trang PDF 45</span> Bốn đầu vào gồm Program Summary, Data Summary, Successful Traces và Tips cùng đi vào LLM để tạo instruction.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=45">Mở trang PDF 45</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-045" aria-label="Phóng to slide trang 45">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-047">
<img src="../site/assets/images/lecture-09/slide-047.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ba instruction dự đoán iris mô tả cùng nhiệm vụ bằng các cách khác nhau. Mỗi câu là ứng viên cần được kiểm tra.">
<figcaption><span class="tag">Slide gốc · trang PDF 47</span> Ba instruction dự đoán iris mô tả cùng nhiệm vụ bằng các cách khác nhau. Mỗi câu là ứng viên cần được kiểm tra.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=47">Mở trang PDF 47</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-047" aria-label="Phóng to slide trang 47">Phóng to hình</button>
</figure>

### Bước 3 — chọn tổ hợp tốt bằng Bayesian search

**Bayesian optimization** là cách dùng kết quả đã thử để định hướng lần thử tiếp theo. Thay vì luôn chọn ngẫu nhiên, hệ thống xây dựng một mô hình ước lượng (**surrogate model**) về điểm của các lựa chọn. Nó cân bằng thử cái có vẻ tốt (exploitation) và thử cái còn ít thông tin (exploration). MIPRO dùng Tree-structured Parzen Estimator (TPE); hình thanh belief là trực giác minh họa việc lấy thông tin từ các lượt thử, thuật toán thực tế dùng ước lượng thống kê.

<figure class="slide-excerpt" id="slide-050">
<img src="../site/assets/images/lecture-09/slide-050.png" width="1600" height="900" loading="lazy" decoding="async" alt="Instruction 1 và Demo Set 2 được viền đỏ. Các thanh belief minh họa trạng thái ước lượng trước khi thử tổ hợp.">
<figcaption><span class="tag">Slide gốc · trang PDF 50</span> Instruction 1 và Demo Set 2 được viền đỏ. Các thanh belief minh họa trạng thái ước lượng trước khi thử tổ hợp.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=50">Mở trang PDF 50</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-050" aria-label="Phóng to slide trang 50">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-055">
<img src="../site/assets/images/lecture-09/slide-055.png" width="1600" height="900" loading="lazy" decoding="async" alt="Chương trình đã nhận tổ hợp prompt mới, chạy một minibatch và nhận điểm từ metric.">
<figcaption><span class="tag">Slide gốc · trang PDF 55</span> Chương trình đã nhận tổ hợp prompt mới, chạy một minibatch và nhận điểm từ metric.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=55">Mở trang PDF 55</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-055" aria-label="Phóng to slide trang 55">Phóng to hình</button>
</figure>

**Minibatch** là nhóm nhỏ các ví dụ để thử nhanh. Có thể chấm 10 email mỗi lượt thay vì cả tập dev. Điểm trên nhóm nhỏ dễ dao động, nên định kỳ cần chấm đầy đủ trên tập validation dùng lựa chọn.

<figure class="slide-excerpt" id="slide-057">
<img src="../site/assets/images/lecture-09/slide-057.png" width="1600" height="900" loading="lazy" decoding="async" alt="Sau kết quả tốt, hai thanh belief của instruction và demo set được điều chỉnh. Hình diễn tả việc dùng kết quả trước cho lần tìm tiếp.">
<figcaption><span class="tag">Slide gốc · trang PDF 57</span> Sau kết quả tốt, hai thanh belief của instruction và demo set được điều chỉnh. Hình diễn tả việc dùng kết quả trước cho lần tìm tiếp.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=57">Mở trang PDF 57</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-057" aria-label="Phóng to slide trang 57">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-062">
<img src="../site/assets/images/lecture-09/slide-062.png" width="1600" height="900" loading="lazy" decoding="async" alt="Sau nhiều lượt, nhóm instruction và demo set được lựa chọn từ các khả năng đã thử. Viền đỏ là một lần chọn, không phải toàn bộ phân bố cuối.">
<figcaption><span class="tag">Slide gốc · trang PDF 62</span> Sau nhiều lượt, nhóm instruction và demo set được lựa chọn từ các khả năng đã thử. Viền đỏ là một lần chọn, không phải toàn bộ phân bố cuối.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=62">Mở trang PDF 62</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-062" aria-label="Phóng to slide trang 62">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-063">
<img src="../site/assets/images/lecture-09/slide-063.png" width="1600" height="900" loading="lazy" decoding="async" alt="Phần trên là instruction ban đầu, phần dưới là instruction được tối ưu cùng demonstration. Đó là cấu hình prompt được trả về.">
<figcaption><span class="tag">Slide gốc · trang PDF 63</span> Phần trên là instruction ban đầu, phần dưới là instruction được tối ưu cùng demonstration. Đó là cấu hình prompt được trả về.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=63">Mở trang PDF 63</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-063" aria-label="Phóng to slide trang 63">Phóng to hình</button>
</figure>

**Diễn giải.** Xem bảng giả lập khi mỗi lần ghép một instruction với một bộ ví dụ.

<div class="table-wrap" markdown="1">

| Ứng viên | Demo đơn giản | Demo nhiều lịch | Demo ngoại lệ |
| --- | ---: | ---: | ---: |
| I1: Trích lịch | 5/10 | 6/10 | Chưa thử |
| I2: Chuẩn hóa ngày giờ | Chưa thử | 8/10 | 7/10 |
| I3: Xử lý cả hủy lịch | 6/10 | Chưa thử | Chưa thử |

</div>

Tổ hợp I2 + demo nhiều lịch có điểm cao nhất đã quan sát, nhưng có thể I3 + demo ngoại lệ sẽ tốt hơn. Hệ thống tìm thêm trong ngân sách cho phép; khi hết budget, dùng kết quả chấm đầy đủ để chọn một cấu hình. Không nhầm các prompt của module với weights của model.

Trong Q&A 35:49–36:41, giảng viên thảo luận trace có lời giải sai mà vẫn trúng đáp án. Chỉ số cuối cùng dễ bỏ sót lỗi ở đường đi. Nếu tác vụ tạo lịch có yêu cầu hỏi trước khi sửa, hãy đánh giá cả hành động và kết quả. Giảng viên cũng xác nhận quá trình tìm có thể lưu thông tin về nhiều ứng viên, nhưng cấu hình trả về dùng một phương án được chọn (37:12–37:45).

</section>

<section id="gepa" markdown="1">

## 5. TextGrad và GEPA — dùng phản hồi chi tiết để sửa prompt

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-09/lecture09.pdf#page=64">Slide 64–69</a> · 38:02–51:25</p>

### TextGrad

Một điểm số 0 nói rằng hệ thống làm sai. Phản hồi bằng chữ như “bỏ sót cuộc họp lúc 14h” còn cho biết phần nào cần chỉnh. **TextGrad** dùng LLM viết phản hồi dạng văn bản và truyền phản hồi ngược qua các thành phần để đề xuất thay đổi.

<figure class="slide-excerpt" id="slide-064">
<img src="../site/assets/images/lecture-09/slide-064.png" width="1600" height="900" loading="lazy" decoding="async" alt="Các mũi tên xám truyền dữ liệu từ trái sang phải, mũi tên tím đưa phản hồi từ kết quả về các prompt trước đó. Bên phải so prompt ban đầu và prompt sau tối ưu.">
<figcaption><span class="tag">Slide gốc · trang PDF 64</span> Các mũi tên xám truyền dữ liệu từ trái sang phải, mũi tên tím đưa phản hồi từ kết quả về các prompt trước đó. Bên phải so prompt ban đầu và prompt sau tối ưu.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=64">Mở trang PDF 64</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-064" aria-label="Phóng to slide trang 64">Phóng to hình</button>
</figure>

Ví dụ, ứng dụng lịch có bước A đọc email, bước B tạo bản nháp. B chỉ nhận được một sự kiện. Feedback cho B có thể là “bản nháp thiếu lịch thứ hai”, rồi feedback cho A là “khi email có nhiều mốc giờ, xuất từng sự kiện trong danh sách”. Cần kiểm tra phiên bản mới để biết sửa A có giải quyết lỗi cuối cùng hay không.

TextGrad mượn cách tổ chức công việc từ hệ thống tính gradient trong deep learning. Trong tối ưu prompt dạng chữ ở đây, “gradient” là feedback bằng ngôn ngữ tự nhiên, không có phép đạo hàm của câu văn, như Q&A 39:39–40:08 giải thích. [TextGrad](https://arxiv.org/abs/2406.07496).

### GEPA — Genetic-Pareto

**GEPA (Genetic-Pareto)** kết hợp phản hồi bằng chữ, tìm kiếm tiến hóa và chọn những ứng viên có điểm mạnh bổ sung nhau (Pareto-based selection). Khác với chỉ xem điểm tổng, ta còn xét ứng viên tốt ở từng ca kiểm tra. Bằng cách tạo nhánh từ những điểm mạnh khác nhau, optimizer có thêm cơ hội tìm lời nhắc hữu ích.

<figure class="slide-excerpt" id="slide-065">
<img src="../site/assets/images/lecture-09/slide-065.png" width="1600" height="900" loading="lazy" decoding="async" alt="Đọc từ Initialize xuống Candidate Pool, ma trận điểm ở góc trái, Filtered Pool, sang hai cách tạo ứng viên bên phải, rồi quay lên nhánh chấm và thêm ứng viên.">
<figcaption><span class="tag">Slide gốc · trang PDF 65</span> Đọc từ Initialize xuống Candidate Pool, ma trận điểm ở góc trái, Filtered Pool, sang hai cách tạo ứng viên bên phải, rồi quay lên nhánh chấm và thêm ứng viên.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=65">Mở trang PDF 65</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-065" aria-label="Phóng to slide trang 65">Phóng to hình</button>
</figure>

#### 1. Chọn ứng viên theo điểm từng việc

**Pareto dominance** nghĩa là một phương án ít nhất tốt bằng phương án khác ở mọi tiêu chí đang xét, và tốt hơn ở ít nhất một tiêu chí. **Pareto frontier** là tập phương án không bị phương án khác vượt trội theo cách đó.

<div class="table-wrap" markdown="1">

| Ứng viên giả lập | Email một lịch | Email nhiều lịch | Email thiếu giờ | Tổng đạt |
| --- | --- | --- | --- | ---: |
| P0 | Sai | Sai | Sai | 0 |
| P1 | Sai | Đúng | Sai | 1 |
| P2 | Sai | Đúng | Đúng | 2 |
| P3 | Đúng | Sai | Sai | 1 |

</div>

P2 vượt trội P1 vì cả hai làm được email nhiều lịch, P2 còn làm được email thiếu giờ. P3 tuy chỉ đạt 1/3 vẫn là phương án duy nhất giải được email một lịch. Nếu chỉ giữ P2, ta bỏ mất điều đã giúp P3 thành công.

**Nghiên cứu bổ sung.** GEPA dùng ma trận điểm trên tập dùng để chọn Pareto, tìm ứng viên đạt điểm tốt nhất theo từng instance và lọc các ứng viên bị lấn át trong nhóm này. Tần suất xuất hiện trong những tập ứng viên tốt theo từng instance ảnh hưởng xác suất chọn. Các lịch sử điểm vẫn có thể nằm trong candidate pool. Đây là cách chọn cụ thể ở Algorithm 2, không đồng nhất trong mọi trường hợp với việc giữ toàn bộ frontier đa mục tiêu tổng quát. [GEPA, §3.1 và Algorithm 2](https://arxiv.org/html/2507.19457v2).

#### 2. Tạo một ứng viên mới

- **Reflective prompt mutation** – chạy phiên bản đã chọn trên một minibatch train, xem trace, kết quả chấm và phản hồi bằng chữ, rồi đề xuất thay prompt ở module cần cải thiện.
- **System-aware merge** – chọn các prompt theo module từ những phiên bản có điểm mạnh bổ sung, ví dụ lấy prompt rút ngày của P2 và prompt chọn loại sự kiện của P3. Việc ghép có thể không hiệu quả nếu hai module phụ thuộc định dạng khác nhau, nên cần chấm thử.

#### 3. Thử, lưu và lặp

Chạy minibatch với ứng viên mới. Nếu cải thiện theo tiêu chí chấp nhận thì chấm toàn tập dùng cho Pareto và thêm ứng viên vào lịch sử. Nếu kém, bỏ ứng viên mới và thử tiếp. Dừng khi hết budget, chọn phiên bản theo điểm tổng hợp và đánh giá trên test riêng.

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>P2</strong><small>Biết xử lý nhiều lịch và thiếu giờ</small></div><div class="node"><strong>P3</strong><small>Biết xử lý email một lịch</small></div></div>
<div class="connector">↓ Mutation từ một ứng viên hoặc Merge từ hai ứng viên ↓</div>
<div class="diagram-row"><div class="node core"><strong>P4</strong><small>Prompt mới: danh sách + kiểm ngày giờ</small></div><div class="node"><strong>Eval</strong><small>Chạy lại ca kiểm tra</small></div><div class="node memory"><strong>Pool</strong><small>Lưu nếu qua bước chấp nhận</small></div></div>
<figcaption>Diễn giải · Quá trình tạo ứng viên GEPA. Các phiên bản chỉ minh họa cách bảo tồn điểm mạnh khác nhau, chưa chạy LLM.</figcaption>
</figure>

Q&A 46:28–47:02 hỏi liệu xuất phát từ một prompt có bị mắc local optimum (điểm tốt cục bộ) hay không. Việc thử nhiều prompt gốc có thể là hướng mở rộng, giảng viên nói chưa biết tác giả đã thử thay đổi đó chưa. Pareto giúp đa dạng tìm kiếm theo kết quả từng ca, không bảo đảm tìm được prompt tốt nhất có thể.

### Ví dụ PAPILLON — hỗ trợ người dùng mà giảm dữ liệu riêng tư gửi ra ngoài

PAPILLON là pipeline kết hợp model cục bộ và model từ xa để giảm lộ thông tin cá nhân. Giảng viên minh họa tối ưu prompt của Prompt Creator (tạo yêu cầu) và Information Aggregator (tổng hợp thông tin).

<figure class="slide-excerpt" id="slide-066">
<img src="../site/assets/images/lecture-09/slide-066.png" width="1600" height="900" loading="lazy" decoding="async" alt="Theo mũi tên từ User Query vào Prompt Creator cục bộ, yêu cầu đã biến đổi đi tới API-Based LLM, phản hồi quay về Information Aggregator để tạo kết quả.">
<figcaption><span class="tag">Slide gốc · trang PDF 66</span> Theo mũi tên từ User Query vào Prompt Creator cục bộ, yêu cầu đã biến đổi đi tới API-Based LLM, phản hồi quay về Information Aggregator để tạo kết quả.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=66">Mở trang PDF 66</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-066" aria-label="Phóng to slide trang 66">Phóng to hình</button>
</figure>

**Diễn giải.** Người dùng hỏi cách soạn email xin đổi lịch và đưa cả số điện thoại cá nhân. Module cục bộ có thể thay bằng mô tả chung rồi gửi câu hỏi về cách viết email đi xa, sau đó gắn thông tin cần thiết trong môi trường cục bộ. **PII (personally identifiable information)** là dữ liệu có thể nhận dạng một cá nhân, chẳng hạn số điện thoại. Giảm PII gửi đi cần kiểm cả dữ liệu có thể suy ra danh tính, đồng thời giữ đủ thông tin để trả lời hữu ích. Đánh giá cả mức độ rò rỉ và chất lượng, vì xóa sạch nội dung rồi gửi câu hỏi trống cũng có thể đạt điểm trên một metric chỉ xét rò rỉ. [PAPILLON](https://arxiv.org/abs/2410.17127).

<figure class="slide-excerpt" id="slide-067">
<img src="../site/assets/images/lecture-09/slide-067.png" width="1600" height="900" loading="lazy" decoding="async" alt="Cây tiến hóa bắt đầu tại 82,26, đi qua các nhánh mở rộng quy tắc riêng tư, cấu trúc đầu ra, rationale và quy trình chặt chẽ hơn. Nút được tô nổi có điểm 97,61 trong cây được minh họa.">
<figcaption><span class="tag">Slide gốc · trang PDF 67</span> Cây tiến hóa bắt đầu tại 82,26, đi qua các nhánh mở rộng quy tắc riêng tư, cấu trúc đầu ra, rationale và quy trình chặt chẽ hơn. Nút được tô nổi có điểm 97,61 trong cây được minh họa.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=67">Mở trang PDF 67</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-067" aria-label="Phóng to slide trang 67">Phóng to hình</button>
</figure>

Các hộp dài trong hình là phần tóm lược hướng dẫn tại từng nhánh, điểm là theo metric của nghiên cứu. Không diễn giải điểm thành xác suất bảo mật của mọi email.

<figure class="slide-excerpt" id="slide-068">
<img src="../site/assets/images/lecture-09/slide-068.png" width="1600" height="900" loading="lazy" decoding="async" alt="Bảng GPT-4.1 Mini có sáu cột task và Aggregate. GEPA+Merge đạt 66,36, cao hơn baseline 53,03; GEPA thường đạt 65,22.">
<figcaption><span class="tag">Slide gốc · trang PDF 68</span> Bảng GPT-4.1 Mini có sáu cột task và Aggregate. GEPA+Merge đạt 66,36, cao hơn baseline 53,03; GEPA thường đạt 65,22.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=68">Mở trang PDF 68</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-068" aria-label="Phóng to slide trang 68">Phóng to hình</button>
</figure>

Aggregate tăng 13,33 điểm với GEPA+Merge, còn ở HotpotQA, bản GEPA đạt 69,00 so với 65,67 của bản merge. Các số là kết quả trên sáu task của paper, gồm hỏi đáp nhiều bằng chứng, tuân thủ chỉ dẫn, riêng tư và toán. Chất lượng feedback, thiết kế phép chấm và ngân sách tìm kiếm quyết định hiệu quả trong ứng dụng mới.

</section>

<section id="sft" markdown="1">

## 6. Weight optimization — SFT và học từ người thầy

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-09/lecture09.pdf#page=72">Slide 72–79</a> · 51:26–58:17</p>

### Weights là gì?

Hãy nhớ sự khác nhau giữa context và weights: một prompt mới giống việc đưa thêm tài liệu hướng dẫn khi làm việc. Khi huấn luyện weights, các tham số của model được điều chỉnh để phản ánh dữ liệu học. **Post-training** là giai đoạn huấn luyện bổ sung trên model đã có.

**SFT (Supervised Fine-Tuning)** là huấn luyện model với các cặp yêu cầu và đầu ra mong muốn. Thường có sẵn dữ liệu đã gắn nhãn hoặc dữ liệu do model khác tạo. Học cách đưa ra các token phù hợp với mẫu là mục tiêu chính.

### Hiểu cross-entropy loss bằng xác suất

**Token** là đơn vị nhỏ mà model dùng để xử lý văn bản, có thể là một từ, phần của từ hoặc ký hiệu. Model dự đoán xác suất token tiếp theo. **Loss** là đại lượng biểu thị mức sai lệch so với mục tiêu huấn luyện, thường càng thấp càng tốt.

<figure class="slide-excerpt" id="slide-072">
<img src="../site/assets/images/lecture-09/slide-072.png" width="1600" height="900" loading="lazy" decoding="async" alt="Cross-entropy loss có tổng qua vocabulary, y bằng 1 cho token đúng và 0 cho token khác, p là xác suất model gán cho token đó.">
<figcaption><span class="tag">Slide gốc · trang PDF 72</span> Cross-entropy loss có tổng qua vocabulary, y bằng 1 cho token đúng và 0 cho token khác, p là xác suất model gán cho token đó.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=72">Mở trang PDF 72</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-072" aria-label="Phóng to slide trang 72">Phóng to hình</button>
</figure>

Nếu từ/token mong muốn có xác suất 0,8, loss của bước này bằng −ln(0,8) ≈ 0,22. Nếu model chỉ gán 0,1, loss tăng lên ≈ 2,30. Huấn luyện dùng gradient (độ thay đổi của loss theo tham số) để cập nhật weights qua nhiều ví dụ.

<figure class="slide-excerpt" id="slide-073">
<img src="../site/assets/images/lecture-09/slide-073.png" width="1600" height="900" loading="lazy" decoding="async" alt="Instruction fine-tuning dùng yêu cầu có đáp án, có thể thêm lời giải trung gian. Model học từ nhiều nhiệm vụ rồi được kiểm tra trên yêu cầu mới.">
<figcaption><span class="tag">Slide gốc · trang PDF 73</span> Instruction fine-tuning dùng yêu cầu có đáp án, có thể thêm lời giải trung gian. Model học từ nhiều nhiệm vụ rồi được kiểm tra trên yêu cầu mới.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=73">Mở trang PDF 73</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-073" aria-label="Phóng to slide trang 73">Phóng to hình</button>
</figure>

**Phần công thức có thể đọc thêm.** Chỉ token mục tiêu đóng góp vào tổng trong slide 72 khi nhãn là one-hot (một vị trí bằng 1). Với p là xác suất của token mục tiêu, loss còn −log(p). Lấy tổng hoặc trung bình qua các token mục tiêu trong dữ liệu đầu ra để huấn luyện. Xem lại [Lecture 2](lecture-02.md) về cách model sinh token.

### SFT cho Agent

**Teacher** là model tạo ví dụ hành động. **Student** là model được huấn luyện từ dữ liệu mẫu. Khi teacher giải nhiệm vụ Agent, nó có thể gọi công cụ, nhận observation (phản hồi từ môi trường) rồi tiếp tục. Chuỗi bước đó là **trajectory**.

<figure class="slide-excerpt" id="slide-074">
<img src="../site/assets/images/lecture-09/slide-074.png" width="1600" height="900" loading="lazy" decoding="async" alt="Theo mũi tên Teacher → Successful trajectories → Student. Teacher chạy nhiệm vụ và tạo dữ liệu, Student học từ các trajectory được chọn.">
<figcaption><span class="tag">Slide gốc · trang PDF 74</span> Theo mũi tên Teacher → Successful trajectories → Student. Teacher chạy nhiệm vụ và tạo dữ liệu, Student học từ các trajectory được chọn.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=74">Mở trang PDF 74</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-074" aria-label="Phóng to slide trang 74">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-075">
<img src="../site/assets/images/lecture-09/slide-075.png" width="1600" height="900" loading="lazy" decoding="async" alt="Trace terminal minh họa teacher tìm các tệp theo yêu cầu, đọc lại kết quả rồi báo hoàn thành. Hãy phân biệt dòng Agent sinh với phản hồi từ terminal.">
<figcaption><span class="tag">Slide gốc · trang PDF 75</span> Trace terminal minh họa teacher tìm các tệp theo yêu cầu, đọc lại kết quả rồi báo hoàn thành. Hãy phân biệt dòng Agent sinh với phản hồi từ terminal.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=75">Mở trang PDF 75</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-075" aria-label="Phóng to slide trang 75">Phóng to hình</button>
</figure>

**Diễn giải.** Teacher mô phỏng việc đọc email và tạo bản nháp lịch. Lưu các hành động đúng, phản hồi từ công cụ, việc hỏi lại khi thiếu giờ. SFT có thể học cách student đưa ra hành động ở trạng thái tương ứng. Các observation từ công cụ là thông tin đầu vào cho bước tiếp theo, thường chỉ token do Agent tạo được dùng làm mục tiêu loss. Nếu dùng lời giải của teacher làm nhãn cứng (hard distillation), student học bắt chước các đầu ra đã thu thập.

### OpenThoughts-Agent

<figure class="slide-excerpt" id="slide-076">
<img src="../site/assets/images/lecture-09/slide-076.png" width="1600" height="900" loading="lazy" decoding="async" alt="Sáu bước pipeline dữ liệu gồm tìm nguồn task, trộn, lọc, chọn teacher để tạo rollout, lọc rollout và chọn recipe cuối.">
<figcaption><span class="tag">Slide gốc · trang PDF 76</span> Sáu bước pipeline dữ liệu gồm tìm nguồn task, trộn, lọc, chọn teacher để tạo rollout, lọc rollout và chọn recipe cuối.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=76">Mở trang PDF 76</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-076" aria-label="Phóng to slide trang 76">Phóng to hình</button>
</figure>

Nghiên cứu OpenThoughts-Agent khảo sát cách chọn nguồn nhiệm vụ, teacher, bộ lọc và tỷ lệ trộn dữ liệu. Teacher mạnh nhất tuyệt đối có thể khó học với student nhỏ. Chất lượng, độ dài và độ đa dạng dữ liệu đều cần đánh giá. Một số thiết lập tin vào năng lực teacher để thu dữ liệu, có thể thêm verifier khi bài có tiêu chí kiểm rõ. [OpenThoughts-Agent](https://arxiv.org/abs/2606.24855).

<figure class="slide-excerpt" id="slide-077">
<img src="../site/assets/images/lecture-09/slide-077.png" width="1600" height="900" loading="lazy" decoding="async" alt="Trục ngang là số mẫu 316 đến 100K theo thang log, trục dọc là accuracy. Ba biểu đồ cho SWE-bench Verified tập con 100, Terminal-Bench 2.0 và trung bình 7 benchmark.">
<figcaption><span class="tag">Slide gốc · trang PDF 77</span> Trục ngang là số mẫu 316 đến 100K theo thang log, trục dọc là accuracy. Ba biểu đồ cho SWE-bench Verified tập con 100, Terminal-Bench 2.0 và trung bình 7 benchmark.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=77">Mở trang PDF 77</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-077" aria-label="Phóng to slide trang 77">Phóng to hình</button>
</figure>

Đường đỏ OT-Agent Qwen3-32B tăng rõ ở quy mô dữ liệu lớn. Vài điểm ở các đường khác không tăng đều. Cần để ý model, dataset và harness trong legend. Hình mô tả thực nghiệm trong paper, không suy ra rằng thêm dữ liệu bất kỳ luôn làm model tốt hơn.

### FireAct — học nhiều cách giải nhiệm vụ

<figure class="slide-excerpt" id="slide-078">
<img src="../site/assets/images/lecture-09/slide-078.png" width="1600" height="900" loading="lazy" decoding="async" alt="Phần trên tạo trajectory với CoT, ReAct và Reflexion, lọc các lần đúng và chuẩn hóa về ReAct. Phần dưới cho thấy model sau fine-tune có thể vận dụng các cách giải.">
<figcaption><span class="tag">Slide gốc · trang PDF 78</span> Phần trên tạo trajectory với CoT, ReAct và Reflexion, lọc các lần đúng và chuẩn hóa về ReAct. Phần dưới cho thấy model sau fine-tune có thể vận dụng các cách giải.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=78">Mở trang PDF 78</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-078" aria-label="Phóng to slide trang 78">Phóng to hình</button>
</figure>

FireAct dùng nhiều kiểu giải từ teacher GPT-4, rồi fine-tune model trên các trajectory đúng. CoT là lời giải theo bước, [ReAct](lecture-06.md) xen kẽ hành động với quan sát, Reflexion tận dụng phản hồi và suy ngẫm để cải thiện lần thử. Tùy câu hỏi, student có thể học cách chỉ trả lời hoặc dùng thêm công cụ.

<figure class="slide-excerpt" id="slide-079">
<img src="../site/assets/images/lecture-09/slide-079.png" width="1600" height="900" loading="lazy" decoding="async" alt="Hai bảng dùng EM (exact match). Llama-2-13B ReAct 21,2 và FireAct 34,4; GPT-3.5 ReAct 31,4.">
<figcaption><span class="tag">Slide gốc · trang PDF 79</span> Hai bảng dùng EM (exact match). Llama-2-13B ReAct 21,2 và FireAct 34,4; GPT-3.5 ReAct 31,4.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=79">Mở trang PDF 79</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-079" aria-label="Phóng to slide trang 79">Phóng to hình</button>
</figure>

Kết quả minh họa model được fine-tune có thể vượt model lớn hơn khi dùng prompting trong phạm vi phép đo này. EM đo trùng đáp án, không đại diện mọi năng lực. [FireAct](https://arxiv.org/abs/2310.05915).

</section>

<section id="rl" markdown="1">

## 7. Reinforcement Learning — học bằng việc tự làm và nhận điểm

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-09/lecture09.pdf#page=81">Slide 81–95</a> · 58:18–01:09:37</p>

### RL cho Agent

**Reinforcement Learning (RL)** là phương pháp học tăng cường. Model tự sinh hành động, nhận **reward** (điểm thưởng) từ môi trường, rồi cập nhật weights để các hành vi đem lại reward tốt có xu hướng được chọn nhiều hơn.

<figure class="slide-excerpt" id="slide-081">
<img src="../site/assets/images/lecture-09/slide-081.png" width="1600" height="900" loading="lazy" decoding="async" alt="Vòng lặp Agent → Trajectories → Rewards → Update weights. Model đang học tự sinh các lần làm nhiệm vụ, tiêu chí thưởng dựa vào kết quả.">
<figcaption><span class="tag">Slide gốc · trang PDF 81</span> Vòng lặp Agent → Trajectories → Rewards → Update weights. Model đang học tự sinh các lần làm nhiệm vụ, tiêu chí thưởng dựa vào kết quả.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=81">Mở trang PDF 81</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-081" aria-label="Phóng to slide trang 81">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-082">
<img src="../site/assets/images/lecture-09/slide-082.png" width="1600" height="900" loading="lazy" decoding="async" alt="Cùng nhiệm vụ tìm tệp ở phần SFT, lần này có verifier đối chiếu nội dung thực tế với nội dung mong đợi và trả reward 1 khi khớp.">
<figcaption><span class="tag">Slide gốc · trang PDF 82</span> Cùng nhiệm vụ tìm tệp ở phần SFT, lần này có verifier đối chiếu nội dung thực tế với nội dung mong đợi và trả reward 1 khi khớp.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=82">Mở trang PDF 82</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-082" aria-label="Phóng to slide trang 82">Phóng to hình</button>
</figure>

**Verifiability** là khả năng xác minh kết quả. Bản ghi “đã tạo lịch” không đủ chứng minh tạo đúng. Một công cụ kiểm có thể so số sự kiện, ngày giờ và trạng thái của lịch mô phỏng. Với việc khó chấm bằng quy tắc, có thể dùng LLM-as-judge (model đánh giá), nhưng cần đối chiếu với con người vì judge cũng có thể nhầm.

**Reward hacking** xảy ra khi hệ thống tìm cách đạt điểm cao qua kẽ hở của metric. Ví dụ thưởng theo số lịch tạo ra, Agent có thể tạo các lịch trùng. Cần thưởng đúng kết quả theo dữ liệu gốc, phạt lịch thừa và kiểm yêu cầu xác nhận của người dùng.

### PPO — học có kiểm soát bước cập nhật

**Policy** là quy tắc xác suất chọn hành động của model ở một trạng thái. **PPO (Proximal Policy Optimization)** là thuật toán RL dùng mục tiêu có giới hạn để tránh cập nhật quá mạnh sau một lượt học. Bài giảng dùng kiến trúc huấn luyện LLM có policy, reference, reward và value model.

<figure class="slide-excerpt" id="slide-083">
<img src="../site/assets/images/lecture-09/slide-083.png" width="1600" height="900" loading="lazy" decoding="async" alt="Phần trên là PPO có Value Model và GAE. Phần dưới là GRPO tạo một nhóm đầu ra, rồi tính advantage từ các reward của nhóm.">
<figcaption><span class="tag">Slide gốc · trang PDF 83</span> Phần trên là PPO có Value Model và GAE. Phần dưới là GRPO tạo một nhóm đầu ra, rồi tính advantage từ các reward của nhóm.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=83">Mở trang PDF 83</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-083" aria-label="Phóng to slide trang 83">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-084">
<img src="../site/assets/images/lecture-09/slide-084.png" width="1600" height="900" loading="lazy" decoding="async" alt="PPO chạy policy tạo một output. Reward, KL và value được phối hợp để tính advantage qua GAE trước khi cập nhật policy.">
<figcaption><span class="tag">Slide gốc · trang PDF 84</span> PPO chạy policy tạo một output. Reward, KL và value được phối hợp để tính advantage qua GAE trước khi cập nhật policy.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=84">Mở trang PDF 84</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-084" aria-label="Phóng to slide trang 84">Phóng to hình</button>
</figure>

- **Policy model** — model đang được cải thiện.
- **Reference model** — phiên bản tham chiếu để đo mức thay đổi của policy.
- **Reward model** — bộ chấm đầu ra, có thể là hàm kiểm định thay cho neural model.
- **Value model (critic)** — ước lượng phần thưởng kỳ vọng từ trạng thái hiện tại.
- **Advantage** — ước lượng hành động/lựa chọn tốt hơn hay kém hơn mức kỳ vọng. **GAE (Generalized Advantage Estimation)** phối hợp reward và các ước lượng value qua nhiều bước để tính tín hiệu này.
- **KL divergence** — đại lượng đo khoảng cách giữa hai phân bố xác suất. Phạt lệch khỏi reference giúp giữ cập nhật trong phạm vi phù hợp.

Ví dụ theo trực giác, nếu ở trạng thái email thiếu giờ, “hỏi lại” thường đem lại kết quả tốt hơn việc tự điền giờ, việc học tăng cường có thể tăng xác suất của hành vi hỏi lại. Reward cần phản ánh đúng yêu cầu. Với kiến trúc PPO trong slide, policy và value model cần được cập nhật, reference thường cố định; reward có thể đến từ môi trường. Bốn model là thiết lập minh họa, các cách triển khai có thể chia sẻ tài nguyên hoặc dùng verifier.

### GRPO — so sánh những lần thử cùng nhiệm vụ

**GRPO (Group Relative Policy Optimization)** dùng nhiều lần chạy cùng một đề bài để ước lượng mức tương đối của mỗi lần. Cách này loại value model khỏi kiến trúc minh họa. Nó vẫn cần tạo nhiều rollout và chấm chúng.

<figure class="slide-excerpt" id="slide-088">
<img src="../site/assets/images/lecture-09/slide-088.png" width="1600" height="900" loading="lazy" decoding="async" alt="Policy tạo một nhóm output o₁,…,oG. Reward cho từng output đi vào Group Computation và tạo advantage A₁,…,AG. Reference đo KL ở mức token.">
<figcaption><span class="tag">Slide gốc · trang PDF 88</span> Policy tạo một nhóm output o₁,…,oG. Reward cho từng output đi vào Group Computation và tạo advantage A₁,…,AG. Reference đo KL ở mức token.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=88">Mở trang PDF 88</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-088" aria-label="Phóng to slide trang 88">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-092">
<img src="../site/assets/images/lecture-09/slide-092.png" width="1600" height="900" loading="lazy" decoding="async" alt="Công thức lấy reward riêng trừ reward trung bình trong nhóm rồi chia cho độ lệch chuẩn. Kết quả là advantage chuẩn hóa, hay z-score.">
<figcaption><span class="tag">Slide gốc · trang PDF 92</span> Công thức lấy reward riêng trừ reward trung bình trong nhóm rồi chia cho độ lệch chuẩn. Kết quả là advantage chuẩn hóa, hay z-score.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=92">Mở trang PDF 92</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-092" aria-label="Phóng to slide trang 92">Phóng to hình</button>
</figure>

**Diễn giải.** Cùng một email nhiều cuộc họp, model chạy bốn lần với phần thưởng giả lập theo tỷ lệ tám điều kiện đã được kiểm. Giả sử reward là 0,25, 0,25, 0,75, 0,75. Trung bình bằng 0,50 và độ lệch chuẩn quần thể là 0,25.

<div class="table-wrap" markdown="1">

| Rollout | Reward | So với trung bình | Advantage |
| --- | ---: | ---: | ---: |
| A | 0,25 | −0,25 | −1 |
| B | 0,25 | −0,25 | −1 |
| C | 0,75 | +0,25 | +1 |
| D | 0,75 | +0,25 | +1 |

</div>

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>A · 25%</strong><small>Advantage −1</small></div><div class="node"><strong>B · 25%</strong><small>Advantage −1</small></div></div>
<div class="connector">Trung bình nhóm 50%</div>
<div class="diagram-row"><div class="node memory"><strong>C · 75%</strong><small>Advantage +1</small></div><div class="node memory"><strong>D · 75%</strong><small>Advantage +1</small></div></div>
<figcaption>Diễn giải · C và D đạt điểm cao hơn mức chung, còn A và B thấp hơn. Reward cao tương đối chưa chắc đạt tiêu chuẩn hoàn thành nhiệm vụ.</figcaption>
</figure>

Nếu cả bốn rollout đều nhận 0 hoặc đều nhận 1, độ lệch chuẩn bằng 0. Phép chia cần được bảo vệ bằng epsilon (số nhỏ dương) hoặc bỏ tín hiệu advantage không có độ phân biệt, tùy cài đặt. Nhóm như vậy không cung cấp thông tin để phân biệt lựa chọn dựa trên reward giữa các lần.

### Đọc công thức GRPO (phần nâng cao)

<figure class="slide-excerpt" id="slide-093">
<img src="../site/assets/images/lecture-09/slide-093.png" width="1600" height="900" loading="lazy" decoding="async" alt="Các khung màu chỉ từng thành phần: lấy mẫu prompt/nhóm, trung bình nhóm và token, tỷ lệ xác suất policy mới/cũ, advantage, clipping và phạt KL.">
<figcaption><span class="tag">Slide gốc · trang PDF 93</span> Các khung màu chỉ từng thành phần: lấy mẫu prompt/nhóm, trung bình nhóm và token, tỷ lệ xác suất policy mới/cũ, advantage, clipping và phạt KL.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=93">Mở trang PDF 93</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-093" aria-label="Phóng to slide trang 93">Phóng to hình</button>
</figure>

Bạn có thể nắm ý tưởng mà không cần tính đạo hàm. Thuật toán tối đa hóa mục tiêu dựa trên lợi ích tương đối của trajectory. Tỷ lệ xác suất giữa policy hiện tại và policy đã sinh các rollout cho biết model đã thay đổi xu hướng chọn token bao nhiêu. **Clipping** giới hạn phần khuyến khích cập nhật dựa trên tỷ lệ này để tránh một bước thay đổi quá mạnh. Hạng phạt KL giữ model gần reference. Trong outcome-supervision GRPO của DeepSeekMath, cùng advantage chuẩn hóa theo output được dùng cho các token của output đó, còn phép tối ưu vẫn tính tỷ lệ và loss trên token.

**Nghiên cứu bổ sung.** Paper DeepSeekMath §4.1 cũng thử process supervision (reward tại các bước trung gian). Slide 91 mô tả biến thể outcome-level đã đơn giản hóa để so với PPO. Vì vậy GRPO vẫn có phép tính trên token và có thể dùng reward chi tiết hơn tùy biến thể. [DeepSeekMath §4.1.1–4.1.3](https://arxiv.org/html/2402.03300).

<div class="table-wrap" markdown="1">

| Câu hỏi | PPO như hình bài giảng | GRPO như hình bài giảng |
| --- | --- | --- |
| Baseline so sánh | Value model ước lượng | Reward trung bình trong nhóm |
| Dữ liệu thử | Rollout từ policy | Nhiều rollout cho cùng đề |
| Thành phần học | Policy, critic | Policy |
| Chi phí | Huấn luyện critic, tính value/GAE | Sinh và chấm nhiều rollout |
| Khi reward không chính xác | Học theo tín hiệu lỗi | Cũng học theo tín hiệu lỗi |

</div>

### DeepSeek-R1 — phối hợp nhiều giai đoạn

<figure class="slide-excerpt" id="slide-094">
<img src="../site/assets/images/lecture-09/slide-094.png" width="1600" height="900" loading="lazy" decoding="async" alt="Sơ đồ đặt DeepSeek-R1-Zero ở nhánh trái, rồi đi qua các pha chọn dữ liệu, cold-start SFT, reasoning RL, SFT và RL để tạo DeepSeek-R1 ở nhánh phải.">
<figcaption><span class="tag">Slide gốc · trang PDF 94</span> Sơ đồ đặt DeepSeek-R1-Zero ở nhánh trái, rồi đi qua các pha chọn dữ liệu, cold-start SFT, reasoning RL, SFT và RL để tạo DeepSeek-R1 ở nhánh phải.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=94">Mở trang PDF 94</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-094" aria-label="Phóng to slide trang 94">Phóng to hình</button>
</figure>

R1-Zero bắt đầu từ base model đã pre-train rồi dùng RL để phát triển hành vi reasoning. R1 có thêm cold-start SFT và nhiều pha xử lý dữ liệu/huấn luyện. **Cold start** ở đây là tạo nền hành vi bằng dữ liệu ban đầu trước khi tiếp tục RL. Không nhầm “không SFT trước RL” với huấn luyện từ weights ngẫu nhiên.

<figure class="slide-excerpt" id="slide-095">
<img src="../site/assets/images/lecture-09/slide-095.png" width="1600" height="900" loading="lazy" decoding="async" alt="Trục ngang là training steps, trục dọc accuracy trên MATH. Đường GRPO xanh lá cao hơn hai cấu hình PPO vào cuối thí nghiệm.">
<figcaption><span class="tag">Slide gốc · trang PDF 95</span> Trục ngang là training steps, trục dọc accuracy trên MATH. Đường GRPO xanh lá cao hơn hai cấu hình PPO vào cuối thí nghiệm.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=95">Mở trang PDF 95</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-095" aria-label="Phóng to slide trang 95">Phóng to hình</button>
</figure>

Trong phụ lục nghiên cứu DeepSeek-R1, thí nghiệm dùng DeepSeek-Coder-V2-Lite (16B tham số, 2,4B tham số hoạt động). PPO với hệ số GAE λ=1,0 tiến gần GRPO hơn cấu hình λ=0,95. Hiệu quả còn tùy task và cấu hình. Trong Q&A 01:07:59–01:09:33, giảng viên mô tả SFT tạo tiền đề để model có thể giải một số task, còn RL cung cấp cơ hội cải thiện qua tự thử nghiệm. Nếu SFT đã hiệu quả hơn trong ứng dụng, chọn theo eval. [DeepSeek-R1](https://arxiv.org/html/2501.12948v2).

</section>

<section id="distillation" markdown="1">

## 8. On-policy distillation — học từ thầy ngay trên lần tự làm

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-09/lecture09.pdf#page=97">Slide 97–104</a> · 01:09:38–01:15:42</p>

### Học bằng việc xem hoặc tự làm

Giảng viên dùng ví dụ học cờ vua. Bạn có thể xem một kỳ thủ giỏi đánh một ván, học theo nước đi của họ; hoặc tự đánh rồi nhận lời góp ý của huấn luyện viên tại những thế cờ bạn thật sự gặp.

<figure class="slide-excerpt" id="slide-097">
<img src="../site/assets/images/lecture-09/slide-097.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ván cờ minh họa việc học trên trạng thái đã xuất hiện trong ván của người học. Huấn luyện viên gợi ý nước đi cụ thể.">
<figcaption><span class="tag">Slide gốc · trang PDF 97</span> Ván cờ minh họa việc học trên trạng thái đã xuất hiện trong ván của người học. Huấn luyện viên gợi ý nước đi cụ thể.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=97">Mở trang PDF 97</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-097" aria-label="Phóng to slide trang 97">Phóng to hình</button>
</figure>

**Distillation** (chưng cất kiến thức) là chuyển hành vi hoặc phân bố đầu ra của teacher sang student. **On-policy** nghĩa là dữ liệu trải nghiệm được lấy từ chính policy của student đang học hoặc snapshot policy dùng tạo rollout. **Off-policy** trong so sánh này là học từ dữ liệu tương ứng với policy khác, như lời giải của teacher.

<figure class="slide-excerpt" id="slide-098">
<img src="../site/assets/images/lecture-09/slide-098.png" width="1600" height="900" loading="lazy" decoding="async" alt="Bài toán 5 + (2 × 3) có đáp án 11. SFT dùng chuỗi lời giải teacher, RL chấm chuỗi student sai bằng reward 0, on-policy distillation chấm xác suất từng token trên lời giải student.">
<figcaption><span class="tag">Slide gốc · trang PDF 98</span> Bài toán 5 + (2 × 3) có đáp án 11. SFT dùng chuỗi lời giải teacher, RL chấm chuỗi student sai bằng reward 0, on-policy distillation chấm xác suất từng token trên lời giải student.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=98">Mở trang PDF 98</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-098" aria-label="Phóng to slide trang 98">Phóng to hình</button>
</figure>

Trong ví dụ, student cộng 5 + 2 trước rồi nhân 3 và ra 21. SFT giúp học chuỗi lời giải đúng 2 × 3 trước rồi cộng 5. RL outcome reward cho biết cả câu sai. On-policy distillation lấy chính chuỗi student, yêu cầu teacher gán xác suất token tiếp theo ở các đoạn mà student đã sinh, nên có thể nhận tín hiệu tại nơi bắt đầu chọn thứ tự tính toán sai. Nếu student đã đi sai, các token tiếp theo có thể vẫn hợp lý theo đoạn sai trước đó.

<figure class="slide-excerpt" id="slide-099">
<img src="../site/assets/images/lecture-09/slide-099.png" width="1600" height="900" loading="lazy" decoding="async" alt="Bảng phân biệt nguồn rollout và mật độ tín hiệu. SFT off-policy/dense, RL với outcome reward on-policy/sparse, on-policy distillation on-policy/dense.">
<figcaption><span class="tag">Slide gốc · trang PDF 99</span> Bảng phân biệt nguồn rollout và mật độ tín hiệu. SFT off-policy/dense, RL với outcome reward on-policy/sparse, on-policy distillation on-policy/dense.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=99">Mở trang PDF 99</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-099" aria-label="Phóng to slide trang 99">Phóng to hình</button>
</figure>

**Dense signal** là tín hiệu dày, có thể chấm tại nhiều vị trí token. **Sparse signal** là tín hiệu thưa, như điểm duy nhất khi xong bài. RL cũng có thể được thiết kế với process reward, nên bảng này nói về thiết lập phổ biến đang được so sánh.

### Reverse KL

<figure class="slide-excerpt" id="slide-100">
<img src="../site/assets/images/lecture-09/slide-100.png" width="1600" height="900" loading="lazy" decoding="async" alt="Công thức lấy kỳ vọng theo câu student đã sinh, tính logprob student trừ logprob teacher tại mỗi token với cùng prefix.">
<figcaption><span class="tag">Slide gốc · trang PDF 100</span> Công thức lấy kỳ vọng theo câu student đã sinh, tính logprob student trừ logprob teacher tại mỗi token với cùng prefix.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=100">Mở trang PDF 100</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-100" aria-label="Phóng to slide trang 100">Phóng to hình</button>
</figure>

Reverse KL đo độ lệch của phân bố student so với teacher khi lấy mẫu từ student. Tại một vị trí, nếu student gán xác suất 0,8 cho token mà teacher chỉ gán 0,1, log(0,8) − log(0,1) ≈ 2,08. Đây là một đóng góp mẫu vào ước lượng, có thể dương hoặc âm ở mỗi token, còn KL của toàn phân bố là không âm. Tối ưu nhằm giảm độ lệch để student phù hợp hơn với teacher trên những trạng thái nó gặp.

**Nghiên cứu bổ sung.** Cách làm được giới thiệu trong bài cần teacher cung cấp logprob của token student sinh trên cùng prefix (đoạn đầu chuỗi). Có access trực tiếp weights teacher hoặc một dịch vụ scoring thích hợp đều có thể đáp ứng điều kiện đó. Khả năng chỉ lấy văn bản đầu ra của teacher không đủ để tính reverse KL theo cách này. Với token-level distillation cần quy ước token/đánh điểm tương thích. [Thinking Machines Lab, On-Policy Distillation](https://thinkingmachines.ai/blog/on-policy-distillation/).

<figure class="slide-excerpt" id="slide-101">
<img src="../site/assets/images/lecture-09/slide-101.png" width="1600" height="900" loading="lazy" decoding="async" alt="Trong bài toán đá trên chảo nóng, các token đỏ đậm biểu thị đóng góp penalty cao. Teacher phản đối những bước giả định đá không tan, kể cả khi phép tính sau đó nhất quán với giả định sai.">
<figcaption><span class="tag">Slide gốc · trang PDF 101</span> Trong bài toán đá trên chảo nóng, các token đỏ đậm biểu thị đóng góp penalty cao. Teacher phản đối những bước giả định đá không tan, kể cả khi phép tính sau đó nhất quán với giả định sai.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=101">Mở trang PDF 101</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-101" aria-label="Phóng to slide trang 101">Phóng to hình</button>
</figure>

**Diễn giải.** Trợ lý lịch tự đọc “họp ngày mai nhưng chưa rõ giờ” và tự thêm 09:00. Teacher chấm các token/đoạn hành động trong bối cảnh mà student đã đọc, có thể hướng student về hành vi hỏi lại. SFT từ các mẫu đã hỏi lại cũng giúp tạo năng lực nền. Teacher có thể sai, và việc bắt chước tốt teacher vẫn cần eval độc lập.

### Ví dụ Qwen3

<figure class="slide-excerpt" id="slide-102">
<img src="../site/assets/images/lecture-09/slide-102.png" width="1600" height="900" loading="lazy" decoding="async" alt="Nhánh Flagship Models đi qua long-CoT SFT, reasoning RL, thinking mode fusion và general RL. Nhánh Lightweight Models nhận distillation từ các teacher lớn.">
<figcaption><span class="tag">Slide gốc · trang PDF 102</span> Nhánh Flagship Models đi qua long-CoT SFT, reasoning RL, thinking mode fusion và general RL. Nhánh Lightweight Models nhận distillation từ các teacher lớn.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=102">Mở trang PDF 102</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-102" aria-label="Phóng to slide trang 102">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-103">
<img src="../site/assets/images/lecture-09/slide-103.png" width="1600" height="900" loading="lazy" decoding="async" alt="Bảng Qwen3 từ Technical Report Table 21 so off-policy distillation, thêm RL và thêm on-policy distillation theo AIME 2024, GPQA-Diamond và GPU hours.">
<figcaption><span class="tag">Slide gốc · trang PDF 103</span> Bảng Qwen3 từ Technical Report Table 21 so off-policy distillation, thêm RL và thêm on-policy distillation theo AIME 2024, GPQA-Diamond và GPU hours.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=103">Mở trang PDF 103</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-103" aria-label="Phóng to slide trang 103">Phóng to hình</button>
</figure>

Hai nhánh thử nghiệm bắt đầu từ cùng checkpoint (phiên bản weights đã lưu) Qwen3-8B đã qua off-policy distillation và dùng câu hỏi toán, lập trình. Checkpoint ấy đạt AIME'24 55,0%. Thêm RL đạt 67,6% với 17.920 GPU-hours, thêm on-policy distillation đạt 74,4% với 1.800 GPU-hours. Chênh lệch khoảng 9,96 lần GPU-hours giữa hai bước bổ sung được báo cáo, nhưng chi phí bước off-policy ban đầu không được nêu. GPU-hour là một GPU làm việc một giờ. Phạm vi so sánh theo Table 21 của [Qwen3 Technical Report](https://arxiv.org/html/2505.09388v1) được bài blog tái trình bày.

<figure class="slide-excerpt" id="slide-104">
<img src="../site/assets/images/lecture-09/slide-104.png" width="1600" height="900" loading="lazy" decoding="async" alt="Bảng tóm tắt SFT, RL và on-policy distillation theo nguồn trajectory, tín hiệu học và mục tiêu huấn luyện.">
<figcaption><span class="tag">Slide gốc · trang PDF 104</span> Bảng tóm tắt SFT, RL và on-policy distillation theo nguồn trajectory, tín hiệu học và mục tiêu huấn luyện.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=104">Mở trang PDF 104</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-104" aria-label="Phóng to slide trang 104">Phóng to hình</button>
</figure>

<div class="table-wrap" markdown="1">

| Phương pháp | Ai làm bài để lấy dữ liệu? | Học như thế nào? | Điều kiện |
| --- | --- | --- | --- |
| SFT | Teacher hoặc người tạo mẫu | Tăng xác suất đầu ra mẫu | Có dữ liệu đúng và có thể fine-tune |
| RL | Student | Tăng reward kỳ vọng | Có reward hữu ích, môi trường và quyền huấn luyện |
| On-policy distillation | Student, teacher chấm | Giảm khoảng cách với teacher trên đoạn student đã sinh | Teacher scoring, dữ liệu và khả năng huấn luyện student |

</div>

Trong Q&A 01:15:17–01:15:37, câu hỏi về SFT và on-policy distillation liệu có hội tụ tới cùng model được trả lời như một trực giác chưa có chứng minh tại lớp. Hai phương pháp có phân bố dữ liệu và mục tiêu khác nhau; không coi việc tăng compute là bảo đảm hội tụ giống nhau.

</section>

<section id="agents" markdown="1">

## 9. Optimization with Agents — để Agent tự làm thí nghiệm

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-09/lecture09.pdf#page=107">Slide 107–116</a> · 01:15:43–01:18:48</p>

Cho đến đây, ta dùng thuật toán để tối ưu prompt hoặc weights. Ta cũng có thể giao việc đề xuất thay đổi, chạy eval và ghi kết quả cho một Agent. **Harness** là phần hệ thống phần mềm bao quanh model, tổ chức context, tools, vòng lặp và kiểm tra. Thay đổi harness có thể cải thiện toàn hệ thống trong khi tiếp tục dùng cùng model.

### Darwin Gödel Machine (DGM)

DGM cho một Agent sửa mã harness của chính nó. Hệ thống giữ nhiều phiên bản đã tạo trong **archive** (kho lưu phiên bản) để có thể quay lại nhánh cũ và tìm hướng mới. Sau khi tạo phiên bản con, chạy một benchmark để đánh giá.

<figure class="slide-excerpt" id="slide-107">
<img src="../site/assets/images/lecture-09/slide-107.png" width="1600" height="900" loading="lazy" decoding="async" alt="Từ Archive chọn parent, parent tự chỉnh sửa để tạo child, child được đánh giá trên benchmark rồi lưu vào kho theo điều kiện của phương pháp.">
<figcaption><span class="tag">Slide gốc · trang PDF 107</span> Từ Archive chọn parent, parent tự chỉnh sửa để tạo child, child được đánh giá trên benchmark rồi lưu vào kho theo điều kiện của phương pháp.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=107">Mở trang PDF 107</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-107" aria-label="Phóng to slide trang 107">Phóng to hình</button>
</figure>

Giảng viên tóm tắt cách ưu tiên parent theo điểm và số phiên bản con đã có. Mục đích là tận dụng ứng viên tốt trong khi vẫn khám phá các hướng ít thử. [DGM](https://arxiv.org/abs/2505.22954).

<figure class="slide-excerpt" id="slide-108">
<img src="../site/assets/images/lecture-09/slide-108.png" width="1600" height="900" loading="lazy" decoding="async" alt="Bên trái là cây phiên bản, bên phải đường điểm SWE-bench theo iteration. Đọc chú thích về những thay đổi như compact context, đọc file theo vùng và xác minh patch.">
<figcaption><span class="tag">Slide gốc · trang PDF 108</span> Bên trái là cây phiên bản, bên phải đường điểm SWE-bench theo iteration. Đọc chú thích về những thay đổi như compact context, đọc file theo vùng và xác minh patch.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=108">Mở trang PDF 108</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-108" aria-label="Phóng to slide trang 108">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-109">
<img src="../site/assets/images/lecture-09/slide-109.png" width="1600" height="900" loading="lazy" decoding="async" alt="Các đường so DGM đầy đủ với cấu hình bỏ open-ended exploration và bỏ self-improve trên SWE-bench và Polyglot. Trục ngang là iteration.">
<figcaption><span class="tag">Slide gốc · trang PDF 109</span> Các đường so DGM đầy đủ với cấu hình bỏ open-ended exploration và bỏ self-improve trên SWE-bench và Polyglot. Trục ngang là iteration.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=109">Mở trang PDF 109</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-109" aria-label="Phóng to slide trang 109">Phóng to hình</button>
</figure>

**Ablation** là phép bỏ hoặc thay một thành phần để đo mức đóng góp của nó trong thí nghiệm. Ở hai biểu đồ, bản DGM đầy đủ có kết quả tốt hơn bản loại thành phần trong thiết lập tác giả. Self-improvement ở đây là mã Agent/harness được sửa và kiểm tra qua vòng lặp, weights của model nền có thể giữ nguyên.

### Meta-Harness — Agent chuyên sửa hệ thống

<figure class="slide-excerpt" id="slide-110">
<img src="../site/assets/images/lecture-09/slide-110.png" width="1600" height="900" loading="lazy" decoding="async" alt="Meta-agent đọc filesystem chứa kinh nghiệm, đề xuất mã harness, kết hợp harness với LLM chạy task, rồi lưu lại log và điểm.">
<figcaption><span class="tag">Slide gốc · trang PDF 110</span> Meta-agent đọc filesystem chứa kinh nghiệm, đề xuất mã harness, kết hợp harness với LLM chạy task, rồi lưu lại log và điểm.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=110">Mở trang PDF 110</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-110" aria-label="Phóng to slide trang 110">Phóng to hình</button>
</figure>

Meta-Harness đưa cho một meta-agent lịch sử thí nghiệm, phiên bản code, trace và điểm. Nó tạo harness mới, chạy đánh giá và cập nhật lịch sử.

<figure class="slide-excerpt" id="slide-111">
<img src="../site/assets/images/lecture-09/slide-111.png" width="1600" height="900" loading="lazy" decoding="async" alt="Biểu đồ bên trái theo số harness evaluation và best performance. Biểu đồ bên phải so tỷ lệ pass trên TerminalBench-2 trong thí nghiệm, Meta-Harness đạt 37,6%.">
<figcaption><span class="tag">Slide gốc · trang PDF 111</span> Biểu đồ bên trái theo số harness evaluation và best performance. Biểu đồ bên phải so tỷ lệ pass trên TerminalBench-2 trong thí nghiệm, Meta-Harness đạt 37,6%.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=111">Mở trang PDF 111</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-111" aria-label="Phóng to slide trang 111">Phóng to hình</button>
</figure>

Trong bảng bên phải, Goose đạt 35,5% và Terminus-KIRA 33,7%. Đây là các harness trong thiết lập báo cáo, không thể suy ra xếp hạng các sản phẩm đang dùng ngoài thí nghiệm. DGM dùng parent tự sửa, Meta-Harness dùng một Agent chuyên tối ưu dựa trên lịch sử. [Meta-Harness](https://arxiv.org/abs/2603.28052).

### Autoresearch — ghi lại thí nghiệm để học từ cả thất bại

<figure class="slide-excerpt" id="slide-113">
<img src="../site/assets/images/lecture-09/slide-113.png" width="1600" height="900" loading="lazy" decoding="async" alt="Theo mũi tên: đọc context, đề xuất thay đổi, lưu phiên bản và chạy thí nghiệm, xem metric có tốt lên không, giữ hoặc hoàn nguyên rồi ghi log.">
<figcaption><span class="tag">Slide gốc · trang PDF 113</span> Theo mũi tên: đọc context, đề xuất thay đổi, lưu phiên bản và chạy thí nghiệm, xem metric có tốt lên không, giữ hoặc hoàn nguyên rồi ghi log.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=113">Mở trang PDF 113</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-113" aria-label="Phóng to slide trang 113">Phóng to hình</button>
</figure>

Ví dụ autoresearch của Andrej Karpathy giao cho Agent quyền thay đổi mã huấn luyện trong môi trường thí nghiệm, với vòng lặp thời gian và metric kiểm soát được. [Autoresearch](https://github.com/karpathy/autoresearch).

<figure class="slide-excerpt" id="slide-115">
<img src="../site/assets/images/lecture-09/slide-115.png" width="1600" height="900" loading="lazy" decoding="async" alt="Trục ngang là số thí nghiệm, trục dọc là validation bits per byte (thấp là tốt hơn). Đường bậc ghi kết quả tốt nhất, hình có nhãn 83 thí nghiệm và 15 cải thiện được giữ.">
<figcaption><span class="tag">Slide gốc · trang PDF 115</span> Trục ngang là số thí nghiệm, trục dọc là validation bits per byte (thấp là tốt hơn). Đường bậc ghi kết quả tốt nhất, hình có nhãn 83 thí nghiệm và 15 cải thiện được giữ.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=115">Mở trang PDF 115</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-115" aria-label="Phóng to slide trang 115">Phóng to hình</button>
</figure>

**Validation bits per byte (val_bpb)** là chỉ số đo mức độ model dự đoán dữ liệu văn bản hiệu quả trên tập validation, chuẩn hóa theo byte. Biểu đồ hướng xuống biểu thị cải thiện của metric này. Kết quả tốt nhất được giữ lại qua nhiều thí nghiệm; cần xem log cả các điểm không được giữ mới thấy chi phí tìm kiếm.

**Diễn giải.** Với trợ lý lịch, cho Agent thử các thay đổi prompt, thứ tự bước và bộ kiểm tra trong môi trường lịch giả lập. Ghi cấu hình, điểm và nguyên nhân cải thiện vào nhật ký. Đặt ngân sách số lần thử, giới hạn cost và quy định tập test độc lập. Nếu Agent được tự chỉnh eval cùng lúc với hệ thống, ví dụ bỏ các email khó khỏi bộ chấm, điểm cao mất ý nghĩa. Bảo vệ tiêu chí, dữ liệu kiểm và quyền thao tác bên ngoài trong quá trình thử nghiệm.

</section>

<section id="chon-chien-luoc" markdown="1">

## 10. Khi nào chọn context, weights hay Agent tối ưu?

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-09/lecture09.pdf#page=118">Slide 118–122</a> · 01:18:49–01:20:24</p>

### Dùng kết hợp khi phù hợp

<figure class="slide-excerpt" id="slide-118">
<img src="../site/assets/images/lecture-09/slide-118.png" width="1600" height="900" loading="lazy" decoding="async" alt="BetterTogether mô tả thuật toán xen kẽ tối ưu prompt và weights ở trái. Bảng bên phải so nhiều thứ tự thay đổi trên ba model và ba nhiệm vụ.">
<figcaption><span class="tag">Slide gốc · trang PDF 118</span> BetterTogether mô tả thuật toán xen kẽ tối ưu prompt và weights ở trái. Bảng bên phải so nhiều thứ tự thay đổi trên ba model và ba nhiệm vụ.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=118">Mở trang PDF 118</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-118" aria-label="Phóng to slide trang 118">Phóng to hình</button>
</figure>

BetterTogether cho thấy có trường hợp tối ưu prompt rồi fine-tune weights rồi tối ưu prompt lại có lợi. Sau khi weights thay đổi, model có thể phản ứng khác với cùng prompt nên nên đo lại. Nghiên cứu so các cấu hình cụ thể, không có một thứ tự tối ưu bắt buộc cho mọi hệ thống. [BetterTogether](https://aclanthology.org/2024.emnlp-main.597/).

<figure class="slide-excerpt" id="slide-119">
<img src="../site/assets/images/lecture-09/slide-119.png" width="1600" height="900" loading="lazy" decoding="async" alt="Hai đồ thị Qwen3 8B: trục ngang số rollout, đường GEPA xanh dương, MIPROv2 xanh lá, GRPO cam. Chấm tròn là validation và sao là test; IFBench có thang test riêng bên phải.">
<figcaption><span class="tag">Slide gốc · trang PDF 119</span> Hai đồ thị Qwen3 8B: trục ngang số rollout, đường GEPA xanh dương, MIPROv2 xanh lá, GRPO cam. Chấm tròn là validation và sao là test; IFBench có thang test riêng bên phải.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=119">Mở trang PDF 119</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-119" aria-label="Phóng to slide trang 119">Phóng to hình</button>
</figure>

**Sample efficiency** đo số lượng trải nghiệm cần để đạt một mức hiệu quả. Hình cho thấy GEPA cải thiện validation nhanh với ít rollout hơn GRPO trong hai thiết lập được chọn. Một rollout dài có thể tốn nhiều token hơn rollout khác, optimizer còn phải trả chi phí reflection và chấm. Do đó hãy đo tổng chi phí thay vì chỉ số lượt chạy. Slide 120 lặp lại đồ thị OpenThoughts-Agent ở [phần SFT](#slide-077), cho thấy weight optimization cũng có thể tận dụng lượng dữ liệu lớn.

<figure class="slide-excerpt" id="slide-121">
<img src="../site/assets/images/lecture-09/slide-121.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ba tình huống thuận lợi cho context optimization: chỉ có API, cần tối ưu lại nhanh hoặc tương tác môi trường tốn kém.">
<figcaption><span class="tag">Slide gốc · trang PDF 121</span> Ba tình huống thuận lợi cho context optimization: chỉ có API, cần tối ưu lại nhanh hoặc tương tác môi trường tốn kém.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=121">Mở trang PDF 121</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-121" aria-label="Phóng to slide trang 121">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-122">
<img src="../site/assets/images/lecture-09/slide-122.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ba động lực thử weight optimization: context optimization không đủ hiệu quả, cần student rẻ hơn từ teacher, hoặc context ngày càng dài.">
<figcaption><span class="tag">Slide gốc · trang PDF 122</span> Ba động lực thử weight optimization: context optimization không đủ hiệu quả, cần student rẻ hơn từ teacher, hoặc context ngày càng dài.<span class="slide-credit">CS329Z Lecture 09. <a href="../docs/lecture-09/lecture09.pdf#page=122">Mở trang PDF 122</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-122" aria-label="Phóng to slide trang 122">Phóng to hình</button>
</figure>

**Diễn giải.** Bảng dưới đây giúp bạn chọn theo vấn đề thật.

<div class="table-wrap" markdown="1">

| Vấn đề đang gặp | Hướng nên thử | Điều cần đo |
| --- | --- | --- |
| AI quên yêu cầu về định dạng, thiếu ví dụ | Few-shot, MIPROv2 | Đúng cấu trúc, đủ sự kiện |
| Traces cho thấy lỗi lặp ở một số bước | TextGrad hoặc GEPA | Điểm từng nhóm lỗi, độ dài prompt |
| Chỉ dùng model qua API, không có quyền fine-tune | Context optimization | Chi phí, độ trễ, chất lượng |
| Model nhỏ cần học hành động từ teacher | SFT | Test trên tác vụ mới, chi phí chạy |
| Student đã có năng lực nền và có reward kiểm được | RL | Reward thực, lỗi hành động, tài nguyên |
| Có teacher scoring và muốn cải thiện student qua trạng thái tự sinh | On-policy distillation | Chất lượng student, GPU-hours, lỗi teacher |
| Lỗi nằm ở tools, thứ tự bước, cách xử lý context | Tối ưu harness, Agent optimizer | Kết quả toàn nhiệm vụ, kiểm hồi quy |

</div>

Một phép tính chi phí nhỏ. Giả sử cấu hình A tốn 100 đơn vị chi phí cho 100 email và đúng 80 email. Chi phí trên một email đúng = 100/80 = 1,25. Cấu hình B tốn 80 đơn vị và đúng 90 email, tỷ lệ này ≈ 0,89. Nhưng nếu B tự động xử lý các email đáng ra cần hỏi lại, bạn cần chữa metric trước khi chọn B. Khi phải fine-tune weights, tính cả chi phí chuẩn bị dữ liệu, huấn luyện, thử nghiệm và phục vụ trong thời gian dự kiến.

</section>

<section id="tu-hoc" markdown="1">

## 11. Bài tập tự học

<p class="source-line">Bài tập tự học · Dùng số liệu và tình huống giả lập trong giáo trình. Không cần API, GPU hoặc viết code.</p>

### 1. Ba trụ cột

Bạn có một chatbot hỗ trợ nhân sự, nhưng chưa lưu câu hỏi thường gặp, chưa có đáp án kiểm và chỉ biết người dùng thỉnh thoảng phàn nàn. Cần chuẩn bị gì để tối ưu?

<details markdown="1"><summary>Xem đáp án</summary>

Thu thập câu hỏi thật được ẩn danh và đáp án/quy trình đúng để tạo tập dữ liệu. Ghi phiên bản system hiện tại, chạy baseline và thiết kế eval về độ chính xác, tuân thủ quy trình, tốc độ. Tách train/dev/test trước khi tìm prompt.

</details>

### 2. Chọn few-shot

Có 10 email train và 6 email dev. Bạn thử 3 nhóm ví dụ, điểm dev lần lượt 4/6, 5/6, 3/6. Nhóm nào nên đưa vào lần đánh giá cuối?

<details markdown="1"><summary>Xem đáp án</summary>

Chọn nhóm thứ hai theo điểm dev, sau đó đánh giá một lần trên test độc lập. Nếu thử lại nhiều lần để quyết định theo test thì test đã trở thành dữ liệu chọn cấu hình; cần bộ test mới để ước lượng tổng quát hóa.

</details>

### 3. Entropy và lỗi

Model A luôn dự đoán “Hỏi lại”. Model B dự đoán 50% “Tạo nháp” và 50% “Hỏi lại”. Model nào đúng hơn?

<details markdown="1"><summary>Xem đáp án</summary>

Chưa xác định được. B có global entropy cao hơn, nhưng cần nhãn hoặc verifier để biết từng email có đúng hay không. Nếu dữ liệu gồm toàn email thiếu giờ, A có thể đúng toàn bộ.

</details>

### 4. Pareto

P1 đúng ở A và B, P2 đúng ở A và C, P3 chỉ đúng ở B. Nếu mỗi ca tính một điểm, ứng viên nào bị vượt trội?

<details markdown="1"><summary>Xem đáp án</summary>

P1 vượt trội P3 vì cùng đúng B và còn đúng A. Giữ P1 và P2 trong ví dụ Pareto này vì mỗi phương án đúng ở một ca mà phương án kia sai. Cả hai cùng đạt 2/3. Việc giữ cả hai tạo cơ hội tìm ứng viên mới.

</details>

### 5. Feedback cho GEPA

Email chứa hai cuộc họp nhưng Agent chỉ xuất một cuộc. Hãy viết feedback bằng chữ và một instruction mới có thể thử.

<details markdown="1"><summary>Xem đáp án</summary>

Feedback mẫu: Email có hai mốc giờ 9h và 14h. Bản nháp hiện chỉ có sự kiện 9h. Instruction ứng viên: Đọc toàn bộ email và tạo một mục cho mỗi sự kiện; kiểm lại tất cả mốc giờ trước khi xuất danh sách. Chạy lại cả email nhiều lịch, một lịch và email không có sự kiện.

</details>

### 6. Tính advantage GRPO

Một nhóm có bốn reward 0,0,1,1. Áp dụng độ lệch chuẩn quần thể, tính advantage từng lần.

<details markdown="1"><summary>Xem đáp án</summary>

Mean = 0,5. Standard deviation = 0,5. Hai lần reward 0 có advantage −1, hai lần reward 1 có advantage +1. Cả nhóm cùng 0 sẽ không tạo tín hiệu tương đối phân biệt; cần xử lý chia cho 0.

</details>

### 7. Phân biệt ba cách học

Student tự đặt lịch sai, teacher biết đặt đúng. Nếu có toàn bộ bản ghi của teacher nhưng chỉ truy cập được văn bản đầu ra, phương pháp nào đơn giản để bắt đầu? Nếu có verifier lịch đúng, có thêm lựa chọn nào?

<details markdown="1"><summary>Xem đáp án</summary>

SFT từ bản ghi teacher đã chọn lọc là một lựa chọn. Nếu có reward qua verifier, RL trên rollout của student cũng khả thi. On-policy distillation theo slide cần khả năng chấm logprob/token của teacher trên đầu ra student.

</details>

### 8. Thiết kế thí nghiệm

Hãy viết một bảng 12 email giả lập cho trợ lý lịch, phân loại theo một lịch, nhiều lịch, thiếu giờ và hủy/dời lịch. Chia 6 train, 3 dev, 3 test sao cho có nhiều loại email. Chọn ba prompt ứng viên và tự đóng vai model bằng cách ghi đầu ra cho mỗi email dev. Đánh dấu các kết quả giả lập và so sánh với đáp án.

<details markdown="1"><summary>Gợi ý tự chấm</summary>

Sản phẩm gồm một bảng dữ liệu có ngày gốc/múi giờ, 3 prompt, bảng điểm dev, lý do chọn prompt và bảng kết quả test cho prompt đã chọn. Điểm đạt nếu đủ sự kiện, ngày giờ và đúng loại hành động. Ghi riêng lỗi tự điền giờ. Đây là bài mô phỏng đánh giá, bạn chưa đo chất lượng của một LLM thật. Nếu muốn thay đổi metric, ghi rõ phiên bản và chạy lại baseline theo metric mới.

</details>

<div class="callout exercise" markdown="1">

**Tự kiểm tra sau bài học.** Bạn có thể giải thích vì sao một prompt hay vẫn cần eval? Phân biệt được dữ liệu dùng chọn prompt và dữ liệu kiểm tra cuối? Đọc được mũi tên của GEPA, PPO, GRPO và SFT? Biết khi nào reward chỉ cho điểm kết quả, khi nào teacher cung cấp tín hiệu từng token? Nếu còn lẫn, quay lại hình tổng quan từng phương pháp trước khi đọc công thức.

</div>

</section>

<section id="nguon" markdown="1">

## 12. Nguồn và đọc tiếp

**Nội dung bài giảng.** [PDF Lecture 09 — Optimization](../docs/lecture-09/lecture09.pdf) · [Video gốc](https://youtu.be/e_m99aR7_3Q). Slide do Diyi Yang, Michael Ryan, John Yang ghi trên bìa. Các ảnh trong bài là trang PDF đầy đủ, có credit nguồn nếu bản gốc cung cấp.

**Nghiên cứu bổ sung** (nguồn gốc đã đối chiếu; phạm vi đọc từng nguồn ghi tại [Research](../notes/lecture-09/research.md)).

- [Fantastically Ordered Prompts and Where to Find Them](https://arxiv.org/abs/2104.08786), Lu et al. (2022) — ảnh hưởng thứ tự demonstrations và entropy.
- [STaR](https://arxiv.org/abs/2203.14465), Zelikman et al. (2022) — tạo lời giải và lọc bằng đáp án.
- [DSPy](https://arxiv.org/abs/2310.03714), Khattab et al. (2023/2024) — tối ưu các module và bootstrap.
- [OPRO](https://arxiv.org/abs/2309.03409), Yang et al. (2024) — LLM đề xuất từ lịch sử điểm.
- [MIPRO](https://arxiv.org/html/2406.11695v2), Opsahl-Ong et al. (2024) — grounding, instruction, demonstration và tìm tổ hợp.
- [TextGrad](https://arxiv.org/abs/2406.07496), Yuksekgonul et al. (2024) — truyền feedback dạng văn bản.
- [GEPA](https://arxiv.org/html/2507.19457v2), Agrawal et al. (2026) — reflective evolution và Pareto selection.
- [PAPILLON](https://arxiv.org/abs/2410.17127) (2025) — giảm thông tin riêng tư gửi tới LLM từ xa.
- [OpenThoughts-Agent](https://arxiv.org/abs/2606.24855), Raoof et al. (2026) — recipe dữ liệu SFT cho Agent.
- [FireAct](https://arxiv.org/abs/2310.05915), Chen et al. (2023) — fine-tune Agent từ nhiều cách giải.
- [DeepSeekMath](https://arxiv.org/html/2402.03300), Shao et al. (2024) — PPO, GRPO và group advantage.
- [DeepSeek-R1](https://arxiv.org/abs/2501.12948) (2025/2026) — pipeline SFT/RL.
- [On-Policy Distillation](https://thinkingmachines.ai/blog/on-policy-distillation/), Kevin Lu và Thinking Machines Lab (2025) — token feedback và reverse KL.
- [Qwen3 Technical Report](https://arxiv.org/abs/2505.09388) (2025) — pipeline post-training và so sánh distillation.
- [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954), Zhang et al. (2025/2026) — Agent tự sửa harness.
- [Meta-Harness](https://arxiv.org/abs/2603.28052), Lee et al. (2026) — harness optimizer dựa trên lịch sử.
- [Autoresearch](https://github.com/karpathy/autoresearch), Andrej Karpathy — vòng lặp thí nghiệm tự động.
- [BetterTogether](https://aclanthology.org/2024.emnlp-main.597/), Soylu et al. (2024) — phối hợp prompt và weight optimization.

Xem [glossary về Optimization](../knowledge/glossary.md#optimization-bai-9) và [concept map](../knowledge/concept-map.md). Bài dùng kết quả nghiên cứu lịch sử theo điều kiện báo cáo. Hình và lời giải thích đã được đối chiếu, transcript chưa được hiệu đính bằng audio, chưa tái lập các thí nghiệm.

</section>
