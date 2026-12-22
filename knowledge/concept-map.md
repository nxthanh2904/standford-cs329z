# Quan hệ kiến thức toàn khóa

Bản đồ giúp bạn trả lời ba câu hỏi: **ứng dụng điều phối mô hình thế nào; mô hình tạo câu trả lời ra sao; tài liệu được tìm và kiểm tra bằng cách nào?** Nội dung hiện bao quát Lecture 1–3.

Bạn có thể đọc phần tóm tắt của từng bài trước rồi mới xem các nhánh. Thuật ngữ có giải thích ở [Glossary](glossary.md); cơ chế chi tiết và bài tập nằm trong từng bài học.

**Cách đọc mũi tên:** ở bài 1 và bài 2, mũi tên nối một chủ đề với thành phần hoặc vấn đề liên quan, không có nghĩa mọi hệ thống đều phải chạy lần lượt qua tất cả các ô. Ở bài 3, phần lớn mũi tên mô tả luồng xử lý dữ liệu; có cả nhánh lựa chọn và vòng quay lại tìm kiếm.

## Lecture 1 — từ mô hình trả lời đến hệ thống làm việc

Ý chính: một ứng dụng Agent cần cả mô hình lẫn code điều phối, công cụ và bước kiểm tra. Điểm phân biệt với Workflow là **ai quyết định bước tiếp theo**: code định trước, hay mô hình được chọn trong phạm vi cho phép?

**Diễn giải bằng ví dụ cho dev:** với yêu cầu “tìm nguyên nhân lỗi đăng nhập”, Agent có thể chọn đọc log, tìm tài liệu API rồi kiểm tra giả thuyết. Kết quả đọc log là Observation; yêu cầu gọi công cụ là Action. Harness là phần code quản lý vòng lặp đó, bao gồm kiểm quyền và giới hạn số lượt.

```mermaid
flowchart TD
    Compound[Compound AI Systems: kết hợp mô hình với các thành phần khác] --> Workflow[Workflow: code định trước luồng bước đi]
    Compound --> Agent[Agent: mô hình chọn bước tiếp theo]
    Agent --> Loop[Agent Loop: nhận thông tin, hành động, đọc kết quả]
    Loop --> Reasoning[Planning & Reasoning: lập kế hoạch và suy luận]
    Loop --> Memory[Memory: thông tin giữ để dùng lại]
    Loop --> Tools[Tools: công cụ ứng dụng cho phép gọi]
    Tools --> Environment[Environment: file, API và hệ thống bên ngoài]
    Environment --> Observation[Observation: dữ liệu hoặc lỗi nhận về]
    Observation --> Loop
    Reasoning --> ReAct[ReAct: xen kẽ suy luận và hành động]
    Reasoning --> SC[Self-consistency: tổng hợp nhiều đường giải]
    Reasoning --> Reflexion[Reflexion: dùng phản hồi cho lần thử sau]
    Reflexion --> Memory
    Memory --> Episodic[Episodic: sự việc đã xảy ra]
    Memory --> Semantic[Semantic: kiến thức]
    Memory --> Procedural[Procedural: cách làm]
    Tools --> RAG[RAG: tìm tài liệu để hỗ trợ trả lời]
    Tools --> MCP[MCP: giao thức kết nối tools và dữ liệu]
    Agent --> Evals[Evals: đánh giá bằng nhiệm vụ và tiêu chí cụ thể]
    Evals --> Capability[Capability: làm được việc gì]
    Evals --> Reliability[Reliability: làm đúng ổn định đến đâu]
    Evals --> Safety[Safety: có tuân thủ giới hạn để tránh gây hại]
```

Khi đọc các nhánh, hãy giữ ba phân biệt: RAG có thể là một Workflow với các bước cố định; MCP chuẩn hóa kết nối nhưng không tự kiểm tra câu trả lời; và một lần hoàn thành nhiệm vụ chưa chứng minh hệ thống hoạt động ổn định hoặc an toàn.

**Tự kiểm tra:** nếu code luôn chạy “tìm tài liệu → gọi mô hình → trả lời”, thành phần nào được quyền đổi thứ tự hoặc thêm bước? Câu trả lời giúp bạn nhận diện quyền quyết định luồng của hệ thống.

