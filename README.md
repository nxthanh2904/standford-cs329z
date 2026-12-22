# CS329Z — Engineering AI Agents

Giáo trình tự học tiếng Việt từ slide, transcript Stanford CS329Z và nghiên cứu có dẫn nguồn. Thuật ngữ chuyên ngành giữ bằng tiếng Anh. Mỗi bài giải thích cơ chế, có ví dụ, hình slide, Q&A và tự kiểm tra. Đây là tài liệu biên soạn độc lập, không phải giáo trình hay bản dịch chính thức của Stanford.

## Mở tài liệu

Mở [site/index.html](site/index.html) bằng trình duyệt để xem mục lục. Đã có giáo trình cho lectures **1, 2, 3, 4, 6, 7, 8, 9, 17, 18**; không cần cài thư viện hay chạy server để đọc. Giữ nguyên cấu trúc repo để truy cập offline cả raw, notes và hình; nguồn nghiên cứu bên ngoài cần mạng.

Trang chủ giới thiệu khóa học Stanford CS329Z và vai trò của trang web như một tài liệu đồng hành tiếng Việt để đọc trước, tra cứu và ôn tập. Nút chính “Xem bài học” dẫn đến danh mục bài trên web. Video gốc được đính kèm theo từng buổi khi có liên kết nguồn. Có sơ đồ Observe → Decide → Act tương tác, danh mục tự cập nhật theo nguồn bài và liên kết tài liệu đồng hành. Animation dùng CSS và Web Animations API, không tải thư viện ngoài; hỗ trợ `prefers-reduced-motion`. Nguồn giao diện ở `scripts/templates/index.html`, `site/assets/css/home.css` và `site/assets/js/home.js`; chạy build để sinh lại `site/index.html`. Xem [review phần giới thiệu](notes/home-intro-review.md).

