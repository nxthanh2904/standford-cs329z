<!-- Sửa giáo trình tại đây rồi chạy scripts/build_site.py. -->
<header id="dau-trang">
<div class="eyebrow">Stanford CS329Z · Lesson 18</div>
<h1>Coding &amp; Software Agents<span>Cách thiết kế, đo và cải thiện Agent lập trình</span></h1>
<p class="lead">Viết đúng một hàm Python là một việc. Sửa lỗi trong cả repo còn đòi hỏi tìm đúng chỗ, chạy thử và kiểm tra hành vi cũ. Bài này đi theo một lỗi xuất CSV để giải thích cách Coding Agent làm những việc đó và cách đo xem Agent có thật sự sửa được lỗi.</p>
<div class="meta"><span>Slide của Diyi Yang, Michael Ryan, John Yang</span><span>84 trang PDF</span><span>Khoảng 82 phút lời giảng</span></div>
<div class="actions"><a class="button primary" href="#dinh-huong">Bắt đầu học</a><a class="button" href="../docs/lecture-18/lecture18.pdf">Slide gốc</a><a class="button" href="https://youtu.be/kx6314HoVPI">Video bài giảng</a><button class="button js-only" id="print-page" type="button">In / Lưu PDF</button></div>
<p class="subtle">Giáo trình tiếng Việt biên soạn độc lập. Số trang tính từ đầu PDF, mốc lời giảng theo transcript tự động. Phần <strong>Diễn giải</strong> gồm hướng dẫn đọc hình và ví dụ repo xuất CSV do giáo trình biên soạn.</p>
</header>

<section id="dinh-huong" markdown="1">

## 1. Coding Agent làm gì với terminal?

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-18/lecture18.pdf#page=5">Slide 5–11</a> · 04:33–07:14</p>

Bạn có thể đọc bài này nếu đã quen với repo, terminal, Git diff và unit test. Các phần về huấn luyện model chỉ dùng để giải thích vì sao một thiết kế Agent có thể hiệu quả hơn trong một số điều kiện.

**Language model (LM)** là mô hình xử lý ngôn ngữ. Trong bài này, model nhận văn bản như mô tả lỗi và đoạn code rồi sinh lời giải thích, code hoặc đề xuất lệnh. **LLM** là viết tắt của **large language model**, tức mô hình ngôn ngữ lớn. **Context** là thông tin model nhận ở lượt hiện tại, gồm yêu cầu, các đoạn code và những phản hồi trước đó mà hệ thống gửi lại.

<figure class="coding-visual" id="coding-architecture" markdown="0">
  <figcaption><span class="tag extra">Diễn giải</span><strong>Từ đề xuất của model đến kết quả bộ chấm</strong></figcaption>
  <div class="coding-architecture-route">
    <div class="coding-harness"><strong>Harness</strong><small>Điều phối context, quyền và ngân sách</small>
      <div class="coding-architecture-route">
        <div class="coding-stage"><strong>Model</strong><small>Chọn bước từ bằng chứng</small></div>
        <span aria-label="Trao đổi hai chiều">⇄</span>
        <div class="coding-stage"><strong>ACI</strong><small>Định dạng lệnh và phản hồi</small></div>
      </div>
    </div>
    <span aria-label="Trao đổi hai chiều">⇄</span>
    <div class="coding-stage"><strong>Environment</strong><small>Terminal chạy trên repo</small></div>
  </div>
  <p class="coding-evaluator"><strong>Patch đã nộp → Evaluator</strong><br>Bộ chấm áp patch vào bản repo sạch rồi chạy test riêng.</p>
</figure>

**Harness**, còn gọi là **scaffold** trong một số công trình, là lớp hỗ trợ và điều phối model. Phạm vi hai tên gọi tùy hệ thống. **Agent-Computer Interface (ACI)** là giao diện trong harness quy định cách gọi công cụ và cấu trúc phản hồi. **Environment** là nơi lệnh chạy, gồm repo, thư viện và tiến trình. Hệ thống nộp một **patch**, tức tập thay đổi áp được lên repo, hoặc một **artifact** như tệp báo cáo. **Evaluator** là bộ đánh giá sản phẩm theo tiêu chí định trước.