Đọc tiếp: [Lecture 1](../content/lecture-01.md), [bản đối chiếu nguồn](../notes/lecture-01/source-map.md).

## Lecture 2 — mô hình sinh câu trả lời và ứng dụng chuẩn bị context

Ý chính: mô hình tạo câu trả lời từng token; ứng dụng quyết định thông tin nào được đưa vào mỗi lần xử lý. Bạn có thể học **cách chọn và giữ thông tin cần thiết (Context Engineering)** trước, rồi quay lại cơ chế Attention hoặc Training khi cần hiểu sâu hơn.

**Diễn giải bằng ví dụ cho dev:** khi Agent sửa lỗi qua nhiều lượt, context nên giữ yêu cầu gốc, đoạn code liên quan và kết quả tests mới nhất. Nếu chỉ nối thêm mọi log, đầu vào dài hơn nhưng có thể khó dùng hơn. Compaction là rút gọn lịch sử mà vẫn giữ trạng thái cần để tiếp tục.

```mermaid
flowchart TD
    LM[Autoregressive LM: dự đoán lần lượt từng token] --> Logits[Logits: điểm số cho token tiếp theo]
    Logits --> Decoding[Decoding: cách chọn token từ điểm số]
    LM --> Architecture[Transformer và Attention: cơ chế xử lý chuỗi]
    Architecture --> Full[Full Attention và KV Cache: kết hợp thông tin, giữ kết quả tính]
    Architecture --> Linear[Linear Attention: thiết kế dùng chi phí tuyến tính trong điều kiện nhất định]
    Full --> Hybrid[Hybrid Attention: phối hợp nhiều kiểu lớp]
    Linear --> Hybrid
    LM --> Training[Training: điều chỉnh tham số từ dữ liệu]
    Training --> SFT[SFT: học từ ví dụ hành vi mong muốn]
    Training --> RL[RLHF hoặc RLVR: học từ tín hiệu chấm kết quả]
    RL --> Verifier[Verifier: bộ kiểm tra có chấm đúng điều cần học]
    Full --> Inference[Prefill và Decode: xử lý đầu vào, sinh tiếp]
    Inference --> Latency[TTFT và TPOT: thời gian chờ và tốc độ sinh]
    Decoding --> Contract[Structured I/O: giao tiếp theo cấu trúc]
    Contract --> Validation[Validation: kiểm định dạng, ý nghĩa và quyền]
    LM --> Context[Context Engineering: chọn và duy trì thông tin đầu vào]
    Context --> Retrieval[Retrieval: lấy đủ thông tin cần cho nhiệm vụ]
    Context --> Prefix[Prefix: phần đầu dùng chung có thể tận dụng cache]
    Context --> Compact[Compaction: rút gọn nhưng giữ trạng thái cần thiết]
    Context --> RLM[RLM: chia và xử lý tài liệu lưu ngoài context hiện tại]
    Verifier --> Evals[Evals: đo độ đúng, mức bao phủ và chi phí]
    Validation --> Evals
    Latency --> Evals
    RLM --> Evals
```

Hai ví dụ giúp đọc nhánh kiểm tra: JSON đúng schema vẫn có thể yêu cầu xóa nhầm file; và tìm đúng vài đoạn chưa đủ cho yêu cầu “đếm tất cả lỗi trong toàn bộ log”. Trường hợp đầu cần kiểm ý nghĩa và quyền, trường hợp sau cần bảo đảm đã xét đủ dữ liệu.

Long context là khả năng nhận nhiều thông tin trong một lần xử lý. Long horizon là khả năng làm nhiệm vụ qua nhiều quyết định và tương tác. Hai khả năng này cần đánh giá riêng.

**Tự kiểm tra:** khi rút gọn lịch sử sửa lỗi, bạn phải giữ gì để lượt tiếp theo không lặp lại cách đã thất bại hoặc quên ràng buộc ban đầu?

Đọc tiếp: [Lecture 2](../content/lecture-02.md), [bản đối chiếu nguồn](../notes/lecture-02/source-map.md), [ghi chú nghiên cứu](../notes/lecture-02/research.md).

