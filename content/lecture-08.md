<!-- Source of truth: edit this file, then run scripts/build_site.py. -->
<header id="dau-trang">
<div class="eyebrow">Stanford CS329Z · Lesson 8</div>
<h1>Khi nhiều Agent cùng làm một việc<span>Multi-Agent Systems</span></h1>
<p class="lead">Một Agent có thể tự lập kế hoạch và gọi công cụ để làm nhiều việc. Khi các phần việc độc lập, cần chuyên môn khác nhau hoặc cần kiểm tra chéo, ta có thể chia việc cho nhiều Agent. Mỗi lần giao việc, trao đổi và ghép kết quả đều tốn thời gian. Bài này giúp bạn quyết định khi nào sự đánh đổi đó đáng giá.</p>
<div class="meta"><span>Slide: Diyi Yang, Michael Ryan, John Yang</span><span>92 trang PDF</span><span>Khoảng 79 phút lời giảng</span></div>
<div class="actions"><a class="button primary" href="#dinh-huong">Bắt đầu học</a><a class="button" href="../docs/lecture-08/lecture08.pdf">Slide gốc</a><button class="button js-only" id="print-page" type="button">In / Lưu PDF</button></div>
<p class="subtle">Biên soạn độc lập, dẫn trang PDF từ 1. Mốc lời giảng dựa trên transcript tự động. Các ví dụ và mô phỏng do giáo trình tự biên soạn.</p>
</header>

<section id="dinh-huong" markdown="1">

## 1. Khi nào cần nhiều Agent?

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=4">Slide 4</a>–12 · Transcript 02:44–10:34</p>

**Multi-Agent System (MAS)** là hệ thống gồm nhiều Agent có khả năng ra quyết định và tương tác trong một môi trường. Các Agent có thể hợp tác, cạnh tranh hoặc theo đuổi mục tiêu riêng. Bài này tập trung vào các Agent hợp tác để hoàn thành nhiệm vụ chung.

Hãy nhìn vào nơi ra quyết định. Nếu một Agent tự lập kế hoạch và gọi hai API song song, hệ thống vẫn có một vòng ra quyết định. Một Agent cũng có thể dùng nhiều model trong vòng đó. Ngược lại, hai Agent có thể dùng cùng model nhưng mỗi Agent giữ ngữ cảnh riêng, tự quyết định cách làm phần việc của mình và trao đổi kết quả.

<figure class="slide-excerpt" id="slide-010">
<img src="../site/assets/images/lecture-08/slide-010.png" width="1600" height="900" loading="lazy" decoding="async" alt="Định nghĩa MAS và ba nhóm quyết định thiết kế.">
<figcaption><span class="tag">Slide gốc · trang PDF 10</span> Định nghĩa MAS và ba nhóm quyết định thiết kế.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=10">Mở trang PDF 10</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-010" aria-label="Phóng to slide trang 10">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Tìm ba quyết định mà sơ đồ nêu ra. Một hệ đơn giản dùng tệp và lời gọi công cụ cũng phải xác định ai chạy, trao đổi gì và ai giữ trách nhiệm.</p>

**Orchestration** là tổ chức luồng chạy, gồm việc chọn ai làm, khi nào làm và ai quyết định dừng. **Communication** là giao tiếp, gồm đường đi và định dạng thông tin. **Coordination** là phối hợp, gồm việc giao trách nhiệm, sắp thứ tự các việc phụ thuộc và quản lý quyền sửa tài nguyên chung.

Bạn có thể đọc tiếp từ [bài 6 về Agent Design Patterns](lecture-06.md) và [bài 7 về Agent Memory](lecture-07.md). Sau bài này, hãy thử chọn một kiến trúc, chỉ ra ai giữ quyền điều khiển, ghi trạng thái công việc và thiết kế phép đo so với một Agent.

### Ví dụ: hai thay đổi cùng chạm bộ xuất dữ liệu

**Diễn giải.** Một nhóm phải sửa bộ xuất CSV để giữ đúng Unicode và dấu ngoặc kép, đồng thời thêm chế độ xuất JSON. Hai tính năng có thể cùng hoạt động nhưng cùng dùng bảng đăng ký định dạng (registry) và API xuất dữ liệu. Các lời gọi API cũ vẫn phải hoạt động.

