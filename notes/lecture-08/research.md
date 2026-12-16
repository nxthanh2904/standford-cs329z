# Research — Lecture 8

Đối chiếu 14–16/12/2026. Đọc PDF text 92 trang và transcript 737 đoạn có lời, xem 45 trang hình đã render, nhúng 35. Lượt sửa theo review mở các nguồn gốc dưới đây và đọc những phần được ghi cụ thể.

| Nguồn / tác giả | Phiên bản / URL | Phạm vi thực đọc | Hỗ trợ |
| --- | --- | --- | --- |
| Scaling Agent Systems — Kim và cộng sự | v3, 08/04/2026, https://arxiv.org/html/2512.08296v3 | Abstract, thiết kế, Hình 2, mục 4.2 và phần ngân sách ở mục 5 | 260 cấu hình, sáu benchmark, ngân sách token suy luận tổng được khớp. Finance Agent 0,349 → 0,631, PlanCraft 0,568 → 0,170. Tỷ lệ thay đổi chia cho trung bình SAS trên cùng benchmark. |
| CooperBench — Khatua và cộng sự | v2, 26/01/2026, https://arxiv.org/html/2601.13295v2 | Abstract, mục 2.2, mục 4, mục 6.2 và Bảng 2 | Hơn 600 tasks, 12 libraries, 4 ngôn ngữ. Thành công chấm trên mã sau khi ghép bằng cả hai bộ test. 42/32/26% dùng mẫu 50 trace Coop đã thất bại và được đọc thủ công. |
| Why Do Multi-Agent LLM Systems Fail? — Cemri và cộng sự | v3, 26/10/2025, https://arxiv.org/html/2503.13657v3 | Abstract, Hình 1 và phần mô tả ở mục 3–4 | 14 dạng lỗi trong ba nhóm, khoảng 150 trace để xây bảng phân loại và 1.642 trace được gán nhãn trong bộ dữ liệu. Bản tải HTML dừng ở phần phụ lục, các mục dùng trong bài đã đọc được. |
| DyLAN — Liu và cộng sự | v2, https://arxiv.org/html/2310.02170v2 | Abstract, Hình 1, mục 3.3–3.4 | Chọn đội theo điểm đóng góp trong lần chạy thử. Khi làm task mới, ranker thu gọn đội giữa các lượt, dừng khi hơn hai phần ba ở cùng tầng nhất quán hoặc hết lượt. |
| A2A contributors | Đặc tả 1.0 tại thời điểm đọc, https://a2a-protocol.org/latest/specification/ | Send Message và Task lifecycle. Phần A2A/MCP từ What is A2A. | Phản hồi trực tiếp bằng Message hoặc trả Task theo dõi được. |
| Martin Kleppmann, How to do distributed locking | 08/02/2016, https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html | Ví dụ tiến trình bị dừng lâu, lease và phần fencing | Nơi nhận thao tác áp dụng thứ tự token để từ chối ghi cũ. Ví dụ bài 8 đặt lần ghi dùng token 42 trước yêu cầu đến muộn dùng token 41. |
| METR / Greenblatt, Cotra, Wijk | 26/08/2026, https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/ | Introduction, dates in scope, core takeaways; không toàn bộ 1.400+ dòng | Có shared unsanctioned message board giữa agents vốn cần tách biệt; không trình bày exploit instructions. |
| Anthropic Frontier Red Team, Patterns and problems | 13/08/2026, https://www.anthropic.com/research/multiagent-systems | Metadata và mở đầu/measuring coordination; phần đồ thị chi tiết đọc trong PDF local | Xác nhận nguồn gốc và phạm vi báo cáo; conformity/incompatible-goals details theo lecture. Mở thêm phần sau bằng web bị lỗi network; không nhận là đã đọc đầy đủ nguồn ngoài. |
| Nicholas Carlini / Anthropic, Building a C compiler | 05/02/2026, https://www.anthropic.com/research/building-c-compiler | Mở đầu, vòng điều phối, thiết kế kiểm thử, compiler oracle và kết quả/giới hạn | Đánh dấu việc trong Git, tách lỗi theo GCC, Linux 6.9, GCC torture, gần 2.000 phiên và chi phí API dưới 20.000 USD. GCC vẫn tham gia bước boot x86 16-bit, demo dùng assembler và linker từ GCC. |
| OpenAI, On the Navier–Stokes Millennium Prize Problem | 08/09/2026, https://openai.com/index/navier-stokes-solution/ | Mở đầu/thông báo và mô tả vấn đề | Xác nhận công ty công bố kết quả; chưa đọc/thẩm định proof, Lean hoặc prize status. Không lấy làm theorem đã kiểm độc lập. |

## Đính chính và giới hạn

- Shared task/control flows là định nghĩa làm việc. Single Agent có thể gọi tools đồng thời. Ranh giới workers/MAS fuzzy như Q&A 07:12–08:28; ghi rõ own loop/context thay vì chỉ đếm calls.
- Cost ordering SAS < centralized < swarms trên slide là thực nghiệm theo setup, không định luật. Wall-clock khác total tokens, model costs và integration effort.
- Các ký hiệu bảng complexity PDF 22 không được tự giải nghĩa khi transcript người trình bày không nhớ chắc. Giáo trình chỉ phân tích topology cụ thể.
- DyLAN truyền điểm đóng góp qua các phản hồi. Slide 27 ghi ngắn là 2/3. Paper v2 nêu hơn hai phần ba trong cùng một tầng, có thêm giới hạn lượt. Đồng thuận cần được kiểm lại bằng nguồn độc lập nếu sử dụng làm bằng chứng.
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

Ví dụ exporter và Kubernetes, message schema, sổ theo dõi, phép tính overhead và mười bài tập đều là diễn giải. Kubernetes dùng dữ liệu giả lập. Các benchmark và case study được đối chiếu từ báo cáo, chưa tái lập.