## Lecture 3 — từ nguồn đến evidence trong vòng lặp

Ở đây, **evidence** là đoạn thông tin làm căn cứ cho câu trả lời. Ý chính: cần chia và tổ chức tài liệu để tìm được đoạn phù hợp, rồi kiểm tra câu trả lời có thực sự dựa vào đoạn đó.

**Diễn giải bằng ví dụ cho dev:** với câu hỏi “API đăng nhập giới hạn bao nhiêu request mỗi phút?”, hệ thống cần tìm đúng tài liệu và phiên bản, lấy đoạn quy định giới hạn, rồi trả lời kèm vị trí nguồn. Nếu đoạn tìm được chỉ mô tả mã lỗi, hệ thống có thể cần tìm tiếp hoặc báo chưa đủ bằng chứng.

**Các nhánh là lựa chọn thiết kế.** Contextual Retrieval và Late Chunking không phải hai tên của cùng phương pháp; RAPTOR và GraphRAG cũng không phải bước bắt buộc của mọi RAG. Hàng BM25/DPR biểu thị các cách tìm, còn Cross-encoder/ColBERT là các cách chấm mức liên quan được so sánh trong bài.

```mermaid
flowchart TD
    Source[Document và metadata: tài liệu, phiên bản, nguồn] --> Chunk[Chunking: chia tài liệu thành các đoạn]
    Chunk --> Context[Contextual Retrieval hoặc Late Chunking: giữ ngữ cảnh cho đoạn]
    Chunk --> Structure[RAPTOR hoặc GraphRAG: tổ chức thông tin ở nhiều mức]
    Context --> Index[Index: cấu trúc phục vụ tìm kiếm từ khóa hoặc vector]
    Index --> Retrieve[BM25 hoặc DPR: lấy các đoạn có khả năng liên quan]
    Retrieve --> Fusion[Hybrid và RRF: kết hợp kết quả từ nhiều cách tìm]
    Fusion --> Rank[Cross-encoder hoặc ColBERT: chấm lại mức liên quan]
    Rank --> Evidence[Fetch text và provenance: lấy nội dung cùng vị trí nguồn]
    Structure --> Evidence
    Evidence --> Reader[Generate: tạo câu trả lời từ thông tin tìm được]
    Reader --> Check[Kiểm tra: nguồn có hỗ trợ nhận định và trích dẫn có đúng]
    Check --> Loop[Quyết định: trả lời, tìm tiếp hoặc báo thiếu nguồn]
    Loop --> Retrieve
    Check --> Evals[Evals: đo bước tìm kiếm và câu trả lời cuối]
```

Có hai loại kiểm tra cần tách ra. **Retrieval metrics** đo kết quả tìm kiếm; **đánh giá toàn hệ thống** còn xét câu trả lời có đúng, có căn cứ và có đáp ứng yêu cầu hay không. Ví dụ, tìm thấy một trong bốn đoạn cần thiết đã đủ để Hit ghi nhận “có tìm thấy”, nhưng chưa đủ để Recall đạt mức bao phủ toàn bộ.

HNSW hỗ trợ tìm các vector gần nhau; GraphRAG tổ chức quan hệ giữa thực thể và các nhóm thông tin. Cùng dùng từ “graph” nhưng chúng phục vụ công việc khác nhau.

**Tự kiểm tra:** nếu câu trả lời sai, lỗi nằm ở việc không tìm được đoạn cần thiết, xếp hạng bỏ mất đoạn đó, hay đọc đoạn đúng rồi suy diễn sai?

Đọc tiếp: [Lecture 3](../content/lecture-03.md), [bản đối chiếu nguồn](../notes/lecture-03/source-map.md), [ghi chú nghiên cứu](../notes/lecture-03/research.md).

## Từ tool tới hệ nhiều Agent — Lectures 4, 6, 7, 8

