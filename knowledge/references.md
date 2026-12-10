# Tài liệu tham khảo toàn khóa

Hiện tổng hợp nguồn đã dùng cho Lecture 1; ngày đối chiếu và phạm vi đọc ở [research.md](../notes/lecture-01/research.md). Bài 2 chưa được nghiên cứu.

Các paper bên dưới được đối chiếu ở mức abstract và metadata; không tuyên bố tái lập thí nghiệm hoặc đã rà toàn bộ phụ lục.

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
