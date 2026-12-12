# Tài liệu tham khảo toàn khóa

Tổng hợp nguồn đã dùng cho Lecture 1 và 2; ngày đối chiếu và phạm vi đọc ở [research bài 1](../notes/lecture-01/research.md) và [research bài 2](../notes/lecture-02/research.md).

Các paper trong bảng đầu được đối chiếu ở mức abstract và metadata; phạm vi mở rộng của Lecture 2 ghi ở bảng riêng. Không tuyên bố tái lập thí nghiệm hoặc đã rà toàn bộ phụ lục.

| Nguồn | URL | Phạm vi hỗ trợ |
| --- | --- | --- |
| Yao et al., ReAct, 2022 / ICLR 2023 | https://arxiv.org/abs/2210.03629 | Reasoning và acting xen kẽ để lấy observation và cập nhật kế hoạch |
| Wang et al., Self-Consistency, 2022 / ICLR 2023 | https://arxiv.org/abs/2203.11171 | Sampling reasoning paths và tổng hợp đáp án |
| Shinn et al., Reflexion, 2023 | https://arxiv.org/abs/2303.11366 | Linguistic feedback, memory, không cập nhật weights |
| Park et al., Generative Agents, 2023 | https://arxiv.org/abs/2304.03442 | Experience record, reflection, retrieval; xác minh năm |
| Wang et al., Voyager, 2023 | https://arxiv.org/abs/2305.16291 | Skill library bằng executable code và phản hồi môi trường |
| Schick et al., Toolformer, 2023 | https://arxiv.org/abs/2302.04761 | Học lựa chọn API, thời điểm, arguments và dùng kết quả |
| Patil et al., Gorilla, 2023 | https://arxiv.org/abs/2305.15334 | API calls kết hợp retrieval tài liệu |
| Anthropic, Building effective agents, 19/12/2024 | https://www.anthropic.com/research/building-effective-agents | Workflow/Agent và đánh đổi complexity, latency, cost |
| MCP Architecture, revision 2025-06-18 | https://modelcontextprotocol.io/specification/2025-06-18/architecture | Host quản lý clients, client nối server; server cung cấp tools/resources/prompts |
| Zhang et al., Attacking Vision-Language Computer Agents via Pop-ups, v2, 24/05/2025 | https://arxiv.org/abs/2411.02391 | Định nghĩa attack success và đối chiếu số liệu với slide 66 |
| Shao et al., PrivacyLens, 2024, v3 2025 | https://arxiv.org/abs/2409.00138 | Contextual privacy trong hành động thực tế khác câu trả lời thăm dò |
| Anthropic, Investigating reward tampering, 17/06/2024 | https://www.anthropic.com/research/reward-tampering | Specification gaming, sycophancy và reward tampering trong nghiên cứu có kiểm soát |
| Greenblatt, Cotra & Wijk, METR, 26/08/2026 | https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/ | Core takeaways và giới hạn điều tra về phối hợp qua message board |
| LangChain, Memory overview, trang không ghim phiên bản | https://docs.langchain.com/oss/python/concepts/memory | Phạm vi thread / nhiều phiên khác với loại nội dung memory; đọc các mục khái niệm, không dùng SDK. Truy cập 11/12/2026; xem research bài 1. |
| Malcolm Featonby, Amazon Builders’ Library, Making retries safe with idempotent APIs | https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/ | Retry và mã nhận diện request; đọc các mục được ghi trong research bài 1. Truy cập 11/12/2026. |

## Nguồn bổ sung từ Lecture 2

Truy cập 11/12/2026. Phiên bản, phạm vi đọc và giới hạn cụ thể ở [research bài 2](../notes/lecture-02/research.md).

| Nguồn | Phiên bản / URL | Phạm vi hỗ trợ |
| --- | --- | --- |
| Vaswani et al., Attention Is All You Need | 2017, [v7](https://arxiv.org/html/1706.03762v7) | §3–4: Attention, FFN, position và chi phí |
| Katharopoulos et al., Transformers are RNNs | 2020, [v3](https://arxiv.org/html/2006.16236v3) | §3: feature maps, associativity và causal state |
| Ouyang et al., InstructGPT | 2022, [v1](https://arxiv.org/abs/2203.02155) | Abstract: demonstrations, SFT và human feedback |
| John Yang et al., SWE-smith | 2025, [v2](https://arxiv.org/abs/2504.21798v2) | Abstract và hình slide: môi trường, data sinh, Pass@1 có điều kiện |
| Leviathan, Kalman, Matias, Speculative Decoding | 2023, [v2](https://arxiv.org/html/2211.17192v2) | §2: draft/target, acceptance và correction |
| Zheng et al., SGLang | 2024, [v2](https://arxiv.org/abs/2312.07104v2) | Abstract và hình slide: FSM, structured execution |
| Bertsch et al., Oolong | 2025, [v2 (2026)](https://arxiv.org/abs/2511.02817v2) | Abstract: classification và aggregation trong long context; không trộn chart lecture với số revision mới |
| Zhang, Kraska, Khattab, Recursive Language Models | 2025, [v3 (2026)](https://arxiv.org/abs/2512.24601v3) | Abstract: prompt như dữ liệu môi trường, inspect/decompose/recursive calls |
| Anthropic Engineering, Effective context engineering | [29/09/2025](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) | Quản trị toàn bộ context qua nhiều lượt |
| Maxime Labonne, Decoding Strategies | [29/10/2024](https://huggingface.co/blog/mlabonne/decoding-strategies) | Logits, Temperature, beam, top-k và nucleus |
| Su et al., RoFormer | 2021, [v5 (2023)](https://arxiv.org/html/2104.09864v5) | §2.2 và §3.2: cộng positional embedding so với phép quay Q/K; truy cập 13/12/2026 |
| Chen et al., Evaluating Large Language Models Trained on Code | 2021, [v2](https://arxiv.org/html/2107.03374v2) | §2.1: Pass@k và functional correctness; truy cập 13/12/2026, không tái lập benchmark |