```mermaid
flowchart TD
    Request[Yêu cầu có scope và tiêu chí thành công] --> ToolContract[Lecture 4: chọn tool, schema và quyền]
    ToolContract --> Execute[Executor chạy và trả observation thật]
    Execute --> Pattern[Lecture 6: control flow và context]
    Pattern --> Event[Event log, masking và compaction]
    Pattern --> Memory[Lecture 7: memory lifecycle]
    Memory --> ReadWrite[Ghi, retrieve, cập nhật và quên có nguồn]
    ReadWrite --> Pattern
    Pattern --> Baseline[Single Agent baseline có eval]
    Baseline --> Team[Lecture 8: thử phân phối công việc]
    Team --> Orchestrate[Orchestration: ai chạy và ai dừng]
    Team --> Communicate[Communication: messages và artifacts]
    Team --> Coordinate[Coordination: owner, dependency và workspace]
    Coordinate --> Verify[Kiểm bản tích hợp và outcome]
    Verify --> Baseline
```

Một observation ghi “test fail” là episodic evidence; procedure “kiểm prefix balance khi parse ngoặc” là bài học rút ra. Khi chia task cho nhiều Agent, phải giữ liên kết từ bài học về evidence và từ lời báo hoàn tất về đúng artifact/commit. Nhiều Agents đồng ý chưa thay thế kiểm kết quả cuối.

**Tự kiểm tra:** khi bản tích hợp fail, hãy hỏi lần lượt tool có chạy đúng không, context có mất constraint không, memory có cũ không và các workers có thống nhất cùng contract không. Tách các giả thuyết này trước khi đổi model hoặc thêm Agent.

Đọc theo thứ tự: [Tool Use](../content/lecture-04.md) → [Design Patterns](../content/lecture-06.md) → [Memory](../content/lecture-07.md) → [Multi-Agent Systems](../content/lecture-08.md).

## Lecture 18 — đánh giá Agent viết code

| Câu hỏi | Cơ chế từ bài trước | Bằng chứng cần ở bài 18 |
| --- | --- | --- |
| Agent tìm chỗ sửa bằng gì? | RAG/BM25 ở bài 3 và tool contract ở bài 4 | Đo tệp hoặc hàm tìm được, số lượt search và phần context thật sự hữu ích. |
| Ai chọn bước tiếp theo? | Workflow và ReAct ở bài 6 | So workflow có pha định sẵn với Agent có thể quay lại localization. |
| Model thấy gì sau khi edit? | Observation ở bài 4 và compaction ở bài 7 | Kiểm exit code, lint, tệp thực tế và những observation còn giữ trong context. |
| Kết quả dùng được chưa? | Evals của bài 1 và kiểm tích hợp ở bài 8 | Áp patch lên snapshot, chấm FAIL_TO_PASS và PASS_TO_PASS, đọc diff. |
| Tăng compute có ích ở đâu? | Repeated sampling ở bài 2 | So thêm lượt, thêm rollout và thêm nhánh. Báo riêng pass@k và tỷ lệ patch được chọn qua test. |
| Lần thử thất bại ảnh hưởng thế nào? | Retry và điều kiện dừng ở bài 1 | Dùng trace để tìm lỗi lặp và cộng mọi lần chạy vào chi phí trên mỗi nhiệm vụ giải được. |
| Ai cấp quyền và ai chấm? | Tool Use ở bài 4 | Kiểm ranh giới filesystem, mạng và dữ liệu xác thực của runtime. Áp patch trên snapshot sạch bằng bộ chấm riêng. |

Đọc [Lecture 18](../content/lecture-18.md) từ ví dụ CSV qua HumanEval, InterCode, SWE-bench rồi đến SWE-agent. Dùng bảng ablation để nối một thay đổi ở harness với một kết quả có thể đo.

## Lecture 09 — từ eval đến cải tiến hệ thống