Trang chủ đã điền khung Stanford CS329Z Fall 2026 theo [lịch chính thức](https://cs329z.stanford.edu/index.html#schedule), đối chiếu 14/12/2026: 19 buổi học, gồm buổi khách mời và Fireside Chat; trang chủ chỉ liệt kê các buổi học, bỏ ngày nghỉ Thanksgiving và Final Project Demo Day theo yêu cầu. Có tên bài gốc, mô tả tiếng Việt, ngày học và các liên kết slide/video/code/readings được nguồn công bố. Hiện 10 bài đã biên soạn, 9 buổi chưa biên soạn; builder chỉ tạo nút vào bài khi có content. Metadata nằm ở [knowledge/course-outline.json](knowledge/course-outline.json), được lưu cùng phiên bản nguồn để build offline; không lấy lịch qua mạng khi build. Xem [review khung khóa học](notes/course-outline-review.md).

Danh sách mặc định thu gọn: giữ số buổi, tên bài và trạng thái; chọn tên bài đã biên soạn để học, mở “Chi tiết” để xem ngày, mô tả và nguồn. Các phần mở rộng dùng HTML details, hoạt động bằng bàn phím và khi tắt JavaScript; nội dung chi tiết hiện đầy đủ khi in. Dòng desktop cao 72px trong lượt kiểm Edge, không tràn trang ở 360–1440px.

Ngày 15/12/2026 bỏ nhóm và điều hướng theo tuần, chuyển thành một danh sách theo thứ tự bài. Bộ lọc “Hiển thị” có “Tất cả bài học” và “Đã biên soạn”, số lượng tự cập nhật theo content thực có. Khi tắt JavaScript vẫn đọc được toàn bộ danh sách và mở Chi tiết. Đã thử bộ lọc/bàn phím, quay lại tất cả, print và 360–1440px trên Edge; xem [review bộ lọc](notes/course-filter-review.md).

## Trạng thái

Ngày 22/12/2026 biên soạn [Lecture 17 — Agent Safety & Guardrails](site/lectures/lecture-17.html) từ PDF Safety and Risks của Diyi Yang (64 trang) và 650 đoạn ASR tới 01:16:59. Bài dành cả cho người không làm AI Engineering, dùng ví dụ trợ lý email và lịch để giải thích threat modeling, STRIDE, reward hacking, privacy, prompt injection, misuse, misalignment, collusion, CaMeL và giám sát. Có 52 hình slide nguyên trang, bốn sơ đồ tiếng Việt, tám bài tập có đáp án, bài thiết kế threat model và [glossary](site/knowledge/glossary.html#agent-safety-bai-17). Xem [source map](notes/lecture-17/source-map.md), [research](notes/lecture-17/research.md) và [review](notes/lecture-17/review.md). Chưa hiệu đính audio hoặc tái lập benchmark.

Ngày 21/12/2026 biên soạn [Lecture 09 — Optimization](site/lectures/lecture-09.html) từ PDF 125 trang và 741 đoạn ASR có lời đến 01:20:24. Bài dành cả cho người chưa làm AI Engineering, dùng ví dụ trợ lý đọc email và tạo bản nháp lịch để giải thích few-shot, OPRO, MIPROv2, TextGrad, GEPA, SFT, PPO, GRPO, on-policy distillation và Agent tối ưu harness. Có 69 hình slide nguyên trang, sơ đồ bằng tiếng Việt, bảng ví dụ, tám bài tập có đáp án và [glossary Optimization](site/knowledge/glossary.html#optimization-bai-9). Xem [source map](notes/lecture-09/source-map.md), [research](notes/lecture-09/research.md) và [review](notes/lecture-09/review.md). Chưa hiệu đính audio hoặc tái lập các benchmark.

Ngày 17/12/2026 biên soạn [Lecture 18 — Coding & Software Agents](site/lectures/lecture-18.html) từ PDF 84 trang và 691 đoạn lời ASR. Bài theo mạch HumanEval, InterCode, SWE-bench và SWE-agent qua ví dụ sửa exporter CSV. Bản cập nhật theo hai file góp ý có 27 hình slide, bảy bài tập có đáp án, bảng so sánh cách điều phối và benchmark, cùng phần sandbox, chẩn đoán lỗi và chi phí trên mỗi nhiệm vụ giải được. Chưa hiệu đính audio hoặc tái lập benchmark. Xem [source map](notes/lecture-18/source-map.md), [research](notes/lecture-18/research.md) và [review](notes/lecture-18/review.md).

Đã rà lại cách diễn đạt toàn bài 18 cho người đọc quen lập trình và hệ thống phần mềm nhưng chưa học AI chuyên sâu. Bài giải thích thuật ngữ ở chỗ dùng, minh họa bằng log, Git diff và unit test, và có [glossary riêng cho bài 18](site/knowledge/glossary.html#coding-agents-bai-18).

Lecture 18 có terminal mô phỏng hai kết quả sau retry, slider `n/c/k` cho pass@k và bộ chấm mô phỏng để so patch CSV với kiểm tra hồi quy JSON. Sơ đồ kiến trúc và biểu đồ ablation đi cùng các minh họa. Nội dung dùng được offline và có bản đọc tĩnh khi tắt JavaScript hoặc in. Giao diện bài 18 dùng chế độ tối theo thiết lập hệ thống.

Ngày 16/12/2026 hoàn tất sửa [bài 8 — Multi-Agent Systems](site/lectures/lecture-08.html) theo review người dùng. Bài có sáu chương, câu văn và chú thích dễ đọc hơn, glossary mở rộng, tám sơ đồ, ba phần tương tác, tình huống Kubernetes giả lập và mười bài tập có đáp án. Đã đối chiếu các nguồn chính và kiểm Edge trên mobile, desktop, bằng bàn phím, khi tắt JavaScript và ở chế độ in. Xem [phạm vi và kết quả](notes/lecture-08/review.md).

Ngày 14–15/12/2026 biên soạn bốn bài mới từ docs người dùng bổ sung: **Lecture 4 — Tool Use; Lecture 6 — Agent Design Patterns and Scaffolds; Lecture 7 — Agent Memory Architectures; Lecture 8 — Multi-Agent Systems**. Tổng cộng 349 trang PDF, 2.846 đoạn ASR có lời, 70 phần giáo trình, 129 hình slide tại chỗ và 26 bài tập có đáp án. Đã trích text toàn PDF và tách lời transcript có số dòng raw, xem contact sheets của 164 trang được render; không khẳng định đã xem mọi chi tiết hình của toàn bộ 349 trang. Có ví dụ calendar/CSV/exporters xuyên suốt, phép tính minh họa, Q&A, nguồn và các đính chính. Không sửa/đổi tên/di chuyển raw. Glossary, concept map và references đã mở rộng theo nội dung thực đọc.

Phạm vi nguồn được ghi rõ ở research từng bài: nhiều paper chỉ đọc abstract/metadata; phần chỉ có trên slide hoặc bị lướt do hết giờ được tách khỏi lời giảng. Chưa hiệu đính audio, chạy các frameworks/model/API hoặc tái lập benchmark. Kết quả kiểm website và integrity mới ở review [bài 4](notes/lecture-04/review.md), [bài 6](notes/lecture-06/review.md), [bài 7](notes/lecture-07/review.md), [bài 8](notes/lecture-08/review.md). Lỗi SHA-256 cũ của PDF Lecture 3 vẫn được giữ để điều tra; không reset manifest cũ nhằm che sai khác.

Lượt kiểm mới đạt tags/IDs/local links/anchors/assets của 11 trang; trên Edge đã tải và mở/đóng đủ 129 hình, thử Enter/Escape và trả focus, mở đáp án bằng bàn phím, mục lục mobile, nội dung tắt JavaScript và print events/styles. Không tràn ngang ở 360/390/768/1440px. Kiểm riêng 8 raw và 164 ảnh mới đạt SHA-256; toàn bộ manifest có 281/282 entries khớp, chỉ PDF Lecture 3 sai khác như đã ghi nhận. Đây không phải kiểm từng trang PDF in hoặc screen reader. [Kết quả kiểm](notes/new-lectures-checks.json), [audit integrity](notes/integrity-review-2026-12-15.json).

Ngày 14/12/2026 bổ sung ba lab tương tác offline: [theo dấu Agent](site/lectures/lecture-01.html#lab-agent-trace), [chọn context sau compaction](site/lectures/lecture-02.html#lab-compaction) và [tìm, đọc, dẫn nguồn RAG](site/lectures/lecture-03.html#lab-rag). Có đáp án, bài tập tĩnh khi tắt JavaScript/in và nguồn chính thức. Đã kiểm nhánh đúng/sai, reset, bàn phím và màn hình 360–1440px trên Edge; không gọi API hoặc tải dữ liệu mạng. Compaction dùng đơn vị dung lượng minh họa, RAG dùng lexical search và corpus A–E giả lập. Xem [review và giới hạn](notes/practice-labs-review-2026-12-14.md).

Ngày 14/12/2026 đã [đối chiếu GitHub CS329Z với ba lecture hiện có](notes/github-course-review-2026-12-14.md): ghi nhận phần có thể bổ sung từ Assignment 1 về kiểm chứng Harness, compaction, search/read và biến thể BM25 khác slide. Kết quả lưu trong notes và research từng bài; đã tích hợp ba lab tự biên soạn ở trên, chưa chạy assignment chính thức.

Ba tài liệu đồng hành có trang HTML riêng: [Glossary](site/knowledge/glossary.html), [Concept map](site/knowledge/concept-map.html), [Nguồn tham khảo](site/knowledge/references.html). Ngày 13/12/2026 đã rà lại ngôn ngữ ba trang này cho dev chưa có nền tảng AI: thêm thuật ngữ nền tảng, giải thích bằng tiếng Việt, ví dụ phần mềm và hướng dẫn chọn nguồn. Sửa nguồn ở `knowledge/*.md`, chạy build để cập nhật trang đọc; kết quả và giới hạn ở [review knowledge](notes/knowledge-review.md).

Cả ba lecture cũng đã được rà ngôn ngữ toàn bài ngày 13/12/2026: thêm hướng dẫn đọc cho dev mới học AI, giải nghĩa thuật ngữ trước cơ chế, làm rõ ký hiệu công thức và viết lại các đoạn/bảng pha nhiều tiếng Anh, kể cả chú thích hình và đáp án. Giữ các ví dụ xuyên suốt, công thức, code, nguồn và 104 ảnh; không đọc lại toàn bộ PDF/audio hoặc kiểm chứng lại mọi paper trong lượt biên tập này. Kiểm tra trình duyệt, cấu trúc/liên kết và build lặp đạt; bước integrity vẫn báo sai khác PDF Lecture 3 như ghi bên dưới. Chưa có thử nghiệm đọc hiểu với người học thực tế. Chi tiết ở [review bài 1](notes/lecture-01/review.md), [bài 2](notes/lecture-02/review.md), [bài 3](notes/lecture-03/review.md) và [kết quả kiểm tra](notes/language-review-2026-12-13.json).

| Bài | Nguồn gốc | Giáo trình | Trang đọc |
| --- | --- | --- | --- |
| 01 · Introduction — What Are Agentic Systems | [Slide, 71 trang](docs/lecture-01/slides.pdf) | [lecture-01.md](content/lecture-01.md) | [Mở bài](site/lectures/lecture-01.html) |
| 02 · LLMs for Builders — Context Engineering | [Slide, 176 trang](docs/lecture-02/slides.pdf) | [lecture-02.md](content/lecture-02.md) | [Mở bài](site/lectures/lecture-02.html) |
| 03 · RAG + Agents — Diyi Yang | [Slide, 63 trang](docs/lecture-03/lecture03.pdf) | [lecture-03.md](content/lecture-03.md) | [Mở bài](site/lectures/lecture-03.html) |
| 04 · Tool Use — Diyi Yang | [Slide, 68 trang](docs/lecture-04/lecture04.pdf) | [lecture-04.md](content/lecture-04.md) | [Mở bài](site/lectures/lecture-04.html) |
| 06 · Agent Design Patterns and Scaffolds | [Slide, 86 trang](docs/lecture-06/lecture06.pdf) | [lecture-06.md](content/lecture-06.md) | [Mở bài](site/lectures/lecture-06.html) |
| 07 · Agent Memory Architectures | [Slide, 103 trang](docs/lecture-07/lecture07.pdf) | [lecture-07.md](content/lecture-07.md) | [Mở bài](site/lectures/lecture-07.html) |
| 08 · Multi-Agent Systems | [Slide, 92 trang](docs/lecture-08/lecture08.pdf) | [lecture-08.md](content/lecture-08.md) | [Mở bài](site/lectures/lecture-08.html) |
| 09 · Optimization | [Slide, 125 trang](docs/lecture-09/lecture09.pdf) | [lecture-09.md](content/lecture-09.md) | [Mở bài](site/lectures/lecture-09.html) |
| 17 · Agent Safety & Guardrails | [Slide, 64 trang](docs/lecture-17/lecture17.pdf) | [lecture-17.md](content/lecture-17.md) | [Mở bài](site/lectures/lecture-17.html) |
| 18 · Coding & Software Agents | [Slide, 84 trang](docs/lecture-18/lecture18.pdf) | [lecture-18.md](content/lecture-18.md) | [Mở bài](site/lectures/lecture-18.html) |

Bài 1–3, bài 9, 17 và 18 có nút mở video bài giảng gốc trên YouTube ở đầu bài và liên kết trong phần nguồn. Các trang bài học và mục lục không cung cấp liên kết mở transcript; file raw và bản xử lý vẫn được giữ để đối chiếu nội bộ.

Bài 3 được biên soạn ngày 13/12/2026 từ PDF và transcript mới: 18 phần, 41 hình slide toàn trang, 653 đoạn lời tới 01:16:19 (mốc 01:16:26 trống). Nội dung đi từ RAG gốc, chunking, Contextual Retrieval, Late Chunking, RAPTOR/GraphRAG, ANN/HNSW tới BM25/DPR, metrics, hybrid/rerank, ColBERT và Agentic RAG. Có ví dụ A–E xuyên suốt, tính tay metrics/RRF/MaxSim, trace có budget, Q&A và sáu bài tập có đáp án. Đã đọc text toàn PDF/transcript và xem 41 trang hình được nhúng; chưa nghe/hiệu đính audio hoặc tái lập benchmark. Xem [source map](notes/lecture-03/source-map.md), [research](notes/lecture-03/research.md), [review](notes/lecture-03/review.md). Giữ nguyên tên raw `lecture03.pdf` người dùng cung cấp.

Bài 1 có 14 phần, 26 hình slide, source map, 587 đoạn transcript đã tách nhiễu và văn bản trích xuất của 71 trang. Transcript sạch còn lỗi ASR và đoạn không nghe rõ; chưa phải bản hiệu đính hoàn chỉnh.

Bài 1 được bổ sung Engineering Extension ngày 11/12/2026: Harness và điều kiện dừng, memory lifecycle, authorization/retry, rubric Evals, calculator xác suất minh họa và [lab Harness offline](labs/lecture-01/README.md). Lab dùng Python 3.9+ và thư viện chuẩn, không cần API key; người đọc giáo trình không cần cài Python. Model/tool trong lab là giả lập, chưa phải LLM đọc tài liệu thật. Các phần này được gắn nhãn biên soạn thêm, không gán cho Stanford.

Bài 2 được biên soạn ngày 11/12/2026: 15 phần, 37 hình slide, giải thích Sampling, Transformer/Attention, Training, Inference, Structured I/O và Context Engineering; có ví dụ xuyên suốt, Q&A, bài tập và đáp án. Đã tách 728 đoạn transcript tới 01:17:47, lưu số dòng raw; chưa hiệu đính audio. Đính chính Temperature và cơ số log của loss. Xem [source map](notes/lecture-02/source-map.md), [research](notes/lecture-02/research.md), [review](notes/lecture-02/review.md).

Lecture 2 cập nhật ngày 13/12/2026 từ review người dùng: sửa câu mở đầu và định nghĩa Repeated Sampling; phân biệt RoPE; thêm ví dụ số Q/K/V, state Linear Attention, trace Prefill/Decode, decoding playground và KV memory calculator. Có mốc tĩnh và bài tập có đáp án để đọc offline, khi tắt JavaScript hoặc in. Đây là diễn giải bổ sung, không phải benchmark model. Kết quả kiểm tra và giới hạn ở [review bài 2](notes/lecture-02/review.md).

Review sử dụng slide ngày 12/12/2026 bổ sung 10 hình ở bài 1 và 17 hình ở bài 2, kèm hướng dẫn đọc và câu hỏi tự kiểm tra. Xem [review hình bài 1](notes/lecture-01/slide-usage-review.md), [review hình bài 2](notes/lecture-02/slide-usage-review.md) và quy tắc trong [CLAUDE.md](CLAUDE.md).

Build hiện sinh 10 bài, 3 trang knowledge và mục lục (14 trang HTML). Bước SHA-256 vẫn báo `docs/lecture-03/lecture03.pdf` khác manifest như lượt kiểm trước; chưa xác định nguyên nhân và giữ nguyên raw/entry cũ. Review Lecture 3 trước đó ghi nhận kiểm SHA-256 của 110 raw/ảnh và kiểm trên Edge: tải và mở/đóng đủ 41 hình, bàn phím, anchor mobile, không tràn trang tại 360/390/768/1440px, nội dung khi tắt JavaScript và CSS print; build lặp không đổi. Chi tiết và giới hạn ở [review bài 3](notes/lecture-03/review.md). Lượt review 12/12/2026 đã kiểm tương tự đủ 63 ảnh của hai bài đầu. Chưa rà từng trang PDF in, dùng screen reader hoặc tái lập benchmark model.

## Cấu trúc

```text
.
├── AGENTS.md
├── README.md
├── docs/
│   ├── lecture-01/
│   │   ├── slides.pdf
│   │   └── transcript.txt
│   ├── lecture-02/
│   │   ├── slides.pdf
│   │   └── transcript.txt
│   ├── lecture-03/
│   │   ├── lecture03.pdf
│   │   └── transcript.txt
│   ├── lecture-04/  # lecture04.pdf, transcript.txt
│   ├── lecture-06/  # lecture06.pdf, transcript.txt
│   ├── lecture-07/  # lecture07.pdf, transcript.txt
│   ├── lecture-08/  # lecture08.pdf, transcript.txt
│   ├── lecture-09/  # lecture09.pdf, transcript.txt
│   ├── lecture-17/  # lecture17.pdf, transcript.txt
│   └── lecture-18/  # lecture18.pdf, transcript.txt
├── guidelines/
│   ├── authoring.md
│   ├── research.md
│   ├── ui-ux.md
│   └── quality-review.md
├── notes/
│   ├── raw-source-manifest.json
│   ├── lecture-04/, lecture-06/, lecture-07/, lecture-08/  # extraction, source map, research, review, ảnh/checks
│   ├── lecture-09/  # extraction, transcript, source map, research, review, manifest ảnh
│   ├── lecture-17/  # extraction, transcript, source map, research, review, manifest ảnh
│   ├── lecture-18/  # extraction, transcript, source map, research, review và manifest ảnh
│   ├── lecture-03/  # extraction, source map, research, review, figures và checks
│   ├── lecture-02/  # extraction, transcript, source map, research, review, figures manifest
│   └── lecture-01/
│       ├── transcript-clean.md
│       ├── slides-extracted.md
│       ├── source-map.md
│       ├── research.md
│       ├── review.md
│       └── slide-crops.json
├── content/
│   ├── lecture-01.md
│   ├── lecture-02.md
│   ├── lecture-03.md
│   ├── lecture-04.md
│   ├── lecture-06.md
│   ├── lecture-07.md
│   ├── lecture-08.md
│   ├── lecture-09.md
│   ├── lecture-17.md
│   └── lecture-18.md
├── labs/
│   └── lecture-01/
│       ├── README.md
│       └── mini_agent.py
├── knowledge/
│   ├── glossary.md
│   ├── concept-map.md
│   └── references.md
├── site/
│   ├── index.html
│   ├── lectures/lecture-01.html
│   ├── lectures/lecture-02.html
│   ├── lectures/lecture-03.html
│   ├── lectures/lecture-04.html, lecture-06.html, lecture-07.html, lecture-08.html
│   ├── lectures/lecture-09.html
│   ├── lectures/lecture-17.html
│   ├── lectures/lecture-18.html
│   └── assets/
│       ├── css/course.css
│       ├── js/lecture.js
│       └── images/lecture-NN/
└── scripts/
    ├── build_site.py
    ├── requirements.txt
    └── templates/
        ├── index.html
        └── lecture.html
```

## Đánh giá cách tổ chức

Cấu trúc phù hợp với khóa học nhiều bài: docs bảo tồn chứng cứ; notes lưu xử lý và đối chiếu; content là giáo trình; knowledge kết nối kiến thức; site phục vụ đọc. Các quy tắc chi tiết chuyển khỏi AGENTS.md vào guidelines giúp dễ bảo trì.

Điểm cần kiểm soát là nội dung Markdown và HTML bị sửa riêng rồi lệch nhau. Repo chọn **sửa giáo trình ở content, sinh HTML bằng build**. Notes lưu chứng cứ, không phải giáo trình thứ hai; knowledge chỉ tổng hợp nội dung thực sự đã dùng.

Thư mục dùng `lecture-NN`; hai bài đầu có PDF `slides.pdf`, bài 3 giữ `lecture03.pdf`. Builder ưu tiên `slides.pdf`, nếu không có thì dùng PDF duy nhất trong thư mục bài để không buộc đổi raw. Tên file là `quality-review.md`, `review.md`, không có ký tự escape. Không đổi tên thư mục workspace đang dùng chỉ để sửa lỗi chính tả tên repo.

Ảnh slide vẫn hiện cạnh giải thích, có caption, số trang và nút phóng to. Theo cấu trúc mới, ảnh chuyển từ Base64 sang assets để HTML gọn và dễ quản lý. Khi gửi bài học cần giữ assets đi kèm. Nội dung bốn file raw và bytes của 16 JPEG giữ nguyên khi chuyển chỗ; ánh xạ và SHA-256 lưu trong notes.

## Sửa giáo trình và build

Chỉ người biên soạn cần Python 3.10+ và thư viện Markdown. Người đọc mở HTML trực tiếp.

```powershell
python -m pip install -r scripts/requirements.txt
python scripts/build_site.py
```

Kiểm tra HTML hiện có mà không build:

```powershell
python scripts/build_site.py --check
```

Sửa [content/lecture-01.md](content/lecture-01.md), CSS/JS hoặc template rồi build lại. Heading và đoạn văn dùng Markdown, các bảng, figure, details, demo có thể giữ HTML. Section chứa Markdown dùng `markdown="1"`. Đường dẫn trong giáo trình tính từ thư mục content; builder tự đổi theo vị trí trang đầu ra.

Builder tạo trang từ content/lecture-*.md, cập nhật mục lục và nhận diện raw chưa có giáo trình; kiểm tra cấu trúc HTML, IDs, local links, anchors và assets. Builder không truy cập mạng và không sửa docs.

Đã kiểm tra build lặp lại cho kết quả giống hệt, 31 liên kết Markdown nội bộ và SHA-256 của 20 file raw/ảnh. Đã xem giao diện desktop/mobile và chạy thử phóng to hình, chuyển bước/reset demo trên Edge; chi tiết trong review bài 1.

## Thêm bài mới

1. Đặt raw vào docs/lecture-NN/; ưu tiên slides.pdf và transcript.txt cho tài liệu mới. Không đổi tên raw đã được cung cấp chỉ để đáp ứng builder.
2. Đọc [AGENTS.md](AGENTS.md) và guideline liên quan.
3. Tạo notes/lecture-NN khi bắt đầu xử lý; lưu bản sạch, text trích xuất, source map, research có phạm vi rõ.
4. Viết content/lecture-NN.md; bổ sung ảnh vào assets và cập nhật knowledge nếu cần.
5. Build, kiểm tra, lưu review và cập nhật trạng thái.

Mỗi bài mới phải đối chiếu nguồn thật trước khi tạo giáo trình và ghi chú. Bài 1 và 2 dùng chung layout và trình phóng to slide; các demo riêng chỉ khởi tạo khi phần tử tương ứng có mặt.

## Nguồn và ghi công

- [Trang chính thức CS329Z](https://cs329z.stanford.edu/).
- [Source map bài 1](notes/lecture-01/source-map.md), [research](notes/lecture-01/research.md), [review](notes/lecture-01/review.md).
- [Source map bài 2](notes/lecture-02/source-map.md), [research](notes/lecture-02/research.md), [review](notes/lecture-02/review.md).
- [Source map bài 3](notes/lecture-03/source-map.md), [research](notes/lecture-03/research.md), [review](notes/lecture-03/review.md).
- [Glossary](knowledge/glossary.md), [concept map](knowledge/concept-map.md), [references](knowledge/references.md).

Giữ xuất xứ và thông tin tác giả của nguồn. Có tài liệu trong repo không mặc nhiên cho phép phát hành lại toàn bộ. Hình trích dùng theo yêu cầu người dùng và ghi trang nguồn.
