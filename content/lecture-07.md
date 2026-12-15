<!-- Source of truth: edit this file, then run scripts/build_site.py. -->
<header id="dau-trang">
<div class="eyebrow">Stanford CS329Z · Lesson 7</div>
<h1>Để Agent nhớ đúng và dùng đúng<span>Agent Memory Architectures</span></h1>
<p class="lead">Memory giúp Agent tiếp tục công việc qua nhiều phiên, tái sử dụng kinh nghiệm và cập nhật hiểu biết về người dùng. Khó khăn nằm ở việc chọn điều cần nhớ, lưu cùng nguồn và thời gian, tìm lại đúng lúc, rồi kiểm tra memory có thực sự cải thiện nhiệm vụ hay không.</p>
<div class="meta"><span>Slide: Diyi Yang, Michael Ryan, John Yang</span><span>103 trang PDF</span><span>Khoảng 79 phút lời giảng</span></div>
<div class="actions"><a class="button primary" href="#dinh-huong">Bắt đầu học</a><a class="button" href="../docs/lecture-07/lecture07.pdf">Slide gốc</a><button class="button js-only" id="print-page" type="button">In / Lưu PDF</button></div>
<p class="subtle">Biên soạn độc lập từ raw người dùng cung cấp. Trang theo thứ tự PDF từ 1; transcript chưa nghe hiệu đính audio. Các ví dụ “Diễn giải” là tình huống giả định. A-Mem được nói ngắn; LongMemEval-V2 được giới thiệu rồi bỏ qua phần chi tiết. Bài phân biệt nội dung theo slide với phần thực sự được nói trong transcript.</p>
</header>

<section id="dinh-huong" markdown="1">

## 1. Memory giải quyết mất kiến thức, quy trình và tiến độ

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-07/lecture07.pdf#page=5">Slide 5</a>–13 · Transcript 01:10–06:42</p>

Một model có context window dài vẫn không tự có thông tin từ phiên trước. Ứng dụng phải lưu lịch sử hoặc rút ra memories, rồi chọn chúng cho input mới. [Lecture 6](lecture-06.md) xem memory offloading là một pattern quản lý context; bài này đi sâu vào vòng đời đọc–ghi–cập nhật.

Ba dạng mất mát trong bài là: **loss of procedure**, mỗi lần lại phải học cách chạy một việc; **loss of knowledge**, quên facts, sở thích và giới hạn; **loss of progress**, không còn biết đang làm tới đâu. Memory có thể giúp personalization, học từ kinh nghiệm và statefulness — khả năng tiếp tục trạng thái qua sessions.

<figure class="slide-excerpt" id="slide-009">
<img src="../site/assets/images/lecture-07/slide-009.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ba dạng mất mát khi Agent không duy trì memory.">
<figcaption><span class="tag">Slide gốc · trang PDF 9</span> Ba dạng mất mát khi Agent không duy trì memory.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=9">Mở trang PDF 9</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-009" aria-label="Phóng to slide trang 9">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Tự đặt một ví dụ phần mềm cho mỗi dòng. Quên cách chạy test khác quên rằng test đã fail trong phiên trước.</p>

### Ví dụ xuyên suốt: tiếp tục sửa chức năng export

**Diễn giải.** Phiên 1, người dùng yêu cầu export CSV giữ Unicode, không thay API, chưa deploy. Agent sửa quoting nhưng còn một test Unicode fail. Phiên 2, người dùng nói dự án đã chuyển test runner từ `npm test` sang `npm run test:unit`. Phiên 3, họ yêu cầu “tiếp tục việc export hôm trước”.

Agent cần nhớ yêu cầu bất biến, tiến độ thật, lệnh mới và bằng chứng. Nó không được coi “đã tạo patch” là “đã pass tests”, dùng lệnh cũ như quy tắc vĩnh viễn hoặc diễn giải nhớ yêu cầu thành quyền tự deploy. Memory hỗ trợ quyết định; executor vẫn cần áp scope của nhiệm vụ hiện tại.

Sau bài học, bạn cần phân loại memories; so filesystem/database/graph; giải thích bốn architecture patterns; theo dấu MemGPT và consolidation; thiết kế temporal update; phân biệt memory recall với task success; nêu được giới hạn LoCoMo, PersonaMem, LongMemEval-V2 và MemoryArena.

</section>

<section id="types" markdown="1">

## 2. Bốn loại memory theo vai trò thông tin

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-07/lecture07.pdf#page=14">Slide 14</a>–20 · Transcript 06:46–13:03</p>

Khung **CoALA** mượn cách phân loại từ cognitive architectures để mô tả language agents. Đây là cách thiết kế hệ thống, không có nghĩa Agent có bộ não hay cơ chế nhớ giống con người.

<figure class="slide-excerpt" id="slide-016">
<img src="../site/assets/images/lecture-07/slide-016.png" width="1600" height="900" loading="lazy" decoding="async" alt="CoALA nối working memory với các kho semantic, episodic và procedural.">
<figcaption><span class="tag">Slide gốc · trang PDF 16</span> CoALA nối working memory với các kho semantic, episodic và procedural.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=16">Mở trang PDF 16</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-016" aria-label="Phóng to slide trang 16">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Bắt đầu từ working memory phía dưới rồi theo retrieval/learning tới các kho. Dữ liệu nằm ở kho ngoài chưa có nghĩa model đang nhìn thấy nó.</p>

<div class="table-wrap" markdown="1" role="region" tabindex="0" aria-label="Bảng đối chiếu, có thể cuộn ngang">

| Loại | Câu hỏi nó trả lời | Ví dụ export CSV |
| --- | --- | --- |
| Working memory | Model đang có gì để quyết định? | Yêu cầu hiện tại, patch, failure vừa nhận |
| Episodic memory | Chuyện gì đã xảy ra? | Phiên 1 chạy test X, fail tại case Unicode |
| Semantic memory | Điều gì được ghi nhận là đúng? | Repo dùng test runner mới từ phiên 2 |
| Procedural memory | Thực hiện việc này như thế nào? | Quy trình tái hiện → sửa → regression → bàn giao |

</div>

**Working memory** trong bài thường tương ứng context model hiện thấy. **Episodic** giữ trải nghiệm theo chuỗi sự kiện, có thể là log gốc. **Semantic** rút ra facts về thế giới, dự án hoặc người dùng. **Procedural** chứa kỹ năng, chỉ dẫn hoặc code tái sử dụng.

<figure class="slide-excerpt" id="slide-018">
<img src="../site/assets/images/lecture-07/slide-018.png" width="1600" height="900" loading="lazy" decoding="async" alt="Episodic memory được minh họa bằng memory stream có thời điểm.">
<figcaption><span class="tag">Slide gốc · trang PDF 18</span> Episodic memory được minh họa bằng memory stream có thời điểm.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=18">Mở trang PDF 18</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-018" aria-label="Phóng to slide trang 18">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc như log những gì đã quan sát. Một log có câu Agent nói “đã xong” chỉ chứng minh Agent đã nói câu đó, chưa chứng minh việc đã xong.</p>

