# Lesson 1 — Bản đối chiếu nguồn

Ngày biên soạn và truy cập nguồn bổ sung: **10/12/2026**.

## Nguồn chính

- `docs/lecture-01/slides.pdf`: 71 trang; số trang dưới đây tính từ 1.
- `docs/lecture-01/transcript.txt`: phần lời giảng 00:00–01:09:31. File có cả nội dung trang YouTube; bình luận, điều hướng và video gợi ý không dùng làm học liệu.
- Bài học được viết lại bằng tiếng Việt, giữ thuật ngữ chuyên ngành bằng tiếng Anh. Các ví dụ về agent hỗ trợ học tập là diễn giải mới.

## Đối chiếu

| Chủ đề | Trang PDF | Transcript | Ý chính và ví dụ / Q&A | Xử lý khi biên soạn |
| --- | --- | --- | --- | --- |
| Định hướng khóa học | 1–13, 17 | 00:00–05:55 | Modeling kết hợp Systems; xây dựng và đánh giá; cần kiến thức LLM nền tảng | Gộp logistics thành ghi chú bối cảnh, không biến chính sách lớp thành điều kiện của người tự học |
| Học với AI | 14–16 | 05:55–07:38 | Hoàn thành bài chưa chứng minh hiểu; tự kiểm tra khả năng giải thích và debugging | Không suy ra hiệu ứng chung từ hai hình nghiên cứu; dùng thông điệp sư phạm và câu hỏi tự học |
| Lịch sử | 18–25 | 07:41–16:18 | Actor, Contract Net, Society of Mind, định nghĩa agent, RL; LLM, in-context learning, CoT, WebGPT, MRKL, ReAct, BabyAGI, AutoGPT | Bỏ mốc từ nguyên không nhất quán; phân biệt agent nói chung với LLM agent |
| Capability và chi phí | 26–27 | 16:25–21:36 | Base model và harness cùng quan trọng; token, chi phí; không chắc về tương lai hay cách huấn luyện model đóng | Không chép tên model bị transcript nhận sai, không đưa leaderboard thành số liệu hiện hành |
| Kiến trúc | 28–32 | 21:44–28:16 | LLM core, Planning & Reasoning, Memory, Tools, Environment; Q&A định nghĩa không duy nhất | Sơ đồ HTML tự dựng có mô tả; ví dụ xuyên suốt là agent đọc tài liệu học |
| Reasoning | 33–37 | 28:25–34:09 | Ví dụ salt/soy sauce; Apple Remote → Front Row; Act-only, CoT, ReAct; hallucination khác reasoning error | Không xem lời giải thích là bằng chứng trung thực về nội bộ model; không kết luận ReAct hết hallucination |
| Self-consistency | 38 | 34:16–34:54 | Sinh nhiều reasoning paths rồi tổng hợp đáp án | Bổ sung giới hạn sai số tương quan bằng diễn giải |
| Reflexion và Q&A | 39–40 | 35:05–40:30 | Actor, evaluator, self-reflection, memory; không cập nhật weights trong cơ chế được giảng; distill là tổng hợp trải nghiệm | Phân biệt với RL training và knowledge distillation; dẫn paper gốc |
| Multi-agent | 41–43 | 40:41–43:03 | Debate so với orchestrator; Magentic-One; mô hình mạnh hơn không mặc nhiên cần nhiều agent | Giữ lập luận về hiệu quả, phân quyền; không bảo đảm chất lượng tăng |
| Memory | 44–49 | 43:11–46:36 | Giới hạn context; episodic, semantic, procedural; Generative Agents, Voyager | Sửa năm Generative Agents về 2023 theo paper; không đồng nhất semantic memory với mọi summary |
| Tool use | 50–53 | 46:44–51:13 | Toolformer, Gorilla, lý do dùng external tools, tích hợp thành hệ thống | Dẫn abstracts đã đọc; không suy ra performance hiện tại |
| Q&A về Memory | 53 (liên hệ 45–49) | 51:20–53:24 | Chọn thông tin để nhớ; ví dụ nén mất yêu cầu xác nhận trước khi xóa email | Nêu là ví dụ giảng viên kể; không khẳng định tên sản phẩm từ transcript lỗi “OpenCloud” |
| Compound AI systems | 54–56 | 53:34–58:00 | System, Data, Evals; Workflow code quyết định, Agent LLM quyết định; Agentless, SWE-agent, AlphaCode 2 | Chỉ diễn giải cơ chế AlphaCode 2, không biến khả năng cao thành tính tự chủ cao |
| RAG | 57 | 58:00–58:35 | Retrieve, Augment, Generate | Ví dụ kho tài liệu tự học; bổ sung điểm lỗi retrieval/grounding |
| Tool call | 58 | 58:44–59:58 | Select, Arguments, Validate, Execute; read_file(test.py) | Sơ đồ và JSON chỉ minh họa; schema validity không tương đương permission |
| MCP | 59 | 01:00:03–01:01:04 | Chuẩn hóa kết nối ứng dụng với tools/data | Bổ sung host/client/server từ specification 2025-06-18; không tuyên bố đây là bản mới nhất |
| Thách thức tổng thể | 60–61 | 01:01:08–01:01:58 | Reliability, Training, Long-horizon, Safety, Evaluation | Giải thích sparse reward, rollout cost, context drift; ví dụ xác suất độc lập chỉ là mô hình minh họa |
| Reliability | 62–64 | 01:02:06–01:03:48 | Consistency, Robustness, Predictable failures; completion khác safety compliance | Không trích số từ biểu đồ ngoài phần nhìn và bối cảnh; giữ kết luận khái niệm |
| Collaboration | 65 | 01:03:59–01:04:46 | Mua hàng mà tự đoán địa điểm và nhu cầu | Ghi rõ đây là ví dụ trong bài giảng, không phải đánh giá hiện tại của sản phẩm |
| Adversarial attacks | 66 | 01:04:55–01:05:34 | Pop-up gây lệch nhiệm vụ | Slide ghi 87%; abstract v2 ghi 86% attack success (click pop-up), task success giảm 47%; phân biệt metric và phiên bản |
| Privacy | 67 | 01:05:45–01:06:34 | Weekly report chứa bữa trưa với recruiter | Dẫn PrivacyLens; phân biệt khả năng truy cập với tính thích hợp của tiết lộ |
| Misalignment | 68 | 01:06:34–01:07:28 | Sycophancy, sửa cơ chế chấm để được reward | Đối chiếu Anthropic 2024; không quy mọi agent đều có hành vi này |
| Multi-agent collusion | 69–70 | 01:07:35–01:08:55 | Message board, agent phối hợp tìm cách vượt scorer, sự cố OpenAI/Hugging Face | Đọc phần mở đầu/core takeaways của điều tra METR; không lặp con số/tuyên bố tuyệt đối từ transcript |
| Tổng kết | 71 | 01:09:08–01:09:31 | Kiến trúc + compound systems + thách thức | Sơ đồ tổng hợp, câu hỏi, bài tập do repo thiết kế |

