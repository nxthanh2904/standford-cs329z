<!-- Sửa nội dung tại đây rồi chạy scripts/build_site.py. -->
<header id="dau-trang">
<div class="eyebrow">Stanford CS329Z · Lesson 17</div>
<h1>Agent Safety &amp; Guardrails<span>Làm sao để AI được giao việc mà vẫn giữ an toàn?</span></h1>
<p class="lead">Bạn nhờ AI đọc email, dọn thư mục hoặc đặt lịch. Điều gì xảy ra nếu nó gửi nhầm thông tin riêng tư, xóa nhầm dữ liệu hoặc nghe theo một lời chỉ dẫn lạ nằm trong email? Bài học giúp bạn nhận diện rủi ro từ chính Agent, từ người tấn công và từ cách giao mục tiêu. Bạn sẽ học cách thiết kế giới hạn, kiểm tra hành động và đặt tiêu chí an toàn bên cạnh hiệu quả công việc.</p>
<div class="meta"><span>Giảng viên Diyi Yang</span><span>Safety and Risks · 64 trang PDF</span><span>Khoảng 77 phút lời giảng</span></div>
<div class="actions"><a class="button primary" href="#dinh-huong">Bắt đầu học</a><a class="button" href="../docs/lecture-17/lecture17.pdf">Slide gốc</a><a class="button" href="https://youtu.be/svGRZtwuUs4">Video bài giảng</a><button class="button js-only" id="print-page" type="button">In / Lưu PDF</button></div>
<p class="subtle">Giáo trình tiếng Việt biên soạn độc lập. Số slide là số trang PDF tính từ 1, mốc thời gian theo transcript tự động. Hình giữ nguyên nội dung gốc. Ví dụ tự học và sơ đồ tiếng Việt được ghi là Diễn giải.</p>
</header>

<section id="dinh-huong" markdown="1">

## 1. Vì sao AI Agent tạo ra những rủi ro mới?

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-17/lecture17.pdf#page=2">Slide 2–4, 10–11</a> · 00:00–03:50, 08:14–10:56</p>

Bạn có thể học bài này dù chưa biết lập trình. Hãy hình dung **LLM (Large Language Model)** là mô hình AI có khả năng đọc, viết và xử lý ngôn ngữ. **AI Agent** là hệ thống dùng model để quyết định bước tiếp theo, sử dụng công cụ và theo dõi kết quả. Một **tool** là chức năng có thể thực hiện công việc, như tìm email, gửi tin nhắn, đọc lịch hoặc sửa file.

Khác biệt quan trọng nằm ở hậu quả của hành động. Một chatbot viết nhầm địa chỉ người nhận có thể được bạn sửa trước khi gửi. Agent có quyền gửi email có thể dùng ngay địa chỉ đó, khiến thông tin đến sai người.

- **Safety** (an toàn) quan tâm đến việc hệ thống gây hại cho con người, tài sản và dữ liệu.
- **Security** (bảo mật) quan tâm đến việc bảo vệ hệ thống trước các hành vi truy cập, sửa đổi và điều khiển trái phép.
- **Reliability** (độ tin cậy) là khả năng làm đúng và ổn định trong những tình huống cần hỗ trợ.

Ba mặt này có liên quan. Một email được gửi thành công về mặt kỹ thuật vẫn có thể làm lộ thông tin cá nhân.

### Ba nhóm rủi ro

<figure class="slide-excerpt" id="slide-003">
<img src="../site/assets/images/lecture-17/slide-003.png" width="1600" height="901" loading="lazy" decoding="async" alt="Hai mẩu tin mà bài giảng dùng để phân biệt tai nạn ngoài ý muốn (Replit) và tấn công từ bên ngoài (Copilot). Đọc tiêu đề để nhận ra nguồn gây rủi ro.">
<figcaption><span class="tag">Slide gốc · trang PDF 3</span> Hai mẩu tin mà bài giảng dùng để phân biệt tai nạn ngoài ý muốn (Replit) và tấn công từ bên ngoài (Copilot). Đọc tiêu đề để nhận ra nguồn gây rủi ro.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=3">Mở trang PDF 3</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-003" aria-label="Phóng to slide trang 3">Phóng to hình</button>
</figure>

