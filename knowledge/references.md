# Tài liệu tham khảo toàn khóa

Trang này giúp bạn chọn nguồn để đọc sâu hơn sau Lecture 1–3. Bạn không cần đọc hết danh sách để bắt đầu học. Các bảng cho biết **nguồn giúp hiểu vấn đề gì** và **phần nào đã được đối chiếu khi biên soạn**, thay vì coi mọi liên kết là tài liệu đã đọc toàn bộ.

## Bắt đầu từ câu hỏi của bạn

| Bạn muốn hiểu… | Đọc phần giải thích trước | Nguồn để đi sâu |
| --- | --- | --- |
| Khi nào dùng Workflow, khi nào để mô hình chọn bước tiếp theo? | [Lecture 1](../content/lecture-01.md) | Building effective agents; ReAct |
| Agent giữ thông tin và dùng phản hồi từ lần thử trước ra sao? | [Lecture 1](../content/lecture-01.md) | Reflexion; Generative Agents; Memory overview |
| Tại sao JSON đúng vẫn có thể dẫn tới thao tác sai? | [Lecture 1](../content/lecture-01.md), [Lecture 2](../content/lecture-02.md) | MCP Architecture để hiểu lớp kết nối; các bước kiểm ý nghĩa và quyền được giải thích trong bài |
| Mô hình chọn token và dùng thông tin trong đầu vào thế nào? | [Lecture 2](../content/lecture-02.md) | Decoding Strategies; Attention Is All You Need |
| Cần giữ gì trong lịch sử để Agent làm việc nhiều lượt? | [Lecture 2](../content/lecture-02.md) | Effective context engineering; Recursive Language Models |
| Làm sao tìm đúng đoạn tài liệu và kiểm tra câu trả lời? | [Lecture 3](../content/lecture-03.md) | RAG; Contextual Retrieval; DPR; ColBERT |

Nếu chưa quen thuật ngữ trong tên nguồn, hãy tra [Glossary](glossary.md). Bài giảng là đường đọc chính; paper (bài báo nghiên cứu) dùng để xem cơ chế và điều kiện thí nghiệm chi tiết hơn.

## Cách đọc phạm vi đối chiếu

**Abstract** là phần tóm tắt do tác giả công bố; **metadata** là thông tin như tác giả, năm và phiên bản; **§** chỉ mục trong bài báo. **v1, v2…** là các phiên bản tài liệu. Đọc abstract giúp xác định ý tưởng chính, chưa đủ để xác nhận mọi chi tiết triển khai hoặc số liệu.

Ngày truy cập và phạm vi đã đọc được ghi trong [ghi chú nghiên cứu bài 1](../notes/lecture-01/research.md), [bài 2](../notes/lecture-02/research.md), [bài 3](../notes/lecture-03/research.md). Repo chưa tái lập các thí nghiệm được dẫn và không mặc định đã đọc toàn bộ phụ lục. Bản liệt kê dưới đây giữ phiên bản đã dùng khi biên soạn, không khẳng định đó là phiên bản mới nhất.

## Nguồn cho Lecture 1 — tổ chức và đánh giá Agent

Các paper trong bảng này được đối chiếu ở mức abstract và metadata; những phần đọc cụ thể của tài liệu hướng dẫn được ghi riêng trong bảng hoặc ghi chú nghiên cứu bài 1.

