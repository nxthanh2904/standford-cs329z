# Quan hệ kiến thức toàn khóa

Hiện bản đồ phản ánh Lecture 1. Chỉ bổ sung liên hệ của bài khác sau khi đã đọc nguồn tương ứng.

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