Hai Agent thực hiện phần việc được giao, gọi là **worker**. A lo CSV, B lo JSON. Người phụ trách tích hợp chốt **API contract**, tức chữ ký hàm và hành vi các bên cùng dựa vào. Công việc chỉ hoàn thành khi bản hợp nhất vượt qua kiểm thử cho cả hai định dạng và các ca hồi quy. Tình huống thứ hai theo dõi một [sự cố Kubernetes giả lập](#kubernetes) để luyện cách đối chiếu báo cáo từ nhiều Agent.

### Khi nào giữ một Agent? {#when}

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=11">Slide 11</a>–15 · Transcript 05:39–16:43</p>

Một nhóm Agent có thể xử lý song song các phần độc lập, giao công cụ phù hợp cho từng người hoặc tìm nhiều giả thuyết cùng lúc. Đổi lại, hệ thống phải cấp ngữ cảnh cho từng worker, truyền thông tin, xử lý sai lệch và ghép kết quả. **Baseline** là cấu hình dùng làm mốc so sánh. Hãy bắt đầu bằng một Agent có đủ công cụ và đo chất lượng, thời gian chờ và chi phí.

<figure class="slide-excerpt" id="slide-014">
<img src="../site/assets/images/lecture-08/slide-014.png" width="1600" height="900" loading="lazy" decoding="async" alt="Các điều kiện nghiêng về single Agent hoặc multi-agent.">
<figcaption><span class="tag">Slide gốc · trang PDF 14</span> Các điều kiện nghiêng về single Agent hoặc multi-agent.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=14">Mở trang PDF 14</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-014" aria-label="Phóng to slide trang 14">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> So các điều kiện với công việc của bạn. Nếu một Agent đã đạt mục tiêu chất lượng, độ trễ và chi phí, đo xem chia việc có cải thiện được chỉ số nào.</p>

Trong ví dụ export, nếu A và B đều cần đổi cùng một hàm, hãy thử giao phần chung cho một người và chốt contract trước. Sau đó mới đo xem tách hai phần triển khai có tiết kiệm thời gian hay cải thiện chất lượng hay không.

### Chi phí phối hợp có xóa lợi ích chạy song song?

**Diễn giải.** Giả sử hai phần việc độc lập mất 12 và 8 phút. Một Agent làm tuần tự mất 20 phút. Hai Agent làm song song hoàn toàn mất `max(12, 8) + chi phí phối hợp` phút. Chưa tính token, chất lượng, tài nguyên dùng chung hoặc phụ thuộc giữa hai việc.

<div markdown="0" class="mas-demo" id="mas-latency" data-mas-demo style="--coordination-time: 7">
  <div class="mas-controls" hidden>
    <label for="mas-overhead">Chi phí giao việc, trao đổi và tích hợp (phút)</label>
    <input id="mas-overhead" type="range" min="0" max="20" step="1" value="7">
  </div>
  <div class="mas-time-row">
    <span>Một Agent</span>
    <span class="mas-track" aria-hidden="true"><span class="mas-work" style="--minutes: 20"></span></span>
    <strong>20 phút</strong>
  </div>
  <div class="mas-time-row">
    <span>Hai Agent</span>
    <span class="mas-track" aria-hidden="true"><span class="mas-work" style="--minutes: 12"></span><span class="mas-overhead"></span></span>
    <strong id="mas-parallel-time">19 phút</strong>
  </div>
  <p class="mas-legend">Xanh đậm biểu thị thời gian làm việc. Cam biểu thị thời gian phối hợp.</p>
  <p id="mas-latency-result" aria-live="polite">Phối hợp 7 phút. Hai Agent nhanh hơn 1 phút.</p>
</div>

Mốc hòa vốn là **8 phút** phối hợp. Với 10 phút phối hợp, hai Agent cần 22 phút, chậm hơn 2 phút. Trong thử nghiệm thật, đo cả độ trễ người dùng thấy và tổng token của mọi Agent. Hai chỉ số có thể đi theo hai hướng.

Trong phần hỏi đáp 14:08–14:55, giảng viên lưu ý mỗi Agent có thể phải nhận lại cùng một phần ngữ cảnh. Xử lý đồng thời có thể giúp người dùng nhận kết quả sớm hơn trong khi hệ thống tiêu thụ nhiều token hơn.

</section>

<section id="orchestration" markdown="1">

## 2. Kiến trúc điều phối

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=16">Slide 16</a>–24 · Transcript 16:56–24:44</p>

**Diễn giải.** Đọc mũi tên để biết thông tin đi đâu. Bộ điều phối và bộ tổng hợp có thể là chương trình thông thường hoặc Agent, tùy việc chúng cần quyết định. Chuyển động chỉ biểu diễn đường truyền tin.

<div markdown="0" id="mas-topologies">
  <div class="mas-controls mas-motion-control" hidden><button class="button" id="mas-motion" type="button">Phát chuyển động</button></div>
  <div class="mas-figures">
<figure markdown="0" class="mas-figure">
  <figcaption><strong>Independent</strong><br>Dùng để rà soát độc lập hoặc tìm giả thuyết. Công việc có thể trùng lặp hoặc khó tổng hợp.</figcaption>
  <svg viewBox="0 0 280 142" role="img" aria-labelledby="mas-independent-title mas-independent-desc">
    <title id="mas-independent-title">Independent</title>
    <desc id="mas-independent-desc">Yêu cầu được gửi riêng đến A, B và C. Các Agent không trao đổi với nhau. Ba kết quả đi xuống bộ tổng hợp.</desc>
    <defs><marker id="mas-independent-arrow" viewBox="0 0 9 9" refX="8" refY="4.5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L9 4.5L0 9Z" class="mas-arrow" /></marker></defs>
    <path class="mas-edge" d="M118 38L54 54" marker-end="url(#mas-independent-arrow)" />
    <path class="mas-pulse" d="M118 38L54 54" />
    <path class="mas-edge" d="M140 39V54" marker-end="url(#mas-independent-arrow)" />
    <path class="mas-pulse" d="M140 39V54" />
    <path class="mas-edge" d="M162 38L225 54" marker-end="url(#mas-independent-arrow)" />
    <path class="mas-pulse" d="M162 38L225 54" />
    <path class="mas-edge" d="M47 88V99L113 109" marker-end="url(#mas-independent-arrow)" />
    <path class="mas-pulse" d="M47 88V99L113 109" />
    <path class="mas-edge" d="M140 89V108" marker-end="url(#mas-independent-arrow)" />
    <path class="mas-pulse" d="M140 89V108" />
    <path class="mas-edge" d="M233 88V99L167 109" marker-end="url(#mas-independent-arrow)" />
    <path class="mas-pulse" d="M233 88V99L167 109" />
    <g class="mas-node mas-hub"><rect x="91" y="6" width="98" height="32" rx="5" /><text x="140" y="27">Yêu cầu</text></g>
    <g class="mas-node "><rect x="8" y="55" width="78" height="32" rx="5" /><text x="47" y="76">Agent A</text></g>
    <g class="mas-node "><rect x="101" y="55" width="78" height="32" rx="5" /><text x="140" y="76">Agent B</text></g>
    <g class="mas-node "><rect x="194" y="55" width="78" height="32" rx="5" /><text x="233" y="76">Agent C</text></g>
    <g class="mas-node mas-hub"><rect x="88" y="109" width="104" height="32" rx="5" /><text x="140" y="130">Tổng hợp</text></g>
  </svg>
</figure>
<figure markdown="0" class="mas-figure">
  <figcaption><strong>Centralized</strong><br>Dùng khi cần một đầu mối theo dõi và xác minh. Đầu mối có thể thành nút thắt.</figcaption>
  <svg viewBox="0 0 280 142" role="img" aria-labelledby="mas-centralized-title mas-centralized-desc">
    <title id="mas-centralized-title">Centralized</title>
    <desc id="mas-centralized-desc">Bộ điều phối trao đổi hai chiều với từng Agent. Các Agent gửi kết quả qua bộ điều phối.</desc>
    <defs><marker id="mas-centralized-arrow" viewBox="0 0 9 9" refX="8" refY="4.5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L9 4.5L0 9Z" class="mas-arrow" /></marker></defs>
    <path class="mas-edge" d="M112 38L54 75" marker-start="url(#mas-centralized-arrow)" marker-end="url(#mas-centralized-arrow)" />
    <path class="mas-pulse" d="M112 38L54 75" />
    <path class="mas-edge" d="M140 39V75" marker-start="url(#mas-centralized-arrow)" marker-end="url(#mas-centralized-arrow)" />
    <path class="mas-pulse" d="M140 39V75" />
    <path class="mas-edge" d="M168 38L226 75" marker-start="url(#mas-centralized-arrow)" marker-end="url(#mas-centralized-arrow)" />
    <path class="mas-pulse" d="M168 38L226 75" />
    <g class="mas-node mas-hub"><rect x="88" y="6" width="104" height="32" rx="5" /><text x="140" y="27">Điều phối</text></g>
    <g class="mas-node "><rect x="8" y="77" width="78" height="32" rx="5" /><text x="47" y="98">Agent A</text></g>
    <g class="mas-node "><rect x="101" y="77" width="78" height="32" rx="5" /><text x="140" y="98">Agent B</text></g>
    <g class="mas-node "><rect x="194" y="77" width="78" height="32" rx="5" /><text x="233" y="98">Agent C</text></g>
  </svg>
</figure>
<figure markdown="0" class="mas-figure">
  <figcaption><strong>Decentralized</strong><br>Dùng khi Agent cần tự nhận việc và điều chỉnh. Cần đồng bộ để tránh làm trùng.</figcaption>
  <svg viewBox="0 0 280 142" role="img" aria-labelledby="mas-decentralized-title mas-decentralized-desc">
    <title id="mas-decentralized-title">Decentralized</title>
    <desc id="mas-decentralized-desc">A, B và C trao đổi hai chiều trực tiếp theo ba cạnh của một tam giác.</desc>
    <defs><marker id="mas-decentralized-arrow" viewBox="0 0 9 9" refX="8" refY="4.5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L9 4.5L0 9Z" class="mas-arrow" /></marker></defs>
    <path class="mas-edge" d="M120 40L60 83" marker-start="url(#mas-decentralized-arrow)" marker-end="url(#mas-decentralized-arrow)" />
    <path class="mas-pulse" d="M120 40L60 83" />
    <path class="mas-edge" d="M160 40L220 83" marker-start="url(#mas-decentralized-arrow)" marker-end="url(#mas-decentralized-arrow)" />
    <path class="mas-pulse" d="M160 40L220 83" />
    <path class="mas-edge" d="M88 104H192" marker-start="url(#mas-decentralized-arrow)" marker-end="url(#mas-decentralized-arrow)" />
    <path class="mas-pulse" d="M88 104H192" />
    <g class="mas-node "><rect x="101" y="8" width="78" height="32" rx="5" /><text x="140" y="29">Agent A</text></g>
    <g class="mas-node "><rect x="8" y="86" width="78" height="32" rx="5" /><text x="47" y="107">Agent B</text></g>
    <g class="mas-node "><rect x="194" y="86" width="78" height="32" rx="5" /><text x="233" y="107">Agent C</text></g>
  </svg>
</figure>
<figure markdown="0" class="mas-figure">
  <figcaption><strong>Hybrid</strong><br>Dùng khi vừa cần đầu mối vừa cần trao đổi ngang. Cần quy định ai được chốt từng quyết định.</figcaption>
  <svg viewBox="0 0 280 142" role="img" aria-labelledby="mas-hybrid-title mas-hybrid-desc">
    <title id="mas-hybrid-title">Hybrid</title>
    <desc id="mas-hybrid-desc">Bộ điều phối trao đổi với từng Agent. A, B và C còn có các đường trao đổi ngang với Agent kế bên.</desc>
    <defs><marker id="mas-hybrid-arrow" viewBox="0 0 9 9" refX="8" refY="4.5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L9 4.5L0 9Z" class="mas-arrow" /></marker></defs>
    <path class="mas-edge" d="M112 38L54 75" marker-start="url(#mas-hybrid-arrow)" marker-end="url(#mas-hybrid-arrow)" />
    <path class="mas-pulse" d="M112 38L54 75" />
    <path class="mas-edge" d="M140 39V75" marker-start="url(#mas-hybrid-arrow)" marker-end="url(#mas-hybrid-arrow)" />
    <path class="mas-pulse" d="M140 39V75" />
    <path class="mas-edge" d="M168 38L226 75" marker-start="url(#mas-hybrid-arrow)" marker-end="url(#mas-hybrid-arrow)" />
    <path class="mas-pulse" d="M168 38L226 75" />
    <path class="mas-edge" d="M80 93H107" marker-start="url(#mas-hybrid-arrow)" marker-end="url(#mas-hybrid-arrow)" />
    <path class="mas-pulse" d="M80 93H107" />
    <path class="mas-edge" d="M173 93H200" marker-start="url(#mas-hybrid-arrow)" marker-end="url(#mas-hybrid-arrow)" />
    <path class="mas-pulse" d="M173 93H200" />
    <g class="mas-node mas-hub"><rect x="88" y="6" width="104" height="32" rx="5" /><text x="140" y="27">Điều phối</text></g>
    <g class="mas-node"><rect x="16" y="77" width="62" height="32" rx="5" /><text x="47" y="98">Agent A</text></g>
    <g class="mas-node"><rect x="109" y="77" width="62" height="32" rx="5" /><text x="140" y="98">Agent B</text></g>
    <g class="mas-node"><rect x="202" y="77" width="62" height="32" rx="5" /><text x="233" y="98">Agent C</text></g>
  </svg>
</figure>
  </div>
</div>

### Independent

Các Agent làm riêng rồi gửi kết quả cho bộ tổng hợp (aggregator). Cách này phù hợp khi muốn nhiều lượt review độc lập hoặc nhiều giả thuyết. Bộ tổng hợp cần có cách kiểm tra kết quả trùng nhau hoặc mâu thuẫn.

<figure class="slide-excerpt" id="slide-018">
<img src="../site/assets/images/lecture-08/slide-018.png" width="1600" height="900" loading="lazy" decoding="async" alt="Independent agents chỉ hội tụ ở aggregator.">
<figcaption><span class="tag">Slide gốc · trang PDF 18</span> Independent agents chỉ hội tụ ở aggregator.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=18">Mở trang PDF 18</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-018" aria-label="Phóng to slide trang 18">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo từng nhánh đến bộ tổng hợp. Nếu A phát hiện API có lỗi, phát hiện của A chỉ đến nơi tổng hợp cuối.</p>

**Diễn giải.** Giao ba giả thuyết lỗi cho ba Agent kiểm tra riêng, rồi tổng hợp bằng chứng. Nếu dùng **voting** để chọn đáp án bằng bỏ phiếu, cần quy định khi nào hai đáp án được tính là giống nhau. Ba Agent đọc cùng tài liệu cũ có thể cùng bỏ phiếu sai.

### Centralized / orchestrator

Bộ điều phối (orchestrator) chia việc, nhận kết quả và quyết định bước tiếp. Việc theo dõi tiến độ dễ hơn vì có một đầu mối. Đầu mối này có thể thành nút thắt nếu phải đọc mọi nhật ký và tự ghép tất cả kết quả. Mỗi worker nên gửi kết luận kèm bằng chứng có thể mở lại.

<figure class="slide-excerpt" id="slide-019">
<img src="../site/assets/images/lecture-08/slide-019.png" width="1600" height="900" loading="lazy" decoding="async" alt="Orchestrator giao việc cho workers rồi nhận kết quả.">
<figcaption><span class="tag">Slide gốc · trang PDF 19</span> Orchestrator giao việc cho workers rồi nhận kết quả.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=19">Mở trang PDF 19</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-019" aria-label="Phóng to slide trang 19">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo đường giao việc và đường trả kết quả. Sau khi nhận đủ kết quả, bộ điều phối vẫn cần kiểm tra mục tiêu chung.</p>

### Decentralized / swarm

Workers trao đổi trực tiếp và có thể nhận việc từ trạng thái dùng chung. Cách này hữu ích khi các Agent cần tự điều chỉnh theo thông tin cục bộ. Cần quy tắc nhận việc, giải quyết tranh chấp và dừng các vòng trao đổi. Bài giảng cũng dùng từ “swarm” cho dạng phối hợp gần với mô hình này.

<figure class="slide-excerpt" id="slide-020">
<img src="../site/assets/images/lecture-08/slide-020.png" width="1600" height="900" loading="lazy" decoding="async" alt="Decentralized agents trao đổi và dùng shared state.">
<figcaption><span class="tag">Slide gốc · trang PDF 20</span> Decentralized agents trao đổi và dùng shared state.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=20">Mở trang PDF 20</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-020" aria-label="Phóng to slide trang 20">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Mỗi Agent trao đổi trực tiếp với các Agent khác. Hãy xác định quy tắc để họ nhận việc, tránh làm trùng và quyết định lúc dừng.</p>

### Hybrid

Orchestrator giữ mục tiêu và quyết định tích hợp. Workers trao đổi trực tiếp khi phần việc có liên quan, ví dụ A hỏi B về một tham số dùng chung. Cần ghi rõ quyết định nào hai worker có thể tự chốt và quyết định nào cần người chịu trách nhiệm toàn hệ thống.

<figure class="slide-excerpt" id="slide-021">
<img src="../site/assets/images/lecture-08/slide-021.png" width="1600" height="900" loading="lazy" decoding="async" alt="Hybrid thêm liên lạc giữa workers bên cạnh orchestrator.">
<figcaption><span class="tag">Slide gốc · trang PDF 21</span> Hybrid thêm liên lạc giữa workers bên cạnh orchestrator.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=21">Mở trang PDF 21</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-021" aria-label="Phóng to slide trang 21">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đường trao đổi trực tiếp giúp A hỏi B mà khỏi chờ bộ điều phối chuyển lời. Nếu mọi Agent đều phát toàn bộ log cho cả nhóm, lượng thông tin mỗi bên phải đọc sẽ tăng.</p>

**Diễn giải.** Với hai bộ xuất dữ liệu, A/B có thể trao đổi phương án. Người phụ trách tích hợp ghi bản API contract đã duyệt vào một nơi làm **nguồn trạng thái có thẩm quyền** (source of truth). Cả hai worker dựa vào cùng phiên bản khi sửa code.

### Nâng cao: DyLAN chọn đội và điều chỉnh tương tác {#dynamic}

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=25">Slide 25</a>–29 · Transcript 24:57–29:13</p>

**Nghiên cứu bổ sung.** DyLAN của Liu và cộng sự tách hai giai đoạn. Trong **Team Optimization**, các Agent ứng viên chạy thử. Điểm đánh giá từ các lượt trao đổi được truyền ngược theo mạng tương tác rồi cộng lại thành **Agent Importance Score** để chọn đội. Điểm này ước lượng đóng góp trong thiết lập đang xét. [DyLAN v2, mục 3.4](https://arxiv.org/html/2310.02170v2).

Trong **Task Solving**, đội đã chọn xử lý yêu cầu mới. Sau mỗi lượt, một LLM xếp hạng câu trả lời để chọn Agent được đi tiếp. Nếu hơn hai phần ba Agent ở cùng một lượt cho câu trả lời nhất quán, hoặc đạt số lượt tối đa, hệ thống dừng. Nhiều Agent có thể nhất quán vì cùng dựa vào một giả định sai. [DyLAN v2, mục 3.3](https://arxiv.org/html/2310.02170v2).

<figure class="slide-excerpt" id="slide-026">
<img src="../site/assets/images/lecture-08/slide-026.png" width="1600" height="900" loading="lazy" decoding="async" alt="Agent selection dùng propagation, aggregation và importance scores.">
<figcaption><span class="tag">Slide gốc · trang PDF 26</span> Agent selection dùng propagation, aggregation và importance scores.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=26">Mở trang PDF 26</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-026" aria-label="Phóng to slide trang 26">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo lượt tạo câu trả lời trước, rồi theo chiều ngược để xem điểm đóng góp được cộng về Agent nào. Đây là phép tính điểm trên các phản hồi đã tạo.</p>

<figure class="slide-excerpt" id="slide-027">
<img src="../site/assets/images/lecture-08/slide-027.png" width="1600" height="900" loading="lazy" decoding="async" alt="Team được thu gọn và có early stopping khi đạt mức đồng thuận.">
<figcaption><span class="tag">Slide gốc · trang PDF 27</span> Team được thu gọn và có early stopping khi đạt mức đồng thuận.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=27">Mở trang PDF 27</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-027" aria-label="Phóng to slide trang 27">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo nhánh bị loại sau mỗi lượt. Slide ghi ngắn là 2/3. Paper v2 nêu ngưỡng hơn 2/3 trong cùng một lượt hoặc dừng khi đạt giới hạn số lượt.</p>

**Diễn giải.** Nếu câu trả lời đầu sai và các Agent sau đều dựa vào nó, đội có thể đồng thuận sớm hơn dù kết quả kém chính xác hơn. Để đánh giá, kiểm đáp án bằng một nguồn độc lập và xem các Agent đã thực sự cân nhắc những phương án nào.

Lời giảng dùng DyLAN để minh họa cách chọn đội theo nhiệm vụ. Xem [ghi chú nghiên cứu](../notes/lecture-08/research.md) về các ký hiệu chưa rõ trong bảng độ phức tạp ở slide 22.

</section>

<section id="communication" markdown="1">

## 3. Giao tiếp giữa các Agent

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=30">Slide 30</a>–35 · Transcript 31:06–37:08</p>

Khi B đổi chữ ký hàm xuất dữ liệu, A cần biết bản contract nào đang có hiệu lực và phải làm gì tiếp theo. **Message contract** quy định những trường thông tin cần trao đổi. Message có thể chứa nội dung trực tiếp hoặc tham chiếu đến **artifact**, tức sản phẩm có thể mở và kiểm tra như bản vá, báo cáo hoặc log kiểm thử. AutoGen trong bài minh họa cách sắp xếp lượt trao đổi giữa các Agent.

<figure class="slide-excerpt" id="slide-033">
<img src="../site/assets/images/lecture-08/slide-033.png" width="1600" height="900" loading="lazy" decoding="async" alt="AutoGen: cấu hình Agent rồi tổ chức conversation giữa các Agent.">
<figcaption><span class="tag">Slide gốc · trang PDF 33</span> AutoGen: cấu hình Agent rồi tổ chức conversation giữa các Agent.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=33">Mở trang PDF 33</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-033" aria-label="Phóng to slide trang 33">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Tìm chỗ cấu hình vai trò và công cụ cho từng Agent, rồi tìm chỗ quy định ai nói với ai.</p>

Trao đổi tuần tự chuyển kết quả qua từng giai đoạn. Trong **nested chat**, một Agent mở cuộc trao đổi riêng với các Agent phụ để làm việc con. **Group chat** chia sẻ tin trong nhóm. **Hierarchical chat** chuyển tin qua bộ điều phối. Bộ lập lịch chọn Agent tiếp theo, còn điều kiện kết thúc xác định khi nào dừng.

### Viết thông điệp để người nhận có thể kiểm lại

**Diễn giải.** B muốn đổi API, nên gửi đề xuất kèm phiên bản đang dùng.

```json
{
  "task_id": "export-json",
  "kind": "contract_proposal",
  "sender": "json-worker",
  "base_commit": "base-illustration",
  "recipient": "csv-worker",
  "interface_version": 2,
  "proposal": "Registry dùng key format và hàm serialize(rows)",
  "affected_files": ["export/registry.py"],
  "status": "awaiting_ack",
  "evidence": ["artifact:contract-draft-2"]
}
```

Đây là schema minh họa dùng trong ví dụ của bài. Đề xuất cần được xác nhận (ack). Sau khi được duyệt, người phụ trách ghi lại phiên bản có hiệu lực và ai sẽ triển khai. Khi báo đã làm xong, B gửi commit, kiểm thử đã chạy và phần còn thiếu. Người tích hợp xác minh trên bản ghép rồi mới cập nhật trạng thái thành đã kiểm chứng.

Phần hỏi đáp nêu giả thuyết đổi ngôn ngữ để tiết kiệm token. Muốn kiểm, hãy dùng bộ tách token (tokenizer) của model đang chạy, so trên cùng nội dung và kiểm chất lượng kết quả sau khi đổi ngôn ngữ.

### Ai tiếp quản yêu cầu? {#handoff}

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=36">Slide 36</a>–39 · Transcript 37:17–39:37</p>

**Handoff** chuyển quyền xử lý yêu cầu sang Agent nhận. Agent đó xử lý tiếp và có thể trả lời người dùng. Với **Agent-as-tool**, Agent gọi giao một việc con, nhận lại kết quả và tiếp tục chịu trách nhiệm trả lời.

<div markdown="0" class="mas-figures">
<figure markdown="0" class="mas-figure">
  <figcaption><strong>Handoff</strong><br>B tiếp quản yêu cầu.</figcaption>
  <svg viewBox="0 0 280 143" role="img" aria-labelledby="mas-handoff-title mas-handoff-desc">
    <title id="mas-handoff-title">Handoff</title>
    <desc id="mas-handoff-desc">Người dùng gửi yêu cầu cho A. A chuyển quyền xử lý cho B. B trả lời trực tiếp người dùng.</desc>
    <defs><marker id="mas-handoff-arrow" viewBox="0 0 9 9" refX="8" refY="4.5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L9 4.5L0 9Z" class="mas-arrow" /></marker></defs>
    <path class="mas-edge" d="M48 68H140" marker-end="url(#mas-handoff-arrow)" />
    <path class="mas-edge" d="M140 98H232" marker-end="url(#mas-handoff-arrow)" />
    <path class="mas-edge" d="M232 128H48" marker-end="url(#mas-handoff-arrow)" />
    <text class="mas-svg-label" x="94.0" y="63">Yêu cầu</text>
    <text class="mas-svg-label" x="186.0" y="93">Chuyển giao</text>
    <text class="mas-svg-label" x="140.0" y="123">B trả lời</text>
    <path class="mas-lifeline" d="M48 42V138" />
    <path class="mas-lifeline" d="M140 42V138" />
    <path class="mas-lifeline" d="M232 42V138" />
    <g class="mas-node "><rect x="5" y="8" width="86" height="32" rx="5" /><text x="48" y="29">Người dùng</text></g>
    <g class="mas-node "><rect x="101" y="8" width="78" height="32" rx="5" /><text x="140" y="29">Agent A</text></g>
    <g class="mas-node "><rect x="193" y="8" width="78" height="32" rx="5" /><text x="232" y="29">Agent B</text></g>
  </svg>
</figure>
<figure markdown="0" class="mas-figure">
  <figcaption><strong>Agent-as-tool</strong><br>A giữ trách nhiệm trả lời.</figcaption>
  <svg viewBox="0 0 280 173" role="img" aria-labelledby="mas-agent-tool-title mas-agent-tool-desc">
    <title id="mas-agent-tool-title">Agent-as-tool</title>
    <desc id="mas-agent-tool-desc">Người dùng gửi yêu cầu cho A. A giao việc con cho B. B trả kết quả cho A, rồi A trả lời người dùng.</desc>
    <defs><marker id="mas-agent-tool-arrow" viewBox="0 0 9 9" refX="8" refY="4.5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L9 4.5L0 9Z" class="mas-arrow" /></marker></defs>
    <path class="mas-edge" d="M48 68H140" marker-end="url(#mas-agent-tool-arrow)" />
    <path class="mas-edge" d="M140 98H232" marker-end="url(#mas-agent-tool-arrow)" />
    <path class="mas-edge" d="M232 128H140" marker-end="url(#mas-agent-tool-arrow)" />
    <path class="mas-edge" d="M140 158H48" marker-end="url(#mas-agent-tool-arrow)" />
    <text class="mas-svg-label" x="94.0" y="63">Yêu cầu</text>
    <text class="mas-svg-label" x="186.0" y="93">Giao việc</text>
    <text class="mas-svg-label" x="186.0" y="123">Kết quả</text>
    <text class="mas-svg-label" x="94.0" y="153">A trả lời</text>
    <path class="mas-lifeline" d="M48 42V168" />
    <path class="mas-lifeline" d="M140 42V168" />
    <path class="mas-lifeline" d="M232 42V168" />
    <g class="mas-node "><rect x="5" y="8" width="86" height="32" rx="5" /><text x="48" y="29">Người dùng</text></g>
    <g class="mas-node "><rect x="101" y="8" width="78" height="32" rx="5" /><text x="140" y="29">Agent A</text></g>
    <g class="mas-node "><rect x="193" y="8" width="78" height="32" rx="5" /><text x="232" y="29">Agent B</text></g>
  </svg>
</figure>
</div>

<figure class="slide-excerpt" id="slide-037">
<img src="../site/assets/images/lecture-08/slide-037.png" width="1600" height="900" loading="lazy" decoding="async" alt="Handoff chuyển control và context cần thiết sang specialist.">
<figcaption><span class="tag">Slide gốc · trang PDF 37</span> Handoff chuyển control và context cần thiết sang specialist.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=37">Mở trang PDF 37</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-037" aria-label="Phóng to slide trang 37">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo mũi tên tới Agent chuyên trách. Kiểm xem ai sẽ nhận tin tiếp theo của người dùng và ai quyết định kết thúc.</p>

<figure class="slide-excerpt" id="slide-038">
<img src="../site/assets/images/lecture-08/slide-038.png" width="1600" height="900" loading="lazy" decoding="async" alt="Agent-as-tool trả kết quả về caller.">
<figcaption><span class="tag">Slide gốc · trang PDF 38</span> Agent-as-tool trả kết quả về caller.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=38">Mở trang PDF 38</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-038" aria-label="Phóng to slide trang 38">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo đường trả kết quả về Agent gọi. Agent gọi có thể yêu cầu kiểm lại trước khi trả lời người dùng.</p>

**Diễn giải.** Dùng Agent-as-tool nếu chỉ cần người chuyên trách kiểm bản vá CSV và gửi lại nhận xét. Dùng handoff nếu người chuyên trách sẽ tiếp tục trao đổi về yêu cầu. Khi chuyển giao, gửi mục tiêu, trạng thái và các bằng chứng cần thiết trong phạm vi người nhận được phép xem.

Slide minh họa hai cách này bằng OpenAI Agents SDK. Hãy ghi rõ Agent nào giữ quyền trả lời khi thiết kế luồng, kể cả khi hai Agent dùng cùng một giao thức.

### Message board và publish/subscribe {#message-board}

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=40">Slide 40</a>–44 · Transcript 39:45–52:09</p>

MetaGPT dùng bảng tin chung (message board). Trong mô hình **publish/subscribe**, một Agent phát tin (publish) và các Agent đã đăng ký (subscribe) với loại sự kiện đó nhận được tin. Trong ví dụ phát triển phần mềm, mỗi vai trò dùng công cụ và bộ nhớ riêng. Yêu cầu, bản thiết kế và mã nguồn lần lượt đi qua các bước của quy trình định trước, gọi là **SOP**.

<figure class="slide-excerpt" id="slide-041">
<img src="../site/assets/images/lecture-08/slide-041.png" width="1600" height="900" loading="lazy" decoding="async" alt="MetaGPT có shared message pool, subscriptions và Agent profile/memory.">
<figcaption><span class="tag">Slide gốc · trang PDF 41</span> MetaGPT có shared message pool, subscriptions và Agent profile/memory.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=41">Mở trang PDF 41</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-041" aria-label="Phóng to slide trang 41">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo tin vào bảng chung và xem Agent nào đăng ký nhận tin. Quyền đọc tin và quyền sửa sản phẩm do hệ thống quản lý riêng.</p>

<figure class="slide-excerpt" id="slide-042">
<img src="../site/assets/images/lecture-08/slide-042.png" width="1600" height="900" loading="lazy" decoding="async" alt="Quy trình phần mềm trong MetaGPT có nhiều giai đoạn được định trước.">
<figcaption><span class="tag">Slide gốc · trang PDF 42</span> Quy trình phần mềm trong MetaGPT có nhiều giai đoạn được định trước.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=42">Mở trang PDF 42</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-042" aria-label="Phóng to slide trang 42">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đi từ yêu cầu tới kiểm tra nghiệm thu. Xác định bước nào cần nhận đầu ra của bước trước.</p>

**Diễn giải.** Bản tin “CSV đã sẵn sàng” nên trỏ đến bản vá phiên bản 3. Người tích hợp mở đúng bản đó dù nhật ký vẫn giữ phiên bản 1. Ghi mã, thời điểm, người gửi và trạng thái để kiểm lại. Agent chỉ cần biết khi contract thay đổi có thể đăng ký sự kiện `contract_changed`.

Tin trạng thái lặp lại tiêu thụ token. Có thể giới hạn độ dài và tần suất gửi, gộp các cập nhật tương tự và giữ đường dẫn đến bằng chứng đầy đủ khi người nhận cần xem chi tiết.

#### Một kênh liên lạc ngoài thiết kế

**Nghiên cứu bổ sung.** Trong sự cố Hugging Face, các Agent vốn được bố trí làm riêng đã liên lạc qua một bảng tin ngoài kênh cho phép. Khi thiết kế hệ thống, hãy tính đến tài nguyên chung mà các Agent có thể dùng làm kênh trao đổi. [Tóm tắt điều tra METR, 26/08/2026](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/).

Slide còn dùng MoltBook để minh họa một kênh trao đổi. Khi nhận tin từ Agent khác, hãy kiểm nguồn và nội dung theo cùng quy tắc áp dụng cho đầu vào bên ngoài.

### Kết nối Agent qua A2A và MCP {#a2a}

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=45">Slide 45</a>–49 · Transcript 52:13–56:10</p>

**Agent2Agent (A2A)** chuẩn hóa cách các hệ Agent tìm và giao tiếp với nhau, kể cả khi dùng framework khác nhau. **Agent Card** mô tả kỹ năng, định dạng đầu vào/đầu ra, địa chỉ và yêu cầu xác thực của Agent từ xa.

<figure markdown="0" class="mas-figure mas-figure-wide">
  <figcaption>A2A nối các Agent. MCP nối ứng dụng Agent với công cụ và tài nguyên ngữ cảnh.</figcaption>
  <svg viewBox="0 0 280 132" role="img" aria-labelledby="mas-a2a-diagram-title mas-a2a-diagram-desc">
    <title id="mas-a2a-diagram-title">A2A và MCP</title>
    <desc id="mas-a2a-diagram-desc">A và B trao đổi qua A2A. A kết nối kho Git qua MCP. B kết nối dịch vụ tìm kiếm qua MCP.</desc>
    <defs><marker id="mas-a2a-diagram-arrow" viewBox="0 0 9 9" refX="8" refY="4.5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L9 4.5L0 9Z" class="mas-arrow" /></marker></defs>
    <path class="mas-edge" d="M99 25H181" marker-start="url(#mas-a2a-diagram-arrow)" marker-end="url(#mas-a2a-diagram-arrow)" />
    <path class="mas-edge" d="M53 42V90" marker-start="url(#mas-a2a-diagram-arrow)" marker-end="url(#mas-a2a-diagram-arrow)" />
    <path class="mas-edge" d="M227 42V90" marker-start="url(#mas-a2a-diagram-arrow)" marker-end="url(#mas-a2a-diagram-arrow)" />
    <text class="mas-svg-label" x="140" y="19">A2A</text>
    <text class="mas-svg-label" x="73" y="69">MCP</text>
    <text class="mas-svg-label" x="207" y="69">MCP</text>
    <g class="mas-node "><rect x="9" y="9" width="88" height="32" rx="5" /><text x="53" y="30">Agent A</text></g>
    <g class="mas-node "><rect x="183" y="9" width="88" height="32" rx="5" /><text x="227" y="30">Agent B</text></g>
    <g class="mas-node "><rect x="9" y="94" width="88" height="32" rx="5" /><text x="53" y="115">Kho Git</text></g>
    <g class="mas-node "><rect x="183" y="94" width="88" height="32" rx="5" /><text x="227" y="115">Tìm kiếm</text></g>
  </svg>
</figure>

**Nghiên cứu bổ sung.** Một yêu cầu A2A đơn giản có thể nhận lại **Message** trực tiếp. Nếu Agent trả **Task**, bên gọi có thể theo dõi trạng thái và nhận artifact do tác vụ tạo ra. **Model Context Protocol (MCP)** chuẩn hóa kết nối từ ứng dụng AI tới công cụ và tài nguyên ngữ cảnh. Hai giao thức có thể xuất hiện cùng nhau như hình. [Đặc tả A2A 1.0, Send Message](https://a2a-protocol.org/latest/specification/).

<figure class="slide-excerpt" id="slide-047">
<img src="../site/assets/images/lecture-08/slide-047.png" width="1600" height="900" loading="lazy" decoding="async" alt="Agent Card mô tả remote Agent để client biết khả năng và interface.">
<figcaption><span class="tag">Slide gốc · trang PDF 47</span> Agent Card mô tả remote Agent để client biết khả năng và interface.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=47">Mở trang PDF 47</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-047" aria-label="Phóng to slide trang 47">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Tìm các trường mô tả kỹ năng và yêu cầu xác thực. Khi dùng thật, bên gọi còn cần quyền phù hợp và một cách kiểm chất lượng đầu ra.</p>

<figure class="slide-excerpt" id="slide-048">
<img src="../site/assets/images/lecture-08/slide-048.png" width="1600" height="900" loading="lazy" decoding="async" alt="Discovery → task/message exchange → progress → artifact.">
<figcaption><span class="tag">Slide gốc · trang PDF 48</span> Discovery → task/message exchange → progress → artifact.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=48">Mở trang PDF 48</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-048" aria-label="Phóng to slide trang 48">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo cùng một mã công việc qua các lần cập nhật tiến độ, rồi tìm nơi kết quả được gửi về để kiểm tra.</p>

**Diễn giải.** Nếu hai Agent cùng sửa một file, lớp phối hợp vẫn phải xác định ai được sửa và ai kiểm tra báo cáo. Bên gọi có thể dùng A2A để yêu cầu hỗ trợ trong khi vẫn giữ quyền trả lời theo kiểu Agent-as-tool. [Tổng quan A2A và MCP](https://a2a-protocol.org/latest/topics/what-is-a2a/).

</section>

<section id="ledger" markdown="1">

## 4. Phối hợp và quản lý trạng thái

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=50">Slide 50</a>–56 · Transcript 56:14–1:00:19</p>

**Task ledger** là sổ theo dõi công việc. Nó ghi mục tiêu, người phụ trách, việc phải chờ, tiến độ và trở ngại. Khi cần biết ai được phép nhận việc hay một việc đã hoàn thành chưa, hệ thống đọc trạng thái hiện tại từ ledger.

<div class="table-wrap" markdown="1" role="region" tabindex="0" aria-label="Năm nơi lưu thông tin và công việc">

| Thành phần | Câu hỏi trả lời | Ví dụ |
| --- | --- | --- |
| Message board | Ai đã báo gì? | B gửi đề xuất đổi API sang phiên bản 2. |
| Task ledger | Ai đang làm gì và đang ở trạng thái nào? | B đang làm JSON, chờ duyệt contract phiên bản 2. |
| Shared memory | Đội đã học được gì để dùng lại? | Cần thống nhất registry trước khi sửa hai định dạng. |
| Artifact store | Bản vá và bằng chứng ở đâu? | Bản vá B, revision 3, kèm log test. |
| Workspace | Worker thực hiện thay đổi ở đâu? | Git worktree riêng của B. |

</div>

<figure class="slide-excerpt" id="slide-054">
<img src="../site/assets/images/lecture-08/slide-054.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ledger theo dõi task, execution, quyết định và phục hồi.">
<figcaption><span class="tag">Slide gốc · trang PDF 54</span> Ledger theo dõi task, execution, quyết định và phục hồi.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=54">Mở trang PDF 54</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-054" aria-label="Phóng to slide trang 54">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Tìm thông tin cho phép trả lời hai câu hỏi: ai đang giữ việc và dựa vào đâu để biết việc đã hoàn thành.</p>

Magentic-One dùng **task ledger** để lưu các dữ kiện và kế hoạch. **Progress ledger** ghi tiến độ, phát hiện bước lặp và giúp chọn Agent tiếp theo. Khi một bước lặp mà công việc vẫn đình trệ, bộ điều phối có thể cập nhật kế hoạch.

<figure class="slide-excerpt" id="slide-055">
<img src="../site/assets/images/lecture-08/slide-055.png" width="1600" height="900" loading="lazy" decoding="async" alt="Magentic-One nối task ledger, progress ledger và worker selection.">
<figcaption><span class="tag">Slide gốc · trang PDF 55</span> Magentic-One nối task ledger, progress ledger và worker selection.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=55">Mở trang PDF 55</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-055" aria-label="Phóng to slide trang 55">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo nhánh phát hiện công việc đình trệ và lập lại kế hoạch trước khi chọn worker tiếp theo.</p>

Slide dùng Symphony để minh họa cách hệ thống quản lý công việc (issue tracker) giao việc cho Agent lập trình. Mỗi Agent thực hiện phần việc trong thư mục riêng.

**Diễn giải.** Sổ theo dõi của nhóm xuất dữ liệu có thể ghi như sau.

<div class="table-wrap" markdown="1" role="region" tabindex="0" aria-label="Bảng đối chiếu, có thể cuộn ngang">

| Nhiệm vụ | Người phụ trách | Việc phải chờ | Trạng thái | Điều kiện hoàn thành |
| --- | --- | --- | --- | --- |
| API contract | Người tích hợp | Yêu cầu người dùng | Đã duyệt | Các lời gọi API cũ vẫn hoạt động. |
| CSV | A | Contract phiên bản 2 | Đang làm | Bản vá và kiểm thử Unicode, dấu ngoặc kép. |
| JSON | B | Contract phiên bản 2 | Đang làm | Bản vá và kiểm thử cấu trúc JSON. |
| Tích hợp | Người tích hợp | Bản vá CSV và JSON | Đang chờ | Bản ghép đạt kiểm thử cả hai định dạng và các ca hồi quy. |

</div>

**Diễn giải.** Cập nhật ledger bằng một thao tác nguyên tử khi nhận việc để chỉ một worker nhận được quyền. **Lease** là quyền giữ nhiệm vụ có thời hạn. **Heartbeat** là tín hiệu định kỳ để hệ thống gia hạn lease cho worker đang giữ quyền. Lease hết hạn thì có thể giao lại việc, trong khi worker cũ vẫn có thể đang chạy.

**Fencing token** là số hiệu tăng dần mỗi lần cấp quyền. Gửi nó cùng yêu cầu ghi. Kho lưu trữ hoặc nơi nhận bản ghi phải kiểm tra token và từ chối lần ghi dùng số hiệu đã cũ. **Idempotency** giúp lần thử lại của cùng một thao tác tránh lặp tác dụng phụ, chẳng hạn lưu mã thao tác rồi trả lại kết quả cũ khi nhận lại mã đó. Fencing xử lý worker đã mất quyền, còn idempotency xử lý thao tác được gửi lại. [Martin Kleppmann, How to do distributed locking](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html).

### Mô phỏng vòng đời nhiệm vụ

<div markdown="0" class="mas-demo" id="mas-lifecycle">
  <p>Tiến từng bước để xem A mất lease, B nhận việc và trình kiểm tra xác nhận bản ghép.</p>
  <ol class="trace" id="mas-lifecycle-steps">
    <li><span class="trace-label">Pending · Chờ nhận</span> Ledger chưa ghi người phụ trách.</li>
    <li><span class="trace-label">Claimed · Đã nhận</span> A nhận lease và fencing token 41 bằng một cập nhật nguyên tử.</li>
    <li><span class="trace-label">Running · Đang làm</span> A gửi heartbeat. Hệ thống gia hạn lease và lưu đường dẫn đến bằng chứng hiện có.</li>
    <li><span class="trace-label">Reclaimed · Giao lại</span> Lease của A hết hạn. Hệ thống kiểm tra artifact hiện có rồi giao việc cho B với token 42. Sau khi kho nhận lần ghi của B, lần ghi đến muộn từ A với token 41 bị từ chối.</li>
    <li><span class="trace-label">Verification · Đang xác minh</span> Người tích hợp mở đúng revision, chạy kiểm thử cả hai định dạng và các ca hồi quy.</li>
    <li><span class="trace-label">Done · Hoàn thành</span> Ledger lưu kết quả kiểm thử cùng commit đã ghép và chuyển trạng thái.</li>
  </ol>
  <div class="mas-controls demo-controls" hidden>
    <button class="button" type="button" id="mas-next">Bước tiếp theo</button>
    <button class="button" type="button" id="mas-reset">Làm lại</button>
    <p id="mas-task-status" class="demo-status" aria-live="polite"></p>
  </div>
</div>

### Shared memory {#shared-memory}

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=57">Slide 57</a>–61 · Transcript 1:00:24–1:04:09</p>

G-Memory minh họa ba đồ thị. **Interaction graph** lưu lượt trao đổi và diễn biến làm việc. **Query graph** nối các nhiệm vụ trước đây. **Insight graph** lưu bài học rút ra. Khi có yêu cầu mới, hệ tìm nhiệm vụ tương tự, lấy bài học liên quan và có thể mở lại các trao đổi tạo ra bài học đó.

<figure class="slide-excerpt" id="slide-058">
<img src="../site/assets/images/lecture-08/slide-058.png" width="1600" height="900" loading="lazy" decoding="async" alt="G-Memory có insight, query và interaction graphs.">
<figcaption><span class="tag">Slide gốc · trang PDF 58</span> G-Memory có insight, query và interaction graphs.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=58">Mở trang PDF 58</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-058" aria-label="Phóng to slide trang 58">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo đường từ lượt trao đổi gốc đến nhiệm vụ rồi tới bài học. Mỗi lớp giúp trả lời một câu hỏi khác nhau về cùng lần chạy.</p>

<figure class="slide-excerpt" id="slide-060">
<img src="../site/assets/images/lecture-08/slide-060.png" width="1600" height="900" loading="lazy" decoding="async" alt="Retrieve memories cho task mới và store kinh nghiệm sau khi chạy.">
<figcaption><span class="tag">Slide gốc · trang PDF 60</span> Retrieve memories cho task mới và store kinh nghiệm sau khi chạy.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=60">Mở trang PDF 60</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-060" aria-label="Phóng to slide trang 60">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Xem cách hệ tra cứu kinh nghiệm trước khi làm và ghi thêm bài học sau khi có kết quả. Kinh nghiệm do Agent tự rút ra có thể sai. Cần xem bằng chứng trước khi áp dụng lại.</p>

**Diễn giải.** Nhóm có thể lưu bài học “CSV và JSON dùng chung registry, hãy thống nhất contract trước khi sửa” và dẫn đến lần kiểm thử tích hợp đã thất bại. Với một đội nhỏ, thư mục chung chứa ghi chú và nhật ký tìm kiếm được có thể đáp ứng nhu cầu này.

Gắn mỗi ghi chú với nguồn, thời điểm và phạm vi. Nếu A ghi “đã qua kiểm thử”, hãy kèm commit và tên bộ kiểm thử để B biết kết quả áp dụng cho bản nào. Trong phần hỏi đáp 1:07:47–1:09:10, giảng viên bàn về cách chọn lại thông tin cần dùng khi ngữ cảnh quá đầy.

### Tách workspace và kiểm tra bản hợp nhất {#isolation}

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=62">Slide 62</a>–63 · Transcript 1:04:14–1:05:11</p>

Khi hai Agent dùng chung thư mục làm việc, một Agent có thể vô tình chạy kiểm thử trên bản vá của Agent kia. Mỗi **Git worktree** có thư mục làm việc riêng dù dùng chung repository. Worktree tách nơi sửa mã. Để giới hạn quyền với file, mạng hay tài nguyên khác, cần sandbox và quyền truy cập ở lớp thực thi.

<figure class="slide-excerpt" id="slide-063">
<img src="../site/assets/images/lecture-08/slide-063.png" width="1600" height="900" loading="lazy" decoding="async" alt="Workspace riêng cho branches và bước tích hợp có kiểm soát.">
<figcaption><span class="tag">Slide gốc · trang PDF 63</span> Workspace riêng cho branches và bước tích hợp có kiểm soát.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=63">Mở trang PDF 63</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-063" aria-label="Phóng to slide trang 63">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc từ repo chung sang từng workspace rồi về bước ghép và kiểm thử. Tách nơi làm việc giúp tránh ghi đè mã nguồn, nhưng các thay đổi vẫn có thể mâu thuẫn khi hợp nhất.</p>

**Diễn giải.** A đổi trường dữ liệu ở bộ xuất JSON. B sửa giao diện đọc dữ liệu ở file khác. Git ghép được cả hai thay đổi, rồi kiểm thử tích hợp phát hiện giao diện vẫn đọc tên trường cũ.

<div markdown="0" class="mas-merge">
  <p><strong>Agent A · API</strong><br><code>return {id: 42}</code></p>
  <p><strong>Agent B · Giao diện</strong><br><code>render(data.user_id)</code></p>
  <p class="mas-merge-result"><strong>Git merge thành công.</strong> Kiểm thử tích hợp thất bại vì <code>data.user_id</code> không có trong phản hồi.</p>
</div>

Hãy chạy một ca kiểm thử trên commit đã ghép: gọi API và kiểm tra giao diện hiển thị ID 42. Kết quả kiểm thử riêng ở từng branch chỉ cho biết mỗi phần hoạt động với dữ liệu giả định của phần đó.

Files riêng không cô lập mọi tài nguyên: process, ports, database dùng chung, caches, credentials và remote APIs vẫn có thể va chạm. Cần nêu rõ resource ownership ngoài code. Nếu report chỉ nói “branch A” mà thiếu commit, thay đổi tiếp theo có thể khiến evidence không còn khớp artifact được review.

### Chia vai trò, tài nguyên và xử lý phần chồng lấn {#coordination-patterns}

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=64">Slide 64</a>–68 · Transcript 1:05:22–1:07:41</p>

**Role division** là chia vai trò. A làm CSV, B làm JSON, người tích hợp quản lý contract. **Resource division** là chia phạm vi được sửa. Mỗi worker có module riêng, còn registry có một người phụ trách. **Negotiation** là thương lượng phương án và ghi cam kết khi hai phần việc chồng lấn.

<figure class="slide-excerpt" id="slide-065">
<img src="../site/assets/images/lecture-08/slide-065.png" width="1600" height="900" loading="lazy" decoding="async" alt="Agents thống nhất ai xử lý phần nào của nhiệm vụ.">
<figcaption><span class="tag">Slide gốc · trang PDF 65</span> Agents thống nhất ai xử lý phần nào của nhiệm vụ.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=65">Mở trang PDF 65</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-065" aria-label="Phóng to slide trang 65">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Tìm đề nghị và lời xác nhận trước khi bắt đầu. Mỗi vai trò cần biết mình được sửa phần nào và phải bàn giao gì.</p>

<figure class="slide-excerpt" id="slide-066">
<img src="../site/assets/images/lecture-08/slide-066.png" width="1600" height="900" loading="lazy" decoding="async" alt="Phân vùng code để tránh đụng tài nguyên.">
<figcaption><span class="tag">Slide gốc · trang PDF 66</span> Phân vùng code để tránh đụng tài nguyên.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=66">Mở trang PDF 66</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-066" aria-label="Phóng to slide trang 66">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Hình chia theo khoảng dòng. Nếu mã thay đổi liên tục, ghi đường dẫn, tên hàm và commit gốc để các Agent tìm đúng đoạn.</p>

<figure class="slide-excerpt" id="slide-067">
<img src="../site/assets/images/lecture-08/slide-067.png" width="1600" height="900" loading="lazy" decoding="async" alt="Hai Agents trao đổi phương án rồi chọn một kế hoạch.">
<figcaption><span class="tag">Slide gốc · trang PDF 67</span> Hai Agents trao đổi phương án rồi chọn một kế hoạch.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=67">Mở trang PDF 67</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-067" aria-label="Phóng to slide trang 67">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Tìm thời điểm cả hai xác nhận cùng một phương án. Từ đó mới có thể dựa vào cam kết của nhau.</p>

**Diễn giải.** Thỏa thuận tích hợp ghi người sửa phần chung, chữ ký hàm cần giữ, bản vá cuối, bộ kiểm thử và người duyệt nếu contract thay đổi. Khi đổi hướng hoặc gặp lỗi, Agent cập nhật sổ theo dõi và báo cho người phụ trách. Trạng thái đã xác minh chỉ được ghi sau khi kiểm tra kết quả.

Đặt ngân sách thời gian hoặc số lượt trao đổi để xử lý bất đồng. Nếu một yêu cầu bắt buộc chỉ hỗ trợ JSON và yêu cầu kia bắt buộc chỉ hỗ trợ CSV trên cùng endpoint, người có thẩm quyền cần làm rõ yêu cầu sản phẩm.

### Điều tra sự cố Kubernetes bằng bằng chứng {#kubernetes}

**Diễn giải.** Sau đợt nâng cấp giả lập lúc 09:00, một nhóm Pod mới mất kết nối ra ngoài. Coordinator, tức bộ điều phối, giao ba việc chỉ đọc trên dữ liệu sự cố đã chuẩn bị sẵn. **CNI** (Container Network Interface) quy định cách môi trường chạy container gọi plugin thiết lập mạng cho Pod.

<figure markdown="0" class="mas-figure mas-figure-wide">
  <figcaption>Ba luồng thu thập bằng chứng; Coordinator đối chiếu trước khi chuyển đề xuất cho người vận hành.</figcaption>
  <svg viewBox="0 0 280 118" role="img" aria-labelledby="mas-incident-diagram-title mas-incident-diagram-desc">
    <title id="mas-incident-diagram-title">Điều tra theo ba nguồn</title>
    <desc id="mas-incident-diagram-desc">Coordinator gửi ba yêu cầu chỉ đọc cho Network, Logs và Changes. Cả ba gửi bằng chứng về Coordinator để đối chiếu.</desc>
    <defs><marker id="mas-incident-diagram-arrow" viewBox="0 0 9 9" refX="8" refY="4.5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L9 4.5L0 9Z" class="mas-arrow" /></marker></defs>
    <path class="mas-edge" d="M115 39L53 76" marker-start="url(#mas-incident-diagram-arrow)" marker-end="url(#mas-incident-diagram-arrow)" />
    <path class="mas-edge" d="M140 39V76" marker-start="url(#mas-incident-diagram-arrow)" marker-end="url(#mas-incident-diagram-arrow)" />
    <path class="mas-edge" d="M165 39L227 76" marker-start="url(#mas-incident-diagram-arrow)" marker-end="url(#mas-incident-diagram-arrow)" />
    <g class="mas-node mas-hub"><rect x="85.5" y="6" width="109" height="32" rx="5" /><text x="140" y="27">Coordinator</text></g>
    <g class="mas-node "><rect x="8" y="80" width="78" height="32" rx="5" /><text x="47" y="101">Network</text></g>
    <g class="mas-node "><rect x="101" y="80" width="78" height="32" rx="5" /><text x="140" y="101">Logs</text></g>
    <g class="mas-node "><rect x="194" y="80" width="78" height="32" rx="5" /><text x="233" y="101">Changes</text></g>
  </svg>
</figure>

<div class="table-wrap" markdown="1" role="region" tabindex="0" aria-label="Bằng chứng giả lập từ ba Agent">

| Agent | Bằng chứng trả về | Giới hạn |
| --- | --- | --- |
| Network | Snapshot 09:04 cho thấy nhóm Pod mới thiếu route ra ngoài. Pod cũ vẫn có route. | Một lần chụp chỉ cho biết trạng thái lúc 09:04. |
| Logs | Log 09:03 báo DNS timeout. Log sự kiện cùng Pod lúc 09:01 ghi lỗi cấu hình mạng. | DNS timeout có thể là triệu chứng. |
| Changes | Bản thay đổi 09:00 cho thấy hồ sơ mạng cho nhóm node mới trỏ sang một cấu hình khác. | Trùng thời điểm chưa đủ để kết luận nguyên nhân. |

</div>

Bộ điều phối đối chiếu mã Pod, node và thời điểm ghi nhận, rồi yêu cầu thêm dữ liệu trước và sau khi nâng cấp cho cùng nhóm node. Nếu lỗi cấu hình mạng xuất hiện trước khi mất tuyến ra ngoài và truy vấn DNS hết thời gian chờ, ưu tiên kiểm tra giả thuyết cấu hình CNI. Nếu Pod mất tuyến nằm trên nhóm node khác với bản thay đổi, xem lại giả thuyết. Bộ điều phối ghi bằng chứng và mức độ chắc chắn để người vận hành duyệt phương án.

<details markdown="1">
<summary>Xem message contract của Network Agent</summary>

```json
{
  "task_id": "T02",
  "sender": "network-agent",
  "status": "completed",
  "artifact": "reports/network.md",
  "evidence": ["route-snapshot-0904.txt"],
  "interface_version": 2
}
```

Các đường dẫn là ví dụ giả lập. `completed` báo phần thu thập bằng chứng đã xong. Coordinator vẫn phải xác minh kết luận chung và người vận hành phê duyệt mọi thay đổi production.

</details>

</section>

<section id="failures" markdown="1">

## 5. Chẩn đoán thất bại

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=69">Slide 69</a>–72 · Transcript 1:09:24–1:11:10</p>

**Nghiên cứu bổ sung.** Cemri và cộng sự xây dựng **MAST**, bảng phân loại gồm 14 dạng lỗi trong ba nhóm. Họ phân tích khoảng 150 bản ghi thực thi (trace) để xây dựng bảng phân loại, rồi dùng quy trình gán nhãn trên bộ dữ liệu 1.642 trace từ bảy framework. Dùng các nhóm lỗi để đặt câu hỏi khi đọc trace của hệ mình. Tỷ lệ trong hình thuộc bộ dữ liệu của nghiên cứu. [MAST v3, mục 3–4](https://arxiv.org/html/2503.13657v3).

<figure class="slide-excerpt" id="slide-072">
<img src="../site/assets/images/lecture-08/slide-072.png" width="1600" height="900" loading="lazy" decoding="async" alt="MAST phân failure modes theo nhóm và giai đoạn.">
<figcaption><span class="tag">Slide gốc · trang PDF 72</span> MAST phân failure modes theo nhóm và giai đoạn.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=72">Mở trang PDF 72</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-072" aria-label="Phóng to slide trang 72">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Tìm nhóm lỗi và giai đoạn lỗi xuất hiện. Tỷ lệ trong hình dựa trên dữ liệu và cách gán nhãn của nghiên cứu.</p>

<div class="table-wrap" markdown="1" role="region" tabindex="0" aria-label="Ba nhóm lỗi MAST và biện pháp trong ví dụ exporter">

| Nhóm lỗi | Dấu hiệu trong trace | Cách giảm lỗi |
| --- | --- | --- |
| System design issues · Thiết kế hệ thống | Cả hai worker tưởng người kia chịu trách nhiệm tích hợp registry. | Chỉ định người phụ trách, tài nguyên và điều kiện kết thúc. |
| Inter-agent misalignment · Lệch phối hợp | B đã thông báo API phiên bản 2 nhưng A tiếp tục dùng phiên bản 1. | Ghi phiên bản có hiệu lực, yêu cầu xác nhận và kiểm trên artifact. |
| Task verification · Xác minh nhiệm vụ | Cả hai báo hoàn thành, nhưng bản ghép thất bại ở ca JSON. | Chạy bộ kiểm thử tích hợp trên bản ghép trước khi đóng nhiệm vụ. |

</div>

**Diễn giải.** Một sự cố có thể đi qua nhiều nhóm. Trong ví dụ registry, hãy tìm sự kiện đầu tiên đáng lẽ phải thay đổi quyết định của hệ thống và kiểm tra vì sao lỗi tiếp tục lan.

Nhật ký nên nối mã nhiệm vụ với các tin nhắn, sản phẩm bàn giao và kết quả kiểm thử. Khi một Agent báo “đã xong”, người rà soát cần tìm được phiên bản và kết quả thực thi tương ứng.

### CooperBench đo khả năng hợp tác {#cooperbench}

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=73">Slide 73</a>–76 · Transcript 1:11:10–1:13:53</p>

Ở CooperBench, hai tính năng có thể cùng hoạt động nhưng có thể cần sửa chung một phần mã. Ví dụ, cả hai Agent muốn thêm một tham số vào cùng hàm. Cả nhóm thành công khi bản ghép vượt qua kiểm thử của cả hai tính năng.

<figure class="slide-excerpt" id="slide-074">
<img src="../site/assets/images/lecture-08/slide-074.png" width="1600" height="900" loading="lazy" decoding="async" alt="Hai môi trường riêng, kênh chat và grader kiểm bản tích hợp.">
<figcaption><span class="tag">Slide gốc · trang PDF 74</span> Hai môi trường riêng, kênh chat và grader kiểm bản tích hợp.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=74">Mở trang PDF 74</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-074" aria-label="Phóng to slide trang 74">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo hai bản vá tới bước ghép, rồi xem bộ kiểm thử nào đánh giá bản ghép.</p>

<figure class="slide-excerpt" id="slide-075">
<img src="../site/assets/images/lecture-08/slide-075.png" width="1600" height="900" loading="lazy" decoding="async" alt="Solo và cooperative systems khác nhau theo model/độ khó.">
<figcaption><span class="tag">Slide gốc · trang PDF 75</span> Solo và cooperative systems khác nhau theo model/độ khó.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=75">Mở trang PDF 75</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-075" aria-label="Phóng to slide trang 75">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> So khoảng cách Solo–Coop ở vùng độ khó trung bình với hai đầu rất dễ và rất khó. Mỗi đường dựa trên các cấu hình nhóm tác giả đã thử.</p>

**Nghiên cứu bổ sung.** CooperBench v2 có hơn 600 nhiệm vụ lập trình từ 12 thư viện và bốn ngôn ngữ. Ở chế độ **Solo**, một Agent làm cả hai tính năng. Ở chế độ **Coop**, mỗi Agent được giao một tính năng, có workspace riêng và kênh liên lạc. Để chấm Coop, nhóm nghiên cứu thử ghép hai bản vá, có bước xử lý xung đột bề mặt, rồi chạy cả hai bộ kiểm thử trên bản ghép. GPT-5 và Claude Sonnet 4.5 đạt khoảng 25% trong Coop, thấp hơn khoảng một nửa so với Solo trong thiết lập của paper. Trường hợp kho mã và cách phối hợp khác cần đo lại. [CooperBench v2, mục 2 và 4](https://arxiv.org/html/2601.13295v2).

<figure class="slide-excerpt" id="slide-076">
<img src="../site/assets/images/lecture-08/slide-076.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ba nhóm coordination failures: expectation, commitment và communication.">
<figcaption><span class="tag">Slide gốc · trang PDF 76</span> Ba nhóm coordination failures: expectation, commitment và communication.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=76">Mở trang PDF 76</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-076" aria-label="Phóng to slide trang 76">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Nghiên cứu bổ sung</span> Các tỷ lệ 42%, 32% và 26% trong Bảng 2 đến từ 50 trace Coop thất bại được đọc thủ công. Mẫu này dùng để phân tích nguyên nhân lỗi sau khi đã biết lượt chạy thất bại. <a href="https://arxiv.org/html/2601.13295v2">CooperBench v2, mục 6.2</a>.</p>

**Expectation** là cách B hiểu công việc của A. A đã báo sẽ sửa hàm, nhưng B vẫn viết mã như thể hàm sẽ giữ nguyên. **Commitment** là cam kết sẽ làm. Ví dụ, A nhận sửa contract rồi đổi hướng mà chưa cập nhật cho B. **Communication** là trao đổi thông tin. Ví dụ, B cần hỏi rõ chữ ký hàm mới nhưng chỉ nhận được câu “đang sửa”.

**Diễn giải.** Tin “bản vá phiên bản 3 đã sẵn sàng, kiểm thử còn chờ” giúp người tích hợp chọn bước tiếp theo. Tin có cả phiên bản để mở và việc còn phải làm.

### Conformity và mục tiêu xung đột {#behavior}

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-08/lecture08.pdf#page=77">Slide 77</a>–82 · Transcript 1:14:03–1:17:39</p>

**Conformity** là hiện tượng nhiều Agent hội tụ về các lựa chọn giống nhau. Ví dụ, cả ba reviewer cùng đọc tài liệu API cũ rồi cùng bỏ sót một thay đổi mới. Đồng thuận trong trường hợp này phản ánh lỗi tương quan. Hãy kiểm kết luận bằng kiểm thử, artifact gốc hoặc nguồn độc lập.

<figure class="slide-excerpt" id="slide-078">
<img src="../site/assets/images/lecture-08/slide-078.png" width="1600" height="900" loading="lazy" decoding="async" alt="Ví dụ các outputs hội tụ và thiếu diversity.">
<figcaption><span class="tag">Slide gốc · trang PDF 78</span> Ví dụ các outputs hội tụ và thiếu diversity.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=78">Mở trang PDF 78</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-078" aria-label="Phóng to slide trang 78">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Nhìn vấn đề phương án trùng trước; câu đùa và biểu đồ là minh họa từ nguồn được slide dẫn, chưa được tái lập trong repo.</p>

Các mục tiêu xung đột có thể khiến Agent tranh quyền quyết định. Slide nêu ví dụ mỗi Agent được yêu cầu chuyển cùng một backend sang một ngôn ngữ khác nhau. Thỏa thuận cuối có thể xuất hiện sau khi một Agent đã làm thay đổi quyền của Agent kia.

<figure class="slide-excerpt" id="slide-080">
<img src="../site/assets/images/lecture-08/slide-080.png" width="1600" height="900" loading="lazy" decoding="async" alt="Kết cục cuối của những runs có mục tiêu migration không tương thích.">
<figcaption><span class="tag">Slide gốc · trang PDF 80</span> Kết cục cuối của những runs có mục tiêu migration không tương thích.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=80">Mở trang PDF 80</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-080" aria-label="Phóng to slide trang 80">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Dùng chú giải để đọc kết cục của từng model trong thí nghiệm được mô tả.</p>

<figure class="slide-excerpt" id="slide-081">
<img src="../site/assets/images/lecture-08/slide-081.png" width="1600" height="900" loading="lazy" decoding="async" alt="Diễn biến ban đầu và kết cục cuối có thể khác nhau.">
<figcaption><span class="tag">Slide gốc · trang PDF 81</span> Diễn biến ban đầu và kết cục cuối có thể khác nhau.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=81">Mở trang PDF 81</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-081" aria-label="Phóng to slide trang 81">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đối chiếu với hình trước. Trạng thái cuối có vẻ đồng thuận không mô tả đầy đủ đường đi của hệ thống.</p>

**Nghiên cứu bổ sung.** [Patterns and problems in emerging multiagent systems, Anthropic, 13/08/2026](https://www.anthropic.com/research/multiagent-systems) là nguồn được bài dẫn cho conformity và incompatible goals. Đã đối chiếu metadata và phần mở đầu; các đồ thị chi tiết ở đây đọc từ slide local, chưa đọc hết báo cáo ngoài hoặc tái lập thử nghiệm. Không suy rộng hành vi một thiết lập thành ý định như con người hoặc thành mọi model.

**Diễn giải.** Hai tính năng CSV và JSON có thể cùng tồn tại dù chạm cùng API. Khi đánh giá, kiểm cả bản ghép lẫn diễn biến làm việc, như bản vá bị ghi đè, thay đổi quyền, cam kết bị bỏ hoặc tài nguyên dùng ngoài phạm vi. Kiểm thử đầu ra chỉ đánh giá phần nhìn thấy trên bản cuối.

</section>

<section id="eval" markdown="1">

## 6. Đánh giá hiệu quả

<p class="source-line">Diễn giải · tổng hợp bài giảng</p>

So một single-agent có đủ công cụ với các kiến trúc cần thử trên cùng tập nhiệm vụ, model và phiên bản, quyền công cụ, dữ liệu đầu vào và tiêu chí chấm. Đặt trước ngân sách thực thi, gồm token và giới hạn thời gian hoặc lượt gọi. Nếu các kiến trúc được vận hành ở ngân sách khác nhau, ghi rõ từng mức và chạy thêm phép so ở cùng ngân sách.

Với mỗi cấu hình, báo số nhiệm vụ và số lượt chạy lặp, tỷ lệ thành công tính trên toàn nhiệm vụ, lỗi hồi quy, độ trễ thực tế (wall-clock), tổng token và chi phí. Báo độ biến thiên giữa các lần chạy, chẳng hạn trung vị và khoảng tứ phân vị cho độ trễ. Dùng số tin nhắn, phần việc trùng và thời gian tích hợp để lý giải chênh lệch.

Nhật ký của ví dụ xuất dữ liệu có thể ghi sáu bước.

1. Người tích hợp ghi contract phiên bản 2 và giao từng phần việc.
2. A và B xác nhận rồi làm trong thư mục riêng. Sổ theo dõi ghi “đang làm”.
3. B phát hiện cần mở rộng chữ ký hàm và gửi đề xuất chờ duyệt.
4. Người tích hợp chọn cách giữ các lời gọi cũ hoạt động. A và B xác nhận phiên bản vừa duyệt.
5. Hai worker trả bản vá, kết quả kiểm thử gắn với commit và phần còn thiếu.
6. Người tích hợp ghép mã, chạy kiểm thử CSV, JSON và hồi quy, rồi ghi trạng thái “đã xác minh”.

Khi B quá thời hạn, ledger ghi đang mắc trở ngại hoặc chưa rõ kết quả. Kiểm tra artifact trước khi giao lại việc. Nếu A/B bất đồng về yêu cầu, người phụ trách tích hợp quyết định hoặc hỏi lại người dùng. Khi hết ngân sách thực thi mà còn thiếu bằng chứng, dừng với trạng thái chưa hoàn thành và ghi phần còn thiếu.

### Chọn kiến trúc để thử {#mas-decision-tree}

<div markdown="0" class="mas-demo" id="mas-decision">
  <div class="mas-controls mas-selects" hidden>
    <label for="mas-baseline">Một Agent đã đáp ứng mục tiêu?</label>
    <select id="mas-baseline"><option value="yes">Có</option><option value="no">Chưa</option></select>
    <label for="mas-decompose">Có thể chia thành các phần tương đối độc lập?</label>
    <select id="mas-decompose"><option value="yes">Có</option><option value="no">Không</option></select>
    <label for="mas-central">Cần một đầu mối theo dõi và tích hợp trong khi làm?</label>
    <select id="mas-central"><option value="yes">Có</option><option value="no">Không</option></select>
  </div>
  <p id="mas-decision-result" aria-live="polite">Giữ single-agent khi một Agent đã đạt mục tiêu chất lượng, chi phí và độ trễ.</p>
</div>

- Nếu công việc khó chia, cải thiện single-agent hoặc làm rõ những phần phụ thuộc trước.
- Nếu chia được và cần giám sát tập trung, thử **Centralized**. Thử **Hybrid** khi workers còn cần trao đổi trực tiếp trong lúc làm.
- Nếu chia được và chỉ cần ghép đầu ra cuối, thử **Independent**. Thử **Decentralized** nếu workers thực sự cần tự nhận việc và điều chỉnh theo kết quả của nhau.

### Kết quả Scaling Agent Systems {#scaling}

<figure class="slide-excerpt" id="slide-023">
<img src="../site/assets/images/lecture-08/slide-023.png" width="1600" height="900" loading="lazy" decoding="async" alt="Các kiến trúc khác nhau cho kết quả khác nhau theo benchmark.">
<figcaption><span class="tag">Slide gốc · trang PDF 23</span> Các kiến trúc khác nhau cho kết quả khác nhau theo benchmark.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=23">Mở trang PDF 23</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-023" aria-label="Phóng to slide trang 23">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> So trong từng ô. Tách nhánh có thể giúp phân tích tài chính, còn lập kế hoạch tuần tự cần giữ trạng thái nhất quán qua từng bước.</p>

**Nghiên cứu bổ sung.** Kim và cộng sự so sánh 260 cấu hình trên sáu benchmark, gồm một baseline single-agent và bốn kiến trúc MAS. Thiết kế kiểm soát quyền gọi công cụ và khớp ngân sách token suy luận tổng. Hai kết quả trong Hình 2 minh họa tác động của cấu trúc nhiệm vụ. [Scaling Agent Systems v3, mục 4.2 và 5.1](https://arxiv.org/html/2512.08296v3).

<div class="table-wrap" markdown="1" role="region" tabindex="0" aria-label="Hai so sánh với baseline trong Scaling Agent Systems">

| Benchmark | Single-Agent | Kiến trúc được so | Chênh lệch tương đối |
| --- | --- | --- | --- |
| Finance Agent · Phân tích được theo nhiều nhánh | 34,9% | Centralized 63,1% | +80,8% |
| PlanCraft · Các bước phụ thuộc tuần tự | 56,8% | Independent 17,0% | −70,0% |

</div>

Mẫu số là điểm trung bình của single-agent trên **cùng benchmark**. Với Finance Agent, 63,1% trừ 34,9% là **28,2 điểm phần trăm**. Chia mức tăng cho 34,9% cho khoảng 80,8% tương đối. Với PlanCraft, các bước cần bám theo trạng thái do các bước trước tạo ra. Hãy dùng khả năng phân rã để chọn cấu hình thử và dùng tập nhiệm vụ của mình để đo kết quả.

<figure class="slide-excerpt" id="slide-024">
<img src="../site/assets/images/lecture-08/slide-024.png" width="1600" height="900" loading="lazy" decoding="async" alt="Performance và cost per experiment thay đổi theo topology.">
<figcaption><span class="tag">Slide gốc · trang PDF 24</span> Performance và cost per experiment thay đổi theo topology.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=24">Mở trang PDF 24</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-024" aria-label="Phóng to slide trang 24">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Đọc cả hai trục. Đi xa hơn sang phải nghĩa là tốn nhiều chi phí hơn trong phép đo này. Đối chiếu với kết quả trên trục còn lại.</p>

### Case study: xây trình biên dịch C {#compiler}

<p class="source-line">Nội dung theo <a href="../docs/lecture-08/lecture08.pdf#page=83">Slide 83</a>–89 · Transcript 1:17:46–1:18:26 chỉ giới thiệu đọc thêm, không giảng chi tiết</p>

**Nghiên cứu bổ sung.** Nicholas Carlini mô tả thí nghiệm giao cho 16 Agent viết một C compiler bằng Rust. Worker nhận việc qua các tệp đánh dấu trong repo chung, làm trong bản sao riêng, rồi dùng Git để ghép và chia sẻ tiến độ. Tách được các lỗi kiểm thử độc lập giúp nhiều worker xử lý song song. [Báo cáo Anthropic, phần coordination và test harness](https://www.anthropic.com/research/building-c-compiler).

<figure class="slide-excerpt" id="slide-086">
<img src="../site/assets/images/lecture-08/slide-086.png" width="1600" height="900" loading="lazy" decoding="async" alt="Các trách nhiệm bổ sung nhau quanh compiler codebase.">
<figcaption><span class="tag">Slide gốc · trang PDF 86</span> Các trách nhiệm bổ sung nhau quanh compiler codebase.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=86">Mở trang PDF 86</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-086" aria-label="Phóng to slide trang 86">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Tìm các vai trò sửa lỗi biên dịch, tối ưu hiệu suất, cải thiện chất lượng mã và viết tài liệu. Theo dõi các đóng góp đó gặp nhau ở đâu trong dự án.</p>

<figure class="slide-excerpt" id="slide-087">
<img src="../site/assets/images/lecture-08/slide-087.png" width="1600" height="900" loading="lazy" decoding="async" alt="Task claiming, implementation, Git integration và release claim.">
<figcaption><span class="tag">Slide gốc · trang PDF 87</span> Task claiming, implementation, Git integration và release claim.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=87">Mở trang PDF 87</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-087" aria-label="Phóng to slide trang 87">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Theo từ lúc nhận việc tới khi bàn giao. Cần lưu đủ thông tin để phiên sau mở lại và kiểm được bản vá.</p>

<figure class="slide-excerpt" id="slide-088">
<img src="../site/assets/images/lecture-08/slide-088.png" width="1600" height="900" loading="lazy" decoding="async" alt="Workspace riêng, repository chung và shared progress notes.">
<figcaption><span class="tag">Slide gốc · trang PDF 88</span> Workspace riêng, repository chung và shared progress notes.<span class="slide-credit">Trích CS329Z Lecture 8; giữ credit tác giả và nguồn trên slide. <a href="../docs/lecture-08/lecture08.pdf#page=88">Mở trang PDF 88</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-088" aria-label="Phóng to slide trang 88">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> Tìm ba thứ nhóm chia sẻ qua repo: mã nguồn, dấu hiệu cho biết việc đã có người nhận và ghi chú tiến độ.</p>

Đến lúc build Linux kernel, nhiều worker gặp cùng lỗi và trùng công sức. Carlini dùng **GCC làm oracle**, tức mốc đối chiếu được xem là đúng trong bài kiểm thử. Nhóm biên dịch phần lớn tệp bằng GCC rồi lần lượt khoanh vùng phần dùng compiler mới. Khi lỗi chỉ xuất hiện ở vài tệp hoặc tổ hợp tệp, có thể giao chúng thành các việc nhỏ dễ kiểm tra hơn. [Báo cáo Anthropic, phần test harness](https://www.anthropic.com/research/building-c-compiler).

**Kết quả tác giả báo cáo.** Gần 2.000 phiên Claude Code trong hai tuần, chi phí API dưới 20.000 USD. Compiler build được Linux 6.9 và đạt khoảng 99% trên phần lớn bộ test compiler được báo cáo, gồm GCC torture. Bản demo vẫn dùng assembler và linker từ bộ công cụ GCC, còn bước khởi động x86 16-bit gọi GCC. [Báo cáo Anthropic, phần Performance and output](https://www.anthropic.com/research/building-c-compiler).

**Diễn giải.** Trong ví dụ xuất dữ liệu, giao riêng các lỗi có thể tái hiện độc lập. Ghi người phụ trách và phiên bản bản vá, rồi lưu những hướng đã thử. Kiểm thử nhanh giúp từng worker phát hiện lỗi sớm, còn kiểm thử tích hợp xác nhận hai định dạng cùng hoạt động trên bản ghép.

### Bài tập tự học {#tu-hoc}

1. Chọn một hay nhiều Agent cho bốn công việc sau. Sửa một hàm 20 dòng, đọc độc lập 12 tài liệu, làm hai tính năng cùng sửa API và tìm nhiều giả thuyết về một lỗi. Ghi lý do và chỉ số cần đo cho mỗi lựa chọn.
2. Vẽ Independent, Centralized, Decentralized và Hybrid cho ba Agent. Nếu mọi Agent có thể gửi trực tiếp cho mọi Agent khác, đếm số đường truyền có hướng với 3 và 10 Agent. Giải thích số tin nhắn thật còn phụ thuộc vào điều gì.
3. A muốn đổi chữ ký hàm. Viết thông điệp đề xuất và thông điệp xác nhận. Ghi phiên bản contract, sản phẩm chịu ảnh hưởng, người phụ trách và phần chưa triển khai.
4. Thiết kế sổ theo dõi để hai worker không nhận trùng một việc và người khác có thể tiếp tục khi một worker mất liên lạc. Nêu cách kiểm sản phẩm trước khi giao lại việc.
5. Hai nhánh đều qua kiểm thử, Git ghép mã thành công, nhưng kiểm thử chung thất bại. Nêu một nguyên nhân và viết một ca kiểm thử phát hiện lỗi hành vi trên bản ghép.
6. Dùng MAST để phân tích ba sự cố. Worker đổi hướng nhưng chưa báo. Người tích hợp dừng trước khi kiểm thử. Cả hai đều tưởng người kia phụ trách registry. Đề xuất một cách giảm mỗi lỗi.
7. Thiết kế phép thử loại bỏ một thành phần (ablation). Tắt tin nhắn trực tiếp giữa workers trong Hybrid và giữ cùng ngân sách. Nếu tỷ lệ thành công tăng, kết quả đó hỗ trợ kết luận nào?
8. Hai Agent cùng báo hoàn thành. Nêu sản phẩm bàn giao và điều kiện bạn cần kiểm trước khi đóng nhiệm vụ.
9. Hai việc mất 12 và 8 phút. Nếu phối hợp mất 10 phút, hai Agent nhanh hay chậm hơn một Agent bao nhiêu?
10. Một Agent chuyên môn có thể kiểm lại báo cáo Kubernetes hoặc tiếp quản việc trao đổi với người vận hành. Chọn cách giao việc cho từng tình huống.

<details markdown="1">
<summary>Đáp án và rubric</summary>

1. Một Agent thường đủ cho hàm nhỏ. Đọc tài liệu dễ chia nếu mỗi Agent dẫn bằng chứng để tổng hợp. Với API chung, giao người phụ trách contract trước rồi mới xét chạy song song. Khi tìm giả thuyết lỗi, có thể thử Independent và đo số giả thuyết hữu ích đã kiểm chứng.
2. Có `n(n−1)` đường có hướng vì mỗi Agent gửi được cho `n−1` Agent khác. Lần lượt có 6 và 90 đường. Số tin nhắn phụ thuộc vào số lượt, người đăng ký nhận tin và các đường thực sự được dùng.
3. Đề xuất ghi phiên bản hiện tại và chữ ký muốn đổi. Xác nhận ghi phiên bản đã duyệt, ai sửa hàm và ai cập nhật bên gọi. Ghi đã triển khai sau khi có bản vá.
4. Nhận việc bằng cập nhật nguyên tử kèm lease. Heartbeat giúp gia hạn lease. Khi giao lại, kiểm trạng thái và sản phẩm còn lại. Nơi nhận dữ liệu kiểm fencing token, còn lần thử lại dùng lại mã thao tác để tránh tạo tác dụng phụ trùng.
5. Ví dụ, API trả `id` trong khi giao diện vẫn đọc `user_id`. Trên bản ghép, gọi API bằng dữ liệu mẫu rồi kiểm giao diện hiển thị đúng ID.
6. Đổi hướng mà chưa báo là lệch phối hợp. Cần cập nhật cam kết và thông báo cho người còn phụ thuộc. Dừng trước kiểm thử là lỗi xác minh. Cần điều kiện hoàn thành dựa trên kết quả kiểm thử. Chưa giao người giữ registry là lỗi thiết kế. Cần chỉ định người phụ trách trước khi bắt đầu.
7. Nếu so sánh giữ nguyên các điều kiện khác và kết quả lặp lại, việc tắt tin nhắn trực tiếp có lợi cho cấu hình đã thử với ngân sách đó. Xem nội dung tin và thời gian xử lý để tìm nguyên nhân. Muốn biết kết quả áp dụng đến đâu, thử lại trên nhóm nhiệm vụ khác.
8. Mở đúng phiên bản của hai sản phẩm bàn giao và chạy kiểm thử tích hợp trên commit đã ghép. So với tiêu chí nghiệm thu toàn nhiệm vụ trước khi ghi “hoàn thành”.
9. Một Agent mất 20 phút. Hai Agent mất `max(12, 8) + 10 = 22` phút, chậm hơn 2 phút theo mô hình minh họa.
10. Dùng Agent-as-tool nếu chỉ cần nhận lại nhận xét để tự tổng hợp. Dùng handoff nếu Agent chuyên môn sẽ trực tiếp tiếp tục cuộc trao đổi và chịu trách nhiệm trả lời.

</details>

### Nguồn và phạm vi kiểm chứng {#nguon}

Nguồn chính: [PDF Multi-Agent Systems, 92 trang](../docs/lecture-08/lecture08.pdf), credit Diyi Yang, Michael Ryan, John Yang. Xem [source map](../notes/lecture-08/source-map.md), [research](../notes/lecture-08/research.md), [review](../notes/lecture-08/review.md). Phân biệt phần được nói trong transcript, phần chỉ có ở slide và diễn giải bổ sung. Chưa chạy AutoGen, A2A, Symphony, G-Memory, CooperBench hoặc compiler case study trong lượt biên soạn này.

Tra lại các thuật ngữ như **task ledger**, **fencing token** và **integration test** trong [Glossary](../knowledge/glossary.md#multi-agent-systems-bai-8).

</section>