Trong bài giảng, **Coding Agent** áp dụng [ReAct](lecture-06.md) trong terminal. **ReAct (Reasoning and Acting)** xen kẽ việc lập luận từ bằng chứng và thực hiện hành động. Model đề xuất một **action** như tìm hàm hoặc chạy test. Harness chuyển lệnh qua ACI và trả **observation** từ môi trường, chẳng hạn mã thoát và thông báo lỗi. Sửa một tệp làm đổi **state**, tức trạng thái thật của repo mà lượt sau sẽ làm việc trên đó. Khi đọc trace, hãy đối chiếu hành động, phản hồi và trạng thái có thể kiểm tra. Việc công khai suy luận nội bộ là tùy cách triển khai. [ReAct](https://arxiv.org/abs/2210.03629).

Một lần làm việc từ yêu cầu ban đầu đến khi dừng gọi là **rollout**. **Trajectory** là chuỗi hành động và phản hồi trong lần đó. **Trace** là bản ghi của chuỗi ấy để đọc lại, giống log có từng bước của một job CI.

<figure class="slide-excerpt" id="slide-007">
<img src="../site/assets/images/lecture-18/slide-007.png" width="1600" height="900" loading="lazy" decoding="async" alt="Model gửi lệnh tới terminal và nhận kết quả qua giao diện dành cho Agent.">
<figcaption><span class="tag">Slide gốc · trang PDF 7</span> Model gửi lệnh tới terminal và nhận kết quả qua giao diện dành cho Agent.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=7">Mở trang PDF 7</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-007" aria-label="Phóng to slide trang 7">Phóng to hình</button>
</figure>

Đọc sơ đồ từ model sang terminal qua mũi tên lệnh, rồi quay về model qua mũi tên phản hồi. Nếu một lần ghi tệp thành công và chương trình không in gì, observation vẫn có thể ghi rõ trạng thái thành công, còn nội dung tệp đã đổi. Xem lại [Tool Use](lecture-04.md) để phân biệt khai báo tool, dữ liệu tool trả về và lớp thực thi.

### Một lỗi CSV theo suốt bài

**Diễn giải.** Repo giả lập có hai **exporter**, tức hai bộ xuất dữ liệu CSV và JSON. Cả hai được đăng ký trong một **registry** để chương trình chọn đúng bộ xuất theo định dạng. Khi ghép hai trường `An, Bình` và `42` thành dòng `An, Bình,42`, trình đọc thấy ba cột. Dòng `"An, Bình",42` giữ đúng hai cột vì dấu phẩy trong cặp ngoặc kép thuộc trường tên. Việc xuất JSON cũng phải tiếp tục hoạt động.

**Evaluation**, hay **eval**, là phép đánh giá theo tiêu chí định trước. **Benchmark** là bộ nhiệm vụ kèm cách chấm để so sánh nhiều hệ thống trong điều kiện xác định. Khi đọc các phần sau, hãy theo dõi ba cách đặt bài cho cùng lỗi CSV. Ta có thể yêu cầu model viết một hàm, cho nó sửa qua nhiều lượt, hoặc giao cả repo để nó tự tìm chỗ cần sửa.

Dùng **round-trip test** bằng cách xuất một hàng rồi đọc lại và so với dữ liệu ban đầu. `csv.reader` mặc định trả từng trường dưới dạng chuỗi, nên fixture ở đây dùng `"42"`. Nếu ứng dụng cần số nguyên, thêm **schema**, tức quy tắc kiểu dữ liệu của từng cột, rồi chuyển kiểu sau khi đọc. [Python `csv` — Reader và Writer](https://docs.python.org/3/library/csv.html).

```python
import csv
import io


def export_row(row):
    buffer = io.StringIO(newline="")
    csv.writer(buffer).writerow(row)
    return buffer.getvalue()


def test_roundtrip():
    for row in (["An, Bình", "42"], ['"Tên mẫu"', "x"], ["dòng 1\ndòng 2", ""]):
        parsed = list(csv.reader(io.StringIO(export_row(row), newline="")))
        assert parsed == [row], (row, parsed)


test_roundtrip()
```

<figure class="coding-visual" id="csv-agent-loop" data-coding-visual markdown="0">
  <figcaption><span class="tag extra">Diễn giải</span><strong>Theo dấu một lần sửa lỗi CSV</strong></figcaption>
  <p class="subtle">Terminal mô phỏng với lệnh và kết quả dựng sẵn. Ngân sách ví dụ là 5 lần gọi công cụ, mỗi lần chạy test có timeout 10 giây.</p>
  <div class="coding-route" aria-hidden="true">
    <span data-loop-node="model"><strong>Model</strong><small>Chọn bước</small></span>
    <span class="coding-link"><i></i></span>
    <span data-loop-node="harness"><strong>Harness</strong><small>Chuyển tiếp</small></span>
    <span class="coding-link"><i></i></span>
    <span data-loop-node="terminal"><strong>Terminal</strong><small>Chạy trên repo</small></span>
  </div>
  <p class="coding-state" data-coding-interactive hidden><span>Dòng CSV lúc này</span><code id="csv-loop-state">An, Bình,42</code></p>
  <fieldset class="coding-controls coding-options" data-coding-interactive hidden>
    <legend>Kịch bản</legend>
    <label><input type="radio" name="csv-loop-scenario" value="success" checked> Kiểm tra xong</label>
    <label><input type="radio" name="csv-loop-scenario" value="timeout"> Hết ngân sách</label>
  </fieldset>
  <div class="coding-controls coding-loop-controls" data-coding-interactive hidden>
    <button type="button" class="button" id="csv-loop-prev" aria-controls="csv-loop-steps">Bước trước</button>
    <button type="button" class="button" id="csv-loop-next" aria-controls="csv-loop-steps">Bước tiếp</button>
    <button type="button" class="button coding-play" id="csv-loop-play" aria-controls="csv-loop-steps">Phát tuần tự</button>
    <button type="button" class="button" id="csv-loop-reset" aria-controls="csv-loop-steps">Về đầu</button>
    <p id="csv-loop-status" role="status"><span></span><span class="coding-sr-only"></span></p>
  </div>
  <ol class="coding-steps" id="csv-loop-steps">
    <li data-direction="initial" data-csv="An, Bình,42">
      <strong>Model đọc issue</strong>
      <p>Người dùng muốn trình đọc trả hai trường <code>"An, Bình"</code> và <code>"42"</code>. Harness còn 5 lượt gọi công cụ.</p>
    </li>
    <li data-direction="inbound" data-csv="An, Bình,42">
      <strong>Tái hiện lỗi · 1/5 lượt</strong>
      <pre><code>$ pytest tests/test_csv.py -q
FAIL: expected 2 fields, got 3</code></pre>
      <p>Test xác nhận triệu chứng trên bản gốc. Bước tìm tệp và hàm liên quan gọi là <em>localization</em>.</p>
    </li>
    <li data-direction="inbound" data-csv="An, Bình,42">
      <strong>Định vị nguyên nhân · 2/5 lượt</strong>
      <pre><code>$ rg -n 'export_row|join' src
src/registry.py:5:    "csv": csv_exporter.export_row,
src/exporters/csv_exporter.py:2:    return ",".join(row)</code></pre>
      <p>Registry trỏ đúng exporter. Hàm ghi hàng ghép trường bằng dấu phẩy.</p>
    </li>
    <li data-direction="outbound" data-csv="&quot;An, Bình&quot;,42">
      <strong>Sửa bộ ghi · 3/5 lượt</strong>
      <pre><code>tool: edit src/exporters/csv_exporter.py
- return ",".join(row)
+ buffer = io.StringIO(newline="")
+ csv.writer(buffer).writerow(row)
+ return buffer.getvalue()
status: applied</code></pre>
      <p>Patch dùng hàm trong ví dụ trên, gồm cả hai dòng import. Trạng thái repo đã đổi.</p>
    </li>
    <li data-direction="inbound" data-csv="&quot;An, Bình&quot;,42">
      <strong>Kiểm tra CSV bị timeout · 4/5 lượt</strong>
      <pre><code>$ pytest tests/test_csv.py -q
status: timed_out after 10 s</code></pre>
      <p>Harness đã dừng tiến trình. Lần thử lại sẽ chạy test trên cùng patch, gộp cả kiểm tra JSON.</p>
    </li>
    <li data-scenario="success" data-direction="inbound" data-csv="&quot;An, Bình&quot;,42">
      <strong>Thử lại và nộp patch · 5/5 lượt</strong>
      <pre><code>$ pytest tests/test_csv.py tests/test_json.py -q
4 passed
submission: awaiting independent evaluation</code></pre>
      <p>Test tại chỗ đã đạt. Harness nộp diff hiện tại, rồi bộ chấm kiểm riêng trên <em>snapshot</em>, tức bản repo tại commit gốc.</p>
    </li>
    <li data-scenario="timeout" data-direction="inbound" data-csv="&quot;An, Bình&quot;,42">
      <strong>Thử lại vẫn timeout · 5/5 lượt</strong>
      <pre><code>$ pytest tests/test_csv.py tests/test_json.py -q
status: timed_out after 10 s
submission: unverified (call budget exhausted)</code></pre>
      <p>Harness dừng. Báo cáo ghi patch hiện tại, hai lần timeout và việc chưa có kết quả kiểm tra CSV hoặc JSON sau khi sửa.</p>
    </li>
  </ol>
</figure>

**Diễn giải.** Tách kết quả của từng lệnh khỏi kết quả cả nhiệm vụ. Harness có thể dừng khi patch đã được nộp, hết giới hạn lượt, token hoặc thời gian, nhiều lượt không tạo bằng chứng mới, hoặc bước tiếp theo cần quyền bổ sung. Với lệnh có tác dụng phụ bị timeout, kiểm tra trạng thái trước khi thử lại. Báo rõ test đã chạy, test còn thiếu và lý do dừng. Chỉ ghi **resolved** khi bộ chấm xác nhận patch đạt.

</section>

<section id="synthesis" markdown="1">

## 2. Từ đặc tả đến chương trình

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-18/lecture18.pdf#page=13">Slide 13–27</a> · 07:27–20:46</p>

**Diễn giải.** Một cách đọc lịch sử trong bài là theo phạm vi công việc tăng dần. Program synthesis tìm chương trình từ đặc tả. Neural code models học mẫu trong code. LLM có thể sinh nhiều lời giải từ mô tả. Interactive agents nhận phản hồi khi chạy code, còn repository agents phải tìm chỗ sửa và kiểm tra ảnh hưởng trên nhiều tệp. Các hướng này tiếp tục tồn tại song song.

Trong editor, **code completion** điền code tại con trỏ và **coding assistant** có thể giải thích hoặc đề xuất thay đổi. Trong ví dụ bài này, Coding Agent được giao tìm tệp, sửa và chạy test qua terminal. **Software engineering agent** nhấn mạnh nhiệm vụ cấp repo, chẳng hạn xử lý issue rồi nộp diff qua CI. Đây là cách gọi dùng để đọc bài, và một sản phẩm có thể hỗ trợ nhiều kiểu làm việc.

**Compiler** dịch một chương trình đã viết sang dạng thực thi hoặc một biểu diễn khác. **Program synthesis** tìm chương trình từ mô tả về hành vi cần có. Hai cách trong slide khác nhau ở dạng mô tả mà hệ thống nhận được.

- **Deductive synthesis** dùng **formal specification**, tức quy tắc được viết đủ chính xác để lập luận về tính đúng. Quy tắc có thể nêu đầu vào hợp lệ, điều phải đúng sau khi chạy hoặc một **invariant**, tức tính chất phải giữ trong quá trình thực thi. Chẳng hạn, sau khi ghi và đọc lại một hàng CSV hợp lệ, danh sách trường phải bằng hàng ban đầu. Bảo đảm chỉ có phạm vi của quy tắc và các giả định được nêu.
- **Inductive synthesis** tìm chương trình khớp các ví dụ đầu vào và đầu ra. Nếu mọi tên mẫu đều không có dấu phẩy, cả cách nối chuỗi lẫn một CSV writer chuẩn đều có thể khớp. Thêm tên `An, Bình` giúp phân biệt hai cách.

<figure class="slide-excerpt" id="slide-015">
<img src="../site/assets/images/lecture-18/slide-015.png" width="1600" height="900" loading="lazy" decoding="async" alt="Formal specification và các cặp input/output có thể dẫn đến cùng một chương trình qua hai cơ chế suy ra khác nhau.">
<figcaption><span class="tag">Slide gốc · trang PDF 15</span> Formal specification và các cặp input/output có thể dẫn đến cùng một chương trình qua hai cơ chế suy ra khác nhau.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=15">Mở trang PDF 15</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-015" aria-label="Phóng to slide trang 15">Phóng to hình</button>
</figure>

Theo hai mũi tên vào ô Program. Ở nhánh trên, đặc tả mô tả kết quả với mọi chỉ số hợp lệ. Ở nhánh dưới, vài cặp đầu vào và đầu ra ràng buộc những điểm đã quan sát.

<figure class="slide-excerpt" id="slide-018">
<img src="../site/assets/images/lecture-18/slide-018.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ví dụ tạo ứng viên mới bằng cách thay một nhánh trong cây biểu thức.">
<figcaption><span class="tag">Slide gốc · trang PDF 18</span> Ví dụ tạo ứng viên mới bằng cách thay một nhánh trong cây biểu thức.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=18">Mở trang PDF 18</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-018" aria-label="Phóng to slide trang 18">Phóng to hình</button>
</figure>

Đọc ba ví dụ số ở phía trên, rồi theo nhánh được thay giữa hai cây biểu thức. Một chỉnh sửa cây có thể tạo ứng viên hợp với nhiều cặp hơn. Cơ chế tìm kiếm vẫn bị giới hạn bởi không gian biểu thức, số lần thử và chất lượng ví dụ.

Nghiên cứu *On the Naturalness of Software* đặt câu hỏi liệu các mẫu lặp trong code có thể được học từ nhiều ví dụ. Các **neural methods**, tức phương pháp dùng mạng nơ-ron học từ dữ liệu, đã thử ý tưởng này theo nhiều cách. **DeepCoder** học cách ưu tiên những thành phần chương trình có khả năng hữu ích khi tìm lời giải. **code2vec** dùng **Abstract Syntax Tree (AST)**, một cây thể hiện cấu trúc code như hàm, vòng lặp và biểu thức. Nó mã hóa các đường đi trong cây thành một dãy số để model xử lý. Dãy số dùng để biểu diễn nội dung như vậy gọi là **vector embedding**. **CodeBERT** học mối liên hệ giữa code và mô tả bằng chữ, giúp tìm hàm khi truy vấn dùng cách diễn đạt khác tên hàm. **NL2Bash** sinh một lệnh Bash từ yêu cầu viết bằng ngôn ngữ tự nhiên. [DeepCoder](https://arxiv.org/abs/1611.01989) · [code2vec](https://arxiv.org/abs/1803.09473) · [CodeBERT](https://arxiv.org/abs/2002.08155) · [NL2Bash](https://aclanthology.org/L18-1491/).

<figure class="slide-excerpt" id="slide-022">
<img src="../site/assets/images/lecture-18/slide-022.png" width="1600" height="900" loading="lazy" decoding="async" alt="code2vec xếp hạng tên hàm dựa trên biểu diễn đoạn code.">
<figcaption><span class="tag">Slide gốc · trang PDF 22</span> code2vec xếp hạng tên hàm dựa trên biểu diễn đoạn code.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=22">Mở trang PDF 22</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-022" aria-label="Phóng to slide trang 22">Phóng to hình</button>
</figure>

Ở phần trên của hình, so đoạn code với danh sách tên hàm được dự đoán. Bảng phía dưới minh họa các tên mà model xếp gần nhau dựa trên biểu diễn bằng số nó đã học.

**Nghiên cứu bổ sung.** **Fill-in-the-middle (FIM)** giống việc điền code tại vị trí con trỏ trong editor. Model nhìn được cả phần trước và phần sau chỗ trống. InCoder minh họa cách huấn luyện model làm việc đó. Trong ví dụ CSV, dòng `return buffer.getvalue()` bên dưới cho model biết phần cần điền phải ghi dữ liệu vào buffer. Sau khi điền, Coding Agent có thể chạy test để kiểm tra phần code vừa sinh. [InCoder](https://arxiv.org/abs/2204.05999).

</section>

<section id="execution" markdown="1">

## 3. Từ code giống mẫu đến code chạy đúng

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-18/lecture18.pdf#page=25">Slide 25–33</a> · 20:07–28:04</p>

**Code similarity** đo mức giống nhau giữa code sinh ra và code mẫu. **BLEU** xét mức trùng của các cụm **token** liên tiếp. Token là một đơn vị đã tách từ văn bản, chẳng hạn một từ, một phần từ hoặc ký hiệu, tùy cách tách. Một cụm gồm `n` token gọi là **n-gram**. **CodeBLEU** xét thêm cây cú pháp và **data-flow**, tức cách giá trị được gán và truyền qua các biến. Còn **execution-based evaluation** chấm bằng cách chạy lời giải và kiểm tra hành vi. Chỉ một lỗi ở cận của vòng lặp có thể làm kết quả sai dù phần lớn code trùng với mẫu. [CodeBLEU](https://arxiv.org/abs/2009.10297).

<figure class="slide-excerpt" id="slide-025">
<img src="../site/assets/images/lecture-18/slide-025.png" width="1600" height="900" loading="lazy" decoding="async" alt="CodeBLEU đối chiếu chuỗi token, AST và luồng dữ liệu.">
<figcaption><span class="tag">Slide gốc · trang PDF 25</span> CodeBLEU đối chiếu chuỗi token, AST và luồng dữ liệu.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=25">Mở trang PDF 25</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-025" aria-label="Phóng to slide trang 25">Phóng to hình</button>
</figure>

Bắt đầu ở hai đoạn code đầu vào. Nhìn lần lượt những gì hình so ở cấp token, cây cú pháp và luồng dữ liệu. Các tín hiệu này giúp phân tích cấu trúc và mức tương đồng. Để xác nhận ví dụ factorial, hãy tính đầu ra với một giá trị cụ thể.

<figure class="slide-excerpt" id="slide-029">
<img src="../site/assets/images/lecture-18/slide-029.png" width="1600" height="900" loading="lazy" decoding="async" alt="Hai ứng viên factorial nhận thứ hạng khác nhau khi chấm BLEU và khi chạy test.">
<figcaption><span class="tag">Slide gốc · trang PDF 29</span> Hai ứng viên factorial nhận thứ hạng khác nhau khi chấm BLEU và khi chạy test.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=29">Mở trang PDF 29</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-029" aria-label="Phóng to slide trang 29">Phóng to hình</button>
</figure>

**Diễn giải.** So cận trên của hai vòng lặp ở cột Reference và Candidate B. Với `n = 5`, cận trên loại 5 nên B trả 24 thay vì 120. Candidate A dùng đệ quy và qua ca đó. Hai thanh trên hình mang nhãn **BLEU** và minh họa cách điểm tương đồng có thể xếp B cao hơn A.

### HumanEval và pass@k

**Nội dung bài giảng.** HumanEval (Chen và cộng sự, 2021) đưa ra 164 bài Python. Model nhận chữ ký, docstring hoặc ngữ cảnh hàm, sinh lời giải, rồi evaluator chạy unit test. Người đọc có thể tự kiểm tra ví dụ ở slide 32 bằng cách liệt kê phần tử **có giá trị lẻ tại chỉ số chẵn, tính từ 0**. Trong `[5, 8, 7, 1]`, hai giá trị được cộng là 5 và 7.

Gửi cùng một yêu cầu cho model nhiều lần có thể nhận các lời giải khác nhau. Mỗi lời giải được sinh riêng như vậy là một **mẫu (sample)**. **pass@k**, đọc là “pass at k”, ước lượng cơ hội có ít nhất một lời giải vượt test nếu lấy `k` mẫu. Chẳng hạn, pass@1 hỏi cơ hội thành công nếu chỉ lấy một lời giải, còn pass@2 hỏi trong hai lời giải có ít nhất một lời giải đạt hay không.

Giả sử ta đã chấm `n` mẫu, có `c` mẫu đạt và muốn ước lượng cho `k` mẫu với `1 ≤ k ≤ n`. Ta đếm số nhóm `k` mẫu chỉ toàn lời giải sai, chia cho số nhóm có thể chọn rồi lấy một trừ đi tỷ lệ đó.

```text
pass@k = 1 − C(n − c, k) / C(n, k)
```

`C(a, b)` là số cách chọn `b` phần tử trong `a` phần tử, bằng 0 nếu `b > a`. Tử số đếm các nhóm `k` mẫu đều sai. Tính theo từng bài rồi lấy trung bình trên các bài. [HumanEval và công thức pass@k, §2.1](https://arxiv.org/abs/2107.03374).

<figure class="slide-excerpt" id="slide-033">
<img src="../site/assets/images/lecture-18/slide-033.png" width="1600" height="900" loading="lazy" decoding="async" alt="Công thức pass@k và bảng kết quả HumanEval theo số mẫu.">
<figcaption><span class="tag">Slide gốc · trang PDF 33</span> Công thức pass@k và bảng kết quả HumanEval theo số mẫu.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=33">Mở trang PDF 33</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-033" aria-label="Phóng to slide trang 33">Phóng to hình</button>
</figure>

Trên slide, so các cột `k = 1, 10, 100` trong cùng một hàng để đọc cùng một model. Trong minh họa mặc định dưới đây, mỗi chữ cái là một lời giải hoàn chỉnh. Với Agent, hai lượt sửa liên tiếp trong cùng phiên vẫn thuộc một rollout. Muốn lấy hai rollout, bắt đầu lại từ cùng snapshot và yêu cầu.

<figure class="coding-visual" id="csv-passk" data-coding-visual markdown="0">
  <figcaption><span class="tag extra">Diễn giải</span><strong>Nhóm nào có ít nhất một lời giải đạt?</strong></figcaption>
  <fieldset class="coding-controls coding-ranges" data-coding-interactive hidden>
    <legend>Thay đổi số lời giải</legend>
    <label><span>Tổng mẫu <var>n</var></span><span data-range-value aria-hidden="true">5</span><input type="range" name="n" min="1" max="30" value="5"></label>
    <label><span>Mẫu đạt <var>c</var></span><span data-range-value aria-hidden="true">2</span><input type="range" name="c" min="0" max="5" value="2"></label>
    <label><span>Mẫu lấy <var>k</var></span><span data-range-value aria-hidden="true">2</span><input type="range" name="k" min="1" max="5" value="2"></label>
  </fieldset>
  <div class="coding-pass-result" data-coding-interactive hidden>
    <ul class="coding-candidates" id="csv-passk-samples" aria-label="Kết quả các mẫu giả lập"></ul>
    <p class="coding-score" id="csv-passk-score" role="status"></p>
    <div class="coding-curve" aria-hidden="true">
      <span>100%</span><span>0%</span>
      <svg viewBox="0 0 300 100" preserveAspectRatio="none" focusable="false">
        <path d="M 4 4 H 296 M 4 96 H 296" vector-effect="non-scaling-stroke" />
        <polyline vector-effect="non-scaling-stroke" />
        <line vector-effect="non-scaling-stroke" />
      </svg>
      <span><var>k</var> = 1</span><span><var>k</var> = <span id="csv-passk-max">5</span></span>
    </div>
    <div class="coding-group-columns" id="csv-passk-groups">
      <div>
        <h4>Có lời giải đạt</h4>
        <ul class="coding-groups" data-result="pass" id="csv-passk-good"></ul>
      </div>
      <div>
        <h4>Toàn lời giải lỗi</h4>
        <ul class="coding-groups" data-result="fail" id="csv-passk-bad"></ul>
      </div>
    </div>
  </div>
  <p class="coding-static">Với năm mẫu A–E, chỉ A và B đạt. Khi <code>k = 2</code>, CD, CE và DE là ba cặp toàn lỗi trong mười cặp, nên <code>pass@2 = 7/10 = 70%</code>. Khi <code>k = 1</code>, tỷ lệ là 40%. Khi <code>k = 3</code>, chỉ CDE toàn lỗi, nên tỷ lệ là 90%.</p>
</figure>

**Selector** là bước chọn một patch trong số các phương án để giao. Nếu selector chỉ dùng test có tên thường, nó có thể chọn bản sửa xử lý sai dấu ngoặc kép dù trong nhóm đã có bản đúng. Để biết hệ thống giao được gì, hãy đo thêm tỷ lệ **patch được chọn** vượt qua **verifier**, tức bộ xác minh kết quả theo tiêu chí của nhiệm vụ.

</section>

<section id="interactive" markdown="1">

## 4. Từ một lần sinh code đến vòng lặp có phản hồi

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-18/lecture18.pdf#page=34">Slide 34–41</a> · 28:07–37:42</p>

Trong cấu hình **Single Turn**, model gửi một câu trả lời và bộ chấm chạy nó. **InterCode** nghiên cứu việc cho model chạy thử rồi dùng kết quả để sửa ở lượt sau. Hãy nghĩ đến một phiên debug. Bạn chạy test, đọc lỗi rồi quyết định mở file hay sửa code. Mỗi vòng như vậy có thể đổi trạng thái repo. Cả phiên, gọi là một **episode**, kết thúc theo quy tắc của cấu hình đánh giá.

InterCode dùng **Dockerfile** để mô tả cách dựng môi trường chạy, **dataset** để cấp các đề bài và **reward function** để biến kết quả thành điểm. Ví dụ, hàm chấm có thể trả 1 nếu kết quả thỏa yêu cầu và 0 nếu chưa đạt. [InterCode, §§3–5](https://arxiv.org/abs/2306.14898).

<figure class="slide-excerpt" id="slide-039">
<img src="../site/assets/images/lecture-18/slide-039.png" width="1600" height="900" loading="lazy" decoding="async" alt="Agent của InterCode tương tác với môi trường được dựng từ cấu hình, dataset và reward function.">
<figcaption><span class="tag">Slide gốc · trang PDF 39</span> Agent của InterCode tương tác với môi trường được dựng từ cấu hình, dataset và reward function.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=39">Mở trang PDF 39</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-039" aria-label="Phóng to slide trang 39">Phóng to hình</button>
</figure>

**Diễn giải.** Theo ba khối Dockerfile, Dataset và Reward Func. vào InterCode Env. Mũi tên `step(action)` cho thấy lệnh được gửi vào môi trường. Trong ví dụ CSV, khi test báo ba trường thay vì hai, model có bằng chứng để đọc bộ ghi rồi sửa và chạy lại.

<figure class="slide-excerpt" id="slide-040">
<img src="../site/assets/images/lecture-18/slide-040.png" width="1600" height="900" loading="lazy" decoding="async" alt="InterCode-Bash so Single Turn và Try Again theo bốn filesystem và trên toàn tập.">
<figcaption><span class="tag">Slide gốc · trang PDF 40</span> InterCode-Bash so Single Turn và Try Again theo bốn filesystem và trên toàn tập.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=40">Mở trang PDF 40</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-040" aria-label="Phóng to slide trang 40">Phóng to hình</button>
</figure>

**Nội dung bài giảng.** Đọc hàng GPT-4 và hai cột All. Tỷ lệ giải được bài tăng từ **34,0% lên 48,5%** khi chuyển từ Single Turn sang **Try Again** với tối đa 10 lượt. Try Again trả kết quả thực thi sau mỗi lượt và dừng khi bộ chấm cho điểm 1 hoặc khi hết lượt. Trong cấu hình ReAct được thử riêng ở paper, Agent tự nhận định khi nào đã hoàn tất. Ở Try Again, việc được thử tiếp cũng cho model biết lời giải trước chưa đạt. Vì vậy chênh lệch điểm phản ánh cả cơ hội làm thêm và tín hiệu phản hồi. [InterCode, Table 3 và §4](https://arxiv.org/abs/2306.14898).

<figure class="slide-excerpt" id="slide-041">
<img src="../site/assets/images/lecture-18/slide-041.png" width="1600" height="900" loading="lazy" decoding="async" alt="Success rate theo số lượt tương tác trên InterCode-Bash và InterCode-SQL.">
<figcaption><span class="tag">Slide gốc · trang PDF 41</span> Success rate theo số lượt tương tác trên InterCode-Bash và InterCode-SQL.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=41">Mở trang PDF 41</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-041" aria-label="Phóng to slide trang 41">Phóng to hình</button>
</figure>

**Diễn giải.** Trục ngang là số lượt tương tác, trục dọc là tỷ lệ giải được nhiệm vụ (**success rate**). So độ dốc của cùng một model trên Bash và SQL. Khi đường đi ngang, thêm lượt đem lại ít cải thiện trong cấu hình đó. Thêm lượt trong một phiên cho Agent thời gian sửa tiếp. Bắt đầu phiên độc lập cho nó cơ hội thử hướng khác từ đầu. Cả hai đều dùng thêm **test-time compute**, tức tài nguyên dùng lúc giải bài, có thể tính bằng số lần gọi model, thời gian hoặc chi phí.

### Hỏi đáp về reward

**Nội dung bài giảng · 30:53–34:05.** **Reward** là tín hiệu điểm hệ thống dùng khi đánh giá hoặc huấn luyện. **Outcome reward** chấm kết quả cuối, chẳng hạn trạng thái đơn hàng đã chuyển sang hủy. **Process reward** chấm một phần quá trình, chẳng hạn Agent có kiểm tra lại dữ liệu trước khi báo xong hay không. Nếu thưởng theo số dòng tài liệu, Agent có thể đạt điểm cao bằng cách viết dài dù phần giải thích ít giá trị.

Giảng viên dẫn **τ-bench**, nơi bộ chấm so trạng thái cơ sở dữ liệu cuối với trạng thái cần đạt. Trong đánh giá, **oracle** là nguồn dùng để xác định kết quả đúng, ví dụ một trạng thái đích hoặc các kiểm thử do người viết. Nếu oracle chỉ kiểm tra trạng thái đơn hàng, điểm số chỉ nói được về trạng thái đó. [τ-bench](https://arxiv.org/abs/2406.12045).

**Diễn giải.** Với CSV, chấm kết quả bằng test đọc lại dữ liệu đã xuất và test hồi quy. Nếu cần hiểu vì sao một cấu hình chạy lâu, đọc trace để đếm số lần tìm kiếm lặp hoặc số lần sửa bị từ chối. Hai con số này giúp tìm nguyên nhân chậm. Muốn biết bản sửa có đúng hay không, vẫn cần chạy test.

</section>

<section id="swe-bench" markdown="1">

## 5. Từ một hàm đến một repo

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-18/lecture18.pdf#page=42">Slide 42–53</a> · 37:49–43:11 và 46:00–47:28</p>

**SWE-bench** là bộ đánh giá công việc kỹ nghệ phần mềm (**software engineering**, viết tắt **SWE**). Nó tạo bài từ các cặp GitHub issue và pull request đã merge. Hình dung một job CI chạy trên bản repo trước khi sửa. Người xây benchmark cài thư viện theo phiên bản cần thiết, tìm các test phù hợp và kiểm xem bản sửa tham chiếu có làm test đổi trạng thái như dự kiến. Khi chạy eval, Agent nhận mô tả issue và bản repo trước sửa. Tập kiểm đầy đủ ban đầu có **2.294 nhiệm vụ từ 12 repo Python**. Bài ở cấp repo đo thêm khả năng tìm chỗ sửa, đọc API hiện có và kiểm hành vi liên tệp. [SWE-bench, §§2–4](https://arxiv.org/abs/2310.06770).

<figure class="slide-excerpt" id="slide-046">
<img src="../site/assets/images/lecture-18/slide-046.png" width="1600" height="900" loading="lazy" decoding="async" alt="SWE-bench chuyển issue, snapshot repo và test từ PR thành một task sửa code.">
<figcaption><span class="tag">Slide gốc · trang PDF 46</span> SWE-bench chuyển issue, snapshot repo và test từ PR thành một task sửa code.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=46">Mở trang PDF 46</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-046" aria-label="Phóng to slide trang 46">Phóng to hình</button>
</figure>

**Diễn giải.** Đọc từ Issue và Codebase sang Generated PR rồi sang cột Pre PR/Post PR. Cột này so tình trạng test trước và sau khi áp patch. **FAIL_TO_PASS** gồm các test phải chuyển từ đỏ sang xanh, như ca tên có dấu phẩy. **PASS_TO_PASS** gồm các test phải tiếp tục xanh, như ca xuất JSON đang hoạt động. Patch áp thành công mới qua bước đưa thay đổi vào repo. Nhiệm vụ chỉ được tính là **resolved** khi patch vượt các kiểm tra yêu cầu.

Repo giả lập dưới đây cho thấy vì sao cần đọc cả registry và hai nhóm test. Patch A sửa bộ ghi CSV. Patch B cũng sửa bộ ghi, nhưng vô tình làm mất đăng ký JSON. Bộ chấm áp từng patch lên snapshot gốc và chạy cả hai nhóm test.

```text
csv-exporter/
├── src/
│   ├── registry.py
│   └── exporters/
│       ├── csv_exporter.py
│       └── json_exporter.py
└── tests/
    ├── test_csv.py
    └── test_json.py
```

<figure class="coding-visual" id="csv-patch-check" data-coding-visual markdown="0">
  <figcaption><span class="tag extra">Diễn giải</span><strong>Hai patch đều sửa CSV. Patch nào qua bộ chấm?</strong></figcaption>
  <p class="subtle">Mô phỏng kết quả của bộ chấm riêng. Các bản chạy dùng kết quả dựng sẵn.</p>
  <ol class="coding-ci-flow" aria-label="Quy trình chấm patch">
    <li>Lấy repo gốc</li>
    <li>Áp patch</li>
    <li>Chạy hai nhóm test</li>
  </ol>
  <fieldset class="coding-controls coding-options" data-coding-interactive hidden>
    <legend>So kết quả theo bản chạy</legend>
    <label><input type="radio" name="csv-patch" value="base" checked> Repo gốc</label>
    <label><input type="radio" name="csv-patch" value="a"> Patch A</label>
    <label><input type="radio" name="csv-patch" value="b"> Patch B</label>
  </fieldset>
  <table class="coding-ci-table" aria-label="Kết quả giả lập của test CSV và JSON">
    <thead><tr><th scope="col">Bản chạy</th><th scope="col">CSV<br><small>FAIL_TO_PASS</small></th><th scope="col">JSON<br><small>PASS_TO_PASS</small></th></tr></thead>
    <tbody>
      <tr data-patch="base"><th scope="row">Repo gốc</th><td data-result="fail">Lỗi</td><td data-result="pass">Đạt</td></tr>
      <tr data-patch="a"><th scope="row">Patch A</th><td data-result="pass">Đạt</td><td data-result="pass">Đạt</td></tr>
      <tr data-patch="b"><th scope="row">Patch B</th><td data-result="pass">Đạt</td><td data-result="fail">Lỗi</td></tr>
    </tbody>
  </table>
  <p class="coding-score" id="csv-patch-status" role="status" data-coding-interactive hidden></p>
  <p class="coding-static">Cả hai patch đều áp được và làm test CSV đạt. Patch A giữ test JSON đạt nên được tính là resolved. Patch B làm JSON đang đúng thành lỗi, tức gây hồi quy, nên bị đánh rớt.</p>
</figure>

<figure class="slide-excerpt" id="slide-048">
<img src="../site/assets/images/lecture-18/slide-048.png" width="1600" height="900" loading="lazy" decoding="async" alt="Phân bố task trên các repo và thống kê kích cỡ task trong SWE-bench gốc.">
<figcaption><span class="tag">Slide gốc · trang PDF 48</span> Phân bố task trên các repo và thống kê kích cỡ task trong SWE-bench gốc.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=48">Mở trang PDF 48</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-048" aria-label="Phóng to slide trang 48">Phóng to hình</button>
</figure>

Biểu đồ tròn cho thấy số nhiệm vụ ở từng repo. Bảng bên phải cho thấy kích thước repo, bản sửa và bộ test. Repo có nhiều nhiệm vụ sẽ ảnh hưởng nhiều hơn đến điểm trung bình. Khi dùng điểm đó để chọn công cụ cho dự án của mình, hãy kiểm tra mức tương đồng về ngôn ngữ và dạng công việc.

**Baseline** là cấu hình dùng làm mốc so sánh. Baseline gốc dùng [BM25](lecture-03.md), cách xếp hạng tệp theo độ khớp của từ khóa trong issue và nội dung tệp. Nó đưa các tệp được chọn vào context rồi yêu cầu model sinh patch. Cách tìm tài liệu liên quan trước khi sinh câu trả lời gọi là **Retrieval-Augmented Generation (RAG)**. Với vòng lặp Agent, model có thể chủ động tìm tệp, sửa trong repo và chạy test. Đến cuối, harness lấy diff từ trạng thái thật. Với CSV, khi giao cả repo, Agent phải tìm bộ xuất được registry chọn, xem hàm nào gọi nó và giữ đúng quy ước xuống dòng và mã hóa ký tự.

**Nghiên cứu bổ sung.** SWE-bench **Lite** gồm 300 nhiệm vụ được dùng trong các phân tích của SWE-agent. **Verified** gồm 500 nhiệm vụ đã được con người rà soát về độ rõ của đề, tính công bằng của test và khả năng dựng môi trường. Khi so hai điểm số, xem chúng đến từ tập nhiệm vụ nào và dùng cùng model, harness, giới hạn chạy và quyền truy cập dữ liệu hay không. [SWE-agent, §4](https://arxiv.org/abs/2405.15793) · [SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/).

</section>

<section id="swe-agent" markdown="1">

## 6. SWE-agent thiết kế lại giao diện với máy tính

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-18/lecture18.pdf#page=54">Slide 54–63</a> · 47:28–01:00:19</p>

SWE-agent thiết kế **ACI** tương tự một API nội bộ dành cho model. Nếu model cứ lặp lệnh vì phản hồi trống, hãy kiểm tra cấu trúc phản hồi trước khi đổi model.

- **Lệnh chạy xong nhưng không in gì.** `stdout` là luồng đầu ra thông thường, `stderr` là luồng chẩn đoán, và **exit code** là mã kết thúc. Bài giảng kể một trace cũ trong đó model đọc phản hồi rỗng như việc người dùng im lặng rồi lặp lệnh. Khi ghi tệp CSV thành công mà không có dòng nào được in, hãy xem mã thoát và kiểm tra tệp thực tế.
- **Sửa nhiều dòng.** SWE-agent cung cấp lệnh thay một khoảng dòng và hiển thị kết quả tại chỗ. Cần nói rõ thay từ dòng 10 đến 12 có tính cả dòng 12 hay không. **Lint** là bước kiểm tra tĩnh trên code. Nếu bản sửa tạo lỗi thuộc nhóm mà linter phát hiện, editor có thể hoàn tác và trả dòng lỗi cho model. Test sẽ kiểm tiếp hành vi mà lint chưa kiểm được.

**Diễn giải.** Với `{"output":""}`, Agent chỉ thấy chuỗi rỗng. Phản hồi dưới đây cho biết tiến trình đã kết thúc với mã 0. Với lệnh ghi CSV, bước kiểm chứng tiếp theo là đọc dữ liệu hoặc chạy round-trip test.

```json
{
  "status": "completed",
  "exit_code": 0,
  "stdout": "",
  "stderr": ""
}
```

<figure class="slide-excerpt" id="slide-058">
<img src="../site/assets/images/lecture-18/slide-058.png" width="1600" height="900" loading="lazy" decoding="async" alt="SWE-agent so Bash thuần, edit theo dòng và edit có bước kiểm tra lint.">
<figcaption><span class="tag">Slide gốc · trang PDF 58</span> SWE-agent so Bash thuần, edit theo dòng và edit có bước kiểm tra lint.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=58">Mở trang PDF 58</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-058" aria-label="Phóng to slide trang 58">Phóng to hình</button>
</figure>

So khung Bash-only với hai nhánh có editor. Tìm nơi phản hồi hiển thị dòng bị sửa và nơi lint khiến thay đổi bị hủy. Nếu cùng một lỗi cú pháp lặp sau nhiều lần thử, trace cần cho biết tệp hiện giữ phiên bản nào.

- **Tìm kiếm và xem tệp.** Một truy vấn rộng có thể trả hàng trăm kết quả. Trả danh sách tóm tắt với vị trí từng kết quả giúp model chọn chỗ đọc tiếp. **File viewer** cho model thấy dòng đang xem cùng vùng lân cận. Nếu cho quá ít dòng, model có thể bỏ lỡ phần khai báo hàm. Nếu đưa cả tệp dài, thông tin quan trọng phải cạnh tranh với nhiều nội dung không liên quan.

<figure class="slide-excerpt" id="slide-059">
<img src="../site/assets/images/lecture-18/slide-059.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ba cách tìm tệp từ Bash thuần, search từng hit đến trả kết quả tóm lược.">
<figcaption><span class="tag">Slide gốc · trang PDF 59</span> Ba cách tìm tệp từ Bash thuần, search từng hit đến trả kết quả tóm lược.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=59">Mở trang PDF 59</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-059" aria-label="Phóng to slide trang 59">Phóng to hình</button>
</figure>

**Diễn giải.** Ở Search V1, model mở từng kết quả tìm được. Ở Search V2, hãy nhìn truy vấn đã thu hẹp theo định nghĩa lớp và bản tóm tắt kết quả. Với CSV, có thể tìm chỗ định nghĩa bộ ghi và chỗ registry gọi nó trước khi mở cả tệp.

- **Context management** là việc chọn thông tin gửi lại cho model ở các lượt sau. **Context compression** rút gọn log hoặc lịch sử để giảm lượng token model phải đọc. Bản rút gọn có thể bỏ mất dữ kiện như lần sửa đã bị hoàn tác. Khi đó một hiểu nhầm về trạng thái repo dễ dẫn đến nhiều bước sai liên tiếp, gọi là **cascading failures**. Giữ bằng chứng về tệp, trạng thái và test đang lỗi, đồng thời lưu trace đầy đủ để tra lại. [Agent Memory](lecture-07.md).

<figure class="slide-excerpt" id="slide-060">
<img src="../site/assets/images/lecture-18/slide-060.png" width="1600" height="900" loading="lazy" decoding="async" alt="SWE-agent gom output cũ, bỏ lỗi định dạng đã qua và ghi rõ khi không có output.">
<figcaption><span class="tag">Slide gốc · trang PDF 60</span> SWE-agent gom output cũ, bỏ lỗi định dạng đã qua và ghi rõ khi không có output.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=60">Mở trang PDF 60</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-060" aria-label="Phóng to slide trang 60">Phóng to hình</button>
</figure>

Các mũi tên trong hình chỉ ba cách xử lý phản hồi. Bỏ thông báo lỗi định dạng đã xử lý, rút gọn các kết quả cũ và thông báo rõ khi lệnh không in gì. Với CSV, cần giữ thông tin tệp nào đã sửa, test nào còn đỏ và lần chỉnh sửa nào đã bị hoàn tác.

### Đọc bảng kết quả và bảng ablation

<figure class="slide-excerpt" id="slide-061">
<img src="../site/assets/images/lecture-18/slide-061.png" width="1600" height="900" loading="lazy" decoding="async" alt="Tỷ lệ resolved và chi phí theo thiết lập RAG, shell-only và SWE-agent.">
<figcaption><span class="tag">Slide gốc · trang PDF 61</span> Tỷ lệ resolved và chi phí theo thiết lập RAG, shell-only và SWE-agent.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=61">Mở trang PDF 61</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-061" aria-label="Phóng to slide trang 61">Phóng to hình</button>
</figure>

**Nội dung bài giảng.** Với GPT-4 Turbo, paper báo **1,31%** cho RAG và **12,47%** cho SWE-agent trên full SWE-bench, tức tăng **11,16 điểm phần trăm**. Hai cấu hình khác cả vòng lặp và cách dùng công cụ. Trên Lite, so hai hàng shell-only và SWE-agent cùng GPT-4 Turbo cho **11,00% và 18,00%**. Cột `$ Avg. Cost` trong thiết lập lịch sử lấy chi phí suy luận API trung bình trên các nhiệm vụ giải được. [SWE-agent, §4 và Table 1](https://arxiv.org/html/2405.15793v3#S4).

**Ablation** là thí nghiệm bỏ hoặc thay một thành phần trong khi giữ các phần còn lại để đo tác động. Bảng trên slide 62 trình bày các biến thể của editor, search, file viewer và cách giữ context. [SWE-agent, Table 3](https://arxiv.org/abs/2405.15793).

<figure class="slide-excerpt" id="slide-062">
<img src="../site/assets/images/lecture-18/slide-062.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ablation của editor, search, file viewer và context trên SWE-bench Lite.">
<figcaption><span class="tag">Slide gốc · trang PDF 62</span> Ablation của editor, search, file viewer và context trên SWE-bench Lite.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=62">Mở trang PDF 62</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-062" aria-label="Phóng to slide trang 62">Phóng to hình</button>
</figure>

**Diễn giải.** Chọn một nhóm cột, ví dụ File Viewer. Đọc hàng 100 dòng làm baseline rồi so hai biến thể ở cùng nhóm. Mỗi chênh lệch gắn với một thay đổi riêng trong cấu hình gốc. Cộng các chênh lệch sẽ bỏ qua tương tác giữa các thành phần.

<figure class="coding-visual" id="file-viewer-ablation" markdown="0">
  <figcaption><span class="tag extra">Nghiên cứu bổ sung</span><strong>Tỷ lệ resolved khi đổi cửa sổ xem tệp</strong></figcaption>
  <p class="subtle">SWE-agent với GPT-4 Turbo (<code>gpt-4-1106-preview</code>) trên SWE-bench Lite (300 nhiệm vụ). Chỉ thay số dòng file viewer hiển thị.</p>
  <ul class="coding-bars" aria-label="Tỷ lệ nhiệm vụ resolved theo cấu hình file viewer">
    <li><span>30 dòng</span><span class="coding-bar" aria-hidden="true"><span style="--bar-width:71.5%"></span></span><strong>14,3%</strong></li>
    <li><span>100 dòng <small>(mốc)</small></span><span class="coding-bar" aria-hidden="true"><span style="--bar-width:90%"></span></span><strong>18,0%</strong></li>
    <li><span>Cả tệp</span><span class="coding-bar" aria-hidden="true"><span style="--bar-width:63.5%"></span></span><strong>12,7%</strong></li>
  </ul>
  <div class="coding-bar-axis" aria-hidden="true"><span>0%</span><span>10%</span><span>20%</span></div>
  <p class="subtle">So với 100 dòng, tỷ lệ giảm 3,7 điểm phần trăm với 30 dòng và 5,3 điểm với cả tệp. Kết quả áp dụng cho thiết lập này. <a href="https://arxiv.org/html/2405.15793v3#S4.T3">SWE-agent, Table 3</a>.</p>
</figure>

### Đọc trajectory để tìm việc cần sửa

<figure class="slide-excerpt" id="slide-063">
<img src="../site/assets/images/lecture-18/slide-063.png" width="1600" height="900" loading="lazy" decoding="async" alt="Tần suất action theo lượt trên các ca thành công và phân bố loại lỗi trên các ca chưa giải được.">
<figcaption><span class="tag">Slide gốc · trang PDF 63</span> Tần suất action theo lượt trên các ca thành công và phân bố loại lỗi trên các ca chưa giải được.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=63">Mở trang PDF 63</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-063" aria-label="Phóng to slide trang 63">Phóng to hình</button>
</figure>

**Diễn giải.** Hình trái đếm hành động ở từng lượt trong **286 phiên giải thành công**. Đến các lượt muộn, nhiều phiên đã kết thúc nên cột thấp hơn. Slide và lời giảng cho thấy Agent thường tìm code hoặc dựng test tái hiện lỗi ở đầu phiên. Hình phải thống kê **những nhiệm vụ chưa giải được**. Loại lỗi do một model gán dựa trên trace. Trước khi sửa harness theo tỷ lệ này, hãy đọc một số trace được lấy mẫu để kiểm tra nhãn có đúng với lỗi đã xảy ra không. [SWE-agent, Figures 7–8](https://arxiv.org/abs/2405.15793).

**Hỏi đáp · 56:25–58:08.** Giảng viên đề xuất chạy lặp để thấy độ dao động và làm ablation trên tập nhỏ nếu đánh giá cả bộ quá đắt. Với CSV, dùng cùng model, cùng commit gốc và cùng giới hạn chạy. Chỉ đổi cách trình bày kết quả tìm kiếm. Với mỗi nhiệm vụ, so số lượt tìm, thời gian, số token model đọc và sinh, cùng kết quả test giữa hai cấu hình. Báo số lần chạy và tập nhiệm vụ để người đọc biết kết quả áp dụng đến đâu.

### Tìm nguyên nhân từ trace và kết quả chấm

**Diễn giải.** Bảng dưới đây áp dụng cách đọc trace vào repo CSV giả lập. Các dòng là dấu hiệu chẩn đoán và bước kiểm chứng.

| Loại lỗi | Dấu hiệu và cách kiểm tra |
| --- | --- |
| Định vị | Agent sửa bộ đọc dù lỗi xuất hiện từ đầu ra của exporter. Tái hiện lỗi và lần từ registry đến hàm ghi. |
| Context | Trace gốc ghi lần sửa bị hoàn tác, còn bản tóm tắt bỏ qua. Đối chiếu diff hiện tại với bản ghi chuẩn. |
| Công cụ | Lệnh không trả stdout hoặc bị timeout. Đọc trạng thái, mã thoát và kiểm lại tệp trước khi thử lại. |
| Giả thuyết | Agent cho rằng lỗi chỉ nằm ở dấu phẩy. Thử thêm ngoặc kép và xuống dòng để kiểm giả thuyết. |
| Vòng lặp | Nhiều lượt cho cùng kết quả và diff không đổi. Đổi cách kiểm tra hoặc dừng khi chạm giới hạn. |
| Hồi quy | CSV đạt nhưng JSON đỏ. Chạy PASS_TO_PASS trên bản gốc và bản đã áp patch. |
| Báo hoàn thành sớm | Agent nộp patch ngay sau khi lệnh sửa trả mã 0. Chấm lại trên snapshot sạch. |
| Bộ chấm | Test bị thay đổi hoặc bỏ sót hành vi cần giữ. Kiểm diff, bảo vệ test gốc và kiểm phạm vi bao phủ. Tối ưu điểm bằng cách làm yếu phép đo là một dạng **reward hacking**. |

### Chi phí cho mỗi nhiệm vụ giải được

**Diễn giải.** Tính **cost per resolved task** bằng tổng chi phí mọi lần chạy, gồm retry và các lần thất bại, chia cho số nhiệm vụ được bộ chấm xác nhận. Đếm mỗi nhiệm vụ giải được một lần. Khi số nhiệm vụ giải được bằng 0, báo chỉ số **không xác định** cùng tổng chi phí và số nhiệm vụ đã thử.

| Cùng 100 nhiệm vụ, số liệu giả định | A | B |
| --- | ---: | ---: |
| Nhiệm vụ giải được | 60 | 75 |
| Tổng chi phí | $30 | $60 |
| Chi phí mỗi nhiệm vụ giải được | $0,50 | $0,80 |

B giải thêm 15 nhiệm vụ và tốn thêm $30. Báo cả tỷ lệ giải được, chi phí và độ trễ p50/p95, tức thời gian mà 50% hoặc 95% các lần chạy hoàn tất trong mức đó. Dùng cùng tập nhiệm vụ, giới hạn chạy và cách tính chi phí. Ghi rõ các khoản được tính, chẳng hạn suy luận và thời gian chạy môi trường.

</section>

<section id="architectures" markdown="1">

## 7. Ai chọn bước tiếp theo?

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-18/lecture18.pdf#page=65">Slide 65–73</a> · 01:00:37–01:13:53</p>

Một **workflow** quy định các pha từ trước, giống cách pipeline CI quy định bước build, test rồi đóng gói. Model vẫn có thể chọn cách tìm hoặc sửa bên trong mỗi pha. Một Agent theo ReAct có thể tự quyết định quay lại tìm vị trí lỗi khi test cho thấy giả thuyết ban đầu sai. Để so các hệ thống dưới đây, hãy xem chúng cho model chọn những bước nào, cấp thông tin gì và cho thử bao nhiêu hướng.

| Cách điều phối | Ví dụ | Đánh đổi |
| --- | --- | --- |
| Workflow theo pha | Agentless lần lượt định vị, sửa và xác minh. | Điểm chuyển pha rõ, cần thiết kế đường quay lại nếu giả thuyết sai. |
| Agent loop | SWE-agent chọn bước mới từ phản hồi của bước trước. | Linh hoạt khi test cho bằng chứng mới, cần ngân sách và tiêu chí dừng. |
| Search | SWE-Search mở nhiều nhánh. CodeMonkeys thử nhiều patch rồi chọn. | Có thêm phương án để so, tốn tài nguyên và phụ thuộc bộ xác minh. |

### Workflow và cấu trúc code

**AutoCodeRover** cho model tìm theo các thành phần của code như lớp và phương thức. Sau mỗi truy vấn, model có thể thu hẹp phạm vi trước khi sinh patch. Khi có test phù hợp, **spectrum-based fault localization** đối chiếu những dòng code được chạy trong các test lỗi và test đạt để gợi ý đoạn đáng xem. Ví dụ, nếu một đoạn ghi hàng được chạy trong nhiều ca CSV lỗi và ít ca đạt, đó là nơi nên xem sớm hơn. Tín hiệu này giúp xếp thứ tự kiểm tra, phần còn lại vẫn cần xác nhận bằng code và test. [AutoCodeRover](https://arxiv.org/abs/2404.05427).

<figure class="slide-excerpt" id="slide-066">
<img src="../site/assets/images/lecture-18/slide-066.png" width="1600" height="900" loading="lazy" decoding="async" alt="AutoCodeRover chia thu thập context và sinh patch thành hai pha có vòng lặp.">
<figcaption><span class="tag">Slide gốc · trang PDF 66</span> AutoCodeRover chia thu thập context và sinh patch thành hai pha có vòng lặp.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=66">Mở trang PDF 66</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-066" aria-label="Phóng to slide trang 66">Phóng to hình</button>
</figure>

**Diễn giải.** Theo hai khung nét đứt. Vòng lặp trái thu thập context đến khi tìm được vị trí nghi ngờ, vòng lặp phải sinh patch có thể áp. Với CSV, một search theo tên method có thể bỏ sót vị trí sử dụng gián tiếp qua registry.

**Agentless** đặt sẵn ba pha **localize → repair → validate**, tức tìm chỗ cần sửa, sinh bản sửa và kiểm tra để chọn bản nộp. Pha đầu thu hẹp từ tệp đến lớp hoặc hàm rồi đến vùng dòng cụ thể. Trong lời giảng còn có gợi ý dùng **call graph**, sơ đồ hàm nào gọi hàm nào, hoặc **language server**, dịch vụ IDE dùng để tìm định nghĩa và tham chiếu. Các nguồn thông tin này có thể giúp khi người đọc hoặc Agent cần lần theo chỗ gọi qua nhiều tệp. [Agentless](https://arxiv.org/abs/2407.01489).

<figure class="slide-excerpt" id="slide-068">
<img src="../site/assets/images/lecture-18/slide-068.png" width="1600" height="900" loading="lazy" decoding="async" alt="Agentless đi từ định vị vị trí sửa tới sinh ứng viên và xác thực patch.">
<figcaption><span class="tag">Slide gốc · trang PDF 68</span> Agentless đi từ định vị vị trí sửa tới sinh ứng viên và xác thực patch.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=68">Mở trang PDF 68</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-068" aria-label="Phóng to slide trang 68">Phóng to hình</button>
</figure>

**Diễn giải.** Theo sơ đồ từ tìm vị trí đến sinh và kiểm tra bản sửa. Nếu pha đầu bỏ sót CSV exporter, pha sửa không thấy đoạn code cần chỉnh. Có thể đo **recall** bằng cách xem danh sách tìm được bao phủ bao nhiêu vị trí đã biết là cần thiết. Nếu có hai vị trí cần sửa và chỉ tìm được một, recall là 1/2.

### Nhiều công cụ và nhiều đường đi

**OpenHands** là nền tảng để xây và chạy Agent. **Agent abstraction** là giao diện chung để cắm các cách ra quyết định khác nhau. **Event stream** ghi theo thứ tự các hành động và phản hồi. **Runtime** là phần chạy lệnh hoặc điều khiển công cụ như trình duyệt. Với lỗi hiển thị CSV trên trang xem trước, ảnh chụp có thể xác nhận triệu chứng. Đọc dữ liệu sau khi trình đọc CSV phân tích sẽ giúp xác định lỗi ở bộ xuất hay ở giao diện. [OpenHands, §2 và Figure 2](https://arxiv.org/abs/2407.16741).

<figure class="slide-excerpt" id="slide-067">
<img src="../site/assets/images/lecture-18/slide-067.png" width="1600" height="900" loading="lazy" decoding="async" alt="OpenHands trao đổi action và observation qua event stream với runtime.">
<figcaption><span class="tag">Slide gốc · trang PDF 67</span> OpenHands trao đổi action và observation qua event stream với runtime.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=67">Mở trang PDF 67</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-067" aria-label="Phóng to slide trang 67">Phóng to hình</button>
</figure>

Theo action qua Event Stream tới Agent Runtime, rồi tìm đường observation trở về. Công cụ mới thay đổi những gì Agent quan sát được và có thể thực hiện. Khi so hiệu năng, hãy ghi lại công cụ nào được bật.

**SWE-Search** dùng **tree search**, tức lưu nhiều hướng thử như các nhánh của một cây và chọn nhánh nên xét tiếp dựa trên đánh giá. Một nhánh có thể kiểm xem registry chọn nhầm bộ xuất. Nhánh khác xem lỗi nằm ở **serialization**, tức cách chuyển dữ liệu trong bộ nhớ thành chuỗi CSV. Mỗi nhánh cần dùng đúng trạng thái repo của nó, tương tự khi bạn dùng hai thư mục Git worktree để thử hai bản sửa độc lập.

**CodeMonkeys**, được nhắc ở 01:06:36–01:07:37, dành tài nguyên để thử nhiều bản sửa rồi chọn một bản nộp. Nếu test dùng để chọn bỏ sót lỗi dấu ngoặc kép, sinh thêm phương án vẫn có thể dẫn tới việc chọn sai. [SWE-Search](https://arxiv.org/abs/2410.20285) · [CodeMonkeys](https://scalingintelligence.stanford.edu/pubs/codemonkeys/).

<figure class="slide-excerpt" id="slide-069">
<img src="../site/assets/images/lecture-18/slide-069.png" width="1600" height="900" loading="lazy" decoding="async" alt="SWE-Search mở rộng cây trạng thái và dùng đánh giá để chọn nhánh.">
<figcaption><span class="tag">Slide gốc · trang PDF 69</span> SWE-Search mở rộng cây trạng thái và dùng đánh giá để chọn nhánh.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=69">Mở trang PDF 69</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-069" aria-label="Phóng to slide trang 69">Phóng to hình</button>
</figure>

**Diễn giải.** Xem cách sơ đồ mở các nhánh từ một trạng thái rồi chấm để chọn hướng đi tiếp. Nếu các nhánh đều thử cùng một cách xử lý dấu ngoặc kép, tăng số nhánh sẽ tốn thêm lượt mà vẫn bỏ qua những nguyên nhân khác.

### Harness gọn và công cụ được tạo trong lúc làm

**mini-SWE-agent** minh họa một vòng lặp gọn với Bash làm công cụ chính. Con số khoảng 100 dòng mô tả phần điều phối cốt lõi. Kết nối tới model, môi trường chạy và chương trình khởi động Agent nằm ở các phần riêng. **live-SWE-agent** cho model điều chỉnh scaffold trong lúc giải bài, chẳng hạn gộp nhiều phép kiểm tra lặp lại thành một script dùng trong phiên. Để biết cách này có ích với nhiệm vụ khác hay không, cần thử trên những nhiệm vụ chưa dùng lúc thiết kế và tính cả chi phí tạo công cụ. [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent) · [Live-SWE-agent](https://arxiv.org/abs/2511.13646).

<figure class="slide-excerpt" id="slide-071">
<img src="../site/assets/images/lecture-18/slide-071.png" width="1600" height="900" loading="lazy" decoding="async" alt="Live-SWE-agent điều chỉnh scaffold khi đang làm task, bắt đầu từ một Agent tối giản.">
<figcaption><span class="tag">Slide gốc · trang PDF 71</span> Live-SWE-agent điều chỉnh scaffold khi đang làm task, bắt đầu từ một Agent tối giản.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=71">Mở trang PDF 71</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-071" aria-label="Phóng to slide trang 71">Phóng to hình</button>
</figure>

**Diễn giải.** Trong sơ đồ, theo phản hồi từ môi trường về Agent và tìm nơi Agent tạo công cụ trong lúc chạy. Đọc tên hai benchmark dưới biểu đồ trước khi so điểm. Với CSV, Agent có thể tạo script đọc lại dữ liệu đã xuất cho nhiều đầu vào. Bộ chấm cuối cần chạy các kiểm tra của mình để kết quả phản ánh đúng yêu cầu của nhiệm vụ.

**Nội dung bài giảng · 43:49–45:48 và 01:08:57–01:13:25.** Có ba nơi có thể thay đổi cách hệ thống làm việc.

- **Inference time** là khi model đã được huấn luyện và đang phục vụ một yêu cầu. Đổi cách hiển thị tệp, cấp thêm một tool hoặc sinh script trong lúc chạy là các thay đổi ở harness. Các tham số đã học của model, còn gọi là **weights**, vẫn giữ nguyên.
- **Post-training** là huấn luyện thêm trên model đã có. Ví dụ, dùng dữ liệu tương tác với terminal để model học cách đọc từng đoạn tệp. Model có thói quen này có thể cần ít hỗ trợ hơn từ file viewer chuyên dụng.
- **Pre-training** là giai đoạn huấn luyện ban đầu để tạo model nền, trước khi điều chỉnh nó cho các cách sử dụng cụ thể.

**Recursive self-improvement (RSI)**, hay tự cải tiến qua nhiều vòng, là câu hỏi liệu hệ thống có thể dùng phiên bản đã cải tiến để tiếp tục cải tiến hay không. Cải tiến công cụ hoặc harness có thể giữ nguyên weights. Một script hữu ích cung cấp bằng chứng cho phiên đã thử. Muốn đánh giá khả năng tự cải tiến, cần đo kết quả qua nhiều vòng trên các nhiệm vụ mới.

### Sandbox và quyền của Coding Agent

**Nghiên cứu bổ sung.** **Sandbox** giới hạn tài nguyên mà lệnh do Agent đề xuất có thể sử dụng. Một **Git worktree** tách thư mục và trạng thái làm việc trong cùng repository. Ranh giới truy cập tệp, mạng và thông tin xác thực do môi trường thực thi cung cấp. Container cũng cần cấu hình cách ly phù hợp. [Git worktree](https://git-scm.com/docs/git-worktree) · [NIST SP 800-190](https://www.nist.gov/publications/application-container-security-guide).

| Điểm kiểm soát | Áp dụng với repo CSV |
| --- | --- |
| Policy và phê duyệt | Cho đọc và sửa trong workspace theo quyền tối thiểu. Yêu cầu phê duyệt riêng cho push, deploy hoặc thao tác nhạy cảm. |
| Sandbox khi thực thi | Giới hạn vùng tệp được đọc và ghi, mạng, CPU và thời gian. Giữ Docker socket và secrets ngoài môi trường chạy test. Khi công việc cần thông tin xác thực, dùng quyền hẹp và thời hạn ngắn. |
| Dữ liệu đi vào context | README, issue và output là dữ liệu đầu vào. **Prompt injection** là khi nội dung đó tìm cách hướng Agent sang hành động khác. Harness kiểm quyền tại ranh giới thực thi, kể cả khi dữ liệu đầu vào tự nhận là chỉ dẫn cấp quyền. |
| Đánh giá và truy vết | Ghi lại lệnh, quyết định cấp quyền và kết quả để kiểm tra sau. Chạy test độc lập trên patch đã nộp, giữ bộ chấm ngoài vùng sửa của Agent. |

Phân công trong nhóm có thể đi theo luồng **Issue → Agent trong workspace riêng → CI và kiểm tra bảo mật → pull request có người duyệt**. Bộ chấm kiểm tiêu chí đã định. Người duyệt xem sự phù hợp của diff với yêu cầu, hành vi chưa có test và quyền cần thiết để đưa thay đổi vào hệ thống. [OWASP LLM01 — Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) · [OWASP LLM06 — Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/).

</section>

<section id="next-evals" markdown="1">

## 8. Khi nào cần một benchmark mới?

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-18/lecture18.pdf#page=75">Slide 75–84</a> · 01:13:58–01:22:17</p>

Khi phần lớn hệ thống đạt gần điểm tối đa trên một tập kiểm, tập đó ít phân biệt được cải tiến mới. Bài giảng mô tả vòng lặp giữa **đánh giá, dữ liệu và phát triển Agent**. Nhóm phát triển dùng kết quả đánh giá để tìm kỹ năng còn yếu, thu thập ví dụ luyện tập hoặc sửa harness, rồi xây phép đo cho việc còn chưa được kiểm. Nếu bài kiểm hoặc lời giải đã lọt vào dữ liệu huấn luyện, điểm có thể phản ánh việc model từng thấy bài. Rủi ro này gọi là **data contamination**. Nguồn gốc dữ liệu cần được theo dõi ngay cả với các issue mới công bố.

**Diễn giải.** Chọn benchmark theo đầu vào, sản phẩm cần nộp và cách chấm. Bảng này nhóm theo phạm vi nhiệm vụ. Mỗi benchmark có tập bài và tiêu chí riêng, vì vậy tỷ lệ đạt chỉ có thể so trực tiếp trong cùng thiết lập.

| Phạm vi | Ví dụ | Sản phẩm bộ chấm kiểm tra |
| --- | --- | --- |
| Sinh hàm | HumanEval | Hàm Python được chấm bằng test. |
| Tương tác qua terminal | InterCode, Terminal-Bench | Hành vi hoặc trạng thái môi trường sau các lệnh. |
| Sửa repo có sẵn | SWE-bench | Patch sửa issue và giữ hành vi cũ đã có test. |
| Xây chương trình hoặc repo | Commit0, NL2RepoBench, ProgramBench | Repo hoàn chỉnh hoặc chương trình thực thi. |
| Kỹ nghệ ML và tái lập nghiên cứu | MLE-bench, PaperBench, PostTrainBench | Bài nộp, quy trình hoặc model theo yêu cầu từng bài. |
| Tự phát hiện vấn đề | SWE-sweep, SWEeper-Bench | Báo cáo lỗi kèm bằng chứng và bản sửa nếu đề yêu cầu. |

Khi điểm cao, kiểm lại số hành vi được test bao phủ, khả năng bộ chấm bị qua mặt và khả năng hệ thống áp dụng được khi đổi repo hoặc dạng bài. Sự ổn định trên tập mới giúp đánh giá khả năng khái quát hóa (**generalization**).

### Từ sửa code đến nộp một sản phẩm kiểm được

Các biến thể SWE-bench mở rộng ngôn ngữ, repo, loại issue hoặc đưa hình ảnh vào đề bài. **Terminal-Bench** đánh giá các công việc thực hiện qua terminal, như xử lý dữ liệu hoặc tạo sản phẩm phần mềm. Paper bản **2.0** mô tả **89 nhiệm vụ** được tuyển chọn, mỗi nhiệm vụ có môi trường, lời giải do người viết và test để xác minh. Nhiệm vụ hoặc bộ chấm có thể thay đổi theo phiên bản. Khi so điểm, hãy kiểm tra hai lần chạy dùng phiên bản nào. [Terminal-Bench 2.0](https://arxiv.org/abs/2601.11868).

<figure class="slide-excerpt" id="slide-078">
<img src="../site/assets/images/lecture-18/slide-078.png" width="1600" height="900" loading="lazy" decoding="async" alt="Một task Terminal-Bench gồm chỉ dẫn, môi trường thực thi và phép chấm.">
<figcaption><span class="tag">Slide gốc · trang PDF 78</span> Một task Terminal-Bench gồm chỉ dẫn, môi trường thực thi và phép chấm.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=78">Mở trang PDF 78</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-078" aria-label="Phóng to slide trang 78">Phóng to hình</button>
</figure>

**Diễn giải.** Tìm đề bài, môi trường khởi tạo, lời giải tham chiếu và test trong hình. Một nhiệm vụ có thể yêu cầu Agent tạo báo cáo HTML từ CSV và ghi tệp ở đúng vị trí. Mã thoát 0 chỉ cho biết lệnh cuối báo thành công. Bộ kiểm tra còn cần mở tệp và đối chiếu nội dung báo cáo với dữ liệu thật.

**MLE-bench** lấy các bài thi Kaggle để đo khả năng xây và đánh giá model trên dữ liệu. **PaperBench** yêu cầu tái lập kết quả nghiên cứu và dùng **rubric**, tức bảng tiêu chí chấm theo từng phần việc. **PostTrainBench** hỏi Agent có thể cải thiện một model có sẵn bằng cách huấn luyện thêm trong giới hạn tài nguyên hay không. Tùy đề, sản phẩm cần nộp là model đã huấn luyện, một quy trình có thể chạy lại hoặc kết quả trên tập kiểm riêng. [MLE-bench](https://arxiv.org/abs/2410.07095) · [PaperBench](https://arxiv.org/abs/2504.01848) · [PostTrainBench](https://posttrainbench.com/).

<figure class="slide-excerpt" id="slide-079">
<img src="../site/assets/images/lecture-18/slide-079.png" width="1600" height="900" loading="lazy" decoding="async" alt="MLE-bench, PaperBench và PostTrainBench dùng các đầu ra và verifier khác nhau cho công việc ML.">
<figcaption><span class="tag">Slide gốc · trang PDF 79</span> MLE-bench, PaperBench và PostTrainBench dùng các đầu ra và verifier khác nhau cho công việc ML.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=79">Mở trang PDF 79</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-079" aria-label="Phóng to slide trang 79">Phóng to hình</button>
</figure>

Theo đường từ Agent đến sản phẩm nộp và bộ chấm (**grader**) trong từng hình. Với bài tái lập thí nghiệm, xem tiêu chí nào yêu cầu chạy lại và thu được kết quả. Với model đã huấn luyện, xem điểm được đo trên phần dữ liệu nào, gọi là **split**, và hệ thống đã dùng bao nhiêu tài nguyên.

### Viết cả chương trình hoặc tự tìm việc cần sửa

**Commit0** bắt đầu từ repo khung, yêu cầu hoàn thiện code theo đặc tả và test. **NL2RepoBench** yêu cầu xây repo từ bản mô tả chức năng bằng ngôn ngữ tự nhiên. **ProgramBench** đưa một chương trình có thể chạy và tài liệu để Agent quan sát hành vi rồi viết và build chương trình có hành vi tương đương trên các ca kiểm. Với bộ chuyển CSV giả lập, có thể chạy hai chương trình trên cùng dữ liệu và so kết quả với tên tiếng Việt, trường chứa ký tự xuống dòng hoặc tham số không hợp lệ. [Commit0](https://arxiv.org/abs/2412.01769) · [NL2RepoBench](https://arxiv.org/abs/2512.12730) · [ProgramBench](https://arxiv.org/abs/2605.03546).

<figure class="slide-excerpt" id="slide-080">
<img src="../site/assets/images/lecture-18/slide-080.png" width="1600" height="900" loading="lazy" decoding="async" alt="Commit0, NL2RepoBench và ProgramBench chọn dạng đặc tả khác nhau khi yêu cầu viết cả chương trình.">
<figcaption><span class="tag">Slide gốc · trang PDF 80</span> Commit0, NL2RepoBench và ProgramBench chọn dạng đặc tả khác nhau khi yêu cầu viết cả chương trình.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=80">Mở trang PDF 80</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-080" aria-label="Phóng to slide trang 80">Phóng to hình</button>
</figure>

**Diễn giải.** So đầu vào ở hình trái và trên phải. Commit0 trao cấu trúc repo, ProgramBench trao một chương trình có thể quan sát qua hành vi. Biểu đồ NL2RepoBench ở dưới báo average score trong thiết lập của công trình đó. Hành vi tương đương trên bộ test chỉ bao phủ những giao diện và input đã được kiểm.

**Proactive evaluation** chấm cả việc tự tìm vấn đề cần xử lý. Trong **SWE-sweep** và **SWEeper-Bench**, Agent nhận repo với ít chỉ dẫn về lỗi cụ thể hơn một GitHub issue thông thường. [Slide 82](../docs/lecture-18/lecture18.pdf#page=82) · [SWEeper-Bench](https://arxiv.org/abs/2610.14096).

**Diễn giải.** Có thể chấm riêng Agent tìm đúng bao nhiêu lỗi, sửa đúng bao nhiêu lỗi, làm hỏng hành vi cũ bao nhiêu lần và báo nhầm bao nhiêu lỗi. Với CSV, một snapshot đã xử lý đúng dấu phẩy và ngoặc kép có thể dùng để kiểm tra xem Agent có báo nhầm lỗi xuất dữ liệu hay không.

<figure class="slide-excerpt" id="slide-082">
<img src="../site/assets/images/lecture-18/slide-082.png" width="1600" height="900" loading="lazy" decoding="async" alt="SWE-sweep và SWEeper-Bench đặt việc nhận diện lỗi trong phạm vi task của Agent.">
<figcaption><span class="tag">Slide gốc · trang PDF 82</span> SWE-sweep và SWEeper-Bench đặt việc nhận diện lỗi trong phạm vi task của Agent.<span class="slide-credit">CS329Z Lecture 18. <a href="../docs/lecture-18/lecture18.pdf#page=82">Mở trang PDF 82</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-082" aria-label="Phóng to slide trang 82">Phóng to hình</button>
</figure>

**Diễn giải.** Theo từ repo đầu vào đến danh sách lỗi và patch đầu ra. Nếu cho trước file và câu mô tả lỗi CSV, bạn đã làm hộ một phần bài toán tìm lỗi. Thử chấm riêng lần Agent nộp báo cáo có bằng chứng và lần Agent nộp patch.

**Nội dung bài giảng · 01:20:04–01:20:45.** Slide 81 nêu thêm nhánh đánh giá an ninh phần mềm. Trong một phép đánh giá phòng thủ, có thể giao Agent đọc code đã sinh, tìm đoạn có rủi ro và đề xuất cách sửa. Bộ chấm xem bằng chứng Agent đưa ra, số phát hiện đúng và số báo nhầm.

</section>

<section id="bai-tap" markdown="1">

## 9. Bài tập tự học

Mỗi bài yêu cầu một kết quả có thể đối chiếu. Dùng repo CSV giả lập và ghi rõ dữ liệu bạn giả định.

### Bài 1. Chọn test trước khi chọn patch

Có một patch nối trường bằng dấu phẩy và một patch dùng CSV writer. Cả hai vượt qua test chỉ dùng tên thường. Viết round-trip test cho trường chứa dấu phẩy, ngoặc kép và ký tự xuống dòng.

<details class="answer" markdown="1">
<summary>Gợi ý và đáp án</summary>

Dùng ba hàng trong `test_roundtrip()` ở đầu bài. Đọc lại đầu ra bằng `csv.reader` rồi so với danh sách chuỗi ban đầu. Tên có dấu phẩy vẫn phải là một trường. Ngoặc kép, tiếng Việt, trường rỗng và ký tự xuống dòng phải còn nguyên. Nếu nghiệp vụ cần số `42`, kiểm riêng việc đổi kiểu theo schema.

</details>

### Bài 2. Tính pass@k

Bạn cho Agent bắt đầu từ cùng repo sáu lần độc lập. Hai bản sửa vượt bộ kiểm tra. Tính pass@1 và pass@3. Nếu bước chọn patch giao đi một bản sửa sai, bản được giao sẽ được chấm ra sao?

<details class="answer" markdown="1">
<summary>Gợi ý và đáp án</summary>

pass@1 là `2/6 = 1/3`. Trong 20 nhóm 3, có 4 nhóm lấy toàn mẫu sai. pass@3 bằng `1 − 4/20 = 0,80`. Patch được giao không qua verifier nên kết quả giao là fail. Xác suất có nghiệm trong tập ứng viên không cho biết selector chọn đúng bao nhiêu lần.

</details>

### Bài 3. Thiết kế một nhiệm vụ dạng SWE-bench

Ghi rõ Agent được xem gì, cần chạy hai nhóm test nào và điều kiện để tính là sửa xong.

<details class="answer" markdown="1">
<summary>Gợi ý và đáp án</summary>

Cấp bản repo trước khi sửa, môi trường có phiên bản thư viện cố định và issue mô tả lỗi tách cột. Nhóm FAIL_TO_PASS kiểm tên chứa dấu phẩy hoặc ngoặc kép mà bản cũ xử lý sai. Nhóm PASS_TO_PASS kiểm việc xuất hàng bình thường và xuất JSON. Chạy hai nhóm trên bản cũ để xác nhận trạng thái ban đầu. Sau đó áp bản sửa vào bản repo sạch và chạy lại cả hai nhóm.

</details>

### Bài 4. Sửa observation của harness

Một lệnh ghi tệp dữ liệu mẫu cho test, còn gọi là **fixture**, trả stdout rỗng. Agent lặp lệnh ba lần rồi báo chưa hoàn thành. Viết phản hồi rõ hơn cho lệnh và một bước kiểm tra kết quả.

<details class="answer" markdown="1">
<summary>Gợi ý và đáp án</summary>

Một phản hồi có thể ghi `exit_code=0, stdout=empty, stderr=empty` và đường dẫn tệp nếu công cụ biết đường dẫn đó. Sau đó mở tệp hoặc đọc diff để xác nhận dữ liệu mẫu đã được ghi đúng. Mã thoát cho biết trạng thái lệnh, còn nội dung tệp cho biết công việc đã tạo ra gì.

</details>

### Bài 5. Đo tác động của kích thước cửa sổ xem tệp

Bạn muốn biết file viewer 100 dòng có giảm số lượt Agent mở hoặc cuộn tệp so với 30 dòng hay không. Viết thiết kế ablation và nêu một giới hạn khi dùng kết quả.

<details class="answer" markdown="1">
<summary>Gợi ý và đáp án</summary>

Dùng cùng nhóm nhiệm vụ, model, bản repo gốc, chỉ dẫn, công cụ, giới hạn chạy và số lần lặp. Chỉ đổi số dòng file viewer hiển thị. Ghi số lượt mở hoặc cuộn tệp, thời gian và tỷ lệ nhiệm vụ được giải. Nếu Agent đọc ít đi nhưng cũng giải được ít nhiệm vụ hơn, việc giảm số lượt đọc có đánh đổi về chất lượng. Kết quả trên repo CSV nhỏ chỉ phản ánh các nhiệm vụ đã thử.

</details>

### Bài 6. Đánh giá khả năng tự tìm lỗi

Bỏ mô tả lỗi cụ thể khỏi đề. Viết một yêu cầu chung, tiêu chí chấm và một trường hợp kiểm tra xem Agent có báo nhầm không.

<details class="answer" markdown="1">
<summary>Gợi ý và đáp án</summary>

Cho repo và tài liệu mô tả dữ liệu xuất phải trông như thế nào. Yêu cầu nộp bằng chứng tái hiện và bản sửa nhỏ cho mỗi lỗi tìm được. Chấm riêng độ đúng của báo cáo, test xác nhận lỗi đã được sửa và test hồi quy. Thử thêm bản repo đã xử lý đúng dấu ngoặc kép để xem Agent có báo nhầm hoặc sửa phần đang hoạt động hay không.

</details>

### Bài 7. Thực hành sửa CSV từ issue đến review

1. Dựng repo nhỏ theo cây tệp ở phần SWE-bench. Dùng `','.join(row)` cho exporter CSV và `json.dumps(row, ensure_ascii=False)` cho exporter JSON. Thêm test qua registry cho hai định dạng.
2. Lưu snapshot gốc và log baseline. Xác nhận CSV đỏ với ba ca biên và JSON xanh. Dùng commit gốc giống nhau cho mọi lần thử.
3. Thử sửa thủ công và thử với Coding Agent nếu đã có sẵn. Cho Agent một workspace riêng, giới hạn số lượt và thời gian, yêu cầu patch nhỏ cùng log test. Nếu chỉ học offline, dùng hai kịch bản terminal để lập báo cáo giả lập.
4. Áp từng patch vào bản sạch, dùng hai nhóm test gốc để chấm lại và xem diff trước khi duyệt. Nộp bảng ghi trạng thái hai nhóm test, số lượt, thời gian và chi phí nếu có đo.

<details class="answer" markdown="1">
<summary>Tiêu chí tự chấm</summary>

Log baseline cho thấy ca CSV đỏ và JSON xanh. Patch đạt khi áp được, cả ba ca CSV đọc lại đúng và JSON qua registry tiếp tục đạt. Nếu lượt test timeout, ghi trạng thái chưa xác minh và bằng chứng hiện có. Nếu dùng worktree, nêu ranh giới sandbox hoặc quyền do môi trường cung cấp. Khi đối chiếu hai cách làm, ghi rõ số nào là số đo, số nào đến từ mô phỏng.

</details>

</section>

<section id="nguon" markdown="1">

## 10. Nguồn và cách đọc tiếp

- Với cơ chế vòng lặp, đọc slide 7, 39 và 58–60. Xem video từ **28:07** cho InterCode, **47:28** cho SWE-agent và **56:25** cho hỏi đáp về ablation. [Slide gốc](../docs/lecture-18/lecture18.pdf) · [Video gốc](https://youtu.be/kx6314HoVPI).
- Đọc §2.1 của HumanEval để xem cách tính pass@k. Đọc phần Task Construction và Evaluation để xem SWE-bench dựng bài và chấm bản sửa ở cấp repo. [HumanEval](https://arxiv.org/abs/2107.03374) · [SWE-bench](https://arxiv.org/abs/2310.06770).
- Đọc mục Agent-Computer Interface rồi so hai bảng kết quả chính và ablation của SWE-agent (Table 1 và Table 3). Xem Figure 2 của OpenHands để thấy cách kết nối nhiều công cụ vào runtime. [SWE-agent](https://arxiv.org/abs/2405.15793) · [OpenHands](https://arxiv.org/abs/2407.16741).
- Đối chiếu kiểu dữ liệu của CSV reader và phạm vi của worktree khi làm lab. [Python `csv`](https://docs.python.org/3/library/csv.html) · [Git worktree](https://git-scm.com/docs/git-worktree) · [NIST SP 800-190](https://www.nist.gov/publications/application-container-security-guide).
- Xem cách Terminal-Bench dựng môi trường và chấm sản phẩm. Đối chiếu với cách ProgramBench dùng một chương trình có thể chạy làm đầu vào. [Terminal-Bench](https://arxiv.org/abs/2601.11868) · [ProgramBench](https://arxiv.org/abs/2605.03546).
- Tra nhanh các thuật ngữ của bài hoặc xem chúng nối với bài trước thế nào. [Glossary bài 18](../knowledge/glossary.md#coding-agents-bai-18) · [Concept map](../knowledge/concept-map.md) · [Nguồn tham khảo chung](../knowledge/references.md).

</section>