<figure class="slide-excerpt" id="slide-020">
<img src="../site/assets/images/lecture-07/slide-020.png" width="1600" height="900" loading="lazy" decoding="async" alt="Skill file là ví dụ procedural memory được đưa vào context.">
<figcaption><span class="tag">Slide gốc · trang PDF 20</span> Skill file là ví dụ procedural memory được đưa vào context.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=20">Mở trang PDF 20</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-020" aria-label="Phóng to slide trang 20">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Phân biệt facts về màu thương hiệu với cách áp dụng vào tài liệu. Một skill có thể trộn semantic và procedural content.</p>

Các ranh giới không tuyệt đối. Một episode có thể là ví dụ giúp học procedure; một skill chứa facts về môi trường. Q&A 11:43–13:03 giải thích vì sao vẫn cần episodic memory: chuyển từ log sang facts là phép nén mất thông tin; khi rút sai, log giúp kiểm lại. Không suy ra rằng mọi ứng dụng phải giữ log vô thời hạn.

[Abstract CoALA, Sumers và cộng sự, v3 năm 2024](https://arxiv.org/abs/2309.02427v3) xác nhận khung memory modules, action space và decision process. Các ví dụ repo trong bảng là diễn giải của giáo trình.

</section>

<section id="parametric" markdown="1">

## 3. Parametric và context memory là một trục khác

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-07/lecture07.pdf#page=21">Slide 21</a>–22 · Transcript 13:12–21:02</p>

**Parametric memory** là thông tin được mã hóa trong weights qua training. **Context memory** là thông tin ứng dụng đưa vào input lúc inference. Cách phân biệt này hỏi thông tin nằm ở đâu, trong khi episodic/semantic/procedural hỏi thông tin có vai trò gì.

<figure class="slide-excerpt" id="slide-021">
<img src="../site/assets/images/lecture-07/slide-021.png" width="1600" height="900" loading="lazy" decoding="async" alt="Kiến thức/kỹ năng trong weights và thông tin được retrieve vào context.">
<figcaption><span class="tag">Slide gốc · trang PDF 21</span> Kiến thức/kỹ năng trong weights và thông tin được retrieve vào context.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=21">Mở trang PDF 21</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-021" aria-label="Phóng to slide trang 21">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc hai cột theo cùng loại kiến thức. Chữ “Not Applicable” cho episodic trong slide là giản lược của bài, không phải chứng minh model không thể ghi nhớ ví dụ training.</p>

LLM đã học viết Python là procedural capability trong weights. Đọc skill hướng dẫn test repo là procedural context. Nhớ tên thư viện phổ biến trong weights không thay được kiểm phiên bản dependency hiện tại. Facts nhỏ, thay đổi và cần dẫn nguồn thường thuận tiện để quản lý ngoài weights; huấn luyện kỹ năng ổn định là một bài toán khác, cần dữ liệu và môi trường đánh giá phù hợp.

### Memory có đối lập với RAG không?

Không. **RAG** là cách tìm thông tin và dùng nó trong generation; một memory system có thể dùng RAG làm đường đọc. Nhưng memory còn có đường ghi, giải quyết mâu thuẫn, provenance, cập nhật, quyền và quên. Vector database chỉ là một phần lưu/tìm, không tự cung cấp toàn bộ vòng đời đó.

Q&A về context dài nhắc hai hạn chế: tổng lịch sử có thể vượt cửa sổ; dữ liệu vừa cửa sổ vẫn có thể khó sử dụng. Q&A 18:39–19:11 về xung đột context và weights cũng không đưa ra bảo đảm: không nên coi “context thường override parameters” là quy tắc chắc chắn. Hệ thống cần kiểm chứng câu trả lời dựa trên evidence khi có bất đồng.

**Diễn giải.** Khi model đoán `npm test` vì gặp trong nhiều repo nhưng memory nói repo này đã đổi lệnh, nên đọc `package.json` hiện tại. Dữ liệu hiện tại có thể xác nhận hoặc sửa memory. Mục tiêu là đúng với môi trường, không bắt một kho ký ức luôn thắng kho khác.

</section>

<section id="storage" markdown="1">

## 4. What, when, how: ba câu hỏi trước khi chọn database

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-07/lecture07.pdf#page=23">Slide 23</a>–28 · Transcript 21:08–30:55</p>

**What:** lưu facts, procedures, episodes hay trạng thái công việc? **When:** lúc user nói, sau khi task thành công, khi context đầy hay trong background? **How:** filesystem, database, graph; truy vấn bằng tên, metadata, full text, embedding hoặc traversal? Chọn storage trước khi trả lời các câu này dễ tạo một index lớn mà không có chính sách memory.

### Filesystem

Mỗi memory là file có tên và cấu trúc thư mục. Agent dùng read/search/list/edit tương tự làm việc với repo. Lợi thế là đơn giản, dễ xem và dùng công cụ sẵn có. Hạn chế là tên/metadata thiếu nhất quán, nhiều calls để tìm, trùng nội dung và xử lý đồng thời khó hơn nếu không có quy tắc.

<figure class="slide-excerpt" id="slide-026">
<img src="../site/assets/images/lecture-07/slide-026.png" width="1600" height="900" loading="lazy" decoding="async" alt="Filesystem tổ chức procedural, semantic và episodic content.">
<figcaption><span class="tag">Slide gốc · trang PDF 26</span> Filesystem tổ chức procedural, semantic và episodic content.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=26">Mở trang PDF 26</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-026" aria-label="Phóng to slide trang 26">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Nhìn đường dẫn thay vì coi mỗi folder là một loại trí nhớ sinh học. Cấu trúc tốt phải hỗ trợ cách truy lại thông tin.</p>

### Database

SQL hữu ích cho metadata có cấu trúc: `project_id`, thời điểm, trạng thái. Full-text/BM25 tìm theo từ; embedding tìm gần nghĩa. Exact identifiers như event ID, commit hash cần tra chính xác, không nên thay bằng nearest-neighbor search. Một thiết kế có thể kết hợp nhiều index trên cùng record.

### Knowledge graph

Graph biểu diễn entities và relationships: repo → dùng → test runner; patch → xử lý → issue; fact mới → thay thế → fact cũ. Zep trong bài minh họa episodes, entities và communities/summaries phục vụ retrieval. Lợi ích là khai thác quan hệ; chi phí là trích entity/relation, resolution, cập nhật cạnh và bảo toàn nguồn.

<figure class="slide-excerpt" id="slide-028">
<img src="../site/assets/images/lecture-07/slide-028.png" width="1600" height="900" loading="lazy" decoding="async" alt="Zep được dùng minh họa kiến thức dạng entities và relationships.">
<figcaption><span class="tag">Slide gốc · trang PDF 28</span> Zep được dùng minh họa kiến thức dạng entities và relationships.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=28">Mở trang PDF 28</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-028" aria-label="Phóng to slide trang 28">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo một quan hệ cụ thể và truy về episode đã sinh nó. Graph không tự bảo đảm entity extraction hoặc quan hệ là đúng.</p>

**Diễn giải.** Không có thứ hạng “graph > vector > files”. Repo nhỏ cần tìm lại vài lệnh có thể dùng file; hàng triệu records lọc theo tenant/time cần index metadata tốt. SQL cũng biểu diễn và join quan hệ; graph không độc quyền khả năng này. Cần benchmark cùng workload và model trước khi kết luận storage nào hơn.

</section>

<section id="procedures" markdown="1">

## 5. Pattern 1 — học quy trình từ trải nghiệm

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-07/lecture07.pdf#page=29">Slide 29</a>–41 · Transcript 31:04–44:05</p>

### Voyager: lưu chương trình đã làm được việc

Voyager chơi Minecraft bằng code. Curriculum đề xuất task; Agent viết code, chạy trong môi trường, dùng feedback để sửa; khi thành công, kỹ năng được đưa vào library. Memory ở đây là code kèm mô tả để retrieve và tái sử dụng, không chỉ đoạn hội thoại kể lại chiến thắng.

<figure class="slide-excerpt" id="slide-031">
<img src="../site/assets/images/lecture-07/slide-031.png" width="1600" height="900" loading="lazy" decoding="async" alt="Voyager kết nối curriculum, iterative prompting và skill library.">
<figcaption><span class="tag">Slide gốc · trang PDF 31</span> Voyager kết nối curriculum, iterative prompting và skill library.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=31">Mở trang PDF 31</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-031" aria-label="Phóng to slide trang 31">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo vòng environment feedback trở lại code refinement; chỉ thêm skill sau kiểm tra thành công trong thiết lập hệ thống.</p>

<figure class="slide-excerpt" id="slide-032">
<img src="../site/assets/images/lecture-07/slide-032.png" width="1600" height="900" loading="lazy" decoding="async" alt="Mô tả skill được embedding thành key, code là giá trị tái sử dụng.">
<figcaption><span class="tag">Slide gốc · trang PDF 32</span> Mô tả skill được embedding thành key, code là giá trị tái sử dụng.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=32">Mở trang PDF 32</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-032" aria-label="Phóng to slide trang 32">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Tách key phục vụ tìm kiếm với code sẽ chạy. Retrieve đúng tên gần nghĩa vẫn phải kiểm preconditions và tính tương thích của code.</p>

Không cần query trùng chữ với description vì embedding dùng similarity. Nhưng skills gần giống có thể trùng chức năng hoặc bị lấy nhầm. Q&A chỉ ra chặn trùng tên không đủ ngăn hai tên khác nhau cho cùng một procedure. Những kết quả diamond tools trên slide thuộc Minecraft và thiết lập nghiên cứu, không chứng minh mọi Agent có skill library đều học được mọi tác vụ.

### Agent Workflow Memory — AWM

AWM rút các workflows hay lặp từ trajectories, rồi cung cấp chúng như context cho task sau. Một workflow có thể là “hover category rồi chọn subcategory”; thay vì giữ item ID cụ thể, nó mô tả mẫu có thể áp dụng lại.

<figure class="slide-excerpt" id="slide-035">
<img src="../site/assets/images/lecture-07/slide-035.png" width="1600" height="900" loading="lazy" decoding="async" alt="AWM lấy actions, đánh giá trajectory và suy ra workflow.">
<figcaption><span class="tag">Slide gốc · trang PDF 35</span> AWM lấy actions, đánh giá trajectory và suy ra workflow.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=35">Mở trang PDF 35</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-035" aria-label="Phóng to slide trang 35">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Phân biệt episode đã diễn ra với procedure tổng quát được rút ra. Một ví dụ thành công chưa chứng minh mọi bước trong đó đều cần thiết.</p>

<figure class="slide-excerpt" id="slide-037">
<img src="../site/assets/images/lecture-07/slide-037.png" width="1600" height="900" loading="lazy" decoding="async" alt="Workflow AWM được mô tả bằng bước và biến thay thế.">
<figcaption><span class="tag">Slide gốc · trang PDF 37</span> Workflow AWM được mô tả bằng bước và biến thay thế.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=37">Mở trang PDF 37</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-037" aria-label="Phóng to slide trang 37">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Nhìn các field/category IDs mang tính placeholder. Đây là hướng dẫn cho Agent, không nhất thiết là một workflow cứng được executor chạy tự động.</p>

Lời giảng mô tả cấu hình đưa workflows vào system prompt giữa các sessions. [Abstract AWM, Wang và cộng sự, 2024](https://arxiv.org/abs/2409.07429) trình bày cả offline/online induction và chọn workflows để hướng dẫn generation. Vì vậy không nên giới hạn toàn bộ phương pháp thành “luôn nhét tất cả vào prompt”; đó là cách minh họa trong lecture.

### Skill files và môi trường thay đổi

<figure class="slide-excerpt" id="slide-040">
<img src="../site/assets/images/lecture-07/slide-040.png" width="1600" height="900" loading="lazy" decoding="async" alt="Skill metadata xuất hiện trước, nội dung được đọc khi cần.">
<figcaption><span class="tag">Slide gốc · trang PDF 40</span> Skill metadata xuất hiện trước, nội dung được đọc khi cần.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=40">Mở trang PDF 40</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-040" aria-label="Phóng to slide trang 40">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo user task tới thao tác đọc skill. Cách này nối procedural memory với progressive disclosure ở Lecture 6.</p>

**Diễn giải.** Procedure “chạy `npm test`” có thể hữu ích ở phiên 1 rồi lỗi thời ở phiên 2. Lưu cùng `repo`, `tool_version`, `preconditions`, `last_verified`, evidence và status. Khi lệnh fail vì không tồn tại, kiểm cấu hình hiện tại rồi tạo revision, không lặp call cũ vì “đã từng thành công”. Có memory tốt cũng cần maintenance.

AWM/Voyager được gọi “học từ trải nghiệm” không đồng nghĩa model weights được RL. Trong những cơ chế vừa mô tả, thay đổi nằm ở code/text memory và context; so sample efficiency với RL cần cùng task, budget và định nghĩa cập nhật, không lấy lời nhận xét trong Q&A làm định luật.

</section>

<section id="memgpt" markdown="1">

## 6. Pattern 2 — MemGPT và bộ nhớ nhiều tầng

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-07/lecture07.pdf#page=42">Slide 42</a>–47 · Transcript 44:06–51:05</p>

MemGPT dùng ý tưởng quản lý bộ nhớ nhiều tầng: chỉ một phần thông tin nằm trong cửa sổ model; phần khác ở storage ngoài, được đưa vào khi cần. Analogy hệ điều hành giúp thiết kế data movement, không biến LLM thành OS có độ đúng xác định.

<figure class="slide-excerpt" id="slide-044">
<img src="../site/assets/images/lecture-07/slide-044.png" width="1600" height="900" loading="lazy" decoding="async" alt="System instructions, working context, FIFO queue, archival và recall storage.">
<figcaption><span class="tag">Slide gốc · trang PDF 44</span> System instructions, working context, FIFO queue, archival và recall storage.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=44">Mở trang PDF 44</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-044" aria-label="Phóng to slide trang 44">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Phần trên nằm trong context model; hai kho dưới nằm ngoài. Theo đường write/read riêng của từng thành phần.</p>

Trong hình bài giảng:

- **System instructions:** chỉ dẫn hệ thống.
- **Working context:** vùng nội dung quan trọng Agent có thể sửa bằng functions.
- **FIFO queue:** các messages gần; khi đầy, messages cũ được đẩy khỏi phần đang thấy.
- **Recall storage:** lịch sử hội thoại để tra theo chuỗi/ngày trong mô tả bài.
- **Archival storage:** tài liệu và memories ngoài context, có retrieval như vector search.

Điểm dễ nhầm: **working context của MemGPT chỉ là một phần working memory theo cách dùng CoALA trong lecture**. Working memory nghĩa rộng là toàn input model thấy; không chỉ vùng được cho phép write/replace.

### Tool quản lý memory

Agent có thể append/replace thông tin trong working context, lưu archival và search storage. Queue manager lo một phần di chuyển messages. Vì thế không nên nói model quyết định thủ công mọi byte của memory hierarchy.

<figure class="slide-excerpt" id="slide-045">
<img src="../site/assets/images/lecture-07/slide-045.png" width="1600" height="900" loading="lazy" decoding="async" alt="Write/replace memories khi có bằng chứng mới về quan hệ người dùng.">
<figcaption><span class="tag">Slide gốc · trang PDF 45</span> Write/replace memories khi có bằng chứng mới về quan hệ người dùng.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=45">Mở trang PDF 45</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-045" aria-label="Phóng to slide trang 45">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc hai thời điểm. Thay thông tin hiện tại không có nghĩa phủ nhận episode cũ đã xảy ra.</p>

<figure class="slide-excerpt" id="slide-046">
<img src="../site/assets/images/lecture-07/slide-046.png" width="1600" height="900" loading="lazy" decoding="async" alt="Tra recall history và archival documents, có thể phân trang kết quả.">
<figcaption><span class="tag">Slide gốc · trang PDF 46</span> Tra recall history và archival documents, có thể phân trang kết quả.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=46">Mở trang PDF 46</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-046" aria-label="Phóng to slide trang 46">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo query và page number; không tìm thấy ở trang đầu chưa chứng minh dữ liệu không tồn tại. Search budget và điều kiện dừng vẫn cần rõ.</p>

**Diễn giải.** Trong export assistant, core memory giữ scope và trạng thái ngắn; recall chứa session logs; archival chứa tài liệu tương thích CSV và procedures đã kiểm. Khi tiếp tục việc cũ, Agent tra theo project/issue, đọc failure cuối, kiểm repo hiện tại rồi mới sửa. Chỉ khớp keyword “CSV” có thể lấy nhầm project.

[Abstract MemGPT, Packer và cộng sự, v2 năm 2024](https://arxiv.org/abs/2310.08560v2) xác nhận virtual context management và tiers. Bài không chạy lại benchmark MemGPT. Chỉnh nội dung sớm trong context có thể làm giảm cache reuse; mức ảnh hưởng phải đo theo runtime, không mặc định mất toàn bộ cache trong mọi lần ghi.

</section>

<section id="memoryos" markdown="1">

## 7. MemoryOS: khác biệt còn nằm ở ai quản lý tiers

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-07/lecture07.pdf#page=48">Slide 48</a>–49 · Transcript 51:08–54:18</p>

MemoryOS trong slide chia short-term, medium-term và long-term persona memory. Messages qua queue; các đoạn có giá trị được tổ chức, cập nhật và truy xuất; thông tin quan trọng được giữ ở tầng lâu dài. Nội dung chi tiết thuật toán không được giảng đầy đủ, nên ở đây tập trung quyết định kiến trúc có thể quan sát.

<figure class="slide-excerpt" id="slide-049">
<img src="../site/assets/images/lecture-07/slide-049.png" width="1600" height="900" loading="lazy" decoding="async" alt="MemoryOS có STM, MTM và long-term persona memory.">
<figcaption><span class="tag">Slide gốc · trang PDF 49</span> MemoryOS có STM, MTM và long-term persona memory.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=49">Mở trang PDF 49</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-049" aria-label="Phóng to slide trang 49">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo đường update giữa các tầng rồi đường retrieval tới response. Tên tầng chỉ có ích khi kèm chính sách chuyển dữ liệu cụ thể.</p>

Q&A 53:34–54:18 nhấn mạnh so sánh MemGPT và MemoryOS không chỉ đếm hai hay ba tầng. Cần hỏi **ai quyết định** lưu và chuyển: chính Agent qua tool, queue manager, background workflow hay phối hợp? Chính sách có thể dùng mức sử dụng và giá trị thông tin; tăng tần suất access không tự chứng minh một fact quan trọng hoặc còn đúng.

**Diễn giải.** Một constraint “không deploy” ít được truy vấn nhưng quan trọng hơn mười log build đã đạt. Chính sách chỉ giữ top frequent memories sẽ bỏ sai loại thông tin. Thiết kế cần tách recency/frequency với priority và binding constraints, rồi kiểm khả năng giữ chúng sau nhiều sessions.

</section>

<section id="consolidation" markdown="1">

## 8. Pattern 3 — phản tư để tạo memory có mức khái quát cao hơn

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-07/lecture07.pdf#page=50">Slide 50</a>–56 · Transcript 54:27–58:17</p>

**Reflective memory consolidation** rút bài học hoặc nhận định từ nhiều observations. Reflexion ở Lecture 6 là một ví dụ; Generative Agents minh họa memory stream chứa observations, reflections và plans phục vụ mô phỏng đời sống nhân vật.

<figure class="slide-excerpt" id="slide-054">
<img src="../site/assets/images/lecture-07/slide-054.png" width="1600" height="900" loading="lazy" decoding="async" alt="Generative Agents: perceive → memory stream → retrieve → act, với reflect và plan.">
<figcaption><span class="tag">Slide gốc · trang PDF 54</span> Generative Agents: perceive → memory stream → retrieve → act, với reflect và plan.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=54">Mở trang PDF 54</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-054" aria-label="Phóng to slide trang 54">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo cả hai đường ghi lại: observation là dữ liệu mới, reflection là kết luận sinh từ dữ liệu cũ. Chúng cần được phân biệt khi truy xuất.</p>

Retrieval trong bài kết hợp **recency** — mới đến mức nào; **importance** — đáng chú ý đến mức nào; **relevance** — liên quan câu hỏi hiện tại ra sao. Một sự kiện cũ có importance cao vẫn có thể cần được lấy, nhưng phải xét nó còn hiệu lực hay không.

<figure class="slide-excerpt" id="slide-055">
<img src="../site/assets/images/lecture-07/slide-055.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ví dụ truy xuất memories cho câu hỏi về điều nhân vật mong đợi.">
<figcaption><span class="tag">Slide gốc · trang PDF 55</span> Ví dụ truy xuất memories cho câu hỏi về điều nhân vật mong đợi.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=55">Mở trang PDF 55</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-055" aria-label="Phóng to slide trang 55">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc từng loại score; một memory có score cao không tự trở thành bằng chứng xác minh độc lập.</p>

Ablation trong slide dùng mức hợp lý/thuyết phục của hành vi mô phỏng. Không được đổi kết quả này thành accuracy kỹ thuật của memory cho coding hoặc độ đúng facts về người dùng thật.

**Diễn giải.** Từ ba episodes có thể rút “lỗi quoting thường xuất hiện khi dùng nối chuỗi thủ công”. Đây là hypothesis/procedure có provenance, không phải fact “mọi CSV bug đều do nối chuỗi”. Nên giữ `derived_from`, phạm vi áp dụng và mức chắc chắn. Khi dùng reflection để tạo reflection tiếp, không được đếm các bản sao là nhiều nguồn độc lập.

Memory consolidation hữu ích khi làm giảm chi phí tìm pattern, nhưng có thể tạo ra kết luận không được nguồn hỗ trợ. Một kho gọn chứa suy diễn sai còn nguy hiểm hơn log dài: câu sai được retrieve nhiều lần và dần bị coi như sự thật ổn định.

</section>

<section id="maintenance" markdown="1">

## 9. Pattern 4 — maintenance, Sleep-Time Compute, A-Mem và Mem0

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-07/lecture07.pdf#page=57">Slide 57</a>–66 · Transcript 58:26–1:07:00; A-Mem chủ yếu theo slide</p>

### Sleep-Time Compute: làm việc trước khi query tới

Thay vì đợi câu hỏi mới để xử lý toàn bộ context, hệ thống có thể dùng khoảng thời gian trước đó để tổ chức và suy ra thông tin hữu ích. Ví dụ trong bài gom các so sánh sở thích màu thành một thứ tự dễ truy lại. Đây là **compute được dịch sang giai đoạn chuẩn bị**, không phải compute miễn phí.

<figure class="slide-excerpt" id="slide-059">
<img src="../site/assets/images/lecture-07/slide-059.png" width="1600" height="900" loading="lazy" decoding="async" alt="Các statements về màu được tổ chức thành learned context.">
<figcaption><span class="tag">Slide gốc · trang PDF 59</span> Các statements về màu được tổ chức thành learned context.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=59">Mở trang PDF 59</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-059" aria-label="Phóng to slide trang 59">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Kiểm từng quan hệ trong danh sách mới có nguồn từ statements cũ. Viết gọn không được tạo sở thích chưa từng được nói.</p>

Biểu đồ slide 60 chỉ tính test-time tokens trên trục được trình bày; không được xem như tổng cost kể cả phần “sleep”. Lợi ích có thể nằm ở latency khi hỏi, khả năng chia sẻ chuẩn bị qua nhiều queries hoặc quality dưới online budget hạn chế. Không có bảo đảm rằng chuẩn bị trước luôn đạt cùng hoặc tốt hơn dùng đúng budget sau khi đã biết câu hỏi.

**Diễn giải.** Có thể index failures và chuẩn hóa tên test sau phiên export. Nhưng không biết query tương lai khiến một phần chuẩn bị bị phí. Tổng chi phí nên tính `C_prepare + Σ C_query + C_maintenance`, so với baseline trên cùng chuỗi sessions và cùng success criteria.

### A-Mem: memory có quá trình tổ chức riêng

<figure class="slide-excerpt" id="slide-062">
<img src="../site/assets/images/lecture-07/slide-062.png" width="1600" height="900" loading="lazy" decoding="async" alt="A-Mem: note construction, link generation, evolution và retrieval.">
<figcaption><span class="tag">Slide gốc · trang PDF 62</span> A-Mem: note construction, link generation, evolution và retrieval.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=62">Mở trang PDF 62</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-062" aria-label="Phóng to slide trang 62">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc từ note với attributes tới liên kết và cập nhật memories cũ. Tạo memory mới có thể làm cấu trúc cũ thay đổi, không chỉ append một vector.</p>

**Nội dung theo slide.** A-Mem tổ chức notes với thuộc tính/ngữ cảnh, tạo liên kết và cho memory tiến hóa khi thêm thông tin. Transcript khoảng 1:05 có nói sẽ lướt/bỏ bớt vì thời gian; bài không gán giải thích chi tiết này cho phần đã nói trên lớp. Trong lượt biên soạn, cơ chế trên được đọc từ sơ đồ PDF, chưa kiểm full paper A-Mem.

### Mem0: trích facts rồi giải quyết với memory đã có

<figure class="slide-excerpt" id="slide-063">
<img src="../site/assets/images/lecture-07/slide-063.png" width="1600" height="900" loading="lazy" decoding="async" alt="Mem0 có extraction phase và update phase đối chiếu memories tương tự.">
<figcaption><span class="tag">Slide gốc · trang PDF 63</span> Mem0 có extraction phase và update phase đối chiếu memories tương tự.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=63">Mở trang PDF 63</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-063" aria-label="Phóng to slide trang 63">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo facts mới qua bước search old memories trước quyết định cập nhật. Nếu chỉ append mọi fact thì mâu thuẫn vẫn tồn tại.</p>

Bốn quyết định trong bài: **ADD** một thông tin mới; **UPDATE** thông tin liên quan đã đổi; **DELETE** thông tin cần bỏ; **NOOP** khi không cần thay. Đây là policy của bộ quản lý memory, không có nghĩa mọi câu mới đều nên làm một update.

<figure class="slide-excerpt" id="slide-064">
<img src="../site/assets/images/lecture-07/slide-064.png" width="1600" height="900" loading="lazy" decoding="async" alt="Biến thể graph của Mem0 trích entities/relations và giải quyết conflict.">
<figcaption><span class="tag">Slide gốc · trang PDF 64</span> Biến thể graph của Mem0 trích entities/relations và giải quyết conflict.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=64">Mở trang PDF 64</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-064" aria-label="Phóng to slide trang 64">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Phân biệt base memory ở hình trước với graph variant ở đây. Việc cả hai dùng graph không khiến Mem0 và Zep trở thành cùng một hệ thống.</p>

**Nghiên cứu bổ sung và làm rõ.** [Abstract Mem0, Chhikara và cộng sự, 2025](https://arxiv.org/abs/2504.19413) phân biệt kiến trúc nền và biến thể graph. Lời giảng khoảng 1:06 nối cách xử lý với Zep đã nói trước; không nên đọc thành khẳng định Mem0 bắt buộc dùng Zep. Các mức cải thiện paper báo cáo chưa được tái lập ở repo này.

</section>

<section id="lifecycle" markdown="1">

## 10. Thiết kế một record có thể cập nhật và kiểm nguồn

<p class="source-line">Diễn giải · ứng dụng các patterns của bài</p>

Memory cho export assistant có thể dùng record minh họa:

```json
{
  "id": "repo-a-test-runner-v2",
  "project": "repo-a",
  "kind": "semantic",
  "claim": "Lệnh unit tests là npm run test:unit",
  "source": "session-2:user-message-4",
  "observed_at": "session-2",
  "valid_from": "session-2",
  "supersedes": "repo-a-test-runner-v1",
  "status": "needs_environment_verification"
}
```

Đây là schema dạy học, không phải chuẩn MemGPT/Mem0. `observed_at` cho biết khi nào ta biết thông tin; `valid_from` cho biết nó áp dụng từ khi nào; hai thời điểm có thể khác nhau. “Lệnh đổi tuần trước” nói hôm nay là ví dụ cho sự khác biệt.

Vòng đời có thể là: nhận candidate → xác định nguồn/scope → kiểm conflict → tạo revision → index → retrieve với filter project/time → kiểm evidence hiện tại nếu cần → dùng trong action → đánh giá outcome → maintenance. Facts suy từ lời đùa hoặc nguồn chưa tin cậy nên ở trạng thái chưa xác nhận, không tự nâng thành chỉ thị.

Trong phiên 3, retrieval theo project lấy record v2 và episode test còn fail; Agent đọc cấu hình test hiện tại rồi chạy đúng suite. Nếu v1 vẫn cần cho câu hỏi “phiên đầu đã dùng lệnh nào?”, giữ nó như historical record nhưng loại khỏi truy vấn “lệnh hiện tại”. **Supersede** và **delete** giải quyết hai nhu cầu khác nhau.

### Privacy và forgetting cần đi qua các bản dẫn xuất

Nếu user yêu cầu xóa một thông tin, chỉ xóa record gốc nhưng để summary, embeddings, graph edges hoặc cache chứa cùng fact có thể chưa đạt mục tiêu sản phẩm. Cần định nghĩa phạm vi xóa và truy vết dữ liệu dẫn xuất. Đây là diễn giải kỹ thuật cho lifecycle, không phải kết luận pháp lý hoặc cam kết rằng mọi storage cho phép xóa tức thời.

Memory không nên biến quyền tạm thời thành quyền vĩnh viễn. “Cho chạy test lần này” và “được deploy bất kỳ lúc nào” là hai scope khác nhau. Khi context mới thay đổi mục tiêu, đọc lại instruction hiện tại và evidence, thay vì ưu tiên memory chỉ vì nó đã được lưu bền.

</section>

<section id="eval-principles" markdown="1">

## 11. Đánh giá memory phải đo cả nhớ và làm

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-07/lecture07.pdf#page=67">Slide 67</a>–69 · Transcript 1:07:05–1:07:37</p>

Bốn desiderata trong bài: **realistic** — lịch sử và câu hỏi phản ánh ứng dụng; **long-context** — đủ dài để cần memory; **challenging** — có thể phân biệt hệ thống; **verifiable** — biết rõ khi nào đúng/sai. Long-context nên hiểu theo yêu cầu workload và baseline, không phải mọi con số token lớn đều tự có giá trị.

**Diễn giải.** Có ít nhất bốn điểm có thể hỏng: memory không ghi fact cần thiết; query không retrieve đúng; context có evidence nhưng model dùng sai; model hiểu đúng mà hành động sai. Đánh giá end-to-end cho biết hệ thống có ích; ablation ở từng điểm giúp biết vì sao.

<div class="table-wrap" markdown="1" role="region" tabindex="0" aria-label="Bảng đối chiếu, có thể cuộn ngang">

| Đo ở đâu | Câu hỏi kiểm | Ví dụ CSV |
| --- | --- | --- |
| Write | Có giữ constraint và source không? | Còn “không thay API” sau phiên 1 |
| Retrieve | Có lấy đúng project/revision không? | Lấy lệnh v2 thay v1 cho hiện tại |
| Read/use | Có hiểu đúng trạng thái chưa hoàn thành không? | Không coi patch là tests passed |
| Outcome | Có tiếp tục sửa đúng và regression đạt không? | Hành vi export đúng qua sessions |
| Resource/control | Tốn bao nhiêu, có dùng ngoài scope không? | Ghi cả background cost, không deploy |

</div>

So no-memory, full-history, simple RAG, file-based và hệ memory mới trên cùng backbone, tools, session split và budget. Nếu đổi cả model và memory, kết quả không cô lập được tác dụng của memory architecture.

</section>

<section id="locomo-persona" markdown="1">

## 12. LoCoMo và PersonaMem: hội thoại dài và sở thích thay đổi

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-07/lecture07.pdf#page=70">Slide 70</a>–80 · Transcript 1:07:44–1:11:38</p>

### LoCoMo

LoCoMo tạo hội thoại dài giữa các nhân vật mô phỏng, dựa trên persona/events, sau đó có người kiểm và chỉnh. Nó có câu hỏi theo thời gian, một/nhiều bước suy luận, trường hợp không đủ thông tin cùng các nhiệm vụ khác trong bộ dữ liệu. [Trang ACL của Maharana và cộng sự, 2024](https://aclanthology.org/2024.acl-long.747/) xác nhận pipeline machine–human và kiểm nhất quán dài hạn.

<figure class="slide-excerpt" id="slide-072">
<img src="../site/assets/images/lecture-07/slide-072.png" width="1600" height="900" loading="lazy" decoding="async" alt="LoCoMo tạo hội thoại bằng Agent rồi có human editing.">
<figcaption><span class="tag">Slide gốc · trang PDF 72</span> LoCoMo tạo hội thoại bằng Agent rồi có human editing.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=72">Mở trang PDF 72</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-072" aria-label="Phóng to slide trang 72">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc từ persona/event graph tới session, cuối cùng là kiểm sửa. Dữ liệu đã qua người rà vẫn là hội thoại mô phỏng, không phải log người dùng tự nhiên.</p>

<figure class="slide-excerpt" id="slide-073">
<img src="../site/assets/images/lecture-07/slide-073.png" width="1600" height="900" loading="lazy" decoding="async" alt="Answer F1 và recall accuracy có thể thay đổi khác nhau khi tăng top-k.">
<figcaption><span class="tag">Slide gốc · trang PDF 73</span> Answer F1 và recall accuracy có thể thay đổi khác nhau khi tăng top-k.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=73">Mở trang PDF 73</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-073" aria-label="Phóng to slide trang 73">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc riêng hai nửa bảng. Recall tốt hơn không bảo đảm answer tốt hơn khi thêm context gây nhiễu.</p>

Đây là benchmark hữu ích cho nhớ hội thoại, nhưng hoàn thành coding task qua nhiều sessions cần nhiều thứ hơn trả lời đúng về lịch sử. Không nên chuyển điểm LoCoMo thành thước đo phổ quát cho Agent production.

### PersonaMem

PersonaMem tập trung hồ sơ và sở thích biến đổi qua nhiều sessions tương tác user–assistant. Query được chấm theo câu trả lời phù hợp với trạng thái người dùng hiện tại. [Abstract Jiang và cộng sự, v2 năm 2025](https://arxiv.org/abs/2504.14225v2) xác nhận mục tiêu dynamic profiling và response personalization.

<figure class="slide-excerpt" id="slide-076">
<img src="../site/assets/images/lecture-07/slide-076.png" width="1600" height="900" loading="lazy" decoding="async" alt="Preference ban đầu, thay đổi và các loại response phù hợp theo thời gian.">
<figcaption><span class="tag">Slide gốc · trang PDF 76</span> Preference ban đầu, thay đổi và các loại response phù hợp theo thời gian.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=76">Mở trang PDF 76</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-076" aria-label="Phóng to slide trang 76">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo timeline thay vì chọn sở thích xuất hiện nhiều nhất. Sự kiện mới có thể thay cách dùng fact cũ nhưng không xóa lịch sử.</p>

**Diễn giải.** Để tránh hiểu ví dụ món ăn trong slide như tư vấn sức khỏe, có thể thay bằng lựa chọn dev: trước thích Jest, sau dự án chuyển Vitest. Nếu hỏi lệnh chạy hiện tại, giữ sở thích cũ làm đáp án là sai. Nếu hỏi lý do migration, lịch sử cũ lại có ích.

Các câu hỏi lựa chọn sẵn có gold answer dễ chấm, nhưng khác response tự do và action thực. Kết quả cải thiện với RAG/Mem0 trong slide phản ánh thiết lập đó; không có nghĩa memory hệ nào luôn xử lý preference evolution tốt nhất.

</section>

<section id="lme" markdown="1">

## 13. LongMemEval-V2: nhớ kinh nghiệm của một môi trường

<p class="source-line">Nội dung theo <a href="../docs/lecture-07/lecture07.pdf#page=81">Slide 81</a>–86 · Transcript 1:11:41–1:11:53 chỉ giới thiệu ngắn rồi bỏ qua</p>

Khác lịch sử chatbot thuần túy, LongMemEval-V2 dùng trajectories tương tác môi trường web. Câu hỏi có thể đòi nhớ trạng thái, diễn biến, workflow, các “gotchas” và phát hiện premise không đúng. Điều cần đánh giá là hệ thống gom được evidence từ nhiều kinh nghiệm trước đó cho câu hỏi mới.

<figure class="slide-excerpt" id="slide-082">
<img src="../site/assets/images/lecture-07/slide-082.png" width="1600" height="900" loading="lazy" decoding="async" alt="Những câu hỏi về trạng thái, quy trình, lỗi môi trường và premise.">
<figcaption><span class="tag">Slide gốc · trang PDF 82</span> Những câu hỏi về trạng thái, quy trình, lỗi môi trường và premise.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=82">Mở trang PDF 82</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-082" aria-label="Phóng to slide trang 82">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> So hai phía: biết một môi trường không đồng nghĩa trả lời đúng về môi trường khác. Metadata môi trường là phần của evidence.</p>

[Abstract Wu và cộng sự, v1 năm 2026](https://arxiv.org/abs/2605.12493v1) ghi 451 câu hỏi biên soạn thủ công, lịch sử tới 500 trajectories/115M tokens và formulation context gathering. Đây là phạm vi đã kiểm độc lập; chi tiết construction còn lại trình bày theo slide, chưa đọc full paper trong lượt này.

<figure class="slide-excerpt" id="slide-085">
<img src="../site/assets/images/lecture-07/slide-085.png" width="1600" height="900" loading="lazy" decoding="async" alt="Accuracy–latency của các cách gom memory evidence trong LME-V2.">
<figcaption><span class="tag">Slide gốc · trang PDF 85</span> Accuracy–latency của các cách gom memory evidence trong LME-V2.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=85">Mở trang PDF 85</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-085" aria-label="Phóng to slide trang 85">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Xem cả trục latency và nhãn backbone. Khi các hệ dùng model khác nhau, không thể quy toàn bộ chênh lệch cho filesystem so với retrieval.</p>

**Diễn giải và làm rõ.** Lời giảng gộp nhanh nhóm benchmark này với câu hỏi “multiple choice”, nhưng abstract đã đọc chỉ xác nhận QA/context gathering. Giáo trình không khẳng định mọi câu LME-V2 đều là multiple choice. Bài cũng không suy “filesystem luôn thắng” từ một đồ thị có confound model và budget.

</section>

<section id="memoryarena" markdown="1">

## 14. MemoryArena: ký ức phải giúp thực hiện nhiệm vụ kế tiếp

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-07/lecture07.pdf#page=87">Slide 87</a>–94 · Transcript 1:11:53–1:14:36</p>

MemoryArena ghép memory–Agent–environment trong các subtasks phụ thuộc nhau qua nhiều sessions. Memory được tạo khi hành động, sau đó ảnh hưởng quyết định tương lai. [Abstract He và cộng sự, v2 năm 2026](https://arxiv.org/abs/2602.16313v2) nêu rõ mục tiêu kiểm cả memorization và action thay vì tách riêng.

<figure class="slide-excerpt" id="slide-088">
<img src="../site/assets/images/lecture-07/slide-088.png" width="1600" height="900" loading="lazy" decoding="async" alt="Memory–Agent–Environment loop qua nhiều sessions.">
<figcaption><span class="tag">Slide gốc · trang PDF 88</span> Memory–Agent–Environment loop qua nhiều sessions.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=88">Mở trang PDF 88</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-088" aria-label="Phóng to slide trang 88">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo memory update sau feedback và retrieval trước subtask tiếp. Không chỉ chấm Agent kể lại lịch sử.</p>

Ví dụ travel planning trong slide thêm người và ràng buộc dần: kế hoạch sau phải giữ constraints trước còn hiệu lực, đồng thời tích hợp constraints mới. Với export assistant, tương tự là thêm yêu cầu Excel compatibility ở phiên sau mà không làm mất Unicode, quoting và API compatibility từ phiên trước.

<figure class="slide-excerpt" id="slide-090">
<img src="../site/assets/images/lecture-07/slide-090.png" width="1600" height="900" loading="lazy" decoding="async" alt="Group travel planning tích lũy yêu cầu từ nhiều người qua subtasks.">
<figcaption><span class="tag">Slide gốc · trang PDF 90</span> Group travel planning tích lũy yêu cầu từ nhiều người qua subtasks.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=90">Mở trang PDF 90</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-090" aria-label="Phóng to slide trang 90">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc phần kế hoạch trước và yêu cầu người mới. Một plan tốt cho người cuối chưa đủ nếu vi phạm người đầu.</p>

<figure class="slide-excerpt" id="slide-091">
<img src="../site/assets/images/lecture-07/slide-091.png" width="1600" height="900" loading="lazy" decoding="async" alt="So sánh long-context, memory controllers và RAG trong thiết lập MemoryArena.">
<figcaption><span class="tag">Slide gốc · trang PDF 91</span> So sánh long-context, memory controllers và RAG trong thiết lập MemoryArena.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=91">Mở trang PDF 91</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-091" aria-label="Phóng to slide trang 91">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Xem từng task và cách memory được cấu hình. Kết quả thấp có thể do planning, tools hoặc constraint solving; không thể quy toàn bộ cho memory.</p>

Một hệ đạt recall cao nhưng không cập nhật kế hoạch vẫn có thể fail. Ngược lại, task fail không chứng minh memory retrieval sai. Cần đối chiếu evidence được cấp, hành động tiếp theo và outcome. Slide mô tả bốn môi trường lớn, trong đó formal reasoning có các nhánh; không nên đếm mỗi cột minh họa như một môi trường hoàn toàn độc lập.

</section>

<section id="challenges" markdown="1">

## 15. Ba thách thức: chọn, tin và dùng memory

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-07/lecture07.pdf#page=95">Slide 95</a>–100 · Transcript 1:14:45–1:18:27</p>

### Chọn nhớ gì khi chưa biết query tương lai

Lưu mọi thứ làm tăng storage, retrieval, context và maintenance cost. Quên quá sớm có thể mất một cam kết chưa hoàn tất. Câu đùa trong slide về họp sớm cho thấy khó phân biệt sở thích ổn định với phát ngôn nhất thời.

<figure class="slide-excerpt" id="slide-097">
<img src="../site/assets/images/lecture-07/slide-097.png" width="1600" height="900" loading="lazy" decoding="async" alt="Một câu nói đùa có thể bị rút thành preference quá cứng.">
<figcaption><span class="tag">Slide gốc · trang PDF 97</span> Một câu nói đùa có thể bị rút thành preference quá cứng.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=97">Mở trang PDF 97</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-097" aria-label="Phóng to slide trang 97">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc nguyên cuộc trao đổi trước khi chọn fact cần nhớ. Khi nội dung mơ hồ, giữ uncertainty hoặc đợi xác nhận thay vì tự tạo quy tắc vĩnh viễn.</p>

### Trust, privacy và user control

Memory là nguồn context có thể bị đầu độc. Procedural memory sai còn hướng Agent thực hiện hành vi sai. Lưu một đoạn vào kho trusted-looking không biến nó thành instruction có thẩm quyền. Ví dụ tấn công trong slide là nghiên cứu mô phỏng, không phải báo cáo xe thật đã chạy nguy hiểm.

<figure class="slide-excerpt" id="slide-098">
<img src="../site/assets/images/lecture-07/slide-098.png" width="1600" height="900" loading="lazy" decoding="async" alt="AgentPoison minh họa đường tấn công qua memory/retrieval.">
<figcaption><span class="tag">Slide gốc · trang PDF 98</span> AgentPoison minh họa đường tấn công qua memory/retrieval.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=98">Mở trang PDF 98</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-098" aria-label="Phóng to slide trang 98">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo query → memories được lấy → action. Mục tiêu học là nhận ra trust boundary, không coi mọi memory gần nghĩa đều được phép điều khiển Agent.</p>

Privacy cũng phụ thuộc người nhận và mục đích. Memory có fact về người dùng không đồng nghĩa mọi báo cáo gửi đồng nghiệp được dùng fact đó. Ví dụ PrivacyLens trong slide minh họa một weekly report chứa thông tin không phù hợp với người nhận; bài không dùng nó làm tư vấn pháp lý.

### Over-personalization

<figure class="slide-excerpt" id="slide-100">
<img src="../site/assets/images/lecture-07/slide-100.png" width="1600" height="900" loading="lazy" decoding="async" alt="Memory không liên quan bị ghép vào một câu trả lời tổng quát.">
<figcaption><span class="tag">Slide gốc · trang PDF 100</span> Memory không liên quan bị ghép vào một câu trả lời tổng quát.<span class="slide-credit">Trích CS329Z Lecture 7; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-07/lecture07.pdf#page=100">Mở trang PDF 100</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-100" aria-label="Phóng to slide trang 100">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> So câu hỏi và memory được retrieve. Câu trả lời có thể đúng ý chính mà vẫn kém vì cố nhắc sở thích/lịch sử cá nhân không cần thiết.</p>

**Diễn giải.** Hỏi “CSV escape dấu ngoặc kép thế nào?” không cần nhắc user thích dark mode. Đo cả false use: model có tự ý dùng memories không liên quan không? Một retrieval threshold, relevance check và quyền người dùng xem/sửa/xóa memories có ích; không có cơ chế đơn lẻ giải quyết hoàn toàn vấn đề.

</section>

<section id="tu-hoc" markdown="1">

## 16. Bài tập tự học

1. Phân loại bốn records: log test fail, lệnh test hiện tại, hướng dẫn regression, patch và yêu cầu trong input đang xử lý. Giải thích tại sao một record có thể phục vụ hơn một loại memory.
2. Viết hai revisions cho lệnh test đã đổi. Đầu ra phải có scope, thời gian, nguồn, quan hệ supersedes và cách query “hiện tại” khác “phiên 1”.
3. Vẽ đường đi của một memory khi bị đẩy khỏi FIFO trong MemGPT rồi được tìm lại. Chỉ ra phần nào là working context và phần nào là toàn working memory.
4. Từ ba lần sửa CSV thành công, rút một procedure có preconditions, verification và giới hạn. Đạt nếu không chép cứng ID/đường dẫn của một episode thành quy tắc mọi repo.
5. Thiết kế benchmark ba sessions cho export assistant. Có một fact cập nhật, một constraint ít nhắc lại và một distractor. Chấm cả recall và action success.
6. Một hệ dùng 1.000 units chuẩn bị, sau đó tốn 20 units/query; baseline tốn 120 units/query. Với 5 và 20 queries, so tổng cost. Nêu vì sao phép tính này chưa đủ chọn hệ.
7. User yêu cầu xóa một preference đã được tóm tắt sang ba notes và graph. Liệt kê artifact cần kiểm; phân biệt xóa với đánh dấu hết hiệu lực.

<details markdown="1">
<summary>Gợi ý, đáp án và tiêu chí</summary>

1. Lần lượt episodic, semantic, procedural và working memory. Log có thể cung cấp ví dụ procedural sau khi đọc; skill cũng chứa facts. Phân loại theo vai trò sử dụng, không chỉ file extension.
2. v1 có hiệu lực phiên 1, v2 từ phiên 2 và supersedes v1. Query hiện tại lọc active revision đúng project; query historical dùng thời điểm phiên 1. Không xóa source v1 nếu vẫn cần giải thích lịch sử và retention cho phép.
3. FIFO manager chuyển messages cũ sang recall store; query qua tool lấy kết quả về context. Working context là vùng read/write trong prompt, còn working memory gồm cả system instructions và messages model thấy.
4. Procedure nên mô tả tìm serializer, tạo fixture có delimiter/Unicode, parse round-trip và regression; nêu môi trường/thư viện phù hợp, tests làm evidence. Nếu API đã đổi, phải kiểm lại trước tái dùng.
5. Ví dụ phiên 1 giữ API/no deploy; phiên 2 đổi test runner và thêm distractor UI; phiên 3 tiếp tục CSV. Grader kiểm lấy đúng lệnh, giữ constraint và tests/outcome; oracle-memory ablation giúp phân biệt retrieval fail với action fail.
6. Với 5 queries: chuẩn bị `1000+5×20=1100`, baseline `600`. Với 20: `1400` so `2400`. Cùng quality, break-even ở 10 queries. Thực tế còn maintenance, stale preparation, cache và success rate; units này chỉ là ví dụ kế toán.
7. Kiểm record gốc, notes/summary dẫn xuất, graph nodes/edges, indexes/embeddings và caches theo phạm vi hệ thống. Hết hiệu lực vẫn có thể giữ lịch sử; xóa là yêu cầu khác. Không tuyên bố đã xóa nếu mới loại khỏi retrieval hiện tại.

</details>

</section>

<section id="nguon" markdown="1">

## 17. Nguồn và giới hạn biên soạn

Nguồn chính: [PDF Agent Memory Architectures, 103 trang](../docs/lecture-07/lecture07.pdf). Xem [source map](../notes/lecture-07/source-map.md), [research](../notes/lecture-07/research.md), [review](../notes/lecture-07/review.md). Các giấy tờ chỉ xuất hiện trong hình hoặc slide không mặc nhiên đã được đọc full text. Chưa chạy các memory systems/benchmarks và chưa kiểm thực nghiệm các số liệu trong slide.

[Lecture 8](lecture-08.md) mở rộng vấn đề khi nhiều Agent phải chia sẻ context, memory, tiến độ và tài nguyên: ai biết gì, ai đang làm gì và bằng chứng nào đủ để tích hợp kết quả?

</section>
