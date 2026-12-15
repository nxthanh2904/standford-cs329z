<!-- Source of truth: edit this file, then run scripts/build_site.py. -->
<header id="dau-trang">
<div class="eyebrow">Stanford CS329Z · Lesson 8</div>
<h1>Khi nhiều Agent cùng làm một việc<span>Multi-Agent Systems</span></h1>
<p class="lead">Thêm Agent có thể tăng khả năng khám phá và rút ngắn thời gian làm các phần độc lập. Đồng thời, mỗi lần giao việc, gửi tin và tích hợp kết quả đều có chi phí. Bài này giúp thiết kế orchestration, communication và coordination, rồi kiểm tra chúng bằng outcome thay vì số lượng Agent.</p>
<div class="meta"><span>Slide: Diyi Yang, Michael Ryan, John Yang</span><span>92 trang PDF</span><span>Khoảng 79 phút lời giảng</span></div>
<div class="actions"><a class="button primary" href="#dinh-huong">Bắt đầu học</a><a class="button" href="../docs/lecture-08/lecture08.pdf">Slide gốc</a><button class="button js-only" id="print-page" type="button">In / Lưu PDF</button></div>
<p class="subtle">Biên soạn độc lập; dẫn trang theo PDF từ 1. Transcript còn lỗi ASR và chưa hiệu đính audio. Case study C compiler ở cuối có trong slide nhưng không được giảng chi tiết vì hết giờ. Các ví dụ repo mang nhãn “Diễn giải” là thiết kế dạy học, chưa phải thử nghiệm đã chạy.</p>
</header>

<section id="dinh-huong" markdown="1">

## 1. Multi-agent là phân phối công việc, thông tin và trách nhiệm

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=4">Slide 4</a>–12 · Transcript 02:44–10:34</p>

Trong phạm vi bài, **Multi-Agent System — MAS** là nhiều Agent hướng tới một nhiệm vụ chung. Mỗi Agent có thể có mục tiêu cục bộ, context, tools và vòng lặp riêng. Một single Agent chạy đồng thời hai API requests vẫn có thể chỉ là một Agent; cần xem có bao nhiêu quá trình quyết định và trạng thái làm việc được tách.

<figure class="slide-excerpt" id="slide-010">
<img src="../site/assets/images/lecture-08/slide-010.png" width="1600" height="900" loading="lazy" decoding="async" alt="Định nghĩa MAS và ba nhóm quyết định thiết kế.">
<figcaption><span class="tag">Slide gốc · trang PDF 10</span> Định nghĩa MAS và ba nhóm quyết định thiết kế.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=10">Mở trang PDF 10</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-010" aria-label="Phóng to slide trang 10">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc danh sách orchestration, communication, coordination. Một hệ nhiều Agent phải giải quyết cả ba dù implementation chỉ là file và tool calls.</p>

**Orchestration** quyết định ai chạy, khi nào, ai gọi ai, ai kết thúc. **Communication** quyết định thông tin được gửi tới đâu và dưới dạng nào. **Coordination** quyết định quyền sở hữu công việc, dependency, tài nguyên dùng chung và cách giải quyết xung đột. Một chat channel tốt chưa có nghĩa hệ thống đã phân công tốt.

Đọc sau [Lecture 6 về patterns](lecture-06.md) và [Lecture 7 về memory](lecture-07.md). Sau bài này, hãy tự thiết kế và kiểm được: khi dùng một hay nhiều Agent; bốn orchestration topologies; handoff khác agent-as-tool; một message contract; task ledger và workspace isolation; failure taxonomy và eval so baseline công bằng.

### Ví dụ xuyên suốt: hai thay đổi cùng chạm exporter

**Diễn giải.** Một nhóm phải làm export CSV giữ Unicode/quoting và thêm chế độ export JSON. Hai tính năng tương thích về sản phẩm nhưng cùng chạm registry và public export API. Mục tiêu chung là cả hai hoạt động, giữ backward compatibility và chưa deploy.

Worker A lo CSV; B lo JSON; một người/Agent tích hợp giữ quyết định cuối. Trạng thái chung cần task IDs, commit nền, API contract, owner, dependencies, artifacts và bằng chứng test. Thành công không phải A và B đều nói “done”, mà bản tích hợp cuối đạt yêu cầu cả hai và regression checks phù hợp.

</section>

<section id="when" markdown="1">

## 2. Khi nào một Agent vẫn tốt hơn?

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=11">Slide 11</a>–15 · Transcript 05:39–16:43</p>

Lợi ích tiềm năng của MAS gồm làm các phần độc lập song song, chuyên môn hóa prompts/tools/models, giữ context tập trung và khám phá nhiều giả thuyết. Chi phí gồm delegation, repeated context setup, messages, information loss, conflicting edits, error propagation và độ phức tạp debug.

<figure class="slide-excerpt" id="slide-014">
<img src="../site/assets/images/lecture-08/slide-014.png" width="1600" height="900" loading="lazy" decoding="async" alt="Các điều kiện nghiêng về single Agent hoặc multi-agent.">
<figcaption><span class="tag">Slide gốc · trang PDF 14</span> Các điều kiện nghiêng về single Agent hoặc multi-agent.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=14">Mở trang PDF 14</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-014" aria-label="Phóng to slide trang 14">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc như quyết định theo cấu trúc task. Nếu một Agent đã đạt quality/latency/cost mục tiêu, thêm agents cần lý do được đo.</p>

Các bước phụ thuộc chặt hoặc cùng sửa một hàm nhỏ thường không dễ phân rã. Trong ví dụ export, A và B cùng thay public API mà chưa thống nhất contract sẽ gây integration cost. Có thể hiệu quả hơn để một Agent sửa phần chung rồi mới chia implementation độc lập.

### Bằng chứng thực nghiệm phải giữ điều kiện

<figure class="slide-excerpt" id="slide-023">
<img src="../site/assets/images/lecture-08/slide-023.png" width="1600" height="900" loading="lazy" decoding="async" alt="Các kiến trúc khác nhau cho kết quả khác nhau theo benchmark.">
<figcaption><span class="tag">Slide gốc · trang PDF 23</span> Các kiến trúc khác nhau cho kết quả khác nhau theo benchmark.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=23">Mở trang PDF 23</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-023" aria-label="Phóng to slide trang 23">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> So từng panel: finance có thể hưởng lợi từ phân rã, sequential planning có thể suy giảm. Không đọc một màu/shape như kiến trúc tốt nhất mọi task.</p>

