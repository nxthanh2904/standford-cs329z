# Research — Lecture 7

Đối chiếu 14–15/12/2026. Text PDF 103 trang, transcript 744 đoạn có lời; xem 49 trang hình đã render, nhúng 33. Chưa nghe audio, chạy memory stacks hoặc tái lập benchmarks.

| Nguồn / tác giả | Phiên bản / URL | Phạm vi thực đọc | Hỗ trợ |
| --- | --- | --- | --- |
| CoALA — Sumers và cộng sự | v3, 15/03/2024, https://arxiv.org/abs/2309.02427v3 | Abstract/metadata | Memory modules, action space, decision process; bảng phân loại chi tiết theo lecture. |
| MemGPT — Packer và cộng sự | v2, 12/02/2024, https://arxiv.org/abs/2310.08560v2 | Abstract/metadata | Virtual context và tiers; cơ chế functions/FIFO theo hình đã xem trong slide. |
| AWM — Wang và cộng sự | v1, 11/09/2024, https://arxiv.org/abs/2409.07429 | Abstract/metadata | Offline/online induction, reusable workflows, chọn context; không giới hạn toàn phương pháp thành nạp tất cả mãi vào prompt. |
| Mem0 — Chhikara và cộng sự | v1, 28/04/2025, https://arxiv.org/abs/2504.19413 | Abstract/metadata | Base architecture và graph-enhanced variant khác nhau; không xác nhận phụ thuộc Zep. |
| LoCoMo — Maharana và cộng sự | ACL 2024, https://aclanthology.org/2024.acl-long.747/ | Abstract/metadata | Machine–human generation, temporal event/persona grounding và human editing. |
| PersonaMem — Jiang và cộng sự | v2, 27/10/2025, https://arxiv.org/abs/2504.14225v2 | Abstract/metadata | Dynamic profile, multi-session histories và phù hợp preference hiện tại. |
| LongMemEval-V2 — Wu và cộng sự | v1, 12/05/2026, https://arxiv.org/abs/2605.12493v1 | Abstract/metadata; source ghi Work in Progress | 451 câu hỏi, 5 abilities, tới 500 trajectories/115M tokens; context gathering. Không xác nhận mọi câu là multiple choice. |
| MemoryArena — He và cộng sự | v2, 17/09/2026, https://arxiv.org/abs/2602.16313v2 | Abstract/metadata | Interdependent multi-session subtasks, memory–Agent–environment loop. |

## Mismatch / giới hạn diễn giải

- Working memory (cách dùng trong lecture/CoALA) là toàn input model thấy; MemGPT working context là một phần read/write. Không thay hai thuật ngữ cho nhau.
- Semantic/episodic/procedural là phân vai thông tin; short/long term và parametric/context là các trục khác. “Episodic parametric: N/A” ở slide 21 là giản lược, Q&A cũng nêu có thể tranh luận; không gán một impossibility theorem.
- RAG có thể là read path của memory; memory còn write/update/provenance/forget. Context không bảo đảm luôn thắng parametric knowledge khi conflict.
- Files, SQL, vector và graph là các lựa chọn có thể kết hợp. Graph không độc quyền biểu diễn relations; model/backbone và budget cần được kiểm khi so storage.
- Voyager: chương trình + description embeddings; ngăn trùng tên không xóa semantic duplicates. Kết quả Minecraft không suy thành năng lực mọi agent.
- AWM cập nhật workflows ở context không là RL weights. Q&A nói sample-efficient hơn RL không là kết luận tổng quát nếu thiếu matched setup.
- Bốn architecture patterns do người trình bày tổng hợp; transcript 31:04–31:19 nói rõ là cách đọc papers của họ, không “official textbook taxonomy”.
- MemoryOS details chủ yếu đọc sơ đồ và giải thích ngắn; không khẳng định đã kiểm full algorithm.
- Generative Agents trong slide đánh believable simulation/TrueSkill, không đo độ đúng fact của chatbot/coding production. Reflection là derived claim, không independent evidence.
- Sleep-Time Compute trục test-time tokens không tính toàn sleep compute. Không bảo đảm chuẩn bị trước luôn chính xác hơn hoặc bị chặn trên bởi một baseline chưa định nghĩa; so cùng tổng budget và latency constraints.
- A-Mem được nói ngắn 1:05:08–1:05:57; cấu trúc chi tiết note/link/evolution lấy từ PDF 62. Không nói đã giảng full method hoặc đã đọc full paper.
- Mem0 base và graph variant phân biệt ở PDF 63–64. Transcript 1:06:29 nối với Zep; abstract Mem0 chỉ hỗ trợ graph variant riêng, không khẳng định Mem0 phải dùng Zep.
- LoCoMo recall khác answer F1, mô phỏng có human edit vẫn khác natural user logs. Không đồng nhất recall metric với outcome.
- PersonaMem preference evolution không là quy tắc medical; ví dụ thực hành thay bằng test runner của repo.
- LongMemEval-V2 có slide 81–86 nhưng transcript 1:11:41–1:11:53 lướt rồi bỏ qua. Cột graph labels/backbones khác nhau gây confound; không quy toàn bộ chênh lệch cho filesystem.
- MemoryArena failure có thể từ planning/tools/constraint solving, không chỉ memory. Formal reasoning có các nhánh trong sơ đồ; không đếm mỗi cột thành môi trường hoàn toàn độc lập.
- AgentPoison/PrivacyLens/over-personalization được trình bày theo hình/lecture, chưa đọc full papers. Ví dụ lái xe là thiết lập nghiên cứu, không sự cố xe thật.
- Giai thoại mở đầu PDF 3–4 không dùng làm sự kiện đã kiểm chứng độc lập.

## Diễn giải kỹ thuật mới

Record revisions/supersedes, observed/valid time, deletion propagation, project filters, CSV multi-session eval và cost examples là tự biên soạn. Không phải schema của các memory products; không thực hiện thu thập hoặc lưu thông tin người dùng thật.