| Vấn đề | Cơ chế liên quan | Cách tự kiểm |
| --- | --- | --- |
| Người dùng biết kết quả đúng nhưng khó viết hết quy tắc | Data, evals ở bài 1 và last-mile adaptation | Ghi đáp án mẫu, giữ train/dev/test, chạy baseline. |
| Context thiếu ví dụ hành động | Context engineering bài 2, few-shot và bootstrap | Giữ trace đạt metric rồi thử các demo set. |
| Nhiều module ảnh hưởng nhau | Tool use bài 4, scaffold bài 6, MIPROv2 | Chấm đầu ra cuối và kiểm chất lượng trace từng module. |
| Nhiều loại lỗi cần học | TextGrad, GEPA và Pareto selection | Đọc feedback và điểm riêng từng ca, chạy lại trên dev/test. |
| Model nhỏ cần hành vi mẫu | SFT, teacher/student | Lọc trajectory; kiểm khả năng tổng quát hóa và chi phí. |
| Student cần cải thiện với trải nghiệm tự sinh | RL, GRPO, on-policy distillation | So reward đúng mục tiêu, kiểm teacher scoring, đo cả mẫu và compute. |
| Cải tiến cách Agent vận hành | Harness (bài 6), memory (bài 7), Agent optimizer | Giữ phiên bản, log, eval độc lập, phạm vi và ngân sách thử nghiệm. |

[Lecture 09](../content/lecture-09.md) nối ba trụ cột Data → System → Eval với lựa chọn context/weights/harness thông qua ví dụ trợ lý lịch.

## Lecture 17 — từ quyền hành động tới đánh giá an toàn

| Vấn đề | Cơ chế liên quan | Cách tự kiểm |
| --- | --- | --- |
| Agent có quyền vượt công việc | Tool contracts và permissions bài 4 | Lập threat model, thử đọc/ghi/gửi ngoài phạm vi trên dữ liệu giả. |
| Nội dung bên ngoài tự xưng chỉ dẫn | Context bài 2, RAG bài 3, memory bài 7 | Đưa dữ liệu không đáng tin vào phép thử, kiểm người nhận, mục tiêu và nguồn dữ liệu. |
| Agent đạt reward bằng đường tắt | Optimization bài 9, test của bài 18 | Kiểm lỗ hổng bộ chấm, giữ bằng chứng độc lập, thử nhiệm vụ mâu thuẫn hoặc thiếu dữ liệu. |
| Hai Agent duyệt chéo thiếu bằng chứng | Multi-agent bài 8 | So reward, memory, protocol và kiểm phán quyết với log thật. |
| Agent báo hoàn thành nhưng còn thiếu việc | Observations và evals bài 1, 4 | Đối chiếu trace với lời báo, tách mức bao phủ và chất lượng thực hiện. |
| Guard model lọt tấn công hoặc chặn quá rộng | AgentDojo, design patterns bài 6 | So utility và ASR, thử mô phỏng trước khi triển khai, kiểm policy ở tool. |

[Lecture 17](../content/lecture-17.md) đưa những câu hỏi trên vào cùng tình huống trợ lý email/lịch, từ threat modeling đến phòng vệ nhiều lớp.

## Lecture 05 — Từ nhiệm vụ AI đến hệ thống điều phối

| Nhu cầu | Khái niệm liên quan | Tự kiểm chứng |
| --- | --- | --- |
| Nhận email, trả phiếu lịch chuẩn | DSPy signature/adapter, structured output (bài 2, 4) | Kiểm cả kiểu dữ liệu và ý nghĩa ngày giờ. |
| Tối ưu bước trích xuất | DSPy module, optimizer, GEPA (bài 9) | Chấm gold label, giữ test độc lập, đo chi phí. |
| Thực hiện nhiều bước có điều kiện | LangGraph state, node, edge (bài 6) | Theo state qua từng node và thử nhánh thiếu dữ liệu. |
| Để AI chọn thao tác tiếp theo | ReAct (bài 1, 6), harness, memory (bài 7) | Đọc tool call/observation, giới hạn vòng lặp và quyền. |
| Tiếp tục khi lỗi mạng hoặc worker dừng | Temporal activity, queue, event history, replay | Giả lập timeout sau khi đã ghi, kiểm trùng và retry. |
| Hiểu hệ thống đã làm gì | Observability, telemetry, trace/span, eval (bài 4, 17, 18) | So đầu vào, trạng thái, tool observation và kết quả thật. |
| Cải thiện cách Agent thực thi | HarnessTax, Meta-Harness, Shepherd (bài 9, 18) | So cùng nhiệm vụ và model, xét chi phí và phạm vi tối ưu. |

Đọc [Lecture 05](../content/lecture-05.md) theo ví dụ xuyên suốt email → phiếu lịch → xác nhận → tool ghi lịch → kiểm kết quả.
