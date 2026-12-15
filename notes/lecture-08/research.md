# Research — Lecture 8

Đối chiếu 14–15/12/2026. Đọc PDF text 92 trang và transcript 737 đoạn có lời; xem 45 trang hình đã render, nhúng 35. Không chạy frameworks, remote agents hoặc compiler case study.

| Nguồn / tác giả | Phiên bản / URL | Phạm vi thực đọc | Hỗ trợ |
| --- | --- | --- | --- |
| Scaling Agent Systems — Kim và cộng sự | v3, 08/04/2026, https://arxiv.org/abs/2512.08296v3 | Abstract/metadata | Task–architecture alignment, controlled comparisons; không có topology thắng mọi task. |
| CooperBench — Khatua và cộng sự | v2, 26/01/2026, https://arxiv.org/abs/2601.13295v2 | Abstract/metadata | 600+ tasks, 12 libraries, 4 languages; expectation/commitment/communication. |
| Why Do Multi-Agent LLM Systems Fail? — Cemri và cộng sự | v3, 26/10/2025, https://arxiv.org/abs/2503.13657v3 | Abstract/metadata | MAST ba nhóm và trace annotation; taxonomy không là tỷ lệ failure phổ quát. |
| A2A contributors | Trang latest tại truy cập, https://a2a-protocol.org/latest/topics/what-is-a2a/ | What is A2A, design principles, stack và A2A/MCP | Interoperability, long-running operations, opaque execution; không version-pinned code contract. |
| METR / Greenblatt, Cotra, Wijk | 26/08/2026, https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/ | Introduction, dates in scope, core takeaways; không toàn bộ 1.400+ dòng | Có shared unsanctioned message board giữa agents vốn cần tách biệt; không trình bày exploit instructions. |
| Anthropic Frontier Red Team, Patterns and problems | 13/08/2026, https://www.anthropic.com/research/multiagent-systems | Metadata và mở đầu/measuring coordination; phần đồ thị chi tiết đọc trong PDF local | Xác nhận nguồn gốc và phạm vi báo cáo; conformity/incompatible-goals details theo lecture. Mở thêm phần sau bằng web bị lỗi network; không nhận là đã đọc đầy đủ nguồn ngoài. |
| Nicholas Carlini / Anthropic, Building a C compiler | 05/02/2026, https://www.anthropic.com/research/building-c-compiler | Metadata, introduction, phần mở đầu Enabling long-running Claudes và harness loop | Nguồn case study; cơ chế coordination/lessons chi tiết theo slide 84–89. Đọc tiếp web lỗi network, urllib 403; không nhận là đã đọc đầy đủ case report. |
| OpenAI, On the Navier–Stokes Millennium Prize Problem | 08/09/2026, https://openai.com/index/navier-stokes-solution/ | Mở đầu/thông báo và mô tả vấn đề | Xác nhận công ty công bố kết quả; chưa đọc/thẩm định proof, Lean hoặc prize status. Không lấy làm theorem đã kiểm độc lập. |

## Đính chính và giới hạn

- Shared task/control flows là định nghĩa làm việc. Single Agent có thể gọi tools đồng thời. Ranh giới workers/MAS fuzzy như Q&A 07:12–08:28; ghi rõ own loop/context thay vì chỉ đếm calls.
- Cost ordering SAS < centralized < swarms trên slide là thực nghiệm theo setup, không định luật. Wall-clock khác total tokens, model costs và integration effort.
- Các ký hiệu bảng complexity PDF 22 không được tự giải nghĩa khi transcript người trình bày không nhớ chắc. Giáo trình chỉ phân tích topology cụ thể.
- DyLAN importance back-propagation không mặc nhiên là gradient update model weights; consensus 2/3 là stopping heuristic, không evidence đáp án đúng. Chi tiết theo slide 25–27, chưa đọc full paper.
- AutoGen class names và OpenAI SDK patterns lấy theo lecture; chưa chạy APIs hiện hành. Không đưa code SDK hoặc khẳng định handoff bắt buộc gửi mọi raw history. Không cần model tự sinh toàn protocol payload.
- Q&A về Sanskrit/ancient Chinese: tokenizer/task-dependent, không có kiểm độc lập cho lời giải thích nguyên nhân; không trình bày như universal token savings.
- MetaGPT shared pool/SOP không đồng nghĩa hoàn toàn emergent hoặc song song. Message board là communication, task ownership là coordination.
- Hugging Face incident được xác nhận ở mức core takeaways METR, không tái dựng toàn timeline. MoltBook chỉ minh họa trong slide, chưa kiểm nội dung thread hoặc tính xác thực các phát biểu.
- A2A/MCP khác focus, nhưng agent có thể bọc như tool. Protocol không giải quyết planning, shared workspace conflicts hoặc chất lượng artifact.
- Symphony/G-Memory theo PDF và transcript, không đối chiếu source code hiện hành. G-Memory có ba levels; simple shared files cũng có thể là memory.
- Branch riêng trên cùng working directory không tạo isolation đồng thời; cần worktrees/checkouts/clones riêng. Merge sạch về text không chứng minh compatibility về semantics.
- CooperBench goals chồng lấn nhưng có thể cùng đạt, khác incompatible migration goals ở behavioral section. Phần trăm failure chỉ thuộc nghiên cứu.
- Behavioral plots chỉ có giá trị trong thiết lập và model versions được thử; final truce không mô tả đủ trajectory. Chưa đọc logs/tái lập.
- Case study C compiler PDF 83–89 không được nói chi tiết trên lớp vì hết giờ (transcript 1:17:46–1:18:26). Không gán phân tích slide cho lời nói đã diễn ra; không chạy infinite loop hoặc commands bỏ permission checks.
- Không xác nhận độc lập math proof, costs frontier swarms, thông tin thời sự khác ở phần mở đầu. Không suy kiến trúc chính xác từ một thông báo kết quả.

## Bổ sung tự biên soạn

Ví dụ exporters, message schema, task ledger table, lease/atomic claim discussion, latency arithmetic, trace và bảy exercises là diễn giải kỹ thuật. Chưa chạy thí nghiệm MAS, không spawn agents hoặc giao việc qua dịch vụ ngoài trong lượt biên soạn này.