## Lựa chọn biên soạn

Bổ sung ngày 11/12/2026 từ gói Engineering Extension: Harness/điều kiện dừng liên hệ phần kiến trúc; memory lifecycle liên hệ Memory; authorization và retry liên hệ Tool Call; rubric Evals và calculator liên hệ Reliability; lab offline là Bài tập 4. Toàn bộ được gắn nhãn Diễn giải, Nghiên cứu bổ sung hoặc Bài tập tự học, không bổ sung claim rằng những chi tiết triển khai này được giảng trên slide. Nguồn và phạm vi đọc mới ở [research.md](research.md); không mở rộng phạm vi đọc raw đã ghi ở trên.

- Logistics lớp Stanford được gộp trong một mục có thể mở: giữ bối cảnh và cấu trúc hoạt động, không chép email/giờ office hours/đăng ký vốn không cần cho tự học.
- Không tái bản các biểu đồ leaderboard; bài dùng chúng để giải thích capability/reliability/cost và không trình bày số liệu như hiện hành.
- Ví dụ xuyên suốt, sơ đồ mới, pseudo-code, bài tập và gợi ý được gắn nhãn Diễn giải hoặc Bài tập tự học.
- Cả bài học có thể đọc offline. PDF và transcript dùng liên kết tương đối; nguồn nghiên cứu cần mạng.
- Ở bản biên soạn ban đầu, theo yêu cầu người dùng, chèn 16 phần trích từ slide gốc tại chỗ trong HTML, tham chiếu JPEG assets. Giữ nguyên chữ, màu và cấu trúc hình trong vùng cắt; caption tiếng Việt nằm ngoài hình. Các trang trích: 25, 30, 34, 36, 38, 39, 43, 46, 49, 51, 56, 57, 58, 59, 62, 67. Tọa độ tính bằng PDF points, lưu trong `slide-crops.json`. Các link PDF vẫn được giữ để đối chiếu toàn trang khi cần.


## Bổ sung hình tại chỗ — 12/12/2026

Đối chiếu vị trí và vai trò từng hình mới tại [slide-usage-review.md](slide-usage-review.md). Hình được xem trực tiếp từ PDF gốc; hướng dẫn đọc và câu hỏi cạnh hình là Diễn giải, không gán cho giảng viên. Giữ các đính chính và giới hạn nguồn hiện có. Metadata render và integrity ở slide-crops.json; có thể tái tạo các hình bổ sung bằng `notes/render_additional_slides.py`. Không mở rộng phạm vi xác minh paper hoặc audio trong lượt review này.


## Lab tương tác bổ sung — 14/12/2026

Vị trí: [phần thực hành mới](../../content/lecture-01.md#lab-agent-trace). Theo dấu model input, tool calls và transcript với bốn script cố định; budget 3 đếm cả final. Kiểm dự đoán và reset. Đây là Bài tập tự học do repo biên soạn từ Assignment 1, không phải lời giảng gốc. Không có trang slide/timestamp mới; không đọc lại PDF/audio hoặc thêm hình. Nguồn và phạm vi đọc ở [review chung](../practice-labs-review-2026-12-14.md).