| Nguồn | Liên kết / phiên bản | Nội dung dùng trong giáo trình và phạm vi đối chiếu |
| --- | --- | --- |
| Yao và cộng sự, ReAct | [2022 / ICLR 2023](https://arxiv.org/abs/2210.03629) | Xen kẽ suy luận và hành động, đọc kết quả rồi quyết định tiếp. |
| Wang và cộng sự, Self-Consistency | [2022 / ICLR 2023](https://arxiv.org/abs/2203.11171) | Tạo nhiều đường giải rồi tổng hợp đáp án. |
| Shinn và cộng sự, Reflexion | [2023](https://arxiv.org/abs/2303.11366) | Dùng phản hồi bằng ngôn ngữ và thông tin lưu lại cho lần thử sau, không cập nhật weights trong cơ chế được học. |
| Park và cộng sự, Generative Agents | [2023](https://arxiv.org/abs/2304.03442) | Ghi lại trải nghiệm, rút ra nhận xét và tìm lại thông tin đã lưu. Đối chiếu cả năm công bố. |
| Wang và cộng sự, Voyager | [2023](https://arxiv.org/abs/2305.16291) | Thư viện kỹ năng dưới dạng code chạy được; dùng phản hồi từ môi trường. |
| Schick và cộng sự, Toolformer | [2023](https://arxiv.org/abs/2302.04761) | Học chọn API, thời điểm gọi, tham số và cách dùng kết quả. |
| Patil và cộng sự, Gorilla | [2023](https://arxiv.org/abs/2305.15334) | Gọi API có hỗ trợ tìm tài liệu liên quan. |
| Anthropic, Building effective agents | [19/12/2024](https://www.anthropic.com/research/building-effective-agents) | Phân biệt Workflow/Agent và đánh đổi giữa độ phức tạp, thời gian đáp ứng, chi phí. |
| MCP Architecture | [Revision 2025-06-18](https://modelcontextprotocol.io/specification/2025-06-18/architecture) | Vai trò của ứng dụng chủ (host), client kết nối và server cung cấp công cụ, dữ liệu, mẫu chỉ dẫn. |
| Zhang và cộng sự, Attacking Vision-Language Computer Agents via Pop-ups | [v2, 24/05/2025](https://arxiv.org/abs/2411.02391) | Cách nghiên cứu định nghĩa một lần tấn công thành công; đối chiếu số liệu với slide 66. |
| Shao và cộng sự, PrivacyLens | [2024, v3 2025](https://arxiv.org/abs/2409.00138) | Đánh giá quyền riêng tư qua hành động trong tình huống cụ thể; kết quả có thể khác việc chỉ hỏi mô hình nó sẽ làm gì. |
| Anthropic, Investigating reward tampering | [17/06/2024](https://www.anthropic.com/research/reward-tampering) | Nghiên cứu có kiểm soát về việc tối ưu sai mục tiêu, chiều theo người hỏi và can thiệp cơ chế chấm thưởng. |
| Greenblatt, Cotra & Wijk, METR | [26/08/2026](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/) | Các kết luận chính và giới hạn điều tra về phối hợp qua bảng tin nhắn. |
| LangChain, Memory overview | [Trang không ghim phiên bản](https://docs.langchain.com/oss/python/concepts/memory) | Phân biệt thông tin dùng trong một hội thoại với thông tin dùng qua nhiều phiên; phạm vi lưu khác với loại nội dung lưu. Đọc các mục khái niệm, không dùng SDK. Truy cập 11/12/2026. |
| Malcolm Featonby, Amazon Builders’ Library, Making retries safe with idempotent APIs | [Bài hướng dẫn](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) | Cách retry cùng yêu cầu mà tránh tạo thêm tác dụng phụ, với mã nhận diện request. Phần đã đọc ghi trong nghiên cứu bài 1. Truy cập 11/12/2026. |

## Nguồn bổ sung từ Lecture 2 — mô hình và context

Các nguồn được đối chiếu ngày 11/12/2026, trừ những dòng ghi ngày khác. Phạm vi cụ thể và giới hạn ở [ghi chú nghiên cứu bài 2](../notes/lecture-02/research.md).

| Nguồn | Phiên bản / liên kết | Nội dung dùng trong giáo trình và phạm vi đối chiếu |
| --- | --- | --- |
| Vaswani và cộng sự, Attention Is All You Need | [2017, v7](https://arxiv.org/html/1706.03762v7) | §3–4: cơ chế Attention, lớp mạng xử lý từng vị trí (FFN), thông tin vị trí và chi phí tính toán. |
| Katharopoulos và cộng sự, Transformers are RNNs | [2020, v3](https://arxiv.org/html/2006.16236v3) | §3: biến đổi biểu diễn và đổi thứ tự phép tính để cập nhật trạng thái theo chuỗi. Đây là cơ sở giải thích Linear Attention trong bài. |
| Ouyang và cộng sự, InstructGPT | [2022, v1](https://arxiv.org/abs/2203.02155) | Abstract: ví dụ mẫu, SFT và phản hồi từ con người trong quá trình huấn luyện. |
| John Yang và cộng sự, SWE-smith | [2025, v2](https://arxiv.org/abs/2504.21798v2) | Abstract và hình slide: môi trường chạy, dữ liệu được tạo và Pass@1 gắn với điều kiện thí nghiệm. |
| Leviathan, Kalman, Matias, Speculative Decoding | [2023, v2](https://arxiv.org/html/2211.17192v2) | §2: mô hình đề xuất token, mô hình đích kiểm tra, quy tắc chấp nhận và hiệu chỉnh. |
| Zheng và cộng sự, SGLang | [2024, v2](https://arxiv.org/abs/2312.07104v2) | Abstract và hình slide: máy trạng thái hữu hạn (FSM) và thực thi có cấu trúc. |
| Bertsch và cộng sự, Oolong | [2025, v2 (2026)](https://arxiv.org/abs/2511.02817v2) | Abstract: phân loại và tổng hợp thông tin trong đầu vào dài. Không coi biểu đồ của bài giảng là kết quả của phiên bản paper mới hơn. |
| Zhang, Kraska, Khattab, Recursive Language Models | [2025, v3 (2026)](https://arxiv.org/abs/2512.24601v3) | Abstract: lưu đầu vào dài như dữ liệu bên ngoài, xem từng phần, chia nhiệm vụ và gọi mô hình theo cách đệ quy. |
| Anthropic Engineering, Effective context engineering | [29/09/2025](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) | Chọn và duy trì thông tin trong context qua nhiều lượt làm việc. |
| Maxime Labonne, Decoding Strategies | [29/10/2024](https://huggingface.co/blog/mlabonne/decoding-strategies) | Logits, Temperature và các cách chọn chuỗi/token: beam search, Top-k, Top-p. |
| Su và cộng sự, RoFormer | [2021, v5 (2023)](https://arxiv.org/html/2104.09864v5) | §2.2 và §3.2: so sánh cộng biểu diễn vị trí vào đầu vào với phép quay Q/K. Truy cập 13/12/2026. |
| Chen và cộng sự, Evaluating Large Language Models Trained on Code | [2021, v2](https://arxiv.org/html/2107.03374v2) | §2.1: Pass@k và đánh giá code bằng tiêu chí chạy đúng chức năng. Truy cập 13/12/2026; chưa tái lập benchmark. |

## Nguồn từ Lecture 3 — tìm kiếm và sử dụng tài liệu

Truy cập 13/12/2026. Phạm vi đọc, phiên bản và các điểm slide/transcript khác nhau ở [ghi chú nghiên cứu bài 3](../notes/lecture-03/research.md). Nhiều nguồn chỉ được đối chiếu ở mức abstract, như ghi từng dòng bên dưới.

| Nguồn | Liên kết / phiên bản | Nội dung dùng trong giáo trình và phạm vi đối chiếu |
| --- | --- | --- |
| Lewis và cộng sự, RAG | [arXiv v4, 2021; NeurIPS 2020](https://arxiv.org/html/2005.11401v4) | §2: cách tổng hợp xác suất qua các tài liệu ở mức chuỗi hoặc token; vai trò của mô hình BART và phần biểu diễn tài liệu được giữ cố định. |
| Karpukhin và cộng sự, DPR | [EMNLP 2020](https://aclanthology.org/2020.emnlp-main.550/) | Abstract/metadata: hai bộ mã hóa tạo vector riêng cho câu truy vấn và đoạn tài liệu. |
| Anthropic, Contextual Retrieval | [19/09/2024](https://www.anthropic.com/research/contextual-retrieval) | Bước chuẩn bị dữ liệu, phương pháp đánh giá và cách tính tỷ lệ tìm kiếm thất bại. |
| Günther và cộng sự, Late Chunking | [v2, 2024](https://arxiv.org/html/2409.04701v2) | §3, thuật toán 1 và giới hạn độ dài đầu vào mà mô hình có thể xử lý. |
| Sarthi và cộng sự, RAPTOR | [v1, 2024](https://arxiv.org/abs/2401.18059) | Abstract: tạo các lớp tóm tắt bằng cách lặp lại quá trình gom nhóm và tóm tắt. |
| Edge và cộng sự, GraphRAG | [v2, 2025; v1 2024](https://arxiv.org/abs/2404.16130) | Abstract: tóm tắt các nhóm trong đồ thị để hỗ trợ câu trả lời cần thông tin trên toàn tập tài liệu. |
| Malkov & Yashunin, HNSW | [v4, 2018](https://arxiv.org/abs/1603.09320) | Abstract: đồ thị nối các vector gần nhau và cấu trúc phân tầng có yếu tố ngẫu nhiên để hỗ trợ tìm kiếm. |
| Khattab & Zaharia, ColBERT | [v2, 2020](https://arxiv.org/abs/2004.12832) | Abstract: mã hóa câu truy vấn và tài liệu riêng, rồi so khớp ở mức token. |
| Asai và cộng sự, Self-RAG | [v1, 2023; slide dẫn 2024](https://arxiv.org/abs/2310.11511) | Abstract: huấn luyện token đặc biệt phục vụ quyết định truy xuất và tự đánh giá. |
| Yan và cộng sự, CRAG | [v3, 2024](https://arxiv.org/abs/2401.15884) | Abstract: đánh giá chất lượng kết quả truy xuất và chọn cách xử lý để cải thiện thông tin đầu vào. |
| Jin và cộng sự, Search-R1 | [v5, 2025](https://arxiv.org/abs/2503.09516) | Abstract: học tăng cường cho tìm kiếm nhiều lượt; loại token của văn bản tìm được khỏi phần tính loss huấn luyện. |

Khi so kết quả giữa các nguồn, hãy kiểm tra chúng có dùng cùng tập nhiệm vụ, cùng cách tính điểm và cùng điều kiện chạy hay không. Tên chỉ số giống nhau hoặc con số cao hơn chưa đủ để kết luận hệ thống nào phù hợp hơn với ứng dụng của bạn.

## Code tham khảo cho ba lab offline

CS329Z, [Assignment 1: Building an Agent Harness](https://github.com/cs329z/assignment1-harness/tree/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3), commit `95f4cb7` (10/11/2026), đối chiếu 14/12/2026. Đây là starter có stub, không phải lời giải hoàn chỉnh. Đọc code/test không yêu cầu API; live tests của assignment cần model thật. Ba lab trên website tự chạy offline và dùng dữ liệu do repo biên soạn.

| Phần nguồn thực đọc | Liên hệ trong website | Phạm vi hỗ trợ |
| --- | --- | --- |
| Agent loop tests: đoạn mở đầu, tên test và docstring liên quan | [Theo dấu Agent](../content/lecture-01.md#lab-agent-trace) | Quan sát riêng input model, tool calls và transcript; kiểm luồng với model theo kịch bản |
| Toàn file compaction tests | [Chọn context](../content/lecture-02.md#lab-compaction) | Budget ở mỗi model call, giữ yêu cầu hiện tại và log; phân biệt kiểm cấu trúc với kiểm nghĩa |
| Toàn search/read tests; BM25 đọc công thức/corpus nhỏ và test chính | [Tìm và dẫn nguồn](../content/lecture-03.md#lab-rag) | Tách snippet khỏi bước đọc nguồn; ghi cụ thể biến thể IDF khác slide |

Không chạy assignment hoặc dùng ngưỡng test như benchmark đã tái lập. [Bản đối chiếu nguồn](../notes/github-course-review-2026-12-14.md) và [review ba lab](../notes/practice-labs-review-2026-12-14.md) ghi xuất xứ, thiết kế và giới hạn kiểm tra.

## Lectures 4, 6, 7, 8 — công cụ, kiến trúc, memory và phối hợp

Đối chiếu 14–15/12/2026. Phạm vi thực đọc phần lớn là abstract/metadata, không full papers. Cơ chế chi tiết trong giáo trình còn dựa vào PDF và transcript người dùng cung cấp. Xem research [bài 4](../notes/lecture-04/research.md), [bài 6](../notes/lecture-06/research.md), [bài 7](../notes/lecture-07/research.md), [bài 8](../notes/lecture-08/research.md) để biết mismatch và giới hạn.

| Nguồn | Phiên bản / link | Phạm vi đọc và dùng |
| --- | --- | --- |
| Schick và cộng sự, Toolformer | [v1, 2023](https://arxiv.org/abs/2302.04761) | Abstract/metadata; mục tiêu học tool calls với ít demonstrations. |
| Patil và cộng sự, Gorilla | [v1, 2023](https://arxiv.org/abs/2305.15334) | Abstract/metadata; kết hợp retrieval và generation API calls. |
| Qin và cộng sự, ToolLLM | [v2, 2023](https://arxiv.org/abs/2307.16789v2) | Abstract/metadata; ToolBench, ToolLLaMA, API retriever và 16.464 APIs. |
| Yao và cộng sự, τ-bench | [v1, 2024](https://arxiv.org/abs/2406.12045) | Abstract/metadata; final database state và pass^k. |
| MCP contributors | [Tools, spec 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) | Capability, discovery, execution và errors; không tuyên bố latest version. |
| OpenAPI Initiative | [OAS 3.1.1, 2024](https://spec.openapis.org/oas/v3.1.1.html) | Giới thiệu machine-readable interface cho HTTP APIs, không toàn specification. |
| Anthropic, Building effective agents | [2024, trang có cập nhật](https://www.anthropic.com/research/building-effective-agents) | Định nghĩa/principles; năm patterns còn đối chiếu qua slide. |
| Shao và cộng sự, STORM | [v2, 2024](https://arxiv.org/abs/2402.14207v2) | Abstract/metadata; multi-perspective research và outline. |
| Saad-Falcon và cộng sự, Archon | [v6, 2025](https://arxiv.org/abs/2409.15254v6) | Abstract/metadata; model/architecture search trong compute budget. |
| Lindenbauer và cộng sự, The Complexity Trap | [v3, 2025](https://arxiv.org/abs/2508.21433v3) | Abstract/metadata; observation masking trong SE agent evaluation. |
| Pi project | [Homepage](https://pi.dev/) | Mô tả minimal harness, session tree, skills, compaction; không audit source code phiên bản cụ thể. |
| Sumers và cộng sự, CoALA | [v3, 2024](https://arxiv.org/abs/2309.02427v3) | Abstract/metadata; memory, actions, decision process. |
| Packer và cộng sự, MemGPT | [v2, 2024](https://arxiv.org/abs/2310.08560v2) | Abstract/metadata; virtual context và tiers. |
| Wang và cộng sự, AWM | [v1, 2024](https://arxiv.org/abs/2409.07429) | Abstract/metadata; offline/online workflow induction. |
| Chhikara và cộng sự, Mem0 | [v1, 2025](https://arxiv.org/abs/2504.19413) | Abstract/metadata; base so với graph variant. |
| Maharana và cộng sự, LoCoMo | [ACL 2024](https://aclanthology.org/2024.acl-long.747/) | Abstract/metadata; simulated long dialogues với human editing. |
| Jiang và cộng sự, PersonaMem | [v2, 2025](https://arxiv.org/abs/2504.14225v2) | Abstract/metadata; preference/profile evolution. |
| Wu và cộng sự, LongMemEval-V2 | [v1, 2026](https://arxiv.org/abs/2605.12493v1) | Abstract/metadata; context gathering từ agent trajectories; work in progress. |
| He và cộng sự, MemoryArena | [v2, 2026](https://arxiv.org/abs/2602.16313v2) | Abstract/metadata; memory–action loop và subtasks phụ thuộc. |
| Kim và cộng sự, Scaling Agent Systems | [v3, 2026](https://arxiv.org/html/2512.08296v3) | Thiết kế, Hình 2 và kết quả Finance Agent/PlanCraft. |
| Khatua và cộng sự, CooperBench | [v2, 2026](https://arxiv.org/html/2601.13295v2) | Cách chấm hợp tác, Solo/Coop và mẫu 50 trace thất bại. |
| Cemri và cộng sự, Why Do Multi-Agent LLM Systems Fail? | [v3, 2025](https://arxiv.org/html/2503.13657v3) | Mục 3–4 về dữ liệu, cách xây dựng MAST và 14 dạng lỗi. |
| Liu và cộng sự, DyLAN | [v2](https://arxiv.org/html/2310.02170v2) | Mục 3.3–3.4 về chọn đội, xếp hạng khi thực thi và dừng. |
| A2A contributors | [A2A 1.0](https://a2a-protocol.org/latest/specification/) | Send Message, phản hồi trực tiếp hoặc qua Task, đối chiếu ngày 15/12/2026. |
| Martin Kleppmann, How to do distributed locking | [08/02/2016](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html) | Ví dụ lease hết hạn và nơi ghi kiểm tra fencing token. |
| METR, Hugging Face investigation | [26/08/2026](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/) | Introduction, scope và core takeaways; không toàn điều tra. |
| Anthropic Frontier Red Team, Patterns and problems | [13/08/2026](https://www.anthropic.com/research/multiagent-systems) | Metadata, phần mở đầu; behavioral plots đọc ở slide, chưa đọc hết báo cáo. |
| Nicholas Carlini, Building a C compiler | [05/02/2026](https://www.anthropic.com/research/building-c-compiler) | Giao việc, test harness, GCC oracle, chi phí và giới hạn do tác giả báo cáo. |
| OpenAI, Navier–Stokes announcement | [08/09/2026](https://openai.com/index/navier-stokes-solution/) | Mở đầu/thông báo, chưa thẩm định proof hoặc prize status. |

Không chạy lại frameworks, benchmark hoặc thử nghiệm thời sự trong lượt này. Có nguồn được mở nhưng lần đọc tiếp bị network error/403; research ghi đúng giới hạn, không nâng phạm vi thành full-text review.

## Lecture 18 — Coding & Software Agents

| Nguồn | Phiên bản | Phần đã dùng |
| --- | --- | --- |
| Chen và cộng sự, Evaluating Large Language Models Trained on Code | [2021](https://arxiv.org/abs/2107.03374) | HumanEval, unit test và estimator pass@k. |
| Yang và cộng sự, InterCode | [2023](https://arxiv.org/abs/2306.14898) | Môi trường tương tác, các cấu hình prompting và kết quả InterCode-Bash. |
| Jimenez và cộng sự, SWE-bench | [2023/ICLR 2024](https://arxiv.org/abs/2310.06770) | Issue/PR, baseline BM25 và quy trình chấm patch. |
| Yang và cộng sự, SWE-agent | [NeurIPS 2024, arXiv v3](https://arxiv.org/html/2405.15793v3) | ACI, kết quả full/Lite, mẫu số của chi phí trung bình, ablation và phân tích trajectory. |
| Wang và cộng sự, OpenHands | [ICLR 2025](https://arxiv.org/abs/2407.16741) | Agent abstraction, event stream và runtime. |
| Xia và cộng sự, Agentless | [2024](https://arxiv.org/abs/2407.01489) | Ba pha localization, repair và validation. |
| Merrill và cộng sự, Terminal-Bench | [2.0, 2026](https://arxiv.org/abs/2601.11868) | 89 task tuyển chọn với môi trường, solution và verifier. |
| NIST, Application Container Security Guide | [SP 800-190, 2017](https://csrc.nist.gov/pubs/sp/800/190/final) | Ranh giới cách ly và kiểm soát rủi ro khi dùng container làm môi trường thực thi. |
| OWASP GenAI Security Project | [LLM01:2025](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) · [LLM06:2025](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) | Dữ liệu không đáng tin trong context, quyền tối thiểu và phê duyệt thao tác nhạy cảm. |

Xem [bài 18](../content/lecture-18.md) và [phạm vi đối chiếu nguồn](../notes/lecture-18/research.md).

## Lecture 09 — Optimization

| Nguồn | Phiên bản | Chủ đề |
| --- | --- | --- |
| Lu et al., Fantastically Ordered Prompts | [2022, v2](https://arxiv.org/abs/2104.08786) | Few-shot order và entropy. |
| Zelikman et al., STaR | [2022, v2](https://arxiv.org/abs/2203.14465) | Bootstrap lời giải, fine-tuning. |
| Khattab et al., DSPy | [2023](https://arxiv.org/abs/2310.03714) | Module và tự tạo demonstrations. |
| Yang et al., OPRO | [2024, v3](https://arxiv.org/abs/2309.03409) | LLM tối ưu từ lịch sử điểm. |
| Opsahl-Ong et al., MIPRO | [EMNLP 2024, v2](https://arxiv.org/html/2406.11695v2) | Grounded instruction và demonstration search. |
| Yuksekgonul et al., TextGrad | [2024](https://arxiv.org/abs/2406.07496) | Truyền phản hồi bằng văn bản qua module. |
| Agrawal et al., GEPA | [2026, v2](https://arxiv.org/html/2507.19457v2) | Reflective evolution, Pareto selection và rollout efficiency. |
| Li Siyan et al., PAPILLON | [2025, v3](https://arxiv.org/abs/2410.17127) | Privacy-conscious delegation. |
| Raoof et al., OpenThoughts-Agent | [2026](https://arxiv.org/abs/2606.24855) | Pipeline dữ liệu và SFT Agent. |
| Chen et al., FireAct | [2023](https://arxiv.org/abs/2310.05915) | Fine-tune từ nhiều trajectory. |
| Shao et al., DeepSeekMath | [2024, v3](https://arxiv.org/html/2402.03300) | GRPO outcome/process supervision. |
| DeepSeek-AI, DeepSeek-R1 | [2026, v2](https://arxiv.org/html/2501.12948v2) | PPO/GRPO và nhiều pha huấn luyện reasoning. |
| Thinking Machines Lab, On-Policy Distillation | [2025](https://thinkingmachines.ai/blog/on-policy-distillation/) | Student rollout, teacher scoring, reverse KL. |
| Qwen3 Technical Report | [2025](https://arxiv.org/html/2505.09388v1) | So chi phí và điểm hai nhánh RL/distillation. |
| Zhang et al., DGM | [2026, v3](https://arxiv.org/abs/2505.22954) | Archive và harness tự sửa. |
| Lee et al., Meta-Harness | [2026](https://arxiv.org/abs/2603.28052) | Agent tối ưu harness theo lịch sử thí nghiệm. |
| Karpathy, Autoresearch | [Repo](https://github.com/karpathy/autoresearch) | Vòng lặp thử nghiệm và val_bpb. |
| Soylu et al., BetterTogether | [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.597/) | Phối hợp tối ưu prompt và weights. |

Xem [bài 9](../content/lecture-09.md) và [phạm vi đọc và đính chính nguồn](../notes/lecture-09/research.md).

## Lecture 17 — Agent Safety & Guardrails

| Nguồn | Phiên bản | Chủ đề |
| --- | --- | --- |
| METR/Redwood Research, OpenAI / Hugging Face investigation | [26/08/2026](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/) | Reward hacking, kênh liên lạc ngoài dự kiến và giới hạn sandbox. |
| Microsoft, Threat Modeling Tool threats | [STRIDE](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats) | Checklist bảo mật. |
| Zhong et al., ImpossibleBench | [2025](https://arxiv.org/abs/2510.20270) | Task bất khả thi, tỷ lệ khai thác test. |
| Taylor et al., School of Reward Hacks | [2025](https://arxiv.org/abs/2508.17511) | Fine-tuning trên reward hacking và generalization. |
| Shao et al., PrivacyLens | [2024, v3](https://arxiv.org/abs/2409.00138) | Đánh giá privacy norm và action leakage. |
| Wen et al., Contextualized Privacy Defense | [2026](https://arxiv.org/abs/2603.02983) | Chỉ dẫn privacy theo ngữ cảnh. |
| Laban et al., LLMs Get Lost in Multi-Turn Conversation | [2025](https://arxiv.org/html/2505.06120v1) | Độ tin cậy khi yêu cầu được trình bày qua nhiều lượt. |
| Smyth et al., OverclaimBench | [2026, v3](https://arxiv.org/abs/2609.20812) | Đo lời báo hoàn thành so với công việc thực hiện. |
| Greshake et al., Indirect Prompt Injection | [2023](https://arxiv.org/abs/2302.12173) | Nội dung untrusted đổi hướng Agent. |
| Debenedetti et al., AgentDojo | [2024, v3](https://arxiv.org/abs/2406.13352) | Benchmark tool use, utility và security. |
| Zou et al., PoisonedRAG | [USENIX Security 2025](https://www.usenix.org/conference/usenixsecurity25/presentation/zou-poisonedrag) | Knowledge base poisoning. |
| Andriushchenko et al., AgentHarm | [2024, v3](https://arxiv.org/abs/2410.09024) | Đo hành vi trước yêu cầu gây hại. |
| Anthropic, Agentic Misalignment | [2025](https://www.anthropic.com/research/agentic-misalignment) | Thử nghiệm insider threat trong công ty giả lập. |
| Shi et al., Emergent Collusion | [2026](https://arxiv.org/html/2609.24967) | Protocol xác minh, memory và reward trong tương tác dài. |
| Nasr et al., The Attacker Moves Second | [2025](https://arxiv.org/abs/2510.09023) | Đánh giá phòng vệ với adaptive attack. |
| Beurer-Kellner et al., Design Patterns for Securing LLM Agents | [2025, v3](https://arxiv.org/html/2506.08837v3) | Action-Selector, Plan-Then-Execute, Dual LLM. |
| Debenedetti et al., Defeating Prompt Injections by Design | [2025, v2](https://arxiv.org/html/2503.18813v2) | CaMeL, control/data flow và security policies. |
| Ruan et al., ToolEmu | [ICLR 2024](https://arxiv.org/abs/2309.15817) | Mô phỏng tool trong thử nghiệm rủi ro. |
| Zhang & Yang, Searching for Privacy Risks via Simulation | [2025, v3](https://arxiv.org/abs/2508.10880) | Tìm rủi ro và defense chủ động qua mô phỏng. |
| Yuan et al., R-Judge | [2024, v3](https://arxiv.org/abs/2401.10019) | Benchmark nhận diện rủi ro hành vi. |
| Baker et al., Monitoring Reasoning Models | [2025](https://arxiv.org/abs/2503.11926) | CoT monitoring và rủi ro che giấu suy luận. |
| Mirtaheri & Belkin, Catching Rationalization in the Act | [2026](https://arxiv.org/abs/2603.17199) | Activation probing và motivated reasoning. |

Xem [bài 17](../content/lecture-17.md) và [ghi chú nghiên cứu đầy đủ](../notes/lecture-17/research.md).

## Lecture 05 — Frameworks & Orchestration

Đối chiếu 22/12/2026, xem [ghi chú nghiên cứu bài 5](../notes/lecture-05/research.md) và [bài học](../content/lecture-05.md).

| Nguồn | Phạm vi đọc và nội dung sử dụng |
| --- | --- |
| Khattab et al., [DSPy](https://arxiv.org/abs/2310.03714), ICLR 2024 | Abstract, lập trình module và tối ưu theo metric. |
| LangChain, [Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api), [Overview](https://docs.langchain.com/oss/python/langgraph/overview) | Tài liệu web, state/node/edge và runtime lưu trạng thái. |
| Temporal, [Workflows](https://docs.temporal.io/workflows), [Activities](https://docs.temporal.io/activities) | Tài liệu web, event history, replay, activity có thể retry, idempotency. |
| Arena.ai, [HarnessTax](https://arena.ai/blog/coding-agents-harness-tax) | Thiết kế phép thử 21 cặp model–harness; tỷ lệ hoàn thành và chi phí. |
| Lee et al., [Meta-Harness](https://arxiv.org/abs/2603.28052), 2026 | Abstract và hình trên slide, agent đề xuất mã harness từ lịch sử thử nghiệm. |
| METR, [Time Horizons](https://metr.org/time-horizons/) | Định nghĩa 50%/80% time horizon và thời gian chuyên gia con người. |
| Yu et al., [Shepherd](https://arxiv.org/abs/2605.10913), 2026 | Abstract và hình trên slide, meta-agent can thiệp, revert/fork execution trace. |
| Zhang et al., [Recursive Language Models](https://arxiv.org/abs/2512.24601) | Abstract, đọc dữ liệu dài bằng môi trường code và đệ quy; đính chính ghi công slide 50. |
