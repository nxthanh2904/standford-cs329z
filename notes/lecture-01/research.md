# Lecture 1 — Nghiên cứu bổ sung

## Đối chiếu GitHub khóa học — 14/12/2026

Assignment 1 có thể bổ sung bài đọc test Harness bằng ScriptedLM. Đọc README/adapters và các đoạn test liên quan; chưa chạy assignment hoặc đọc handout PDF. Đọc thêm BAIR Compound AI Systems (định nghĩa và lý do dùng hệ thống), Lilian Weng (overview và đầu Planning/Self-Reflection), AI Agents That Matter (chỉ abstract/metadata arXiv v1). Rubric đã có chi phí; phần đáng mở rộng là holdout và khả năng tái lập. Chi tiết, nguồn ghim commit và giới hạn ở [bản đối chiếu chung](../github-course-review-2026-12-14.md). Chưa tích hợp nguồn mới vào content.

Ngày đối chiếu nguồn: 10/12/2026.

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

## Phần mở rộng Engineering — 11/12/2026

Đọc bốn file trong gói người dùng cung cấp tại `C:\Users\ACER\Downloads\lecture01-contribution\lecture01-contribution`. Đây là đóng góp độc lập chưa đối chiếu repo, không phải raw Stanford. Giữ xuất xứ ở hướng dẫn lab; không sao chép HTML riêng vào site. Không có tác giả cá nhân hoặc giấy phép trong các file đã đọc; chưa xác minh quyền phát hành lại.

| Nguồn | Phiên bản / ngày truy cập | Phạm vi đã đọc và nhận định hỗ trợ |
| --- | --- | --- |
| [LangChain — Memory overview](https://docs.langchain.com/oss/python/concepts/memory) | Trang tài liệu không ghim phiên bản; truy cập 11/12/2026 | Đọc overview, short-term memory, phần đầu long-term memory và phân loại semantic/episodic/procedural. Hỗ trợ phân biệt thread-scoped và across-session memory với loại nội dung lưu. Không kiểm chứng SDK hay chạy framework. |
| [Malcolm Featonby — Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) | Amazon Builders’ Library; không xác định năm từ phần đã đọc; truy cập 11/12/2026 | Đọc Introduction, Retrying and side effects, Reducing client complexity và phần đầu Retries and semantic equivalence. Hỗ trợ rủi ro retry và caller-provided request identifier; không chạy API AWS. |
| [Anthropic — Building effective agents](https://www.anthropic.com/research/building-effective-agents) | Bài gốc 19/12/2024; truy cập lại 11/12/2026 | Đọc định nghĩa Workflow/Agent, lựa chọn độ phức tạp, mục Agents về environment feedback và stopping conditions. Trang cảnh báo tooling đã đổi từ 2024; chỉ dùng ý niệm kiến trúc, không dùng làm hướng dẫn API hiện hành. |

Checklist Capture → Select → Store → Retrieve → Inject → Use → Update/Expire, bảng rubric Evals, ví dụ retry gửi bài làm và lab là diễn giải/bài tập do repo biên soạn từ contribution, không gán cho các tác giả trên. Công thức p^n là mô hình xác suất minh họa đã có trong bài; chỉ thêm calculator, không thêm số liệu benchmark. Không đọc lại slide hay nghe lại video trong lượt tích hợp này; giữ nguyên phạm vi đối chiếu nguồn bài giảng trước đó.


## Tích hợp lab — 14/12/2026

Đã tích hợp nguồn Assignment 1 đã đối chiếu ở trên vào phần thực hành mới. Theo dấu model input, tool calls và transcript với bốn script cố định; budget 3 đếm cả final. Kiểm dự đoán và reset. Dữ liệu và bộ chấm là ví dụ tự biên soạn. Xem [review và phạm vi nguồn](../practice-labs-review-2026-12-14.md), [references chung](../../knowledge/references.md#code-tham-khao-cho-ba-lab-offline). Không chạy assignment hoặc mở rộng phạm vi xác minh PDF/audio.