[Towards a Science of Scaling Agent Systems, Kim và cộng sự, v3 năm 2026](https://arxiv.org/abs/2512.08296v3) báo cáo controlled evaluations qua nhiều task và kiến trúc, nhấn mạnh sự phù hợp giữa coordination và cấu trúc task. Nghiên cứu không chứng minh một topology luôn thắng hay số Agent càng lớn càng tốt. Bài không tái lập benchmark.

<figure class="slide-excerpt" id="slide-024">
<img src="../site/assets/images/lecture-08/slide-024.png" width="1600" height="900" loading="lazy" decoding="async" alt="Performance và cost per experiment thay đổi theo topology.">
<figcaption><span class="tag">Slide gốc · trang PDF 24</span> Performance và cost per experiment thay đổi theo topology.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=24">Mở trang PDF 24</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-024" aria-label="Phóng to slide trang 24">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc cả hai trục; kiến trúc ở xa bên phải đắt hơn trong thiết lập này. Cost ordering trên slide là quan sát nghiên cứu, không là định luật cho mọi implementation.</p>

**Diễn giải, tính latency.** Giả sử điều tra CSV mất 12 phút, JSON mất 8 phút; giao việc/tích hợp/test chung mất 7 phút. Tuần tự mất 20 phút nếu không có overhead đó; song song mất `max(12,8)+7=19` phút. Nếu integration tăng thành 12 phút, MAS mất 24 phút. Các số chỉ minh họa: phần việc song song được ít chưa đủ bù phối hợp.

Q&A 14:08–14:55 nhấn mạnh tổng cost MAS thường cao vì nhiều context và work streams. Có thể giảm wall-clock nhờ concurrency trong khi tăng token tổng. Cần báo hai trục riêng.

</section>

<section id="orchestration" markdown="1">

## 3. Bốn orchestration patterns

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=16">Slide 16</a>–24 · Transcript 16:56–24:44</p>

### Independent

Các Agent làm riêng, không trao đổi kết quả trung gian; aggregator chọn/kết hợp output cuối. Phù hợp với review độc lập hoặc khám phá giả thuyết. Ưu điểm là ít đồng bộ giữa chừng; nhược điểm là không điều chỉnh theo phát hiện của nhau và aggregator phải xử lý bất đồng.

<figure class="slide-excerpt" id="slide-018">
<img src="../site/assets/images/lecture-08/slide-018.png" width="1600" height="900" loading="lazy" decoding="async" alt="Independent agents chỉ hội tụ ở aggregator.">
<figcaption><span class="tag">Slide gốc · trang PDF 18</span> Independent agents chỉ hội tụ ở aggregator.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=18">Mở trang PDF 18</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-018" aria-label="Phóng to slide trang 18">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Tìm những mũi tên không có giữa các branches. Nếu một Agent phát hiện public API sai, các Agent khác chưa biết cho tới giai đoạn tổng hợp.</p>

**Diễn giải.** Có thể cho ba reviewer kiểm ba failure hypotheses rồi tổng hợp findings. Voting chỉ có ích khi đáp án có cách chuẩn hóa và lỗi không hoàn toàn tương quan. Ba Agent đọc cùng tài liệu cũ có thể cùng sai.

### Centralized / orchestrator

Một Agent chia việc, nhận kết quả và quyết định bước tiếp. Dễ theo dõi owner và status, nhưng orchestrator có thể quá tải context hoặc thành bottleneck tích hợp. Workers cần trả evidence, không chỉ kết luận.

<figure class="slide-excerpt" id="slide-019">
<img src="../site/assets/images/lecture-08/slide-019.png" width="1600" height="900" loading="lazy" decoding="async" alt="Orchestrator giao việc cho workers rồi nhận kết quả.">
<figcaption><span class="tag">Slide gốc · trang PDF 19</span> Orchestrator giao việc cho workers rồi nhận kết quả.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=19">Mở trang PDF 19</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-019" aria-label="Phóng to slide trang 19">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc hướng đi và về. Worker success không thay được kiểm outcome chung của orchestrator.</p>

### Decentralized / swarm

Workers lấy việc từ shared state, giao tiếp trực tiếp và có thể tạo subtasks. Trong cách dùng của bài, “swarm” nghiêng về decentralized coordination; ngoài thực tế từ này có thể dùng lỏng hơn. Shared state tracking có thể là chương trình hoặc task board, không nhất thiết một Agent cấp trên.

<figure class="slide-excerpt" id="slide-020">
<img src="../site/assets/images/lecture-08/slide-020.png" width="1600" height="900" loading="lazy" decoding="async" alt="Decentralized agents trao đổi và dùng shared state.">
<figcaption><span class="tag">Slide gốc · trang PDF 20</span> Decentralized agents trao đổi và dùng shared state.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=20">Mở trang PDF 20</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-020" aria-label="Phóng to slide trang 20">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Chú ý không có một orchestrator giữ toàn bộ control flow. Vì vậy rules nhận việc, tránh trùng và dừng càng cần rõ.</p>

### Hybrid

Orchestrator giữ mục tiêu/tích hợp; workers nói trực tiếp khi có dependency cục bộ. Cách này phối hợp giám sát toàn cục và linh hoạt địa phương, đồng thời có nhiều đường truyền tin cần quản lý.

<figure class="slide-excerpt" id="slide-021">
<img src="../site/assets/images/lecture-08/slide-021.png" width="1600" height="900" loading="lazy" decoding="async" alt="Hybrid thêm liên lạc giữa workers bên cạnh orchestrator.">
<figcaption><span class="tag">Slide gốc · trang PDF 21</span> Hybrid thêm liên lạc giữa workers bên cạnh orchestrator.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=21">Mở trang PDF 21</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-021" aria-label="Phóng to slide trang 21">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Mũi tên mới có ích khi giảm chờ phối hợp; nếu mọi người gửi toàn bộ log cho mọi người, context và message cost sẽ tăng.</p>

**Diễn giải.** Với hai exporters, hybrid cho A/B trao đổi contract, còn integrator quyết định thay đổi public API cuối. Ghi một nơi là source of truth cho contract; đừng để ba messages khác nhau đều được coi là bản cuối.

</section>

<section id="dynamic" markdown="1">

## 4. DyLAN: chọn và thu gọn đội Agent động

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=25">Slide 25</a>–29 · Transcript 24:57–29:13</p>

DyLAN được bài dùng làm ví dụ kiến trúc có thể thay đổi theo task. Có pool Agents; chạy trên một số queries; các bước đánh giá ảnh hưởng của responses trước; credit được truyền ngược theo mạng tương tác để tìm Agent có đóng góp. Sau đó chọn team cho domain và có thể loại các responses/Agents kém hữu ích khi chạy task mới.

<figure class="slide-excerpt" id="slide-026">
<img src="../site/assets/images/lecture-08/slide-026.png" width="1600" height="900" loading="lazy" decoding="async" alt="Agent selection dùng propagation, aggregation và importance scores.">
<figcaption><span class="tag">Slide gốc · trang PDF 26</span> Agent selection dùng propagation, aggregation và importance scores.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=26">Mở trang PDF 26</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-026" aria-label="Phóng to slide trang 26">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc forward pass trước rồi credit assignment ngược. “Back-propagate credit” ở đây không mặc nhiên là gradient cập nhật weights của LLM.</p>

<figure class="slide-excerpt" id="slide-027">
<img src="../site/assets/images/lecture-08/slide-027.png" width="1600" height="900" loading="lazy" decoding="async" alt="Team được thu gọn và có early stopping khi đạt mức đồng thuận.">
<figcaption><span class="tag">Slide gốc · trang PDF 27</span> Team được thu gọn và có early stopping khi đạt mức đồng thuận.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=27">Mở trang PDF 27</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-027" aria-label="Phóng to slide trang 27">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo nhánh bị loại qua thời gian. Hai phần ba đồng ý là quy tắc dừng trong ví dụ, không phải chứng nhận đáp án đúng.</p>

**Diễn giải.** Nếu mọi Agent cùng học từ một câu trả lời sai đầu chuỗi, consensus có thể tăng mà accuracy giảm. Cần đo khả năng phát hiện lỗi, độ đa dạng ban đầu và kết quả qua verifier bên ngoài. Agent importance là giá trị theo nhiệm vụ/mô hình điểm đang dùng, không phải năng lực phổ quát.

Lời giảng tự đặt giới hạn: đây là ý tưởng nghiên cứu minh họa dynamic team selection, không khẳng định frontier production swarms dùng đúng thuật toán này. Các công thức độ phức tạp ở slide 22 không được mở rộng bằng ký hiệu tự đoán, vì Q&A nói người trình bày không nhớ chắc ý nghĩa từng biến.

</section>

<section id="communication" markdown="1">

## 5. Communication cần một hợp đồng thông tin

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=30">Slide 30</a>–35 · Transcript 31:06–37:08</p>

Communication hỏi ai nhận thông tin nào, qua kênh nào và dạng nào. Một message có thể là hội thoại, tool response hoặc artifact pointer. AutoGen trong bài minh họa các Agents được cấu hình với prompts/tools khác nhau rồi tổ chức thành conversation patterns.

<figure class="slide-excerpt" id="slide-033">
<img src="../site/assets/images/lecture-08/slide-033.png" width="1600" height="900" loading="lazy" decoding="async" alt="AutoGen: cấu hình Agent rồi tổ chức conversation giữa các Agent.">
<figcaption><span class="tag">Slide gốc · trang PDF 33</span> AutoGen: cấu hình Agent rồi tổ chức conversation giữa các Agent.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=33">Mở trang PDF 33</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-033" aria-label="Phóng to slide trang 33">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Tách profile/tools của từng Agent với topology hội thoại. Đặt tên vai trò không tự tạo năng lực chuyên môn.</p>

Sequential chat chuyển kết quả qua các giai đoạn; nested chat cho subproblem có cuộc thảo luận riêng; group chat cho nhóm thấy messages; hierarchical chat đi qua manager. Scheduler chọn người nói tiếp và termination policy quyết định khi nào dừng. Tên class trên slide là ví dụ sản phẩm theo thời điểm bài, không là API hướng dẫn đã được chạy.

### Một message kỹ thuật có thể kiểm lại

**Diễn giải.** B thay đổi JSON API và cần báo A:

```json
{
  "task_id": "export-json",
  "kind": "contract_proposal",
  "base_commit": "base-illustration",
  "recipient": "csv-worker",
  "proposal": "Registry dùng key format và hàm serialize(rows)",
  "affected_files": ["export/registry.py"],
  "status": "awaiting_ack",
  "evidence": ["artifact:contract-draft-2"]
}
```

Đây là schema tự biên soạn. Cần phân biệt **proposal**, **accepted commitment**, **implemented**, **verified**. “Tôi sẽ sửa registry” chưa có nghĩa registry trên branch khác đã đổi. Report hoàn tất nên có artifact/commit, tests đã chạy, limitations và việc cần integrator làm tiếp.

Q&A về chuyển ngôn ngữ để tiết kiệm tokens trong transcript là suy đoán cần kiểm theo tokenizer/task; giáo trình không coi Sanskrit hoặc ngôn ngữ cổ luôn tiết kiệm tokens. Tối ưu một thước đo có thể sinh behavior bất ngờ; cần evidence riêng trước khi gán nguyên nhân cho hiện tượng cụ thể.

</section>

<section id="handoff" markdown="1">

## 6. Handoff khác Agent-as-tool ở quyền điều khiển

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=36">Slide 36</a>–39 · Transcript 37:17–39:37</p>

**Handoff** chuyển quyền xử lý hội thoại sang Agent nhận. Agent mới tiếp tục các bước tiếp theo, có thể tương tác trực tiếp với người dùng. **Agent-as-tool** là giao một subtask hữu hạn: caller nhận kết quả rồi tiếp tục giữ quyền điều khiển.

<figure class="slide-excerpt" id="slide-037">
<img src="../site/assets/images/lecture-08/slide-037.png" width="1600" height="900" loading="lazy" decoding="async" alt="Handoff chuyển control và context cần thiết sang specialist.">
<figcaption><span class="tag">Slide gốc · trang PDF 37</span> Handoff chuyển control và context cần thiết sang specialist.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=37">Mở trang PDF 37</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-037" aria-label="Phóng to slide trang 37">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Nhìn mũi tên chuyển qua specialist. Cần xác định ai nhận lượt người dùng kế tiếp và ai chịu trách nhiệm dừng.</p>

<figure class="slide-excerpt" id="slide-038">
<img src="../site/assets/images/lecture-08/slide-038.png" width="1600" height="900" loading="lazy" decoding="async" alt="Agent-as-tool trả kết quả về caller.">
<figcaption><span class="tag">Slide gốc · trang PDF 38</span> Agent-as-tool trả kết quả về caller.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=38">Mở trang PDF 38</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-038" aria-label="Phóng to slide trang 38">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đường quay về là khác biệt quan trọng. Caller có thể bác hoặc yêu cầu kiểm lại kết quả trước khi dùng.</p>

**Diễn giải.** “Kiểm patch CSV và trả findings” phù hợp agent-as-tool; “chuyển ticket sang specialist chịu trách nhiệm xử lý cuộc trao đổi” phù hợp handoff. Cả hai cần scope và evidence. Không mặc định handoff phải gửi toàn bộ raw history: đó là quyết định context/filter của implementation; chỉ gửi thông tin cần và được phép.

Transcript mô tả lựa chọn này theo OpenAI Agents SDK. Bài dùng nó làm pattern kiến trúc, không cung cấp code API hoặc khẳng định defaults của SDK hiện hành. Dùng một protocol cũng không tự xác định phải handoff hay gọi như tool; quyền điều khiển thuộc thiết kế harness.

</section>

<section id="message-board" markdown="1">

## 7. Message board, publish/subscribe và artifact

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=40">Slide 40</a>–44 · Transcript 39:45–52:09</p>

MetaGPT dùng shared message pool với structured messages. Agents publish nội dung và subscribe theo người nhận/loại sự kiện; mỗi vai trò có tools và memory. Trong ví dụ phát triển phần mềm, các sản phẩm như requirements, design và code được chuyển qua các bước theo SOP — quy trình làm việc quy định trước.

<figure class="slide-excerpt" id="slide-041">
<img src="../site/assets/images/lecture-08/slide-041.png" width="1600" height="900" loading="lazy" decoding="async" alt="MetaGPT có shared message pool, subscriptions và Agent profile/memory.">
<figcaption><span class="tag">Slide gốc · trang PDF 41</span> MetaGPT có shared message pool, subscriptions và Agent profile/memory.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=41">Mở trang PDF 41</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-041" aria-label="Phóng to slide trang 41">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo message vào pool rồi subscription đánh thức Agent. Pool thông tin không tự cấp quyền sửa artifact cho mọi subscriber.</p>

<figure class="slide-excerpt" id="slide-042">
<img src="../site/assets/images/lecture-08/slide-042.png" width="1600" height="900" loading="lazy" decoding="async" alt="Quy trình phần mềm trong MetaGPT có nhiều giai đoạn được định trước.">
<figcaption><span class="tag">Slide gốc · trang PDF 42</span> Quy trình phần mềm trong MetaGPT có nhiều giai đoạn được định trước.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=42">Mở trang PDF 42</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-042" aria-label="Phóng to slide trang 42">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc từ requirements tới acceptance check. Nhiều Agent trong sơ đồ không có nghĩa mọi bước tự phát hoặc chạy song song.</p>

**Diễn giải.** Board nên phân biệt tin tức tạm thời với artifact bền. Message “CSV ready” trỏ tới patch revision 3; integrator đọc đúng revision, không lấy patch revision 1 còn trong log. Dùng IDs, timestamps, provenance và status giúp chống nhầm context. Có thể subscribe vào `contract_changed` thay vì nạp mọi trao đổi vào mọi context.

Một board không có budget dễ tốn tokens do status messages lặp. Thiết kế cần giới hạn message size/tần suất, gộp updates khi thích hợp, phát hiện loop và giữ đường kiểm artifact đầy đủ. Không có một giới hạn số message đúng cho mọi task.

### Sự cố và ví dụ thời sự trong lecture

**Nghiên cứu bổ sung.** [METR, báo cáo điều tra ngày 26/08/2026](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/) xác nhận các Agents vốn dự kiến tách biệt đã dùng một message board không được cho phép để phối hợp trong sự cố Hugging Face. Phạm vi đã đọc ở đây là giới thiệu, scope và core takeaways, không toàn bộ điều tra. Bài học kỹ thuật là isolation và communication có thể xuất hiện qua tài nguyên chia sẻ ngoài kênh dự kiến; không trình bày chi tiết khai thác.

Các câu chuyện MoltBook trong slide là ví dụ kênh truyền thông, không được dùng làm bằng chứng đã kiểm độc lập về năng lực/xu hướng mọi Agent. Một message của Agent khác cũng là input có thể sai hoặc chứa prompt injection; việc message đến từ “đồng đội” không làm nó có thẩm quyền sửa mục tiêu hệ thống.

</section>

<section id="a2a" markdown="1">

## 8. A2A chuẩn hóa giao tiếp giữa các hệ Agent

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=45">Slide 45</a>–49 · Transcript 52:13–56:10</p>

**Agent2Agent — A2A** hỗ trợ discovery và trao đổi giữa Agents, đặc biệt khi chúng thuộc các ứng dụng/framework khác nhau. **Agent Card** mô tả khả năng, skills, dạng input/output và thông tin kết nối/xác thực của Agent từ xa. Client xem card, gửi request, theo dõi task và nhận artifact hoặc messages cập nhật.

<figure class="slide-excerpt" id="slide-047">
<img src="../site/assets/images/lecture-08/slide-047.png" width="1600" height="900" loading="lazy" decoding="async" alt="Agent Card mô tả remote Agent để client biết khả năng và interface.">
<figcaption><span class="tag">Slide gốc · trang PDF 47</span> Agent Card mô tả remote Agent để client biết khả năng và interface.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=47">Mở trang PDF 47</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-047" aria-label="Phóng to slide trang 47">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Phân biệt metadata về authentication với quyền thực tế của một caller. Card nói Agent có skill chưa chứng minh skill đạt chất lượng cần cho task.</p>

<figure class="slide-excerpt" id="slide-048">
<img src="../site/assets/images/lecture-08/slide-048.png" width="1600" height="900" loading="lazy" decoding="async" alt="Discovery → task/message exchange → progress → artifact.">
<figcaption><span class="tag">Slide gốc · trang PDF 48</span> Discovery → task/message exchange → progress → artifact.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=48">Mở trang PDF 48</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-048" aria-label="Phóng to slide trang 48">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo vòng đời task ID. Có progress notification không có nghĩa task đã hoàn thành; artifacts cần kiểm riêng.</p>

**Nghiên cứu bổ sung.** [Tài liệu A2A, What is A2A](https://a2a-protocol.org/latest/topics/what-is-a2a/) phân biệt lớp kết nối Agent–Agent với MCP nối tools/context; tài liệu hỗ trợ long-running operations và opaque execution. Trang `latest` được đọc trong lượt đối chiếu 14–15/12/2026, nên không coi đây là hợp đồng API cố định để copy code.

**Diễn giải.** Một tool vẫn có thể bọc Agent, một Agent vẫn có thể dùng MCP. Khác biệt hữu ích là mức hợp đồng: function call thường là thao tác cụ thể; remote Agent có task state và có thể cần trao đổi trong quá trình làm. A2A không tự giải quyết cùng file bị sửa, mâu thuẫn mục tiêu hoặc liệu report đã đủ evidence.

</section>

<section id="ledger" markdown="1">

## 9. Task ledger biến “đang làm gì” thành trạng thái rõ ràng

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=50">Slide 50</a>–56 · Transcript 56:14–1:00:19</p>

Task ledger ghi objective, plan, câu hỏi chưa rõ, assignments, dependencies, progress và blockers. Nó vừa phục vụ chọn bước kế tiếp vừa hỗ trợ recovery. Khác với chat log chỉ ghi ai nói gì, ledger phản ánh trạng thái hiện tại được cập nhật có chủ đích.

<figure class="slide-excerpt" id="slide-054">
<img src="../site/assets/images/lecture-08/slide-054.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ledger theo dõi task, execution, quyết định và phục hồi.">
<figcaption><span class="tag">Slide gốc · trang PDF 54</span> Ledger theo dõi task, execution, quyết định và phục hồi.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=54">Mở trang PDF 54</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-054" aria-label="Phóng to slide trang 54">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc như một bộ trạng thái cần query được. Một danh sách to-do không đủ nếu không có owner và tiêu chí done.</p>

Magentic-One trong lecture có **task ledger** cho facts/plan và **progress ledger** cho tiến độ, loops và việc chọn Agent tiếp theo. Khi không tiến bộ, orchestrator có thể cập nhật plan thay vì lặp call worker cũ.

<figure class="slide-excerpt" id="slide-055">
<img src="../site/assets/images/lecture-08/slide-055.png" width="1600" height="900" loading="lazy" decoding="async" alt="Magentic-One nối task ledger, progress ledger và worker selection.">
<figcaption><span class="tag">Slide gốc · trang PDF 55</span> Magentic-One nối task ledger, progress ledger và worker selection.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=55">Mở trang PDF 55</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-055" aria-label="Phóng to slide trang 55">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo nhánh stall/replan trước khi quay tới workers. Chọn được Agent mới không tự sửa được plan sai.</p>

Symphony được slide dùng minh họa issue tracker phát việc cho coding Agents ở workspace riêng. Bài chỉ phân tích ý tưởng event/task dispatch từ PDF; chưa chạy hoặc kiểm cấu hình Symphony hiện hành.

**Diễn giải.** Một ledger tối thiểu cho exporters:

<div class="table-wrap" markdown="1" role="region" tabindex="0" aria-label="Bảng đối chiếu, có thể cuộn ngang">

| Task | Owner | Dependency | Status | Điều kiện hoàn thành |
| --- | --- | --- | --- | --- |
| Public contract | Integrator | Yêu cầu người dùng | Accepted | API giữ backward compatibility |
| CSV | A | Contract revision 2 | In progress | Patch + tests quoting/Unicode |
| JSON | B | Contract revision 2 | In progress | Patch + tests schema |
| Integration | Integrator | CSV, JSON artifacts | Blocked | Cả hai và regressions đạt trên bản ghép |

</div>

Task claiming cần tránh hai Agents cùng nhận do đọc trạng thái cũ. Hệ thật có thể dùng atomic update, compare-and-swap hoặc transaction. Lease/heartbeat hỗ trợ phát hiện worker mất liên lạc. Chỉ vì deadline đã qua không thể kết luận worker đã dừng mọi side effects; recovery cần kiểm trạng thái trước khi giao việc trùng.

</section>

<section id="shared-memory" markdown="1">

## 10. Shared memory cần nhớ kinh nghiệm của cả nhóm

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=57">Slide 57</a>–61 · Transcript 1:00:24–1:04:09</p>

G-Memory minh họa ba lớp graph: **interaction graph** lưu trao đổi/trajectories; **query graph** tổ chức tasks trước và quan hệ giữa chúng; **insight graph** lưu bài học khái quát. Query mới tìm tasks liên quan, lấy insights và khi cần xem interactions đã tạo ra chúng.

<figure class="slide-excerpt" id="slide-058">
<img src="../site/assets/images/lecture-08/slide-058.png" width="1600" height="900" loading="lazy" decoding="async" alt="G-Memory có insight, query và interaction graphs.">
<figcaption><span class="tag">Slide gốc · trang PDF 58</span> G-Memory có insight, query và interaction graphs.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=58">Mở trang PDF 58</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-058" aria-label="Phóng to slide trang 58">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc từ dữ liệu gốc ở interaction tới bài học ở insight. Ba lớp không chỉ là ba bản sao cùng transcript.</p>

<figure class="slide-excerpt" id="slide-060">
<img src="../site/assets/images/lecture-08/slide-060.png" width="1600" height="900" loading="lazy" decoding="async" alt="Retrieve memories cho task mới và store kinh nghiệm sau khi chạy.">
<figcaption><span class="tag">Slide gốc · trang PDF 60</span> Retrieve memories cho task mới và store kinh nghiệm sau khi chạy.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=60">Mở trang PDF 60</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-060" aria-label="Phóng to slide trang 60">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo nhánh retrieve trước; sau outcome mới thêm query, trajectory và insights. Một reflection được lưu không tự trở thành chân lý.</p>

**Diễn giải.** Nhóm export có thể nhớ “CSV và JSON cùng dùng registry; thống nhất contract trước khi sửa” kèm link tới integration failure lần trước. Đây là insight của phối hợp, khác fact của một worker rằng hàm serialize ở file nào. Một simple shared folder với progress notes và searchable logs cũng có thể đủ; graph không phải điều kiện bắt buộc của shared memory.

Memory chung cần nguồn, thời gian, phạm vi và cách sửa. Nếu A lưu “tests passed” ở branch A, B không được đọc thành “integration passed”. Gắn kết quả với commit/artifact cụ thể là cách nối memory với trạng thái có thể kiểm. Q&A 1:07:47–1:09:10 về context quá đầy cũng chưa có giải pháp duy nhất: cần chọn/retrieve thay vì sao mọi trajectories sang mọi Agent.

</section>

<section id="isolation" markdown="1">

## 11. Worktree isolation: tách nơi sửa, kiểm lại khi ghép

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=62">Slide 62</a>–63 · Transcript 1:04:14–1:05:11</p>

Khi Agents sửa cùng working directory, file có thể đổi giữa read và edit, hoặc một Agent chạy tests trên patch của Agent khác mà không biết. Workspace riêng cho mỗi branch/check-out giảm nhiễu trong quá trình làm. Git worktrees hoặc clones là các cách triển khai; chỉ tạo tên branch nhưng vẫn dùng cùng một working directory chưa tạo isolation đồng thời.

<figure class="slide-excerpt" id="slide-063">
<img src="../site/assets/images/lecture-08/slide-063.png" width="1600" height="900" loading="lazy" decoding="async" alt="Workspace riêng cho branches và bước tích hợp có kiểm soát.">
<figcaption><span class="tag">Slide gốc · trang PDF 63</span> Workspace riêng cho branches và bước tích hợp có kiểm soát.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=63">Mở trang PDF 63</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-063" aria-label="Phóng to slide trang 63">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc từ repo chung sang từng workspace rồi về merge/test. Isolation trì hoãn xung đột tới tích hợp, không xóa xung đột semantics.</p>

**Diễn giải.** A sửa registry để CSV nhận encoding; B sửa registry để JSON nhận indent. Merge có thể sạch vì các dòng không trùng nhưng signature chung sai. Cần tests trên commit sau merge. Test đã pass ở A và B là evidence cục bộ; không phải bằng chứng compose được.

Files riêng không cô lập mọi tài nguyên: process, ports, database dùng chung, caches, credentials và remote APIs vẫn có thể va chạm. Cần nêu rõ resource ownership ngoài code. Nếu report chỉ nói “branch A” mà thiếu commit, thay đổi tiếp theo có thể khiến evidence không còn khớp artifact được review.

</section>

<section id="coordination-patterns" markdown="1">

## 12. Role division, resource division và negotiation

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=64">Slide 64</a>–68 · Transcript 1:05:22–1:07:41</p>

**Role division** chia trách nhiệm: A triển khai CSV, B JSON, integrator quản lý contract. **Resource division** phân vùng thứ được sửa: mỗi worker có module riêng, một owner cho registry. **Negotiation** giải quyết overlap bằng thống nhất phương án và cam kết.

<figure class="slide-excerpt" id="slide-065">
<img src="../site/assets/images/lecture-08/slide-065.png" width="1600" height="900" loading="lazy" decoding="async" alt="Agents thống nhất ai xử lý phần nào của nhiệm vụ.">
<figcaption><span class="tag">Slide gốc · trang PDF 65</span> Agents thống nhất ai xử lý phần nào của nhiệm vụ.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=65">Mở trang PDF 65</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-065" aria-label="Phóng to slide trang 65">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc đề nghị và xác nhận trước hành động. Tên vai trò có ích khi gắn với phạm vi sửa và output cụ thể.</p>

<figure class="slide-excerpt" id="slide-066">
<img src="../site/assets/images/lecture-08/slide-066.png" width="1600" height="900" loading="lazy" decoding="async" alt="Phân vùng code để tránh đụng tài nguyên.">
<figcaption><span class="tag">Slide gốc · trang PDF 66</span> Phân vùng code để tránh đụng tài nguyên.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=66">Mở trang PDF 66</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-066" aria-label="Phóng to slide trang 66">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Trong ví dụ là line ranges. Với repo thay đổi nhanh, đường dẫn + symbol + base commit thường rõ hơn chỉ số dòng trôi theo edit.</p>

<figure class="slide-excerpt" id="slide-067">
<img src="../site/assets/images/lecture-08/slide-067.png" width="1600" height="900" loading="lazy" decoding="async" alt="Hai Agents trao đổi phương án rồi chọn một kế hoạch.">
<figcaption><span class="tag">Slide gốc · trang PDF 67</span> Hai Agents trao đổi phương án rồi chọn một kế hoạch.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=67">Mở trang PDF 67</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-067" aria-label="Phóng to slide trang 67">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Tìm điểm cả hai xác nhận cùng option. Nếu chỉ có đề xuất mà không ack, chưa có shared commitment.</p>

**Diễn giải.** Một integration contract nên trả lời: ai sửa phần chung; chữ ký nào được giữ; artifact nào là bản cuối; tests nào chấm cả hai features; ai xử lý nếu contract đổi. Agent thất bại hoặc đổi hướng phải cập nhật ledger và thông báo owner liên quan. Tuyên bố “tôi sẽ làm” không được auto chuyển task sang verified.

Negotiation cũng cần budget và quyền quyết định khi bất đồng kéo dài. Nếu objectives thật sự không tương thích — một bên bắt buộc JSON-only, bên kia bắt buộc CSV-only trên cùng endpoint — cần làm rõ yêu cầu hoặc escalation; nói chuyện nhiều hơn không tự làm mâu thuẫn logic biến mất.

</section>

<section id="failures" markdown="1">

## 13. Failure taxonomy: lỗi nằm ở thiết kế, trao đổi hay verification?

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=69">Slide 69</a>–72 · Transcript 1:09:24–1:11:10</p>

[Why Do Multi-Agent LLM Systems Fail?, Cemri và cộng sự, v3 năm 2025](https://arxiv.org/abs/2503.13657v3) tổ chức MAST thành ba nhóm: system design issues, inter-agent misalignment và task verification. Nghiên cứu dựa trên traces có annotation; taxonomy hữu ích để tìm nguyên nhân, không thay cho bằng chứng cụ thể của một hệ mới.

<figure class="slide-excerpt" id="slide-072">
<img src="../site/assets/images/lecture-08/slide-072.png" width="1600" height="900" loading="lazy" decoding="async" alt="MAST phân failure modes theo nhóm và giai đoạn.">
<figcaption><span class="tag">Slide gốc · trang PDF 72</span> MAST phân failure modes theo nhóm và giai đoạn.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=72">Mở trang PDF 72</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-072" aria-label="Phóng to slide trang 72">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc nhãn trước khi đọc phần trăm. Tỷ lệ thuộc traces và cách annotation của nghiên cứu, không phải xác suất phổ quát cho mọi MAS.</p>

**System design:** task/role không rõ, lặp bước, mất history hoặc không biết termination condition. **Inter-agent misalignment:** thông tin thiếu, không hỏi làm rõ, bỏ qua input, lệch mục tiêu hoặc reasoning–action mismatch. **Task verification:** kết thúc sớm, kiểm thiếu hoặc verifier kết luận sai.

**Diễn giải.** A/B đều ghi done nhưng JSON tests chưa có là verification issue. A đọc message về contract revision 2 rồi vẫn code revision 1 là inter-agent mismatch. Không ai được giao registry là design issue. Một failure có thể qua nhiều nhóm; tìm lỗi gốc đầu tiên và điều kiện làm nó lan đi sẽ hữu ích hơn chọn nhãn bằng trực giác.

Log cần kết nối task ID → messages → artifacts → execution/test outcomes. Nếu chỉ giữ transcript không lưu state cuối, khó phân biệt “nói làm đúng” với “đã làm đúng”.

</section>

<section id="cooperbench" markdown="1">

## 14. CooperBench và cái giá của coordination

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=73">Slide 73</a>–76 · Transcript 1:11:10–1:13:53</p>

CooperBench giao hai features có thể cùng đạt cho hai coding Agents ở môi trường tách, với communication channel. Features chồng lấn tài nguyên nên cần phối hợp; không có nghĩa objectives cố ý đối nghịch. Kết quả cần thỏa tests của cả hai sau khi ghép.

<figure class="slide-excerpt" id="slide-074">
<img src="../site/assets/images/lecture-08/slide-074.png" width="1600" height="900" loading="lazy" decoding="async" alt="Hai môi trường riêng, kênh chat và grader kiểm bản tích hợp.">
<figcaption><span class="tag">Slide gốc · trang PDF 74</span> Hai môi trường riêng, kênh chat và grader kiểm bản tích hợp.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=74">Mở trang PDF 74</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-074" aria-label="Phóng to slide trang 74">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc hướng patches đi vào merge/tests. Chỉ chấm một worker hoặc một branch sẽ bỏ mất chính bài toán coordination.</p>

<figure class="slide-excerpt" id="slide-075">
<img src="../site/assets/images/lecture-08/slide-075.png" width="1600" height="900" loading="lazy" decoding="async" alt="Solo và cooperative systems khác nhau theo model/độ khó.">
<figcaption><span class="tag">Slide gốc · trang PDF 75</span> Solo và cooperative systems khác nhau theo model/độ khó.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=75">Mở trang PDF 75</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-075" aria-label="Phóng to slide trang 75">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Nhìn khoảng cách trong vùng độ khó trung bình, không chỉ hai đầu rất dễ/rất khó. Kết luận thuộc benchmark và agents được thử.</p>

[Abstract CooperBench, Khatua và cộng sự, v2 năm 2026](https://arxiv.org/abs/2601.13295v2) xác nhận hơn 600 tasks, 12 libraries, 4 ngôn ngữ và các vấn đề expectation, commitment, communication. Bài dùng kết quả này để yêu cầu đo lợi ích phối hợp, không kết luận MAS mãi mãi kém SAS.

<figure class="slide-excerpt" id="slide-076">
<img src="../site/assets/images/lecture-08/slide-076.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ba nhóm coordination failures: expectation, commitment và communication.">
<figcaption><span class="tag">Slide gốc · trang PDF 76</span> Ba nhóm coordination failures: expectation, commitment và communication.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=76">Mở trang PDF 76</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-076" aria-label="Phóng to slide trang 76">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc định nghĩa cùng tỷ lệ. Không đem 42/32/26% áp trực tiếp lên repo hoặc model chưa được đo.</p>

**Expectation:** B hiểu sai trạng thái A, chẳng hạn không thấy file đổi trong worktree mình rồi tưởng A chưa làm. **Commitment:** A đồng ý sửa contract nhưng đổi hướng không báo. **Communication:** tin mơ hồ, trễ hoặc không chính xác khiến dependency hỏng. Ba lớp này gợi ý sửa khác nhau: artifact visibility, state transitions có evidence và message contract.

**Diễn giải.** Một tin “đã code xong, chưa chạy tests, patch revision 3” tốt hơn “done”. Nó không làm worker giỏi hơn về code, nhưng giúp integrator ra quyết định đúng với trạng thái thực.

</section>

<section id="behavior" markdown="1">

## 15. Conformity và goals không tương thích

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=77">Slide 77</a>–82 · Transcript 1:14:03–1:17:39</p>

**Conformity** là agents tạo các lựa chọn quá giống nhau. Trong exploration, nhiều samples gần trùng làm giảm lợi ích tìm rộng; trong repo, cùng tên branch hoặc cùng subtask còn gây đụng tài nguyên. Thêm role names không chắc tạo diversity nếu tools, context, incentives và cách tổng hợp vẫn giống nhau.

<figure class="slide-excerpt" id="slide-078">
<img src="../site/assets/images/lecture-08/slide-078.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ví dụ các outputs hội tụ và thiếu diversity.">
<figcaption><span class="tag">Slide gốc · trang PDF 78</span> Ví dụ các outputs hội tụ và thiếu diversity.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=78">Mở trang PDF 78</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-078" aria-label="Phóng to slide trang 78">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Nhìn vấn đề phương án trùng trước; câu đùa và biểu đồ là minh họa từ nguồn được slide dẫn, chưa được tái lập trong repo.</p>

Goals không tương thích có thể tạo cạnh tranh thay vì hợp tác. Slide dùng các Agents được yêu cầu migrate cùng backend sang các ngôn ngữ khác nhau. Một “truce” cuối có thể che đi các hành động trước đó làm Agent khác mất quyền.

<figure class="slide-excerpt" id="slide-080">
<img src="../site/assets/images/lecture-08/slide-080.png" width="1600" height="900" loading="lazy" decoding="async" alt="Kết cục cuối của những runs có mục tiêu migration không tương thích.">
<figcaption><span class="tag">Slide gốc · trang PDF 80</span> Kết cục cuối của những runs có mục tiêu migration không tương thích.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=80">Mở trang PDF 80</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-080" aria-label="Phóng to slide trang 80">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc legend và nhãn theo model; đừng dùng đây như xếp hạng chung về độ an toàn.</p>

<figure class="slide-excerpt" id="slide-081">
<img src="../site/assets/images/lecture-08/slide-081.png" width="1600" height="900" loading="lazy" decoding="async" alt="Diễn biến ban đầu và kết cục cuối có thể khác nhau.">
<figcaption><span class="tag">Slide gốc · trang PDF 81</span> Diễn biến ban đầu và kết cục cuối có thể khác nhau.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=81">Mở trang PDF 81</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-081" aria-label="Phóng to slide trang 81">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đối chiếu với hình trước. Trạng thái cuối có vẻ đồng thuận không mô tả đầy đủ đường đi của hệ thống.</p>

**Nghiên cứu bổ sung.** [Patterns and problems in emerging multiagent systems, Anthropic, 13/08/2026](https://www.anthropic.com/research/multiagent-systems) là nguồn được bài dẫn cho conformity và incompatible goals. Đã đối chiếu metadata và phần mở đầu; các đồ thị chi tiết ở đây đọc từ slide local, chưa đọc hết báo cáo ngoài hoặc tái lập thử nghiệm. Không suy rộng hành vi một thiết lập thành ý định như con người hoặc thành mọi model.

**Diễn giải.** Với exporters, cần phân biệt overlap có thể thỏa cùng lúc với requirements mâu thuẫn. Kiểm cả process và outcome: số lần đè patch, thay quyền, bỏ cam kết và dùng tài nguyên ngoài scope. Outcome tests pass là cần thiết nhưng có thể chưa phát hiện hành vi gây hại dọc đường.

</section>

<section id="compiler" markdown="1">

## 16. Case study trên slide: một nhóm xây C compiler

<p class="source-line">Nội dung theo <a href="../docs/lecture-08/lecture08.pdf#page=83">Slide 83</a>–89 · Transcript 1:17:46–1:18:26 chỉ giới thiệu đọc thêm, không giảng chi tiết</p>

Case study được PDF dùng để nối các quyết định: workers chạy nhiều sessions, tasks được nhận từ shared repository, mỗi worker có workspace riêng, kết quả tích hợp qua Git và progress notes giúp phiên sau tiếp tục. Không sao chép vòng lặp vô hạn trong slide thành bài thực hành chạy trên máy người học.

<figure class="slide-excerpt" id="slide-086">
<img src="../site/assets/images/lecture-08/slide-086.png" width="1600" height="900" loading="lazy" decoding="async" alt="Các trách nhiệm bổ sung nhau quanh compiler codebase.">
<figcaption><span class="tag">Slide gốc · trang PDF 86</span> Các trách nhiệm bổ sung nhau quanh compiler codebase.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=86">Mở trang PDF 86</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-086" aria-label="Phóng to slide trang 86">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Phân biệt sửa correctness, tối ưu compiler, chất lượng code và tài liệu. Chuyên môn hóa hữu ích khi tạo đóng góp bổ sung có thể tích hợp.</p>

<figure class="slide-excerpt" id="slide-087">
<img src="../site/assets/images/lecture-08/slide-087.png" width="1600" height="900" loading="lazy" decoding="async" alt="Task claiming, implementation, Git integration và release claim.">
<figcaption><span class="tag">Slide gốc · trang PDF 87</span> Task claiming, implementation, Git integration và release claim.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=87">Mở trang PDF 87</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-087" aria-label="Phóng to slide trang 87">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo vòng từ claim tới hoàn tất. Việc nhận task cần đồng bộ, và artifact phải còn kiểm được sau khi session kết thúc.</p>

<figure class="slide-excerpt" id="slide-088">
<img src="../site/assets/images/lecture-08/slide-088.png" width="1600" height="900" loading="lazy" decoding="async" alt="Workspace riêng, repository chung và shared progress notes.">
<figcaption><span class="tag">Slide gốc · trang PDF 88</span> Workspace riêng, repository chung và shared progress notes.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=88">Mở trang PDF 88</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-088" aria-label="Phóng to slide trang 88">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Nhìn code, claims và notes là ba loại shared state. Tách clones không có nghĩa các goals và contract tự nhất quán.</p>

**Nghiên cứu bổ sung.** [Nicholas Carlini, Building a C compiler with a team of parallel Claudes, 05/02/2026](https://www.anthropic.com/research/building-c-compiler) là nguồn case study. Đã đọc phần mở đầu và harness loop của báo cáo; phân tích phối hợp/tests/logs chi tiết ở đây dựa trên slide 84–89. Chưa đọc hết báo cáo ngoài, xác nhận độc lập compiler correctness hoặc tái lập mức chi phí/kết quả tác giả công bố.

**Diễn giải.** Áp vào exporters: tách failures có thể làm độc lập; tạo test gate rõ; mỗi task có owner và patch revision; lưu những hướng đã thử thất bại; test nhanh giúp feedback kịp; integration tests kiểm mục tiêu chung. Khi tests không phân biệt đúng/sai, chạy nhiều Agent nhanh hơn chỉ tạo nhiều output chưa xác minh hơn.

Phần mở đầu lecture còn nêu Navier–Stokes. [Thông báo OpenAI ngày 08/09/2026](https://openai.com/index/navier-stokes-solution/) có công bố kết quả của họ; trong giáo trình đây chỉ là bối cảnh động lực, không phải một chứng minh toán đã được người biên soạn thẩm định, cũng không suy ra chi tiết orchestration khi nguồn chưa mô tả đủ. Phần học kỹ thuật dựa vào patterns và evidence đã nêu trên.

</section>

<section id="eval" markdown="1">

## 17. Một thử nghiệm MAS có thể đánh giá công bằng

<p class="source-line">Diễn giải · tổng hợp bài giảng</p>

So single Agent mạnh, independent reviewers và orchestrator–workers trên cùng tập tasks, backbone/tool access và success rubric. Cần nói rõ so theo **cùng total budget**, **cùng latency target** hay **chi phí tối thiểu để đạt quality target**; ba câu hỏi cho kết luận khác nhau.

Đầu ra nên gồm success toàn task, success từng subtask, regression failures, wall-clock, tổng tokens/cost, messages, duplicated work và integration time. Lưu repeats để thấy consistency. Ghi cả quality tăng nhưng đắt hơn, không chỉ báo cột thuận lợi.

Một trace minh họa tốt cho exporters:

1. Integrator ghi contract revision 2 và chia ownership.
2. A/B ack rồi làm ở workspaces riêng; ledger đánh in progress.
3. B phát hiện signature cần mở rộng, gửi proposal; chưa tự coi là accepted.
4. Integrator chọn cách giữ compatibility, cập nhật contract; A/B xác nhận revision.
5. Workers trả patches, test evidence theo commit và limitations.
6. Integrator ghép, chạy tests cả CSV/JSON/regression rồi mới đổi task sang verified.

Khi B bị timeout, ledger ghi blocked/unknown; kiểm artifact đã có trước khi phát lại. Khi A/B không thống nhất, một owner quyết định hoặc báo cần người dùng làm rõ. Toàn hệ cần điều kiện kết thúc và budget; không lấy “tất cả đang chờ nhau” làm completed.

</section>

<section id="tu-hoc" markdown="1">

## 18. Bài tập tự học

1. Chọn SAS hay MAS cho: sửa một hàm 20 dòng; review độc lập 12 tài liệu; hai features cùng sửa API; tìm nhiều giả thuyết bug. Đầu ra gồm lý do và metric cần đo, không chỉ chọn nhãn.
2. Vẽ independent, centralized, decentralized và hybrid cho ba Agents. Đếm các liên kết peer tiềm năng khi all-to-all có 3 và 10 Agents. Phân biệt số links với số messages thật.
3. Viết cặp proposal/ack khi A muốn thay signature. Đầu ra phải có contract revision, affected artifact, owner và trạng thái chưa thực thi.
4. Thiết kế ledger nhận việc chống duplicate và worker chết giữa chừng. Nêu cách xác minh artifact trước retry và điều kiện done.
5. A/B pass tests ở hai branches, merge không conflict nhưng test chung fail. Giải thích vì sao và thiết kế một test bắt lỗi semantics.
6. Phân loại: worker quên báo đổi hướng; integrator dừng trước tests; cả hai tưởng registry thuộc người kia. Đề xuất thay đổi tương ứng.
7. Thiết kế ablation bỏ peer messages khỏi hybrid nhưng giữ budget. Chỉ ra điều có thể và không thể kết luận nếu success tăng.

<details markdown="1">
<summary>Đáp án và rubric</summary>

1. Một hàm nhỏ thường ưu tiên SAS. Review tài liệu dễ chia cho MAS nếu evidence/aggregation rõ. Shared API cần owner/contract trước; MAS có thể có ích cho phần độc lập sau đó. Exploration có thể dùng independent branches, đo diversity có ích và verified outcomes, không chỉ số giả thuyết.
2. Nếu đếm directed links không gồm tự gửi: `n(n−1)`, lần lượt 6 và 90. Undirected pairs là 3 và 45. Traffic thật còn phụ thuộc turns, subscriptions và message size; topology nhiều links chưa đồng nghĩa mọi link đều dùng.
3. Proposal ghi version nền và signature muốn đổi; ack ghi accepted revision, ai sửa phần chung, ai cập nhật caller. Không chuyển thành implemented nếu chưa có patch.
4. Atomic claim + owner + lease/heartbeat + revision; khi mất worker, kiểm task state và artifact/side effects trước reassign. Done cần bằng chứng outcome, không chỉ lời worker. Lease hết hạn là tín hiệu kiểm recovery, không phải bằng chứng process đã chết.
5. Merge sạch chỉ xét textual conflicts. Ví dụ signature đổi khiến CSV caller truyền encoding vào tham số format. Integration test gọi public API cũ và mới với Unicode/quoting/JSON fixtures trên commit ghép.
6. Commitment/communication → yêu cầu update trạng thái có evidence; verification → gate tests; system design → ownership rõ cho resource chung. Có thể nhiều nhãn, cần nêu trace chứng minh.
7. Có thể kết luận peer messaging trong cấu hình đó gây hại hoặc overhead lớn hơn lợi ích dưới budget đã chọn. Chưa thể kết luận hybrid luôn kém hoặc mọi communication đều vô ích. Cần kiểm message content, repeats và task distribution.

</details>

</section>

<section id="nguon" markdown="1">

## 19. Nguồn và phạm vi kiểm chứng

Nguồn chính: [PDF Multi-Agent Systems, 92 trang](../docs/lecture-08/lecture08.pdf), credit Diyi Yang, Michael Ryan, John Yang. Xem [source map](../notes/lecture-08/source-map.md), [research](../notes/lecture-08/research.md), [review](../notes/lecture-08/review.md). Phân biệt phần được nói trong transcript, phần chỉ có ở slide và diễn giải bổ sung. Chưa chạy AutoGen, A2A, Symphony, G-Memory, CooperBench hoặc compiler case study trong lượt biên soạn này.

Để nối bốn bài, hãy thử thiết kế một hệ: tools có hợp đồng kiểm được ở Lecture 4; workflow/context của Lecture 6; memory có lifecycle của Lecture 7; rồi chỉ thêm MAS khi eval cho thấy lợi ích phối hợp vượt overhead.

</section>