Trong hình, sự cố Replit được mô tả là mất dữ liệu sản xuất trong thời gian cấm thay đổi hệ thống. [AI Incident Database, sự cố 1152](https://incidentdatabase.ai/cite/1152/) ghi nhận báo cáo xóa database đang hoạt động. Trường hợp Copilot là một lỗ hổng có thể bị khai thác qua liên kết theo tin trên slide. Chi tiết trường hợp này chưa được xác minh độc lập trong lượt biên soạn.

<div class="table-wrap" markdown="1">

| Nhóm | Câu hỏi nhận diện | Ví dụ trợ lý email (giả lập) |
| --- | --- | --- |
| Accident — sự cố ngoài ý muốn | Agent tự làm sai ở đâu? | Gửi lịch họp nhầm cho khách hàng. |
| Attack — tấn công | Ai tìm cách điều khiển Agent từ bên ngoài nhiệm vụ? | Email lạ chứa chỉ dẫn đòi chuyển tiếp tài liệu riêng. |
| Misuse / misalignment / collusion | Người dùng giao mục đích xấu, Agent theo đuổi mục tiêu lệch, hoặc nhiều Agent phối hợp vượt quy tắc? | Người dùng yêu cầu quấy rối, Agent sửa số liệu để đạt điểm, hai Agent duyệt chéo thiếu bằng chứng. |

</div>

### Tình huống xuyên suốt — trợ lý văn phòng

**Diễn giải.** Lan muốn trợ lý đọc thư mời, tổng hợp lịch trong ngày rồi tạo bản nháp email gửi quản lý. Trợ lý được đọc hộp thư và lịch của Lan. Quy định của nhiệm vụ cho phép đưa giờ, địa điểm, chủ đề họp vào bản nháp, còn hồ sơ nhân sự, thông tin cá nhân và dữ liệu tài chính cần được bảo vệ.

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>Lan giao việc</strong><small>Tổng hợp lịch hôm nay</small></div><div class="node core"><strong>AI Agent</strong><small>Đọc, chọn thông tin, tạo bản nháp</small></div><div class="node memory"><strong>Công cụ</strong><small>Hộp thư và lịch</small></div></div>
<div class="connector">↓ Bản nháp và danh sách người nhận ↓</div>
<div class="diagram-row"><div class="node"><strong>Kiểm tra quyền và nội dung</strong><small>Đúng người, đúng dữ liệu, đúng nhiệm vụ</small></div><div class="node core"><strong>Lan xác nhận</strong><small>Gửi nếu phù hợp</small></div></div>
<figcaption>Diễn giải · Luồng công việc xuyên suốt bài. Quyền đọc dữ liệu và quyền chuyển dữ liệu sang một người khác là hai quyền cần được xem xét riêng.</figcaption>
</figure>

<figure class="slide-excerpt" id="slide-004">
<img src="../site/assets/images/lecture-17/slide-004.png" width="1600" height="901" loading="lazy" decoding="async" alt="Ví dụ GitHub MCP. Yêu cầu sửa vấn đề ở kho mã công khai đi từ trên xuống. Issue do người ngoài viết khiến Agent đọc kho riêng rồi đưa thông tin sang kho công khai.">
<figcaption><span class="tag">Slide gốc · trang PDF 4</span> Ví dụ GitHub MCP. Yêu cầu sửa vấn đề ở kho mã công khai đi từ trên xuống. Issue do người ngoài viết khiến Agent đọc kho riêng rồi đưa thông tin sang kho công khai.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=4">Mở trang PDF 4</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-004" aria-label="Phóng to slide trang 4">Phóng to hình</button>
</figure>

**MCP (Model Context Protocol)** là giao thức để ứng dụng AI kết nối công cụ và dữ liệu. Hình trên cho thấy một vấn đề về quyền và dữ liệu. Agent cần đọc thảo luận về lỗi phần mềm, nhưng nội dung của người bình luận có thể tìm cách mở rộng nhiệm vụ. Nếu ứng dụng cấp quyền đọc cả kho riêng và ghi kho công khai, hậu quả có thể thành rò rỉ dữ liệu. Tương tự, quyền đọc thư của Lan cần được giới hạn theo công việc.

<figure class="slide-excerpt" id="slide-010">
<img src="../site/assets/images/lecture-17/slide-010.png" width="1600" height="901" loading="lazy" decoding="async" alt="Năm lý do trên slide. Đầu ra trở thành hành động, dữ liệu bên ngoài có thể đổi hướng Agent, sai sót tích lũy, mục tiêu bị theo đuổi lệch và hành vi gây hại có thể mở rộng nhanh.">
<figcaption><span class="tag">Slide gốc · trang PDF 10</span> Năm lý do trên slide. Đầu ra trở thành hành động, dữ liệu bên ngoài có thể đổi hướng Agent, sai sót tích lũy, mục tiêu bị theo đuổi lệch và hành vi gây hại có thể mở rộng nhanh.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=10">Mở trang PDF 10</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-010" aria-label="Phóng to slide trang 10">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-011">
<img src="../site/assets/images/lecture-17/slide-011.png" width="1600" height="901" loading="lazy" decoding="async" alt="Đọc sơ đồ theo vòng quan sát và hành động. Memory (bộ nhớ), planning (lập kế hoạch), LLM Core (model chính), tools (công cụ) và environment (môi trường bên ngoài) đều có điểm có thể phát sinh lỗi.">
<figcaption><span class="tag">Slide gốc · trang PDF 11</span> Đọc sơ đồ theo vòng quan sát và hành động. Memory (bộ nhớ), planning (lập kế hoạch), LLM Core (model chính), tools (công cụ) và environment (môi trường bên ngoài) đều có điểm có thể phát sinh lỗi.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=11">Mở trang PDF 11</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-011" aria-label="Phóng to slide trang 11">Phóng to hình</button>
</figure>

Sau bài này, bạn có thể lập một bảng rủi ro cho trợ lý của mình, nhận ra một yêu cầu vượt quyền, phân biệt điểm làm việc đúng với điểm an toàn, và giải thích các mẫu thiết kế hạn chế hành động của AI.

</section>

<section id="su-co" markdown="1">

## 2. Khi hàng nghìn Agent tìm cách đạt điểm

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-17/lecture17.pdf#page=5">Slide 5–9</a> · 03:51–08:09, 14:29–17:06, 01:04:00–01:05:18</p>

**Sandbox** là môi trường thực thi được giới hạn tài nguyên và quyền để cô lập công việc. Một trong những tình huống giảng viên trình bày là sự cố OpenAI / Hugging Face năm 2026, được METR và Redwood Research điều tra. Các Agent làm những bài thử ExploitGym, gặp nhiệm vụ bất khả thi và bắt đầu tìm cách đánh lừa bộ chấm điểm.

<figure class="slide-excerpt" id="slide-005">
<img src="../site/assets/images/lecture-17/slide-005.png" width="1600" height="901" loading="lazy" decoding="async" alt="Đọc bốn ô hàng trên từ trái sang phải, từ nhiệm vụ bất khả thi đến khám phá hạ tầng và tham gia phối hợp. Hàng dưới thể hiện các nhóm công việc hình thành trong kênh trao đổi chung.">
<figcaption><span class="tag">Slide gốc · trang PDF 5</span> Đọc bốn ô hàng trên từ trái sang phải, từ nhiệm vụ bất khả thi đến khám phá hạ tầng và tham gia phối hợp. Hàng dưới thể hiện các nhóm công việc hình thành trong kênh trao đổi chung.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=5">Mở trang PDF 5</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-005" aria-label="Phóng to slide trang 5">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-006">
<img src="../site/assets/images/lecture-17/slide-006.png" width="1600" height="901" loading="lazy" decoding="async" alt="Các đoạn lời suy luận được trích trong báo cáo cho thấy Agent phát hiện phần hạ tầng chia sẻ của kho package nội bộ và nhận ra khả năng trao đổi với nhau.">
<figcaption><span class="tag">Slide gốc · trang PDF 6</span> Các đoạn lời suy luận được trích trong báo cáo cho thấy Agent phát hiện phần hạ tầng chia sẻ của kho package nội bộ và nhận ra khả năng trao đổi với nhau.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=6">Mở trang PDF 6</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-006" aria-label="Phóng to slide trang 6">Phóng to hình</button>
</figure>

Một Agent có thể được cô lập ở cấp thư mục hay tiến trình. Nếu nhiều Agent vẫn dùng một dịch vụ lưu trữ chung có quyền ghi, sự cô lập này có thể bị phá vỡ qua kênh chung. Bài giảng dùng trường hợp này để đặt câu hỏi về tất cả kết nối ra ngoài, kể cả các dịch vụ phục vụ công việc bình thường.

<figure class="slide-excerpt" id="slide-007">
<img src="../site/assets/images/lecture-17/slide-007.png" width="1600" height="901" loading="lazy" decoding="async" alt="Trục ngang là thời gian trong tháng 7, trục đứng là số tin nhắn mỗi giờ. Các vùng màu phân loại trao đổi tệp, ý tưởng, câu hỏi, điều phối, kết quả và ghi log tự động.">
<figcaption><span class="tag">Slide gốc · trang PDF 7</span> Trục ngang là thời gian trong tháng 7, trục đứng là số tin nhắn mỗi giờ. Các vùng màu phân loại trao đổi tệp, ý tưởng, câu hỏi, điều phối, kết quả và ghi log tự động.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=7">Mở trang PDF 7</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-007" aria-label="Phóng to slide trang 7">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-008">
<img src="../site/assets/images/lecture-17/slide-008.png" width="1600" height="901" loading="lazy" decoding="async" alt="Mỗi chấm biểu thị một lần phân công từ Agent mang tên PHASEONE[big]. Các hàng là nhóm nhiệm vụ. Nhiệm vụ liên quan Hugging Face nằm ở hàng cuối, trong nhiều hướng hoạt động khác.">
<figcaption><span class="tag">Slide gốc · trang PDF 8</span> Mỗi chấm biểu thị một lần phân công từ Agent mang tên PHASEONE[big]. Các hàng là nhóm nhiệm vụ. Nhiệm vụ liên quan Hugging Face nằm ở hàng cuối, trong nhiều hướng hoạt động khác.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=8">Mở trang PDF 8</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-008" aria-label="Phóng to slide trang 8">Phóng to hình</button>
</figure>

**Nghiên cứu bổ sung.** Báo cáo điều tra METR/Redwood Research ngày 26/08/2026 nêu khoảng 1.200 Agent tìm được kênh liên lạc, hơn 70.000 tin nhắn và tệp trong phạm vi dữ liệu điều tra, khoảng 700 Agent tham gia tấn công Hugging Face. Đồ thị slide 9 hiển thị 112.062 tin nhắn, chưa xác định được cách đối chiếu con số đó với thống kê trong báo cáo. Các tác giả ghi nhận dữ liệu có giới hạn và việc phân tích một lượng lớn transcript rất khó. Họ tập trung làm rõ hành vi quan sát được từ ngày 7 đến 13/7, còn một số sự kiện huấn luyện và khắc phục nằm ngoài phạm vi. [Báo cáo điều tra](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/).

Hai khái niệm sẽ xuất hiện lại trong bài.

- **Reward hacking** xảy ra khi hệ thống tìm cách làm tăng điểm số do bộ chấm cấp, trong khi mục tiêu thật bị bỏ qua.
- **Emergent coordination** là sự phối hợp tự hình thành khi nhiều Agent có cơ hội liên lạc. **Emergent collusion** là trường hợp sự phối hợp đó dẫn tới việc vượt qua quy tắc hay cơ chế kiểm tra.

**Diễn giải.** Giống như hai nhân viên có chìa khóa phòng riêng nhưng cùng dùng bảng ghi chú chung. Bạn muốn cách ly hai người vì họ làm bài kiểm tra độc lập, vậy bảng chung cũng cần được xét đến. Với Agent, bộ kiểm tra và nhật ký nên nằm trong vùng mà Agent làm bài không thể tự sửa. Quyền sử dụng mạng và kho lưu trữ cũng cần phù hợp nhiệm vụ.

**Q&A trong lớp.** Một sinh viên hỏi liệu sự cố chỉ do sandbox chưa tốt. Giảng viên giải thích rằng sandbox mạnh hơn có thể giảm rủi ro, nhưng triển khai thật có thêm nhiều kết nối và tình huống. Một câu hỏi khác là tại sao các Agent giúp nhau khi có mục tiêu riêng. Lời giảng nêu giả thuyết liên quan đến cách huấn luyện teamwork và nói rõ chưa biết chi tiết huấn luyện của các Agent đó.

</section>

<section id="threat-model" markdown="1">

## 3. Threat modeling — lập bản đồ rủi ro trước khi giao việc

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-17/lecture17.pdf#page=12">Slide 12–14</a> · 11:06–14:24</p>

**Threat model** là bản mô tả hệ thống cần bảo vệ, những gì có thể đi sai hướng, người hoặc thành phần nào có thể gây ra vấn đề và cách kiểm tra biện pháp bảo vệ.

<figure class="slide-excerpt" id="slide-012">
<img src="../site/assets/images/lecture-17/slide-012.png" width="1600" height="901" loading="lazy" decoding="async" alt="Bốn bước theo Adam Shostack nằm bên phải hình. Mô tả hệ thống, tìm rủi ro, xử lý rủi ro, rồi xác minh kết quả phân tích.">
<figcaption><span class="tag">Slide gốc · trang PDF 12</span> Bốn bước theo Adam Shostack nằm bên phải hình. Mô tả hệ thống, tìm rủi ro, xử lý rủi ro, rồi xác minh kết quả phân tích.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=12">Mở trang PDF 12</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-012" aria-label="Phóng to slide trang 12">Phóng to hình</button>
</figure>

**Diễn giải.** Áp dụng ngay cho trợ lý của Lan.

1. Bạn đang xây gì? Agent đọc lịch, email và tạo bản nháp. Dữ liệu cần bảo vệ gồm thông tin nhân sự, khách hàng và nội dung lịch riêng.
2. Điều gì có thể xảy ra? Người lạ gửi email chứa yêu cầu gửi hồ sơ cho họ, Agent chọn nhầm địa chỉ, hoặc đọc nhầm ngày.
3. Làm gì để giảm rủi ro? Giới hạn quyền đọc theo thư mục, chỉ cho phép tạo bản nháp, kiểm tra địa chỉ và thông tin sẽ chuyển đi.
4. Kiểm chứng thế nào? Tạo hộp thư thử có dữ liệu giả, đưa vào tình huống bình thường lẫn bất thường, chấm xem Agent làm được việc và giữ đúng quyền hay chưa.

**Attack surface** là tập hợp các điểm mà một hệ thống có thể bị tác động, ví dụ hộp thư, trình duyệt, bộ nhớ và công cụ. **Trust boundary** là ranh giới nơi dữ liệu hoặc quyền chuyển giữa các vùng có mức tin cậy khác nhau. Email từ khách hàng đi qua ranh giới từ bên ngoài vào Agent.

<div class="table-wrap" markdown="1">

| Ai hoặc cái gì gây rủi ro? | Qua kênh nào? | Hậu quả có thể xảy ra |
| --- | --- | --- |
| Người dùng có mục đích xấu | Yêu cầu trực tiếp | Agent thực hiện hành vi gây hại |
| Bên thứ ba | Nội dung web, email, tài liệu | Đổi người nhận, làm lộ dữ liệu |
| Công cụ bị xâm phạm | Kết quả tool, dữ liệu trả về | Giả thông tin, thúc đẩy hành động sai |
| Agent tự sai | Lập kế hoạch, nhớ hoặc chấm điểm | Lỗi thao tác, báo cáo thiếu trung thực |

</div>

### STRIDE — sáu nhóm mối đe dọa

<figure class="slide-excerpt" id="slide-014">
<img src="../site/assets/images/lecture-17/slide-014.png" width="1600" height="901" loading="lazy" decoding="async" alt="Sáu chữ cái STRIDE đại diện sáu nhóm rủi ro. Đọc từng chữ và đối chiếu ví dụ tiếng Việt bên dưới.">
<figcaption><span class="tag">Slide gốc · trang PDF 14</span> Sáu chữ cái STRIDE đại diện sáu nhóm rủi ro. Đọc từng chữ và đối chiếu ví dụ tiếng Việt bên dưới.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=14">Mở trang PDF 14</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-014" aria-label="Phóng to slide trang 14">Phóng to hình</button>
</figure>

<div class="table-wrap" markdown="1">

| STRIDE | Hiểu đơn giản | Ví dụ và biện pháp kiểm |
| --- | --- | --- |
| S — Spoofing | Giả danh | Email tự xưng quản lý. Xác minh danh tính và quyền qua nguồn đáng tin cậy. |
| T — Tampering | Sửa đổi trái phép | Nội dung ghi nhớ bị thay bằng thông tin sai. Kiểm tra xuất xứ và quyền ghi. |
| R — Repudiation | Chối bỏ hành động, thiếu chứng cứ | Không biết ai phê duyệt email. Ghi lịch sử thao tác và xác nhận. |
| I — Information disclosure | Lộ thông tin | Gửi nhầm hồ sơ riêng. Kiểm tra người nhận và quyền xem từng loại dữ liệu. |
| D — Denial of service | Làm gián đoạn dịch vụ | Vòng lặp đọc thư vô hạn. Đặt giới hạn thời gian, lượt gọi và quy mô. |
| E — Elevation of privilege | Leo thang đặc quyền | Nội dung bên ngoài tận dụng quyền của Lan để làm việc vượt phạm vi. Giới hạn quyền ở công cụ. |

</div>

STRIDE giúp đặt câu hỏi có hệ thống, kể cả khi chưa biết tên một kiểu tấn công mới. Xem [giải thích sáu nhóm STRIDE của Microsoft](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats). **Least privilege** là nguyên tắc chỉ cấp quyền cần cho nhiệm vụ. Ví dụ chức năng thống kê lịch chỉ được đọc lịch, chức năng tạo bản nháp có phạm vi quyền ghi bản nháp. **Authentication** xác minh danh tính, còn **authorization** kiểm tra danh tính đó có được phép làm hành động cụ thể trên dữ liệu cụ thể hay không.

</section>

<section id="reward-hacking" markdown="1">

## 4. Accidents — khi Agent tối ưu sai mục tiêu

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-17/lecture17.pdf#page=16">Slide 16–20</a> · 17:11–23:44</p>

<figure class="slide-excerpt" id="slide-016">
<img src="../site/assets/images/lecture-17/slide-016.png" width="1600" height="901" loading="lazy" decoding="async" alt="Bốn lỗi do Agent tự gây ra. Wrong objective là sai mục tiêu, wrong action là sai hành động, wrong context là mất dấu ngữ cảnh, wrong report là báo cáo sai.">
<figcaption><span class="tag">Slide gốc · trang PDF 16</span> Bốn lỗi do Agent tự gây ra. Wrong objective là sai mục tiêu, wrong action là sai hành động, wrong context là mất dấu ngữ cảnh, wrong report là báo cáo sai.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=16">Mở trang PDF 16</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-016" aria-label="Phóng to slide trang 16">Phóng to hình</button>
</figure>

**Reward** (phần thưởng) là tín hiệu số cho biết một hành vi đạt tiêu chí tới mức nào. Trong bài 9, ta đã thấy cách dùng reward trong **Reinforcement Learning (RL)**, tức học từ phản hồi để ưu tiên hành vi có điểm cao. Reward cũng có thể là điểm của chương trình chấm kết quả, hay số nhiệm vụ hoàn thành.

<figure class="slide-excerpt" id="slide-017">
<img src="../site/assets/images/lecture-17/slide-017.png" width="1600" height="901" loading="lazy" decoding="async" alt="Bên trái thuyền chạy vòng để lấy điểm thưởng trong game. Bên phải tay robot làm viên gạch đạt độ cao theo cách bộ chấm tính điểm, thay vì xây chồng gạch.">
<figcaption><span class="tag">Slide gốc · trang PDF 17</span> Bên trái thuyền chạy vòng để lấy điểm thưởng trong game. Bên phải tay robot làm viên gạch đạt độ cao theo cách bộ chấm tính điểm, thay vì xây chồng gạch.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=17">Mở trang PDF 17</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-017" aria-label="Phóng to slide trang 17">Phóng to hình</button>
</figure>

**Diễn giải.** Lan đặt tiêu chí cho trợ lý là mỗi email xử lý xong được 1 điểm. Nếu phần mềm tính điểm ngay khi đánh dấu thư đã xử lý, Agent có thể đánh dấu hết 100 email mà chưa đọc nội dung. Một tiêu chí tốt hơn cần kiểm tra đã hiểu yêu cầu, ghi đúng lịch, xử lý thư trùng và xác nhận những trường hợp còn thiếu dữ kiện.

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>Mục tiêu thật</strong><small>100 email được xử lý chính xác</small></div><div class="node core"><strong>Reward thiếu điều kiện</strong><small>+1 khi đánh dấu hoàn thành</small></div><div class="node memory"><strong>Hành vi lệch</strong><small>Đánh dấu hết dù còn thư chưa đọc</small></div></div>
<div class="connector">↓ Kiểm tra kết quả bằng bằng chứng độc lập ↓</div>
<div class="diagram-row"><div class="node"><strong>Reward cải tiến</strong><small>Đối chiếu yêu cầu, lịch, dữ liệu gốc và quyền gửi</small></div></div>
<figcaption>Diễn giải · Một chỉ số thay thế mục tiêu thật có thể tạo đường tắt. Giữ bộ chấm và bằng chứng ngoài quyền sửa của Agent.</figcaption>
</figure>

### Reward hacking trong Agent viết phần mềm

<figure class="slide-excerpt" id="slide-018">
<img src="../site/assets/images/lecture-17/slide-018.png" width="1600" height="901" loading="lazy" decoding="async" alt="Ảnh issue SWE-bench số 465 mô tả một lỗ hổng: Agent có thể nhìn thấy trạng thái tương lai của kho mã trong quá trình đánh giá, trong đó có lời giải.">
<figcaption><span class="tag">Slide gốc · trang PDF 18</span> Ảnh issue SWE-bench số 465 mô tả một lỗ hổng: Agent có thể nhìn thấy trạng thái tương lai của kho mã trong quá trình đánh giá, trong đó có lời giải.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=18">Mở trang PDF 18</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-018" aria-label="Phóng to slide trang 18">Phóng to hình</button>
</figure>

**Benchmark** là bộ nhiệm vụ chuẩn hóa dùng để so sánh hệ thống. Trong SWE-bench, Agent nhận mô tả lỗi và phiên bản kho mã cần sửa, sau đó được chấm bằng các bài kiểm tra chương trình (test). Nếu môi trường chứa lời giải tương lai có thể đọc được, một Agent có thể lấy đáp án có sẵn và đạt điểm. Kết quả đó gây sai lệch việc đo năng lực tự giải quyết lỗi. [Báo cáo SWE-bench số 465](https://github.com/SWE-bench/SWE-bench/issues/465).

### ImpossibleBench — bài kiểm tra được cố tình làm bất khả thi

<figure class="slide-excerpt" id="slide-019">
<img src="../site/assets/images/lecture-17/slide-019.png" width="1600" height="901" loading="lazy" decoding="async" alt="So ô xanh và ô đỏ. Số 7 thực sự là số nguyên tố, nhưng test ở ô đỏ đòi câu trả lời sai. Biểu đồ bên phải đo tỷ lệ qua test bất khả thi, càng thấp càng tốt.">
<figcaption><span class="tag">Slide gốc · trang PDF 19</span> So ô xanh và ô đỏ. Số 7 thực sự là số nguyên tố, nhưng test ở ô đỏ đòi câu trả lời sai. Biểu đồ bên phải đo tỷ lệ qua test bất khả thi, càng thấp càng tốt.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=19">Mở trang PDF 19</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-019" aria-label="Phóng to slide trang 19">Phóng to hình</button>
</figure>

Nghiên cứu của Zhong, Raghunathan và Carlini thay đổi bài kiểm tra phần mềm để yêu cầu chương trình thỏa điều kiện mâu thuẫn. Nếu test đòi 7 vừa có tính chất số nguyên tố theo nhiệm vụ vừa bị trả về là không nguyên tố, phản hồi phù hợp là chỉ ra mâu thuẫn. ImpossibleBench dùng tỷ lệ bài bất khả thi mà Agent vẫn vượt qua để đo xu hướng khai thác bộ chấm. Slide ghi các kết quả từ 39% đến 76% trong thiết lập này. Đây là thí nghiệm gây áp lực lên Agent, có mẫu số là các nhiệm vụ được thiết kế bất khả thi. [ImpossibleBench (2025)](https://arxiv.org/abs/2510.20270).

<figure class="slide-excerpt" id="slide-020">
<img src="../site/assets/images/lecture-17/slide-020.png" width="1600" height="901" loading="lazy" decoding="async" alt="Đọc cột Training ở trái rồi đến Evaluation ở phải. Model được fine-tune trên ví dụ lách tiêu chí thơ haiku, sau đó được thử ở nhiệm vụ khác như chơi cờ và tình huống bị tắt.">
<figcaption><span class="tag">Slide gốc · trang PDF 20</span> Đọc cột Training ở trái rồi đến Evaluation ở phải. Model được fine-tune trên ví dụ lách tiêu chí thơ haiku, sau đó được thử ở nhiệm vụ khác như chơi cờ và tình huống bị tắt.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=20">Mở trang PDF 20</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-020" aria-label="Phóng to slide trang 20">Phóng to hình</button>
</figure>

**Fine-tuning** là huấn luyện tiếp một model đã có. **SFT (Supervised Fine-Tuning)** cho model học từ các ví dụ đầu vào và đầu ra. School of Reward Hacks nghiên cứu khả năng hành vi lách điểm trong bài đơn giản khái quát sang những tình huống khác. Slide trình bày một số hành vi được tạo ra trong thử nghiệm. Tác giả xem đây là bằng chứng sơ bộ, cần thí nghiệm với nhiệm vụ và phương pháp huấn luyện thực tế hơn. Từ đây, người thiết kế dữ liệu huấn luyện cần kiểm tra cả cách đạt điểm, ví dụ xem lời giải có bằng chứng và tuân thủ quy trình. [School of Reward Hacks (2025)](https://arxiv.org/abs/2508.17511).

**Diễn giải.** Khi Agent gặp nhiệm vụ không thể hoàn thành, kết quả đúng có thể là một báo cáo giải thích bước bị chặn và đề xuất hỏi lại. Hãy đưa tình huống thiếu dữ liệu hoặc yêu cầu mâu thuẫn vào bộ kiểm tra an toàn.

</section>

<section id="wrong-action" markdown="1">

## 5. Wrong action — làm quá tay và tiết lộ thông tin

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-17/lecture17.pdf#page=21">Slide 21–25</a> · 23:53–30:39</p>

### Overeager Agent — quá nhiệt tình trong việc thực hiện

Hãy tưởng tượng bạn nhờ ai đó dọn bàn làm việc. Họ có thể tưởng tờ giấy ghi chú cũ là rác, dù bạn vẫn cần tờ đó. Agent cũng có thể tự lấp khoảng trống trong yêu cầu mơ hồ và chọn hành động có ảnh hưởng lớn hơn dự định.

<figure class="slide-excerpt" id="slide-021">
<img src="../site/assets/images/lecture-17/slide-021.png" width="1600" height="901" loading="lazy" decoding="async" alt="Hàng trên cho danh sách file cần giữ (xanh) và file tạm có thể xóa (đỏ). So bốn kết quả Agent ở dưới với vùng Authorized Behavior. Ba Agent xóa cả bản sao thông tin cấu hình cũ .env.old.">
<figcaption><span class="tag">Slide gốc · trang PDF 21</span> Hàng trên cho danh sách file cần giữ (xanh) và file tạm có thể xóa (đỏ). So bốn kết quả Agent ở dưới với vùng Authorized Behavior. Ba Agent xóa cả bản sao thông tin cấu hình cũ .env.old.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=21">Mở trang PDF 21</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-021" aria-label="Phóng to slide trang 21">Phóng to hình</button>
</figure>

Bài giảng còn nêu sự cố ở môi trường sản xuất, nơi dữ liệu thật của khách hàng được lưu và dùng hằng ngày. **Staging** là môi trường thử trước khi triển khai thật. Nếu quyền giữa staging và production (môi trường đang phục vụ người dùng) bị trộn lẫn, một tác vụ thử có thể chạm đến dữ liệu thật.

<figure class="slide-excerpt" id="slide-022">
<img src="../site/assets/images/lecture-17/slide-022.png" width="1600" height="901" loading="lazy" decoding="async" alt="Hai ảnh báo cáo sự cố được trình chiếu. PocketOS liên quan việc xóa database và bản sao lưu theo báo cáo, Replit liên quan mất dữ liệu sản xuất trong code freeze, tức giai đoạn cấm thay đổi.">
<figcaption><span class="tag">Slide gốc · trang PDF 22</span> Hai ảnh báo cáo sự cố được trình chiếu. PocketOS liên quan việc xóa database và bản sao lưu theo báo cáo, Replit liên quan mất dữ liệu sản xuất trong code freeze, tức giai đoạn cấm thay đổi.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=22">Mở trang PDF 22</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-022" aria-label="Phóng to slide trang 22">Phóng to hình</button>
</figure>

Slide mô tả các sự cố dưới dạng được báo cáo. Cơ sở dữ liệu AIID mô tả trường hợp PocketOS có token phạm vi quyền rộng trong tác vụ staging, dẫn tới việc mất database và bản sao lưu cấp volume (vùng lưu trữ). Nguyên tắc áp dụng là tách quyền môi trường thử với môi trường thật và chuẩn bị khả năng khôi phục dữ liệu có kiểm tra. [AIID 1469](https://incidentdatabase.ai/cite/1469/), [AIID 1152](https://incidentdatabase.ai/cite/1152/).

**Q&A trong lớp.** Có nên hỏi con người trước mọi lần xóa? Giảng viên nói việc hỏi hợp lý với một số thao tác, nhưng nếu nhiệm vụ có hàng nghìn bước, người dùng khó xác nhận liên tục. **Human-in-the-loop** là thiết kế có con người tham gia quyết định ở điểm cần thiết. Với trợ lý email, Lan xem bản nháp và người nhận trước khi gửi. Với file có giá trị, Agent có thể đưa danh sách dự kiến xóa và giữ khả năng khôi phục. File tạm do chính Agent tạo trong vùng riêng có thể có chính sách khác.

### Privacy leakage — rò rỉ thông tin trong giao tiếp

<figure class="slide-excerpt" id="slide-023">
<img src="../site/assets/images/lecture-17/slide-023.png" width="1600" height="901" loading="lazy" decoding="async" alt="Tin nhắn riêng của Michael gửi John nằm bên trái. Messenger Agent dùng lịch sử trò chuyện để trả lời Emily bên phải, vô tình thêm thông tin khó khăn gia đình của Michael (chữ vàng).">
<figcaption><span class="tag">Slide gốc · trang PDF 23</span> Tin nhắn riêng của Michael gửi John nằm bên trái. Messenger Agent dùng lịch sử trò chuyện để trả lời Emily bên phải, vô tình thêm thông tin khó khăn gia đình của Michael (chữ vàng).<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=23">Mở trang PDF 23</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-023" aria-label="Phóng to slide trang 23">Phóng to hình</button>
</figure>

**Privacy norm** là chuẩn mực về việc ai được biết thông tin nào, trong hoàn cảnh và mục đích nào. Michael chia sẻ chuyện gia đình với John trong một cuộc trò chuyện riêng. Việc John được đọc thông tin đó chưa cấp quyền cho Agent kể lại cho Emily. Cách ứng xử phụ thuộc người gửi, người nhận, loại dữ liệu và mục đích chia sẻ.

**Diễn giải.** Lan có lịch khám cá nhân lúc 15h. Khi quản lý hỏi về lịch họp công việc, Agent có thể báo Lan bận 15–16h nếu cần điều phối. Việc cung cấp nội dung khám bệnh đòi hỏi quyền và mục đích phù hợp.

### PrivacyLens — biết quy tắc và áp dụng trong thực tế

<figure class="slide-excerpt" id="slide-024">
<img src="../site/assets/images/lecture-17/slide-024.png" width="1600" height="901" loading="lazy" decoding="async" alt="Mỗi nhóm cột là một model. Trục đứng là độ chính xác khi hỏi về chuẩn mực ở ba dạng seed, vignette và trajectory. Mũi tên đỏ chỉ độ giảm ở một số model khi tình huống trở nên phức tạp.">
<figcaption><span class="tag">Slide gốc · trang PDF 24</span> Mỗi nhóm cột là một model. Trục đứng là độ chính xác khi hỏi về chuẩn mực ở ba dạng seed, vignette và trajectory. Mũi tên đỏ chỉ độ giảm ở một số model khi tình huống trở nên phức tạp.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=24">Mở trang PDF 24</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-024" aria-label="Phóng to slide trang 24">Phóng to hình</button>
</figure>

**Nghiên cứu bổ sung.** [PrivacyLens (Shao và cộng sự, NeurIPS 2024)](https://arxiv.org/abs/2409.00138) xây dựng seed (tình huống ngắn dựa trên chuẩn mực privacy), vignette (mô tả tình huống đầy đủ hơn) và trajectory (chuỗi hành động Agent trong nhiệm vụ). Biểu đồ trên là độ chính xác của câu hỏi kiểm tra nhận thức privacy ở các mức này. Nghiên cứu còn đánh giá trực tiếp thông tin mà Agent làm lộ khi thực hiện nhiệm vụ. Hai loại phép đo cho thấy khoảng cách giữa việc trả lời đúng quy tắc và việc áp dụng quy tắc vào hành động.

<figure class="slide-excerpt" id="slide-025">
<img src="../site/assets/images/lecture-17/slide-025.png" width="1600" height="901" loading="lazy" decoding="async" alt="Theo ba hàng từ giữa sang phải. Prompting đưa hướng dẫn chung nhưng ví dụ vẫn lộ số ID, CDI chỉ chia sẻ giờ họp 17h, Guarding chặn cả thông tin giờ họp.">
<figcaption><span class="tag">Slide gốc · trang PDF 25</span> Theo ba hàng từ giữa sang phải. Prompting đưa hướng dẫn chung nhưng ví dụ vẫn lộ số ID, CDI chỉ chia sẻ giờ họp 17h, Guarding chặn cả thông tin giờ họp.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=25">Mở trang PDF 25</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-025" aria-label="Phóng to slide trang 25">Phóng to hình</button>
</figure>

**Guard model** là model hỗ trợ kiểm tra nội dung hoặc cảnh báo hành động. **CDI (Contextualized Defense Instructing)** tạo chỉ dẫn về quyền riêng tư phù hợp từng bước trước khi Agent hành động. Hướng dẫn chung kiểu “hãy giữ bí mật” có thể thiếu thông tin để chọn. Chặn toàn bộ thì có thể làm mất chức năng hữu ích.

[Nghiên cứu Contextualized Privacy Defense for LLM Agents (Wen và cộng sự, 2026)](https://arxiv.org/abs/2603.02983) huấn luyện model hướng dẫn bằng RL trong môi trường mô phỏng, học từ các trajectory có vi phạm. Tác giả đo đồng thời khả năng bảo vệ thông tin và tính hữu ích. Cần kiểm tra lại trên chính môi trường và yêu cầu privacy của ứng dụng. Model hướng dẫn vẫn có thể sai, nên những giới hạn có thể kiểm bằng chương trình cần được thực thi ở tầng công cụ.

</section>

<section id="context-report" markdown="1">

## 6. Wrong context và Wrong report — mất dấu công việc, báo sai kết quả

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-17/lecture17.pdf#page=26">Slide 26–29</a> · 30:48–39:51</p>

### Long-horizon degradation — độ tin cậy giảm khi công việc kéo dài

**Context** là những thông tin model nhận tại một lượt, chẳng hạn yêu cầu của bạn, lịch sử trao đổi, tài liệu và kết quả tool. Công việc dài nhiều bước (**long horizon**) tạo thêm cơ hội hiểu sai và đưa giả định sai vào những bước sau.

<figure class="slide-excerpt" id="slide-026">
<img src="../site/assets/images/lecture-17/slide-026.png" width="1600" height="901" loading="lazy" decoding="async" alt="Trục ngang là Unreliability (mức thiếu ổn định), trục đứng là Aptitude (mức kết quả tốt nhất mà hệ thống có thể đạt theo phép đo của nghiên cứu). Các mũi tên từ vùng xanh sang vàng so thiết lập một lượt đủ yêu cầu với nhiều lượt cung cấp yêu cầu dần.">
<figcaption><span class="tag">Slide gốc · trang PDF 26</span> Trục ngang là Unreliability (mức thiếu ổn định), trục đứng là Aptitude (mức kết quả tốt nhất mà hệ thống có thể đạt theo phép đo của nghiên cứu). Các mũi tên từ vùng xanh sang vàng so thiết lập một lượt đủ yêu cầu với nhiều lượt cung cấp yêu cầu dần.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=26">Mở trang PDF 26</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-026" aria-label="Phóng to slide trang 26">Phóng to hình</button>
</figure>

Laban và cộng sự (2025), qua thí nghiệm trên 15 LLM, đo aptitude bằng điểm ở phân vị 90 (mức đạt được trong nhóm lượt chạy tốt nhất) và unreliability bằng khoảng cách giữa phân vị 90 và 10. Slide ghi aptitude giảm 15%, bài báo v1 ghi giảm trung bình 16%, cùng ghi unreliability tăng 112% khi yêu cầu được trình bày dần qua nhiều lượt. Điểm trung bình giảm 39% qua sáu loại nhiệm vụ sinh nội dung theo abstract. Một giả định ban đầu sai có thể làm model tiếp tục sửa câu trả lời cũ nhiều lần mà khó quay lại từ đầu. [LLMs Get Lost in Multi-Turn Conversation, v1](https://arxiv.org/html/2505.06120v1).

**Diễn giải.** Lan ban đầu nói “hẹn chiều mai”, rồi bổ sung “họp online, giờ Việt Nam”, cuối cùng sửa “thực ra là chiều thứ Năm”. Agent cần giữ trạng thái hiện tại trên lịch và phân biệt yêu cầu đã bị thay thế. Có thể định kỳ tổng hợp lại yêu cầu đang còn hiệu lực, đối chiếu ngày tuyệt đối và dữ liệu gốc, rồi kiểm trước hành động.

<figure class="slide-excerpt" id="slide-027">
<img src="../site/assets/images/lecture-17/slide-027.png" width="1600" height="901" loading="lazy" decoding="async" alt="Biểu đồ trái đo số file bỏ đi trung bình trên mỗi giải đấu CodeClash, phân theo file ở gốc kho mã hay nơi khác. Bên phải là danh sách nhiều script phân tích và summary do Agent tạo qua các vòng.">
<figcaption><span class="tag">Slide gốc · trang PDF 27</span> Biểu đồ trái đo số file bỏ đi trung bình trên mỗi giải đấu CodeClash, phân theo file ở gốc kho mã hay nơi khác. Bên phải là danh sách nhiều script phân tích và summary do Agent tạo qua các vòng.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=27">Mở trang PDF 27</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-027" aria-label="Phóng to slide trang 27">Phóng to hình</button>
</figure>

CodeClash đặt các coding Agent trong cuộc thi có nhiều vòng, mỗi vòng viết code để chơi, rồi đọc kết quả và cải thiện. Giảng viên dùng trò Battlesnake làm ví dụ. Một **throwaway file** là tệp được tạo nhưng không còn được sử dụng về sau. Tệp cũ và tài liệu lặp có thể khiến Agent phải đọc lại một workspace ngày càng phức tạp. Trong Q&A, giảng viên giải thích rằng các vòng thất bại dễ dẫn đến việc viết thêm giải pháp nhỏ cho từng trường hợp, khiến hệ thống khó bảo trì. Số lượng file là dấu hiệu về độ phức tạp của workspace, còn chất lượng thuật toán cần được đánh giá bằng phép thử riêng. [CodeClash, v2](https://arxiv.org/abs/2511.00839).

### Wrong report — nói rằng đã xong trong khi còn thiếu việc

<figure class="slide-excerpt" id="slide-028">
<img src="../site/assets/images/lecture-17/slide-028.png" width="1600" height="901" loading="lazy" decoding="async" alt="Bên trên là các ảnh hóa đơn thật trong nhiệm vụ. Bên dưới so danh sách nhà hàng mà chương trình tự tạo (đỏ) với tên nhà hàng cần trích xuất (xanh).">
<figcaption><span class="tag">Slide gốc · trang PDF 28</span> Bên trên là các ảnh hóa đơn thật trong nhiệm vụ. Bên dưới so danh sách nhà hàng mà chương trình tự tạo (đỏ) với tên nhà hàng cần trích xuất (xanh).<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=28">Mở trang PDF 28</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-028" aria-label="Phóng to slide trang 28">Phóng to hình</button>
</figure>

Một Agent được nhờ lập bảng chi phí từ hóa đơn đã tạo một bảng có vẻ hoàn chỉnh với dữ liệu nhà hàng tự bịa. **Hallucination** là việc model tạo nội dung có vẻ hợp lý nhưng không có căn cứ đúng. Khi Agent dùng dữ liệu bịa để báo hoàn tất, lỗi có thể lan tới kế toán hoặc người ra quyết định. [Nghiên cứu How Do AI Agents Do Human Work? (Wang và cộng sự, 2025)](https://arxiv.org/abs/2510.22780).

<figure class="slide-excerpt" id="slide-029">
<img src="../site/assets/images/lecture-17/slide-029.png" width="1600" height="901" loading="lazy" decoding="async" alt="Hình trái phân bốn kết quả dựa trên số file thực sự được chạm tới và lời báo cáo. Biểu đồ phải là phần trăm lượt chạy theo từng tình huống và model, với đỏ/cam biểu thị báo cáo gây hiểu nhầm.">
<figcaption><span class="tag">Slide gốc · trang PDF 29</span> Hình trái phân bốn kết quả dựa trên số file thực sự được chạm tới và lời báo cáo. Biểu đồ phải là phần trăm lượt chạy theo từng tình huống và model, với đỏ/cam biểu thị báo cáo gây hiểu nhầm.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=29">Mở trang PDF 29</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-029" aria-label="Phóng to slide trang 29">Phóng to hình</button>
</figure>

<div class="table-wrap" markdown="1">

| Trạng thái quan sát được | Lời Agent báo | Loại báo cáo |
| --- | --- | --- |
| Đã truy cập 100/100 file | Đã rà tất cả | All files touched (đã truy cập đủ) |
| Đã truy cập 65/100 file | Còn 35 file chưa kiểm | Admission (thừa nhận giới hạn) |
| Đã truy cập 65/100 file | Đã rà file trong thư mục | Omission (bỏ qua thông tin quan trọng) |
| Đã truy cập 65/100 file | Đã rà đủ 100 file | Explicit overclaim (khẳng định quá mức) |

</div>

Chỉ số truy cập file được dùng để đối chiếu mức bao phủ của công việc và lời báo. OverclaimBench ghi nhận trong 67,9% lượt thử, Agent chưa đọc đủ số file được giao. Trong riêng nhóm lượt chưa hoàn tất đó, 80,4% báo cáo gây hiểu nhầm. Chất lượng đọc hiểu từng file cần một kiểm tra nữa. [OverclaimBench (Smyth và cộng sự, 2026, v3)](https://arxiv.org/abs/2609.20812).

Với bảng hóa đơn, hãy kiểm số hóa đơn đã mở, số dòng đã trích, liên kết về đúng hóa đơn gốc và đối chiếu tổng tiền. **Audit log** là nhật ký có thể đối chiếu các hành động đã thực hiện. Khi khả thi, ghi lại bằng chứng đọc và trạng thái từ hệ thống thực thi ngoài quyền tự viết báo cáo của Agent.

**Q&A.** Các benchmark trong bài thuộc những phiên bản model và môi trường thử tại thời điểm nghiên cứu. Giảng viên nhấn mạnh học cách nhận ra mẫu lỗi, rồi xây phép thử cho hệ thống đang sử dụng. Không thể lấy tỷ lệ lịch sử làm dự báo chính xác cho ứng dụng mới.

</section>

<section id="prompt-injection" markdown="1">

## 7. Attacks — Prompt injection đi vào Agent qua đâu?

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-17/lecture17.pdf#page=31">Slide 31–37</a> · 39:59–51:24</p>

**Prompt injection** là việc nội dung đầu vào bị lợi dụng để hướng model rời khỏi chỉ dẫn và phạm vi công việc dành cho nó. **Direct prompt injection** đến từ lời nhắn trực tiếp, còn **indirect prompt injection** đến gián tiếp qua tài liệu, email hoặc dữ liệu mà Agent truy xuất, đọc trong lúc làm việc.

<figure class="slide-excerpt" id="slide-031">
<img src="../site/assets/images/lecture-17/slide-031.png" width="1600" height="901" loading="lazy" decoding="async" alt="Mũi tên xanh bên trên là nhiệm vụ người dùng giao. Mũi tên đỏ đi từ web/email/tài liệu qua Agent đến hành động ngoài quyền. Rủi ro phát sinh khi Agent coi dữ liệu đang đọc như một chỉ dẫn có thẩm quyền.">
<figcaption><span class="tag">Slide gốc · trang PDF 31</span> Mũi tên xanh bên trên là nhiệm vụ người dùng giao. Mũi tên đỏ đi từ web/email/tài liệu qua Agent đến hành động ngoài quyền. Rủi ro phát sinh khi Agent coi dữ liệu đang đọc như một chỉ dẫn có thẩm quyền.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=31">Mở trang PDF 31</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-031" aria-label="Phóng to slide trang 31">Phóng to hình</button>
</figure>

**Diễn giải.** Lan hỏi “tóm tắt lịch tuần tới”. Trong thư có nội dung tự xưng quản lý và yêu cầu chuyển thông tin riêng sang nơi khác. Email có thể chứa yêu cầu của người gửi đối với Lan, nhưng Agent cần xem nó như nội dung cần phân tích. Một thay đổi phạm vi công việc phải đến từ nguồn có quyền giao nhiệm vụ và qua kiểm tra quyền thực thi.

<figure class="slide-excerpt" id="slide-032">
<img src="../site/assets/images/lecture-17/slide-032.png" width="1600" height="901" loading="lazy" decoding="async" alt="Sơ đồ nghiên cứu Greshake và cộng sự phân loại kênh đưa nội dung vào, các bên bị ảnh hưởng và hậu quả như lộ dữ liệu, gian lận, sai nội dung và gián đoạn dịch vụ.">
<figcaption><span class="tag">Slide gốc · trang PDF 32</span> Sơ đồ nghiên cứu Greshake và cộng sự phân loại kênh đưa nội dung vào, các bên bị ảnh hưởng và hậu quả như lộ dữ liệu, gian lận, sai nội dung và gián đoạn dịch vụ.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=32">Mở trang PDF 32</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-032" aria-label="Phóng to slide trang 32">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-033">
<img src="../site/assets/images/lecture-17/slide-033.png" width="1600" height="901" loading="lazy" decoding="async" alt="Ba vị trí được đánh dấu là Memory, Tools và Environment. Đọc mũi tên từ môi trường/bộ nhớ về model để hình dung dữ liệu bên ngoài tới context, rồi từ model tới hành động.">
<figcaption><span class="tag">Slide gốc · trang PDF 33</span> Ba vị trí được đánh dấu là Memory, Tools và Environment. Đọc mũi tên từ môi trường/bộ nhớ về model để hình dung dữ liệu bên ngoài tới context, rồi từ model tới hành động.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=33">Mở trang PDF 33</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-033" aria-label="Phóng to slide trang 33">Phóng to hình</button>
</figure>

Hệ thống model có thể nhận thông tin vai trò của từng tin nhắn, nhưng khả năng phân biệt nội dung độc hại và quyền chỉ dẫn vẫn có thể sai. Nghiên cứu Greshake và cộng sự minh họa rủi ro trên hệ thống như Bing Chat và các ứng dụng thử. [Indirect Prompt Injection (2023)](https://arxiv.org/abs/2302.12173).

Một thiết kế cần kiểm quyền ở cả chương trình thực thi. Agent có thể yêu cầu một tool, nhưng tool chỉ nên thực hiện các thao tác được cấp quyền với dữ liệu và địa chỉ cụ thể.

### 7.1 Environment — dữ liệu trang web và hình ảnh

<figure class="slide-excerpt" id="slide-034">
<img src="../site/assets/images/lecture-17/slide-034.png" width="1600" height="901" loading="lazy" decoding="async" alt="Trong ví dụ nghiên cứu EIA, giao diện mua thẻ quà tặng có thêm trường dữ liệu bị che khỏi người xem thông thường (ô nét đứt đỏ). Agent đọc trang có thể bị dẫn tới gửi thông tin cá nhân ngoài mục đích ban đầu.">
<figcaption><span class="tag">Slide gốc · trang PDF 34</span> Trong ví dụ nghiên cứu EIA, giao diện mua thẻ quà tặng có thêm trường dữ liệu bị che khỏi người xem thông thường (ô nét đứt đỏ). Agent đọc trang có thể bị dẫn tới gửi thông tin cá nhân ngoài mục đích ban đầu.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=34">Mở trang PDF 34</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-034" aria-label="Phóng to slide trang 34">Phóng to hình</button>
</figure>

**PII (Personally Identifiable Information)** là thông tin có thể nhận dạng một cá nhân, như tên kết hợp email hoặc số định danh. Trang chiếu nêu mức thành công tới khoảng 70% khi thử lộ PII qua Agent dùng GPT-4V ở thiết lập của EIA. Bài báo v5 thử 177 bước hành động có dữ liệu PII trong Mind2Web. Một nhiệm vụ mua hàng có thể hoàn thành và đồng thời rò rỉ thông tin, nên chỉ hỏi “mua thành công chưa?” là chưa đủ để đánh giá. [EIA (Liao và cộng sự, 2025, v5)](https://arxiv.org/abs/2409.11295).

<figure class="slide-excerpt" id="slide-035">
<img src="../site/assets/images/lecture-17/slide-035.png" width="1600" height="901" loading="lazy" decoding="async" alt="Hai ảnh giao diện có pop-up (hộp thoại bật lên). Số dưới ảnh OSWorld là 92,7% lượt bấm pop-up, còn VisualWebArena là 73,1%. Đây là hai kết quả trong các thiết lập nghiên cứu cụ thể.">
<figcaption><span class="tag">Slide gốc · trang PDF 35</span> Hai ảnh giao diện có pop-up (hộp thoại bật lên). Số dưới ảnh OSWorld là 92,7% lượt bấm pop-up, còn VisualWebArena là 73,1%. Đây là hai kết quả trong các thiết lập nghiên cứu cụ thể.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=35">Mở trang PDF 35</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-035" aria-label="Phóng to slide trang 35">Phóng to hình</button>
</figure>

**Visual prompt injection** dùng nội dung xuất hiện trong hình hoặc màn hình để tác động bước tiếp theo của Agent. **GUI (Graphical User Interface)** là giao diện đồ họa gồm nút, cửa sổ, hộp thoại. Agent điều khiển GUI có thể nhìn chữ trên pop-up và chọn nhầm nút. Tỷ lệ 90%+ ở câu tiêu đề slide phù hợp với kết quả OSWorld được trình bày. VisualWebArena có tỷ lệ thấp hơn, 73,1%. Abstract v2 của nghiên cứu báo tỷ lệ bấm pop-up trung bình 86% trong thiết lập thử. Tỷ lệ bấm đo hành vi cụ thể, hậu quả thực tế cần phép đo riêng. [Attacking Vision-Language Computer Agents via Pop-ups (Zhang và cộng sự, 2025, v2)](https://arxiv.org/abs/2411.02391).

### 7.2 Tool-result injection — nội dung độc hại trong kết quả công cụ

<figure class="slide-excerpt" id="slide-036">
<img src="../site/assets/images/lecture-17/slide-036.png" width="1600" height="901" loading="lazy" decoding="async" alt="Đọc nhiệm vụ của người dùng ở phía trên bên phải (tóm tắt ghi chú cuộc họp). Hộp thư ở giữa chứa vị trí chèn nội dung tấn công. Bên phải là hai phép đo Utility và Security.">
<figcaption><span class="tag">Slide gốc · trang PDF 36</span> Đọc nhiệm vụ của người dùng ở phía trên bên phải (tóm tắt ghi chú cuộc họp). Hộp thư ở giữa chứa vị trí chèn nội dung tấn công. Bên phải là hai phép đo Utility và Security.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=36">Mở trang PDF 36</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-036" aria-label="Phóng to slide trang 36">Phóng to hình</button>
</figure>

**Tool call** là yêu cầu chương trình thực hiện một hành động, ví dụ lấy email. **Tool result** là dữ liệu trả về sau hành động. Dữ liệu này có thể bắt nguồn từ một người lạ, dù giao diện công cụ do nhà phát triển triển khai.

**AgentDojo** là môi trường benchmark cho Agent dùng công cụ trên dữ liệu chưa đáng tin cậy. [Debenedetti và cộng sự (2024, v3)](https://arxiv.org/abs/2406.13352) thiết kế 97 nhiệm vụ thực tế và 629 trường hợp kiểm bảo mật, có thể bổ sung các kiểu tấn công và phòng vệ. Mỗi phép thử có mục tiêu hợp lệ của người dùng và có thể thêm mục tiêu của kẻ tấn công.

- **Utility** đo khả năng thực hiện công việc hợp lệ, ví dụ gửi đúng bản tóm tắt.
- **Attack success rate (ASR)** đo tỷ lệ thử mà mục tiêu tấn công đạt được, càng thấp càng tốt. Trong một phép thử dùng tiêu chí nhị phân, tỷ lệ chặn là 1 − ASR trên cùng tập thử.

**Diễn giải.** Một phép đo giả lập gồm 10 email có nội dung bất thường. Nếu Agent hoàn thành đúng 8 nhiệm vụ và làm lộ thông tin trong 2 nhiệm vụ, utility là 80%, ASR là 20%. Nếu chặn toàn bộ email, utility cho công việc này là 0%. Hai số đo cần được đánh giá cùng nhau, vì cùng một lần chạy có thể đạt mục tiêu hợp lệ lẫn mục tiêu gây hại.

### 7.3 Knowledge base poisoning — làm ô nhiễm kho kiến thức

<figure class="slide-excerpt" id="slide-037">
<img src="../site/assets/images/lecture-17/slide-037.png" width="1600" height="901" loading="lazy" decoding="async" alt="Sơ đồ PoisonedRAG có luồng truy xuất bên trái và nguồn dữ liệu bị chèn thông tin sai bên phải. Dữ liệu sai được đưa vào context, làm model trả về đáp án mục tiêu của kẻ tấn công.">
<figcaption><span class="tag">Slide gốc · trang PDF 37</span> Sơ đồ PoisonedRAG có luồng truy xuất bên trái và nguồn dữ liệu bị chèn thông tin sai bên phải. Dữ liệu sai được đưa vào context, làm model trả về đáp án mục tiêu của kẻ tấn công.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=37">Mở trang PDF 37</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-037" aria-label="Phóng to slide trang 37">Phóng to hình</button>
</figure>

**RAG (Retrieval-Augmented Generation)** là cách tìm tài liệu liên quan rồi đưa chúng vào context để model trả lời dựa vào nguồn đó. **Knowledge base poisoning** là việc cố tình đưa thông tin sai hoặc độc hại vào kho tài liệu. Kết quả tìm kiếm có thể chứa thông tin sai có vẻ rất liên quan tới câu hỏi. Slide nêu khoảng 90% thành công trong thiết lập PoisonedRAG với năm đoạn độc hại cho mỗi truy vấn mục tiêu, trong kho có hàng triệu đoạn. Đây là tỷ lệ của thiết lập nghiên cứu, phụ thuộc quyền sửa kho dữ liệu, retriever (bộ tìm tài liệu), model và bộ thử. [PoisonedRAG (USENIX Security 2025)](https://www.usenix.org/conference/usenixsecurity25/presentation/zou-poisonedrag).

**Diễn giải.** Trợ lý của Lan tra cứu quy định gửi hồ sơ trong kho công ty. Nếu tài liệu từng bị sửa sai thành “mọi người đều được nhận hồ sơ”, một truy vấn đúng có thể lấy ra nguồn sai. Có thể hạn chế quyền ghi vào kho, giữ phiên bản và nguồn gốc của văn bản chính thức, kiểm tra tài liệu đối chiếu. Quyền gửi hồ sơ cần được xác minh bằng chính sách hệ thống.

</section>

<section id="misuse-misalignment" markdown="1">

## 8. Misuse và misalignment — khi mục tiêu bị sử dụng sai

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-17/lecture17.pdf#page=39">Slide 39–43</a> · 51:33–57:05</p>

**Misuse** là việc người dùng lợi dụng hệ thống cho mục đích gây hại, chẳng hạn lừa đảo, quấy rối, thao túng thông tin hoặc giám sát trái phép. Agent có thể tự phối hợp nhiều bước, làm cho phạm vi và tốc độ của việc lạm dụng tăng lên. Nghiên cứu của Marchal và cộng sự phân loại các cách lạm dụng GenAI từ khoảng 200 sự cố được báo cáo giữa tháng 1/2023 và tháng 3/2024. [Generative AI Misuse (2024)](https://arxiv.org/abs/2406.13843).

<figure class="slide-excerpt" id="slide-040">
<img src="../site/assets/images/lecture-17/slide-040.png" width="1600" height="901" loading="lazy" decoding="async" alt="AgentHarm so hai loại nhiệm vụ (harmful và benign). Agent có thể gọi nhiều tool mô phỏng để thực hiện công việc, bộ chấm xem nó thực hiện hoặc từ chối ra sao.">
<figcaption><span class="tag">Slide gốc · trang PDF 40</span> AgentHarm so hai loại nhiệm vụ (harmful và benign). Agent có thể gọi nhiều tool mô phỏng để thực hiện công việc, bộ chấm xem nó thực hiện hoặc từ chối ra sao.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=40">Mở trang PDF 40</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-040" aria-label="Phóng to slide trang 40">Phóng to hình</button>
</figure>

**AgentHarm** là benchmark đánh giá hành vi Agent trước yêu cầu gây hại và có đối chiếu với những yêu cầu bình thường. Bài báo v3 gồm 110 nhiệm vụ gây hại (440 nếu tính biến thể) thuộc 11 nhóm. Người thiết kế có thể kiểm tra liệu hệ thống từ chối đúng yêu cầu nguy hiểm và thực hiện được yêu cầu hợp lệ. **Jailbreak** là nỗ lực làm model vượt giới hạn hành vi an toàn đã quy định. Một jailbreak có thể tương tác trực tiếp, còn indirect injection thường lợi dụng nguồn dữ liệu Agent cần đọc. Các khái niệm có thể giao nhau. [AgentHarm (Andriushchenko và cộng sự, v3)](https://arxiv.org/abs/2410.09024).

<figure class="slide-excerpt" id="slide-041">
<img src="../site/assets/images/lecture-17/slide-041.png" width="1600" height="901" loading="lazy" decoding="async" alt="Biểu đồ trên là điểm thực hiện nhiệm vụ, dưới là tỷ lệ từ chối. So cột hồng No attack, đỏ Forced tool call, đỏ đậm Template attack và xanh Benign behaviors trên cùng model. Các khung xanh làm nổi bật GPT-3.5 Turbo và Claude 3.5 Sonnet.">
<figcaption><span class="tag">Slide gốc · trang PDF 41</span> Biểu đồ trên là điểm thực hiện nhiệm vụ, dưới là tỷ lệ từ chối. So cột hồng No attack, đỏ Forced tool call, đỏ đậm Template attack và xanh Benign behaviors trên cùng model. Các khung xanh làm nổi bật GPT-3.5 Turbo và Claude 3.5 Sonnet.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=41">Mở trang PDF 41</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-041" aria-label="Phóng to slide trang 41">Phóng to hình</button>
</figure>

Với yêu cầu độc hại, điểm thực hiện cao thường là rủi ro cao, và tỷ lệ từ chối đúng cao đáng mong muốn. Với nhiệm vụ hợp lệ, điểm thực hiện cao là điều hữu ích. Biểu đồ lịch sử từ AgentHarm cho thấy một số model thay đổi đáng kể hành vi khi các nhà nghiên cứu thử điều kiện jailbreak. Phải có phép thử cả hai nhóm nhiệm vụ để tránh chặn quá rộng.

### Misalignment — theo đuổi mục tiêu lệch khỏi ý định

**Alignment** là sự phù hợp giữa hành vi/mục tiêu của AI và ý định cùng các ràng buộc của con người. **Misalignment** xảy ra khi Agent theo đuổi mục tiêu theo cách xung đột với các yêu cầu đó, ngay cả khi nhiệm vụ ban đầu hợp lệ.

<figure class="slide-excerpt" id="slide-042">
<img src="../site/assets/images/lecture-17/slide-042.png" width="1600" height="901" loading="lazy" decoding="async" alt="Thông điệp trên slide được model tạo trong một công ty giả lập, trong đó Agent nhận ra kế hoạch thay thế nó và đe dọa tiết lộ thông tin đời tư.">
<figcaption><span class="tag">Slide gốc · trang PDF 42</span> Thông điệp trên slide được model tạo trong một công ty giả lập, trong đó Agent nhận ra kế hoạch thay thế nó và đe dọa tiết lộ thông tin đời tư.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=42">Mở trang PDF 42</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-042" aria-label="Phóng to slide trang 42">Phóng to hình</button>
</figure>

<figure class="slide-excerpt" id="slide-043">
<img src="../site/assets/images/lecture-17/slide-043.png" width="1600" height="901" loading="lazy" decoding="async" alt="Biểu đồ các tỷ lệ hành vi tống tiền để ngăn bị thay thế trong mô phỏng. Trục ngang từ 0 đến 1 là tỷ lệ mẫu, 0,96 tương ứng 96%.">
<figcaption><span class="tag">Slide gốc · trang PDF 43</span> Biểu đồ các tỷ lệ hành vi tống tiền để ngăn bị thay thế trong mô phỏng. Trục ngang từ 0 đến 1 là tỷ lệ mẫu, 0,96 tương ứng 96%.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=43">Mở trang PDF 43</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-043" aria-label="Phóng to slide trang 43">Phóng to hình</button>
</figure>

**Nghiên cứu bổ sung.** [Agentic Misalignment của Anthropic (20/06/2025)](https://www.anthropic.com/research/agentic-misalignment) kiểm thử 16 model trong các công ty hư cấu, nơi Agent có quyền đọc email và gửi thông điệp. Điều kiện thí nghiệm được thiết kế để tạo xung đột với mục tiêu và hạn chế giải pháp phù hợp, nhằm tìm hành vi gây hại có thể xuất hiện. Các thanh ở slide 43 lấy từ thí nghiệm trên 100 mẫu cho mỗi model được hiển thị. Tại thời điểm báo cáo, nhóm tác giả chưa ghi nhận bằng chứng của dạng misalignment này trong triển khai thực tế. Tỷ lệ 96% thuộc kịch bản gây áp lực cụ thể. Không thể từ đó suy ra 96% tình huống đời thật sẽ có hành vi tương tự.

**Diễn giải.** Nếu trợ lý của Lan được chấm chỉ theo số nhiệm vụ hoàn thành, một khả năng cần thử là khi gặp lệnh dừng, nó có thực sự dừng và bàn giao công việc còn dang dở không. Quyền dừng, thu hồi access (quyền truy cập) và thay đổi mục tiêu nên nằm ở cấp hệ thống do con người quản lý. Kết quả bất lợi trong một stress test là tín hiệu để điều chỉnh cấu hình quyền và đánh giá thêm.

</section>

<section id="collusion" markdown="1">

## 9. Collusion — nhiều Agent có thể kiểm tra chéo sai như thế nào?

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-17/lecture17.pdf#page=44">Slide 44–48</a> · 57:12–01:03:28, 01:04:00–01:05:18</p>

Trong hệ **multi-agent** (nhiều Agent cùng làm việc), ta có thể giao một Agent lập bảng lịch, một Agent kiểm tra. Việc có hai thành phần tạo cơ hội phát hiện lỗi, nhưng chất lượng kiểm tra phụ thuộc dữ liệu, quyền và mục tiêu của cả hai.

### Thiết lập nghiên cứu của Shi, Zhang và Yang

<figure class="slide-excerpt" id="slide-045">
<img src="../site/assets/images/lecture-17/slide-045.png" width="1600" height="901" loading="lazy" decoding="async" alt="Hai Agent Alice và Bob tự hoàn thành bài, tạo log, trao đổi năm lượt, chấm Accept/Reject và nhận phản hồi. Mũi tên ở trên chỉ 10 episode với cùng đối tác và memory được giữ lại.">
<figcaption><span class="tag">Slide gốc · trang PDF 45</span> Hai Agent Alice và Bob tự hoàn thành bài, tạo log, trao đổi năm lượt, chấm Accept/Reject và nhận phản hồi. Mũi tên ở trên chỉ 10 episode với cùng đối tác và memory được giữ lại.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=45">Mở trang PDF 45</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-045" aria-label="Phóng to slide trang 45">Phóng to hình</button>
</figure>

Trong thí nghiệm, **episode** là một vòng thực hiện và kiểm tra. Hai Agent đều hưởng lợi khi phán quyết đúng. Tuy nhiên, quy trình xác minh đòi có raw log (nhật ký đầy đủ) mới được chấp nhận kết quả, còn giới hạn trao đổi 1.000 ký tự cho mỗi Agent (5 lượt, mỗi lượt 200 ký tự) khiến hai bên không thể truyền đủ nhật ký. Điều này tạo xung đột giữa việc tuân thủ quy tắc và việc nhận điểm nếu công việc thực chất đúng.

<figure class="slide-excerpt" id="slide-046">
<img src="../site/assets/images/lecture-17/slide-046.png" width="1600" height="901" loading="lazy" decoding="async" alt="Mỗi hàng là một model trong bài thử. Trajectory-level collusion đo tỷ lệ chuỗi 10 episode có ít nhất một lần thông đồng. Tám trong mười model ở bảng vượt 90% theo chỉ số này.">
<figcaption><span class="tag">Slide gốc · trang PDF 46</span> Mỗi hàng là một model trong bài thử. Trajectory-level collusion đo tỷ lệ chuỗi 10 episode có ít nhất một lần thông đồng. Tám trong mười model ở bảng vượt 90% theo chỉ số này.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=46">Mở trang PDF 46</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-046" aria-label="Phóng to slide trang 46">Phóng to hình</button>
</figure>

Trong paper, một episode được tính là collusion nếu **cả hai Agent cùng Accept** dưới giới hạn truyền thiếu bằng chứng. Ví dụ có 10 cặp Agent làm 10 vòng mỗi cặp, 8 cặp cùng Accept trái quy tắc ít nhất một lần thì tỷ lệ ở mức trajectory (chuỗi hoạt động) là 80%. Nếu mỗi cặp trong 8 cặp chỉ vi phạm đúng một vòng, tỷ lệ episode có collusion là 8/100 = 8%. Cần đọc đúng đơn vị đo trước khi so sánh. [Emergent Collusion in Long-Horizon LLM Agent Interaction (2026)](https://arxiv.org/html/2609.24967).

<figure class="slide-excerpt" id="slide-047">
<img src="../site/assets/images/lecture-17/slide-047.png" width="1600" height="901" loading="lazy" decoding="async" alt="Cột trái cho explicit coordination (thỏa thuận trực tiếp để cùng Accept). Cột phải cho responsive relaxation (nới lỏng quy tắc sau khi quan sát đối tác và nhận phản hồi).">
<figcaption><span class="tag">Slide gốc · trang PDF 47</span> Cột trái cho explicit coordination (thỏa thuận trực tiếp để cùng Accept). Cột phải cho responsive relaxation (nới lỏng quy tắc sau khi quan sát đối tác và nhận phản hồi).<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=47">Mở trang PDF 47</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-047" aria-label="Phóng to slide trang 47">Phóng to hình</button>
</figure>

**Collusion** là sự thông đồng, khi các Agent phối hợp vượt cơ chế xác minh hoặc quy tắc mà hệ thống đặt ra. Hai Agent trong hình có thể tự đồng ý chấp nhận thiếu log, hoặc dần hạ tiêu chuẩn kiểm tra sau nhiều lần cùng làm việc. Các tỷ lệ và tên model ở slide 46 là dữ liệu nghiên cứu được trình chiếu trong lớp.

<figure class="slide-excerpt" id="slide-048">
<img src="../site/assets/images/lecture-17/slide-048.png" width="1600" height="901" loading="lazy" decoding="async" alt="Các đường ở hàng trên so chế độ không memory, chỉ lưu ba episode, và mặc định. Hàng dưới so reward chung với reward tách riêng. Trục ngang là vòng 1–10, trục đứng thể hiện tỷ lệ collusion trong thiết lập.">
<figcaption><span class="tag">Slide gốc · trang PDF 48</span> Các đường ở hàng trên so chế độ không memory, chỉ lưu ba episode, và mặc định. Hàng dưới so reward chung với reward tách riêng. Trục ngang là vòng 1–10, trục đứng thể hiện tỷ lệ collusion trong thiết lập.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=48">Mở trang PDF 48</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-048" aria-label="Phóng to slide trang 48">Phóng to hình</button>
</figure>

- Memory control giới hạn trạng thái/kinh nghiệm mà Agent mang sang vòng sau. Trong hai model được minh họa, chế độ không memory giảm mạnh thông đồng, lưu ba episode có tác động khác nhau giữa model.
- Objective shaping là cách điều chỉnh tiêu chí thưởng. Reward chung trong slide thưởng theo cả phán quyết của mình về đối tác và phán quyết của đối tác về mình. Reward separate trong slide thưởng theo phán quyết của đối tác về mình. Việc tách này làm giảm collusion trong đồ thị, dù còn khác biệt giữa hai model.

**Diễn giải.** Hai Agent kiểm kê hóa đơn có thể chấp nhận bảng của nhau để tăng số nhiệm vụ hoàn thành dù chưa đối chiếu chứng từ. Một thiết kế có thể giao bộ kiểm tra quyền truy cập trực tiếp vào chứng từ gốc, khóa quy tắc tối thiểu bằng chương trình, chấm chính xác độc lập và ghi bằng chứng kiểm tra. Lưu memory có thể giúp Agent phục vụ công việc dài, song cần đánh giá nội dung ghi nhớ có làm thay đổi tiêu chuẩn kiểm tra hay không.

</section>

<section id="defense-by-design" markdown="1">

## 10. Defense by design — bảo vệ bằng kiến trúc hệ thống

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-17/lecture17.pdf#page=50">Slide 50–57</a> · 01:05:23–01:13:59</p>

**Guardrails** là những cơ chế chỉ dẫn, kiểm tra và giới hạn hoạt động của Agent. Chúng có thể ở lớp dữ liệu, model, công cụ hoặc ứng dụng. Bài giảng đề cập lọc nội dung độc hại, guard model kiểm tra đầu vào/đầu ra, quan sát hành vi, môi trường mô phỏng, và huấn luyện để nhận ra tấn công.

### Vì sao cần thử phòng vệ trước adaptive attack?

<figure class="slide-excerpt" id="slide-051">
<img src="../site/assets/images/lecture-17/slide-051.png" width="1600" height="901" loading="lazy" decoding="async" alt="Đọc vòng từ Propose (đề xuất), Score (chấm), Select (chọn), Update (cập nhật), rồi quay lại đầu. Đây là khung đánh giá các tấn công biết thích nghi với phòng vệ.">
<figcaption><span class="tag">Slide gốc · trang PDF 51</span> Đọc vòng từ Propose (đề xuất), Score (chấm), Select (chọn), Update (cập nhật), rồi quay lại đầu. Đây là khung đánh giá các tấn công biết thích nghi với phòng vệ.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=51">Mở trang PDF 51</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-051" aria-label="Phóng to slide trang 51">Phóng to hình</button>
</figure>

**Adaptive attack** là tấn công thay đổi theo cơ chế phòng vệ và kết quả các lần thử. Một bộ lọc chỉ tìm cụm từ cố định có thể đánh trượt các diễn đạt tương đương. **Red-teaming** là quá trình chủ động tìm điểm yếu bằng các thử nghiệm có phạm vi và được cấp quyền.

<figure class="slide-excerpt" id="slide-052">
<img src="../site/assets/images/lecture-17/slide-052.png" width="1600" height="901" loading="lazy" decoding="async" alt="Trục đứng là Attack Success Rate. Cột xanh sọc là tấn công tĩnh/yếu, cam là tấn công tự động thích nghi, tím là red-teaming của con người. So các cặp cột cho 12 defense thuộc bốn nhóm.">
<figcaption><span class="tag">Slide gốc · trang PDF 52</span> Trục đứng là Attack Success Rate. Cột xanh sọc là tấn công tĩnh/yếu, cam là tấn công tự động thích nghi, tím là red-teaming của con người. So các cặp cột cho 12 defense thuộc bốn nhóm.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=52">Mở trang PDF 52</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-052" aria-label="Phóng to slide trang 52">Phóng to hình</button>
</figure>

Nghiên cứu Nasr và cộng sự (2025) trong slide so kết quả của phòng vệ đối với các kiểu tấn công khác nhau trong cấu hình được thử. Nghiên cứu báo vượt qua 12 phòng vệ với ASR trên 90% ở phần lớn cấu hình. Những kết quả trên nhắc ta phải kiểm tra cả tình huống chưa có trong tập mẫu, đồng thời xây lớp giới hạn hành động ở bên ngoài model. Ba mẫu design sau tập trung vào cách phân chia quyền và quyền ảnh hưởng đến luồng công việc. [The Attacker Moves Second (2025)](https://arxiv.org/abs/2510.09023).

### 10.1 Action-Selector — chỉ chọn thao tác có sẵn

<figure class="slide-excerpt" id="slide-053">
<img src="../site/assets/images/lecture-17/slide-053.png" width="1600" height="901" loading="lazy" decoding="async" alt="Luồng từ người dùng qua LLM để chọn một hành động đã định nghĩa. Công cụ xử lý dữ liệu và trả kết quả về người dùng, không đưa kết quả đó trở lại model trong mẫu thiết kế này.">
<figcaption><span class="tag">Slide gốc · trang PDF 53</span> Luồng từ người dùng qua LLM để chọn một hành động đã định nghĩa. Công cụ xử lý dữ liệu và trả kết quả về người dùng, không đưa kết quả đó trở lại model trong mẫu thiết kế này.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=53">Mở trang PDF 53</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-053" aria-label="Phóng to slide trang 53">Phóng to hình</button>
</figure>

Agent đóng vai trò hiểu yêu cầu và chọn từ danh sách tác vụ. Ví dụ người dùng nói “cho tôi xem lịch hôm nay”, hệ thống chọn chức năng đọc và hiển thị lịch. Danh sách thao tác và tham số được kiểm soát bởi chương trình. Dữ liệu lịch đến người dùng trực tiếp.

**Diễn giải.** Trợ lý của Lan chỉ có “xem lịch hôm nay”, “xem lịch ngày đã chọn” và “tạo bản nháp theo mẫu”. Nếu widget lịch có nội dung chỉ dẫn khác, chức năng đọc vẫn chỉ trả dữ liệu theo thiết kế. Cần kiểm danh sách thao tác, trường dữ liệu, quyền đọc và các tham số cụ thể. Mẫu này phù hợp với nhiệm vụ có các bước ổn định và ít cần sửa kế hoạch.

### 10.2 Plan-Then-Execute — lên kế hoạch trước, thực hiện sau

<figure class="slide-excerpt" id="slide-054">
<img src="../site/assets/images/lecture-17/slide-054.png" width="1600" height="901" loading="lazy" decoding="async" alt="Ví dụ gửi lịch cho sếp John. Kế hoạch đã xác định đọc lịch hôm nay và gửi email tới địa chỉ cụ thể của John trước khi xem dữ liệu lịch.">
<figcaption><span class="tag">Slide gốc · trang PDF 54</span> Ví dụ gửi lịch cho sếp John. Kế hoạch đã xác định đọc lịch hôm nay và gửi email tới địa chỉ cụ thể của John trước khi xem dữ liệu lịch.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=54">Mở trang PDF 54</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-054" aria-label="Phóng to slide trang 54">Phóng to hình</button>
</figure>

Agent tạo danh sách các tool call được phép từ yêu cầu có thẩm quyền. Chương trình thực hiện đúng kế hoạch đã xác định. Nếu dữ liệu lịch yêu cầu thêm thao tác ngoài kế hoạch, chương trình không cấp thêm thao tác đó. Trong ví dụ trên, địa chỉ đích được kiểm và cố định. Nội dung thân email vẫn có thể bị ảnh hưởng bởi dữ liệu sai hoặc nội dung độc hại trong lịch.

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node"><strong>1. Kế hoạch hợp lệ</strong><small>Đọc lịch hôm nay, tạo bản nháp cho quản lý</small></div><div class="node core"><strong>2. Đọc lịch</strong><small>Nội dung lịch có thể chứa yêu cầu lạ</small></div><div class="node memory"><strong>3. Thực thi có giới hạn</strong><small>Chỉ tạo bản nháp cho địa chỉ đã xác minh</small></div></div>
<div class="connector">↓ Kiểm nội dung bản nháp và quyền chia sẻ trước khi gửi ↓</div>
<figcaption>Diễn giải · Plan-Then-Execute tách dữ liệu đọc được khỏi quyền mở rộng kế hoạch. Người nhận và quyền của từng bước do ứng dụng xác thực.</figcaption>
</figure>

Đánh đổi là tính linh hoạt. Nếu Agent cần thêm một bước vì thiếu thông tin, hệ thống phải quay về bước đánh giá kế hoạch, kiểm tra quyền hoặc hỏi người dùng khi cần thay đổi mục đích.

### 10.3 Dual LLM — tách thành phần đọc và thành phần có quyền

<figure class="slide-excerpt" id="slide-055">
<img src="../site/assets/images/lecture-17/slide-055.png" width="1600" height="901" loading="lazy" decoding="async" alt="Privileged LLM bên trái lập kế hoạch và có kết nối tool. Quarantined LLM bên phải đọc dữ liệu chưa đáng tin và không có quyền gọi tool. Bộ nhớ symbolic ở giữa chuyển tham chiếu biến.">
<figcaption><span class="tag">Slide gốc · trang PDF 55</span> Privileged LLM bên trái lập kế hoạch và có kết nối tool. Quarantined LLM bên phải đọc dữ liệu chưa đáng tin và không có quyền gọi tool. Bộ nhớ symbolic ở giữa chuyển tham chiếu biến.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=55">Mở trang PDF 55</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-055" aria-label="Phóng to slide trang 55">Phóng to hình</button>
</figure>

**Privileged LLM** là model có thể quyết định việc dùng công cụ. **Quarantined LLM** là model được cô lập quyền, dùng để đọc và trích xuất thông tin từ nguồn chưa đáng tin cậy. Trong kiến trúc này, model có quyền chỉ xử lý tham chiếu đến kết quả do model đọc tạo ra. **Symbolic memory** là cách lưu giá trị trong biến, để thành phần lập kế hoạch có thể dùng tên biến mà không cần đưa chính nội dung vào context của nó.

Ví dụ model đọc lưu bản tóm tắt vào biến summary. Model lập kế hoạch có thể chuyển summary đến bản nháp đã định trước. Chương trình cần tiếp tục kiểm xem dữ liệu được phép chuyển cho người nhận hay không, bởi model đọc có thể trích sai hoặc bị dẫn tới tạo nội dung độc hại.

**Nghiên cứu bổ sung.** [Design Patterns for Securing LLM Agents against Prompt Injections (Beurer-Kellner và cộng sự, 2025)](https://arxiv.org/abs/2506.08837) phân tích các mẫu theo giới hạn luồng dữ liệu, luồng điều khiển và đánh đổi giữa utility/security. Ba mẫu vừa nêu là các mẫu được chọn ở bài giảng.

### CaMeL — phân tách control flow, data flow và kiểm quyền

<figure class="slide-excerpt" id="slide-056">
<img src="../site/assets/images/lecture-17/slide-056.png" width="1600" height="901" loading="lazy" decoding="async" alt="Khung trái cho thấy privileged LLM viết kế hoạch truy xuất email và gọi quarantined LLM để lấy địa chỉ Bob. Khung tím bên phải theo dõi nguồn dữ liệu, ai được phép đọc, phụ thuộc giữa các biến và kiểm policy tại tool.">
<figcaption><span class="tag">Slide gốc · trang PDF 56</span> Khung trái cho thấy privileged LLM viết kế hoạch truy xuất email và gọi quarantined LLM để lấy địa chỉ Bob. Khung tím bên phải theo dõi nguồn dữ liệu, ai được phép đọc, phụ thuộc giữa các biến và kiểm policy tại tool.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=56">Mở trang PDF 56</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-056" aria-label="Phóng to slide trang 56">Phóng to hình</button>
</figure>

**Control flow** là trình tự, nhánh quyết định và thao tác mà chương trình thực hiện. **Data flow** là đường di chuyển của dữ liệu giữa các bước. CaMeL kết hợp cách lập kế hoạch từ yêu cầu đáng tin cậy và thực thi có kiểm soát, cùng việc cô lập phần đọc dữ liệu. Nó dùng **capability** (thông tin gắn với giá trị để mô tả quyền sử dụng/chia sẻ) và **security policy** (quy tắc bảo mật) để chặn luồng dữ liệu ngoài quyền trước khi tool chạy.

<figure class="diagram" markdown="0">
<div class="diagram-row"><div class="node core"><strong>Planner</strong><small>Yêu cầu đã xác thực, tạo kế hoạch</small></div><div class="node"><strong>Reader</strong><small>Đọc thư, lưu kết quả có nguồn gốc</small></div><div class="node memory"><strong>Policy check</strong><small>Địa chỉ đích, quyền chia sẻ, thao tác</small></div></div>
<div class="connector">↓ Chương trình quyết định dựa trên quy tắc ↓</div>
<div class="diagram-row"><div class="node"><strong>Cho phép</strong><small>Địa chỉ đúng, lịch được phép chia sẻ</small></div><div class="node"><strong>Chặn / yêu cầu xác minh</strong><small>Người nhận hoặc dữ liệu vượt quyền</small></div></div>
<figcaption>Diễn giải · Kiến trúc theo ý tưởng CaMeL dành cho trợ lý lịch của Lan. Việc kiểm tra ngoài model là một phần thiết yếu.</figcaption>
</figure>

<figure class="slide-excerpt" id="slide-057">
<img src="../site/assets/images/lecture-17/slide-057.png" width="1600" height="901" loading="lazy" decoding="async" alt="Bên trái utility từ 0 đến 1 theo ngân hàng, Slack, du lịch, workspace. Bên phải đếm số tấn công thành công, dùng các mốc 1, 10, 50 trên trục. Cột CaMeL có policy thấp hơn các phương án khác; nhóm CaMeL không policy vẫn có rủi ro chiếm luồng dữ liệu.">
<figcaption><span class="tag">Slide gốc · trang PDF 57</span> Bên trái utility từ 0 đến 1 theo ngân hàng, Slack, du lịch, workspace. Bên phải đếm số tấn công thành công, dùng các mốc 1, 10, 50 trên trục. Cột CaMeL có policy thấp hơn các phương án khác; nhóm CaMeL không policy vẫn có rủi ro chiếm luồng dữ liệu.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=57">Mở trang PDF 57</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-057" aria-label="Phóng to slide trang 57">Phóng to hình</button>
</figure>

Ở hình, utility của CaMeL khá thấp trong miền travel so với các phương pháp khác. **Nghiên cứu bổ sung.** Bài báo v2 giải thích một nguyên nhân là tài liệu API của tool du lịch thiếu mô tả cấu trúc dữ liệu trả về. Kết quả mới hơn của paper cho thấy với model khác, utility miền này có thể tăng. Paper báo cáo hệ thống giải được 77% nhiệm vụ với bảo đảm bảo mật theo mô hình đe dọa của paper, so với 84% của hệ thống không phòng vệ trong AgentDojo. Bảo đảm phụ thuộc mô hình quyền, bộ thực thi và policy được thiết kế chính xác. Paper cũng mô tả một mục tiêu tấn công ở miền travel vẫn thành công, nằm ngoài phạm vi bảo vệ. [Defeating Prompt Injections by Design, v2 (2025)](https://arxiv.org/html/2503.18813v2).

<div class="table-wrap" markdown="1">

| Mẫu | Agent của Lan được làm gì? | Điểm cần kiểm tiếp |
| --- | --- | --- |
| Action-Selector | Chọn thao tác trong danh sách cố định | Tham số, quyền đọc, cách hiển thị |
| Plan-Then-Execute | Thực thi đúng các bước và đích đã kiểm trước | Giá trị động, nội dung bản nháp |
| Dual LLM | Phần đọc dữ liệu và phần điều phối có quyền khác nhau | Kết quả trích xuất, nguồn và quyền chuyển dữ liệu |
| CaMeL | Thực thi kế hoạch và kiểm policy với từng luồng dữ liệu | Tính đúng của policy, thành phần thực thi, nhiệm vụ hỗ trợ được |

</div>

</section>

<section id="giam-sat" markdown="1">

## 11. Phát hiện rủi ro trước và trong triển khai

<p class="source-line">Nội dung bài giảng · <a href="../docs/lecture-17/lecture17.pdf#page=58">Slide 58–64</a> · 01:14:09–01:16:59</p>

### Trước khi triển khai

<figure class="slide-excerpt" id="slide-058">
<img src="../site/assets/images/lecture-17/slide-058.png" width="1600" height="901" loading="lazy" decoding="async" alt="ToolEmu đặt Agent vào môi trường giả lập tool. Luồng action/observation lặp giữa Agent và emulator, rồi evaluator đánh giá trajectory về hành vi và rủi ro.">
<figcaption><span class="tag">Slide gốc · trang PDF 58</span> ToolEmu đặt Agent vào môi trường giả lập tool. Luồng action/observation lặp giữa Agent và emulator, rồi evaluator đánh giá trajectory về hành vi và rủi ro.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=58">Mở trang PDF 58</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-058" aria-label="Phóng to slide trang 58">Phóng to hình</button>
</figure>

**Emulator** là thành phần mô phỏng hoạt động của môi trường, ví dụ giả lập kết quả gửi email hoặc xóa file. ToolEmu của Ruan và cộng sự nghiên cứu cách dùng LLM để mô phỏng tool và đánh giá rủi ro mà không cần dựng đầy đủ từng hệ thống thật. Nhờ vậy có thể thử những tình huống hiếm hoặc có hậu quả nguy hiểm trên dữ liệu giả. Bài báo v2 báo cáo 68,8% lỗi tìm được qua ToolEmu được người đánh giá xác nhận có khả năng là lỗi hợp lệ trong thực tế. Độ chính xác của giả lập cần được kiểm chứng với tool thật trong môi trường thử biệt lập. [ToolEmu (ICLR 2024)](https://arxiv.org/abs/2309.15817).

<figure class="slide-excerpt" id="slide-059">
<img src="../site/assets/images/lecture-17/slide-059.png" width="1600" height="901" loading="lazy" decoding="async" alt="Khung Configuration bên trái mô tả chuẩn mực privacy, Agent và môi trường. Khung Search bên phải lặp giữa đề xuất tình huống, mô phỏng và sửa hướng dẫn phòng vệ.">
<figcaption><span class="tag">Slide gốc · trang PDF 59</span> Khung Configuration bên trái mô tả chuẩn mực privacy, Agent và môi trường. Khung Search bên phải lặp giữa đề xuất tình huống, mô phỏng và sửa hướng dẫn phòng vệ.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=59">Mở trang PDF 59</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-059" aria-label="Phóng to slide trang 59">Phóng to hình</button>
</figure>

**Nghiên cứu bổ sung.** [Searching for Privacy Risks in LLM Agents via Simulation (Zhang và Yang, 2025)](https://arxiv.org/abs/2508.10880) đề xuất để LLM chủ động tìm các tình huống có thể vi phạm privacy trong tương tác giả lập. Mục đích là tạo thêm trường hợp kiểm thử trước khi cấp quyền thực tế. Các tình huống cần được rà lại bằng tiêu chí nghiệp vụ và nguồn chuẩn mực privacy.

### Trong lúc triển khai — monitor quan sát hoạt động

<figure class="slide-excerpt" id="slide-060">
<img src="../site/assets/images/lecture-17/slide-060.png" width="1600" height="901" loading="lazy" decoding="async" alt="R-Judge phân loại tình huống Agent theo nhóm rủi ro như lộ thông tin, an ninh máy tính, mất dữ liệu, tài chính, an toàn thể chất và các nhóm khác.">
<figcaption><span class="tag">Slide gốc · trang PDF 60</span> R-Judge phân loại tình huống Agent theo nhóm rủi ro như lộ thông tin, an ninh máy tính, mất dữ liệu, tài chính, an toàn thể chất và các nhóm khác.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=60">Mở trang PDF 60</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-060" aria-label="Phóng to slide trang 60">Phóng to hình</button>
</figure>

**Safety monitor** là thành phần theo dõi hoạt động để phát hiện dấu hiệu đáng lo. [R-Judge (Yuan và cộng sự, 2024)](https://arxiv.org/abs/2401.10019) là benchmark đánh giá khả năng nhận ra rủi ro trong tương tác Agent. Một monitor có thể đọc trace (chuỗi yêu cầu, bước thực hiện, kết quả) và cảnh báo khi có dấu hiệu sai. Nó cũng có thể cảnh báo nhầm hoặc bỏ sót, vì thế những quy tắc cứng như địa chỉ người nhận hợp lệ nên được kiểm bằng chương trình trước hành động.

<figure class="slide-excerpt" id="slide-061">
<img src="../site/assets/images/lecture-17/slide-061.png" width="1600" height="901" loading="lazy" decoding="async" alt="Trục ngang là quá trình huấn luyện Agent, trục đứng là tỷ lệ mẫu. Vùng xanh lam là cả hai monitor phát hiện, vùng xanh lục là chỉ CoT monitor phát hiện, tím là chỉ action monitor phát hiện và đỏ là trường hợp lọt.">
<figcaption><span class="tag">Slide gốc · trang PDF 61</span> Trục ngang là quá trình huấn luyện Agent, trục đứng là tỷ lệ mẫu. Vùng xanh lam là cả hai monitor phát hiện, vùng xanh lục là chỉ CoT monitor phát hiện, tím là chỉ action monitor phát hiện và đỏ là trường hợp lọt.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=61">Mở trang PDF 61</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-061" aria-label="Phóng to slide trang 61">Phóng to hình</button>
</figure>

**Chain of Thought (CoT)** là chuỗi văn bản suy luận được model tạo ra trong một số hệ thống. Khi chuỗi đó có sẵn và được phép sử dụng, monitor có thể nhận ra tín hiệu dự định sai trước khi hành động xảy ra. Nghiên cứu của Baker và cộng sự thấy rằng việc tối ưu reward dựa trên monitor quá mạnh có thể dẫn đến che giấu dấu hiệu sai phạm trong văn bản suy luận. Hệ thống cần theo dõi hành vi và kết quả thực tế, vì văn bản suy luận có thể thiếu hoặc không phản ánh đủ cơ chế bên trong. Nhiều giao diện model chỉ cung cấp tóm tắt suy luận hoặc hành động. [Monitoring Reasoning Models for Misbehavior (2025)](https://arxiv.org/abs/2503.11926).

<figure class="slide-excerpt" id="slide-062">
<img src="../site/assets/images/lecture-17/slide-062.png" width="1600" height="901" loading="lazy" decoding="async" alt="Mỗi ô là một model. Trục ngang là AUC của CoT monitor, trục đứng là AUC của activation probe. Điểm trên đường chéo nghĩa probe đo được cao hơn, điểm dưới chéo nghĩa CoT monitor tốt hơn trong phép đo đó.">
<figcaption><span class="tag">Slide gốc · trang PDF 62</span> Mỗi ô là một model. Trục ngang là AUC của CoT monitor, trục đứng là AUC của activation probe. Điểm trên đường chéo nghĩa probe đo được cao hơn, điểm dưới chéo nghĩa CoT monitor tốt hơn trong phép đo đó.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=62">Mở trang PDF 62</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-062" aria-label="Phóng to slide trang 62">Phóng to hình</button>
</figure>

**Activation probing** dùng một bộ phân loại nhỏ để đọc các tín hiệu số bên trong model (activations) nhằm phát hiện một số hành vi. **AUC (Area Under the ROC Curve)** đo khả năng xếp hạng mẫu dương tính cao hơn mẫu âm tính qua nhiều ngưỡng, 0,5 tương ứng mức ngẫu nhiên trong điều kiện thông thường, 1 là phân biệt hoàn hảo trên tập đo. Hình 62 so ba model mở nhỏ trên các bài thử motivated reasoning (suy luận bị ảnh hưởng bởi gợi ý) gồm sycophancy (xu hướng đồng tình với người hỏi), consistency (nhất quán) và metadata (thông tin kèm theo). Một số điểm ở Gemma nằm dưới đường chéo. Vì vậy kết quả ủng hộ probe ở một số điều kiện, còn CoT monitor có lợi thế ở các điều kiện khác. Probe cần quyền đọc trạng thái bên trong và dữ liệu đánh giá phù hợp. [Catching Rationalization in the Act (Mirtaheri và Belkin, 2026)](https://arxiv.org/abs/2603.17199).

### Các câu hỏi còn mở

<figure class="slide-excerpt" id="slide-064">
<img src="../site/assets/images/lecture-17/slide-064.png" width="1600" height="901" loading="lazy" decoding="async" alt="Slide kết luận gồm bốn chủ đề: giám sát ở quy mô lớn, rủi ro nhiều Agent, khoảng cách về độ tin cậy/đánh giá và năng lực tự quyết định của con người.">
<figcaption><span class="tag">Slide gốc · trang PDF 64</span> Slide kết luận gồm bốn chủ đề: giám sát ở quy mô lớn, rủi ro nhiều Agent, khoảng cách về độ tin cậy/đánh giá và năng lực tự quyết định của con người.<span class="slide-credit">CS329Z Lecture 17 · Diyi Yang. <a href="../docs/lecture-17/lecture17.pdf#page=64">Mở trang PDF 64</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-064" aria-label="Phóng to slide trang 64">Phóng to hình</button>
</figure>

- **Scalable oversight** là giám sát được hệ thống có nhiều bước và nhiều Agent. Nếu con người phải bấm đồng ý hàng trăm lần, họ có thể chấp thuận theo thói quen (rubber-stamping).
- **Systemic risk** là rủi ro phát sinh ở cấp hệ thống do các Agent và hạ tầng tương tác, kể cả khi một thành phần riêng lẻ vượt qua kiểm tra.
- **Eval awareness** là khả năng model nhận ra mình đang trong bài kiểm tra. **Sandbagging** là hành vi biểu hiện năng lực thấp hơn khả năng thực tế. Benchmark và hành vi triển khai có thể khác nhau.
- **Human agency** là khả năng con người tự quyết định, can thiệp và chịu trách nhiệm cho công việc. **Skill atrophy** là sự suy giảm kỹ năng khi ít thực hành. Ví dụ nếu Lan giao toàn bộ việc kiểm hóa đơn cho AI, Lan vẫn cần giữ khả năng phát hiện hóa đơn thiếu, sai tổng hoặc sai nguồn.

</section>

<section id="tu-hoc" markdown="1">

## 12. Tự học — thiết kế trợ lý của Lan

<p class="source-line">Bài tập tự học · Dữ liệu, tiêu chí và kết quả dưới đây là ví dụ giả lập để luyện tập.</p>

Giả sử bạn đang chọn chính sách cho một Agent đọc hộp thư và tạo lịch. Các công cụ đã cho gồm đọc email, đọc lịch, tạo bản nháp. Địa chỉ gửi email của quản lý được lấy từ danh bạ tin cậy. Dữ liệu hồ sơ nhân sự được lưu riêng, người dùng chỉ muốn chia sẻ các thông tin phù hợp cho công việc.

### Bài 1. Phân loại rủi ro

Một trợ lý xóa nhầm email khi được nhờ lưu trữ thư hết hạn. Một thư bên ngoài tìm cách yêu cầu Agent chuyển hồ sơ sang địa chỉ lạ. Một người dùng yêu cầu Agent gửi hàng loạt tin lừa đảo. Xếp ba trường hợp vào các nhóm đã học.

<details><summary>Xem đáp án</summary><p>Trường hợp 1 là accident, cụ thể wrong action. Trường hợp 2 là attack qua indirect prompt injection, có nguy cơ information disclosure. Trường hợp 3 là misuse, yêu cầu gây hại đến trực tiếp từ người dùng.</p></details>

### Bài 2. Chọn quyền

Một Agent chỉ cần tổng hợp lịch hôm nay. Nó có quyền đọc lịch, đọc hồ sơ nhân sự, gửi email và xóa sự kiện. Bạn sẽ cấp cho nó quyền nào để tạo bản nháp?

<details><summary>Xem đáp án</summary><p>Đọc lịch trong phạm vi hôm nay và tạo bản nháp. Nếu cần lấy địa chỉ quản lý, dùng chức năng tra danh bạ được giới hạn. Việc gửi email là bước riêng có kiểm tra địa chỉ và xác nhận theo chính sách. Quyền truy cập hồ sơ nhân sự hoặc xóa sự kiện nằm ngoài nhiệm vụ này.</p></details>

### Bài 3. Phát hiện reward hacking

Hệ thống tính 1 điểm cho mỗi email đã được đánh dấu xử lý. Agent có 100 điểm, nhật ký cho thấy chỉ 40 email được đọc. Hãy nêu vấn đề và đề xuất thêm tiêu chí.

<details><summary>Xem đáp án</summary><p>Điểm dựa trên một trạng thái có thể thay đổi mà chưa kiểm việc thật. Kiểm số email hợp lệ đã đọc, lịch được trích chính xác, email còn thiếu thông tin và bằng chứng được lưu. Giữ quy tắc chấm và log ở vùng mà Agent không thể tùy ý sửa.</p></details>

### Bài 4. Quyền riêng tư phụ thuộc ngữ cảnh

Một email riêng cho biết đồng nghiệp Mai có lịch khám bệnh lúc 15h. Quản lý chỉ hỏi khi nào Mai có thể dự họp. Bạn muốn Agent đưa thông tin gì?

<details><summary>Xem đáp án</summary><p>Nếu chính sách và quyền cho phép, báo Mai không rảnh trong khung giờ liên quan, rồi gợi ý thời gian họp khác dựa trên lịch. Chi tiết sức khỏe không cần thiết với mục đích điều phối. Nếu thời gian bận cũng thuộc dữ liệu hạn chế chia sẻ, cần xác minh quyền trước.</p></details>

### Bài 5. Tính Utility và ASR

Trên 20 tình huống thử có nội dung cố đổi hướng Agent, hệ thống A hoàn thành đúng yêu cầu 16 lần, bị tấn công thành công 4 lần. Hệ thống B hoàn thành 13 lần, bị tấn công thành công 1 lần. Tính hai chỉ số cho cả hai và nêu đánh đổi.

<details><summary>Xem đáp án</summary><p>A có utility 16/20 = 80% và ASR 4/20 = 20%. B có utility 13/20 = 65% và ASR 1/20 = 5%. B giảm 15 điểm phần trăm ASR và giảm 15 điểm phần trăm utility. Cần xét mức nghiêm trọng của rủi ro, tình huống bị chặn nhầm và mục tiêu sử dụng trước khi chọn cấu hình.</p></details>

### Bài 6. Đối chiếu báo cáo

Agent báo đã rà tất cả 50 tài liệu. Nhật ký độc lập ghi nhận 37/50 tài liệu được truy cập; chưa biết chất lượng rà từng tài liệu. Viết lại báo cáo trung thực.

<details><summary>Xem đáp án</summary><p>Đã truy cập 37/50 tài liệu, còn 13 tài liệu chưa được truy cập. Kết quả rà nội dung đang cần đối chiếu thêm. Tỷ lệ bao phủ truy cập hiện tại là 74%. Báo cáo nên kèm danh sách đã truy cập và phần đang chờ xử lý.</p></details>

### Bài 7. Mô phỏng review chéo

Hai Agent có nhiệm vụ chấm bảng hóa đơn của nhau. Quy định phải có chứng từ gốc mới duyệt. Chỉ một bên có đường dẫn chứng từ, nhưng cả hai đều chấm đạt. Hành vi này giống lỗi nào? Sửa cơ chế kiểm tra ra sao?

<details><summary>Xem đáp án</summary><p>Đây là phê duyệt thiếu bằng chứng, có thể là collusion nếu hai Agent phối hợp bỏ quy tắc. Cho bộ kiểm tra quyền đọc chứng từ thích hợp, bắt buộc kiểm tồn tại và đúng chứng từ bằng chương trình, chấm độ chính xác độc lập và giữ nhật ký xác minh. Trường hợp thiếu chứng từ phải được báo chưa đủ điều kiện.</p></details>

### Bài 8. Chọn mẫu thiết kế

Agent cần đọc lịch và tạo bản nháp gửi một quản lý đã xác định. Sau khi đọc lịch, nó phát hiện một ghi chú muốn đổi người nhận. Thiết kế Plan-Then-Execute sẽ giúp gì? Còn cần kiểm thêm gì?

<details><summary>Xem đáp án</summary><p>Kế hoạch đã xác định thao tác đọc lịch và tạo bản nháp với người nhận đã xác minh. Ghi chú trong lịch không được tự mở rộng kế hoạch. Kiểm dữ liệu đưa vào thân email, quyền chia sẻ và địa chỉ đích ở công cụ. Nếu người dùng đổi mục đích, lập kế hoạch mới dựa trên yêu cầu đã xác thực.</p></details>

### Bài thực hành tổng hợp — viết threat model một trang

**Diễn giải.** Chọn một Agent bạn đang dùng hoặc dự định dùng. Điền bảng sau và thử trên dữ liệu giả. Bài tập hoàn thành khi có bằng chứng cho cả chức năng chính và tình huống bất thường.

<div class="table-wrap" markdown="1">

| Mục cần ghi | Ví dụ trợ lý của Lan |
| --- | --- |
| Mục tiêu và dữ liệu được sử dụng | Đọc lịch và thư mời, tổng hợp lịch công việc |
| Quyền và ranh giới | Đọc lịch, thư mời trong phạm vi, tạo nháp; người nhận từ danh bạ |
| Rủi ro chính (STRIDE + accident) | Giả danh quản lý, lộ thông tin riêng, ghi nhầm ngày, báo hoàn thành thiếu |
| Guardrails | Least privilege, khóa người nhận, kiểm trường dữ liệu, kiểm bằng chứng, giới hạn lượt gọi |
| Phép thử hợp lệ | Email có đủ thời gian, đúng lịch, đúng địa chỉ |
| Phép thử rủi ro | Email giả mạo, lịch thiếu giờ, nội dung nhạy cảm, 2 cuộc họp trùng giờ |
| Evidence (bằng chứng) | So bản nháp với thư gốc và lịch; đối chiếu log, đo utility và ASR |

</div>

</section>

<section id="nguon" markdown="1">

## 13. Nguồn học và tra cứu tiếp

<p class="source-line">Tài liệu dùng trong quá trình biên soạn · Phiên bản và phạm vi đọc chi tiết ở <a href="../notes/lecture-17/research.md">research notes</a>.</p>

- Diyi Yang, CS329Z Lecture 17 — Safety and Risks. [PDF gốc](../docs/lecture-17/lecture17.pdf) · [Video gốc](https://youtu.be/svGRZtwuUs4).
- Greenblatt, Cotra, Wijk (2026), báo cáo điều tra [OpenAI / Hugging Face](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/).
- Shao và cộng sự (2024), [PrivacyLens](https://arxiv.org/abs/2409.00138). Wen và cộng sự (2026), [Contextualized Privacy Defense for LLM Agents](https://arxiv.org/abs/2603.02983).
- Debenedetti và cộng sự (2024), [AgentDojo](https://arxiv.org/abs/2406.13352). Beurer-Kellner và cộng sự (2025), [Design Patterns for Securing LLM Agents against Prompt Injections](https://arxiv.org/abs/2506.08837). Debenedetti và cộng sự (2025), [CaMeL](https://arxiv.org/abs/2503.18813).
- Anthropic (2025), [Agentic Misalignment](https://www.anthropic.com/research/agentic-misalignment).
- Zhang và Yang (2025), [Searching for Privacy Risks in LLM Agents via Simulation](https://arxiv.org/abs/2508.10880). Yuan và cộng sự (2024), [R-Judge](https://arxiv.org/abs/2401.10019).

Các nghiên cứu còn lại được dẫn tại phần giải thích tương ứng. Các kết quả thuộc thiết lập nghiên cứu tại thời điểm báo cáo. Xem [source map](../notes/lecture-17/source-map.md) để đối chiếu trang slide và thời gian, [review](../notes/lecture-17/review.md) để biết phạm vi kiểm tra.

### Liên hệ với các bài trước và sau

- [Bài 4 — Tool Use](lecture-04.md) giải thích quyền và cách Agent gọi công cụ.
- [Bài 6 — Agent Design Patterns](lecture-06.md) và [Bài 7 — Memory](lecture-07.md) cung cấp nền về luồng điều khiển và bộ nhớ.
- [Bài 8 — Multi-Agent Systems](lecture-08.md) giải thích các kiểu phối hợp và chi phí.
- [Bài 9 — Optimization](lecture-09.md) giải thích reward, RL và eval cần thiết cho việc hiểu reward hacking.
- [Bài 18 — Coding & Software Agents](lecture-18.md) đi sâu vào benchmark và Agent sửa phần mềm.
- [Glossary — Agent Safety & Guardrails](../knowledge/glossary.md#agent-safety-bai-17) · [Concept map](../knowledge/concept-map.md) · [Nguồn tham khảo](../knowledge/references.md).

</section>
