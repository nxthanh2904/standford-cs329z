# CS329Z — Engineering AI Agents

Giáo trình tự học tiếng Việt biên soạn từ slide, transcript Stanford CS329Z và nghiên cứu có dẫn nguồn. Thuật ngữ chuyên ngành giữ bằng tiếng Anh; mỗi bài có giải thích cơ chế, ví dụ, hình slide, Q&A và bài tập tự kiểm tra. Đây là tài liệu độc lập, không phải giáo trình hay bản dịch chính thức của Stanford.

## Xem nội dung khóa học

👉 **[https://nxthanh2904.github.io/standford-cs329z/site/index.html](https://nxthanh2904.github.io/standford-cs329z/site/index.html)**

Tài liệu đồng hành: [Glossary](https://nxthanh2904.github.io/standford-cs329z/site/knowledge/glossary.html)·[Concept map](https://nxthanh2904.github.io/standford-cs329z/site/knowledge/concept-map.html)·[Nguồn tham khảo](https://nxthanh2904.github.io/standford-cs329z/site/knowledge/references.html)

## Nội dung khóa học

Stanford CS329Z (Fall 2026) gồm 19 buổi: nền tảng về Agent, các building block (tool, RAG, memory, multi-agent), frameworks và design patterns, tối ưu, dữ liệu, đánh giá, an toàn, coding agents và proactive agents. Trang chủ có đầy đủ lịch, tên bài gốc, mô tả, ngày học và liên kết slide/video/code/readings của cả 19 buổi.

**Đã biên soạn (11 bài):** 01, 02, 03, 04, 05, 06, 07, 08, 09, 17, 18.

| Buổi | Bài giảng | Trạng thái | Nội dung chính |
| --- | --- | --- | --- |
| 01 | Introduction — What Are Agentic Systems? | ✅ Đã có | Agent là hệ thống hành động trong môi trường; vòng lặp Observe → Decide → Act; năm thành phần cốt lõi; Workflow vs Agent; lịch sử Agent; reasoning/planning, memory, tools; Compound AI Systems, RAG/MCP; reliability, safety và evaluation. |
| 02 | LLMs for Builders | ✅ Đã có | Cách LLM học và sinh token; decoding; Transformer/Attention (full, linear, hybrid); pretraining, SFT, RLHF/RLVR; Prefill/Decode và KV cache; structured I/O; Context Engineering, compaction và recursive LMs. |
| 03 | Retrieval-Augmented Generation (RAG) | ✅ Đã có | RAG gốc, chunking, Contextual Retrieval, Late Chunking, RAPTOR/GraphRAG; ANN/HNSW; BM25 vs DPR; metrics; hybrid search, reranking, ColBERT; Agentic RAG và chẩn đoán lỗi. |
| 04 | Tool Use & Function Calling | ✅ Đã có | Từ RAG đến tool; Toolformer, ToolkenGPT, ToolLLM, Gorilla; REST, function calling và MCP (discovery, execution, xác thực); đánh giá tool use, pass@k vs pass^k, đọc trace. |
| 05 | Frameworks & Orchestration | ✅ Đã có | Model, workflow, agent; DSPy (signature, module, optimizer, ReAct, RLM); LangGraph (state, node, edge); harness, Temporal (durable execution, retry, idempotency), observability và eval nghiệp vụ. 47 hình slide gốc, 3 hình và 16 sơ đồ tiếng Việt tự biên soạn, ví dụ lịch hẹn và bài tập tự học. |
| 06 | Agent Design Patterns & Scaffolds | ✅ Đã có | Các pattern workflow (chaining, routing, parallelization, orchestrator–workers, evaluator–optimizer) và agent (ReAct, Reflexion/CRITIC, CodeAct, plan-then-execute); context engineering, compaction, context isolation; case study Pi. |
| 07 | Agent Memory Architectures | ✅ Đã có | Bốn loại memory (working, episodic, semantic, procedural); parametric vs context memory; MemGPT/MemoryOS, phản tư, maintenance; thiết kế record; đánh giá memory (LoCoMo, PersonaMem, LongMemEval-V2, MemoryArena). |
| 08 | Multi-Agent Systems | ✅ Đã có | Khi nào cần nhiều Agent; kiến trúc điều phối, handoffs; giao tiếp giữa các Agent; shared memory và quản lý trạng thái; chẩn đoán thất bại; đánh giá hiệu quả. |
| 09 | Optimization | ✅ Đã có | Tối ưu context/prompt/weights: few-shot, reflective optimization, MIPROv2, TextGrad, GEPA; SFT, PPO, GRPO, on-policy distillation; Agent tự tối ưu harness; chọn cách tối ưu phù hợp. |
| 10 | Guest Lecture: Terminal-Bench | ⬜ Chưa có | Cách Terminal-Bench đánh giá Agent giải quyết nhiệm vụ trong môi trường terminal. |
| 11 | What Data Do Agents Need? | ⬜ Chưa có | Phân biệt dữ liệu cho tối ưu và đánh giá; thu thập traces, demonstrations, feedback; data flywheel. |
| 12 | Data Selection & Quality | ⬜ Chưa có | Chọn dữ liệu có ích, lọc chất lượng, xây benchmark nhỏ có mục tiêu, chuyển Agent traces thành dataset. |
| 13 | Evaluation Fundamentals & Benchmark Design | ⬜ Chưa có | Thiết kế benchmark qua request, environment, stopping criteria và scorer; kiểm tra độ tin cậy của phép đánh giá. |
| 14 | Fireside Chat with Andrew Ng | ⬜ Chưa có | Buổi trò chuyện với Andrew Ng do Diyi Yang dẫn dắt. |
| 15 | LLM-as-Judge & Evaluation Infrastructure | ⬜ Chưa có | Thiết kế LLM-as-Judge, nhận diện bias, pairwise vs pointwise, pass@k vs pass^k, hạ tầng Evals. |
| 16 | Guest Lecture: SWE-bench | ⬜ Chưa có | Quá trình phát triển SWE-bench và hướng đánh giá coding capabilities. |
| 17 | Agent Safety & Guardrails | ✅ Đã có | Rủi ro mới của AI Agent; threat modeling và STRIDE; accidents, reward hacking, wrong action/context/report; prompt injection; misuse, misalignment, collusion; defense by design (CaMeL); phát hiện rủi ro trước và khi triển khai. |
| 18 | Coding & Software Agents | ✅ Đã có | Coding Agent làm việc với terminal; HumanEval, InterCode, SWE-bench; SWE-agent và thiết kế agent–computer interface; Claude Code, OpenHands; scaffold ảnh hưởng tới hiệu năng; sandbox, chẩn đoán lỗi, chi phí. |
| 19 | Proactive Agents | ⬜ Chưa có | Từ Agent phản hồi yêu cầu tới Agent chủ động: user models, Next Action Prediction, mixed initiative, privacy và trust. |

Nguồn nghiên cứu từng bài được ghi rõ phạm vi đọc; nhiều paper chỉ đọc abstract/metadata. Chưa hiệu đính audio, chạy các framework/model/API hoặc tái lập benchmark.

## Cấu trúc chính

- `docs/lecture-NN/`: slide và transcript gốc (giữ nguyên, không sửa).
- `notes/lecture-NN/`: trích xuất, source map, research, review.
- `content/lecture-NN.md`: nguồn giáo trình duy nhất để sửa nội dung.
- `knowledge/`: glossary, concept map, references và `course-outline.json` dùng chung.
- `site/`: HTML được sinh bởi build; không sửa trực tiếp.
- `scripts/build_site.py`: build site và kiểm tra liên kết.

## Biên soạn và build

Chỉ người biên soạn cần Python 3.10+ và thư viện Markdown. Người đọc chỉ cần mở trang web ở trên hoặc `site/index.html`.

```powershell
python -m pip install -r scripts/requirements.txt
python scripts/build_site.py
```

Kiểm tra HTML hiện có mà không build:

```powershell
python scripts/build_site.py --check
```

Quy trình và nguyên tắc biên soạn chi tiết nằm trong [AGENTS.md](AGENTS.md) và [guidelines/](guidelines/).

## Nguồn và ghi công

- [Trang chính thức Stanford CS329Z](https://cs329z.stanford.edu/).
- Slide, transcript và hình trích được giữ xuất xứ theo từng bài; lưu không có nghĩa là được phép phát hành lại toàn bộ.
