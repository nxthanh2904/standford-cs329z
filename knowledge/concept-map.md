# Quan hệ kiến thức toàn khóa

Hiện bản đồ phản ánh Lecture 1 và Lecture 2; chỉ thêm liên hệ sau khi đọc nguồn tương ứng.

```mermaid
flowchart TD
    Compound[Compound AI Systems] --> Workflow[Workflow: code chọn luồng]
    Compound --> Agent[Agent: LLM chọn bước tiếp theo]
    Agent --> Loop[Agent Loop]
    Loop --> Reasoning[Planning & Reasoning]
    Loop --> Memory[Memory]
    Loop --> Tools[Tools]
    Tools --> Environment[Environment]
    Environment --> Observation[Observation]
    Observation --> Loop
    Reasoning --> ReAct[ReAct: reasoning và acting xen kẽ]
    Reasoning --> SC[Self-consistency: tổng hợp nhiều paths]
    Reasoning --> Reflexion[Reflexion: feedback cho lần thử tiếp]
    Reflexion --> Memory
    Memory --> Episodic[Episodic: experiences]
    Memory --> Semantic[Semantic: knowledge]
    Memory --> Procedural[Procedural: skills]
    Tools --> RAG[RAG: truy xuất tri thức để sinh câu trả lời]
    Tools --> MCP[MCP: chuẩn kết nối]
    Agent --> Evals[Evals]
    Evals --> Capability[Capability]
    Evals --> Reliability[Reliability]
    Evals --> Safety[Safety]
```

RAG không bắt buộc là một Agent; có thể tổ chức thành Workflow. MCP chuẩn hóa kết nối, không thay thế Reasoning hoặc Evals. Capability, Reliability và Safety là các chiều đánh giá cần phân biệt.

Nguồn nội bộ: [giáo trình Lecture 1](../content/lecture-01.md), [bản đối chiếu](../notes/lecture-01/source-map.md).

Lecture 2 mở rộng LLM Core và nối nó với thiết kế Harness:

```mermaid
flowchart TD
    LM[Autoregressive LM] --> Logits[Logits và phân phối token]
    Logits --> Decoding[Temperature, Top-k, Top-p, Greedy]
    LM --> Architecture[Transformer và Attention]
    Architecture --> Full[Full Attention và KV Cache]
    Architecture --> Linear[Linear Attention và recurrent state]
    Full --> Hybrid[Hybrid Attention]
    Linear --> Hybrid
    LM --> Training[Pretraining, Midtraining, Post-training]
    Training --> SFT[SFT: demonstrations]
    Training --> RL[RLHF hoặc RLVR: reward]
    RL --> Verifier[Chất lượng verifier]
    Full --> Inference[Prefill và Decode]
    Inference --> Latency[TTFT và TPOT]
    Decoding --> Contract[Structured I/O]
    Contract --> Validation[Kiểm schema, nghĩa và quyền]
    Hybrid --> Context[Context Engineering]
    Context --> Retrieval[Retrieval và coverage]
    Context --> Prefix[Prefix ổn định và cache reuse]
    Context --> Compact[Compaction giữ critical state]
    Context --> RLM[RLM: dữ liệu ở environment]
    Verifier --> Evals[Evals về correctness, coverage, chi phí]
    Validation --> Evals
    Latency --> Evals
    RLM --> Evals
```

Long context không đồng nhất long horizon. Structured I/O giúp thành phần giao tiếp, nhưng semantic validation và authorization vẫn cần riêng. Retrieval cho aggregation phải bảo toàn coverage; lấy đúng vài đoạn không chứng minh đã xét đủ cả tập.

Nguồn: [Lecture 2](../content/lecture-02.md), [source map](../notes/lecture-02/source-map.md), [research](../notes/lecture-02/research.md).
