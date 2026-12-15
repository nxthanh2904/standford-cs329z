# Research — Lecture 6

Đối chiếu 14–15/12/2026. Đọc text PDF 86 trang và transcript; xem 38 trang hình đã render, nhúng 32. Chưa nghe audio hoặc chạy các frameworks, Pi, STORM, Archon hay benchmarks.

| Nguồn / tác giả | Phiên bản / URL | Phạm vi thực đọc | Sử dụng |
| --- | --- | --- | --- |
| Anthropic, Building effective agents | 19/12/2024; trang có cập nhật, https://www.anthropic.com/research/building-effective-agents | Phần định nghĩa workflow/agent và nguyên tắc chọn thiết kế; các sơ đồ năm patterns đối chiếu bằng slide local | Taxonomy; không sao danh sách framework thành yêu cầu cài đặt. |
| STORM — Shao và cộng sự | v2, 08/04/2024, https://arxiv.org/abs/2402.14207v2 | Abstract/metadata | Multi-perspective pre-writing và outline; source bias/over-association. Pipeline chi tiết theo PDF 24 và transcript. |
| Archon — Saad-Falcon và cộng sự | v6, 10/06/2025, https://arxiv.org/abs/2409.15254v6 | Abstract/metadata | Search combinations of models/inference techniques trong budget; không tái lập kết quả. |
| The Complexity Trap — Lindenbauer và cộng sự | v3, 27/10/2025, https://arxiv.org/abs/2508.21433v3 | Abstract/metadata | SWE-agent/SWE-bench Verified, OpenHands probe; thu hẹp kết luận masking theo thực nghiệm, không mọi domain. |
| Pi project | Trang homepage tại lúc truy cập, https://pi.dev/ | Nội dung về minimal harness, extensions, session trees, compaction, skills | Đối chiếu triết lý và features ở mức mô tả; không version-pinned source audit hoặc run. |

## Điểm cần phân biệt

- Credit PDF là Diyi Yang, Michael Ryan, John Yang; không tự suy tên người nói từ ASR. Tên model minh họa có thể khác giữa slide/transcript; tránh dùng như metadata sản phẩm hiện hành.
- Workflow có branch/loop vẫn là workflow; orchestrator–workers có độ linh hoạt động và có thể chồng lấn MAS. Cần mô tả worker có own loop/context hay chỉ một LLM call, không cố định ranh giới bằng số calls.
- STORM question/answer loop chỉ “approximately evaluator–optimizer” như slide; không đồng nhất feedback hỏi đáp với một verifier có rubric. Q&A về model supervisor có câu “I don't recall”; không gán kiến trúc big-model judge mà source không xác nhận.
- Archon “unit tests” có thể là tiêu chí đánh giá bằng ngôn ngữ; không nhất thiết executable unit tests. Cần tính chi phí search kiến trúc và giữ test split riêng.
- ReAct details dựa PDF 34–36 và transcript, không tuyên bố đọc full paper trong lượt này. “Thought” trong phương pháp không là yêu cầu hiển thị hidden reasoning cho người dùng.
- Reflexion cập nhật text/context memory, không tự cập nhật weights. Reflection có thể hại nếu thiếu external feedback; kết luận intrinsic self-correction cũ không áp tuyệt đối cho mọi model mới.
- PDF 42 CRITIC có attribution URL trùng paper self-correction ở trang 41. Chưa truy nguyên paper CRITIC trong lượt này; lưu rõ mismatch, không dẫn URL sai như đã kiểm paper.
- CodeAct giảm model turns không đồng nghĩa giảm mọi external operation. Code vẫn cần executor/resource boundaries và outcome checks.
- ReWOO “without observation” áp planner; execution vẫn nhận observations và có thể gọi LLM bên trong tasks. LLMCompiler chỉ chạy song song những nút đủ dependencies; replanning thuộc vòng ngoài.
- Mệnh đề “được superseded” bởi code generation là quan điểm trong lecture; không loại DAG scheduling hoặc planning khỏi thiết kế hiện hành.
- Event log khác context dựng cho model. Append-only dùng cho audit không đồng nghĩa lưu mọi data mãi; retention nằm ở chính sách hệ thống.
- Thay prefix có thể giảm cache reuse, không nhất thiết mất toàn KV cache trong mọi runtime. Không đưa công thức chi phí cache chưa kiểm.
- Complexity Trap abstract kiểm scope SE agents; transcript có mô tả rộng hơn. Giáo trình giữ phạm vi nghiên cứu hẹp đã đối chiếu.
- Skill hướng dẫn cách làm, tool thực thi interface; progressive disclosure có thể phối hợp với event logs, masking và compaction.
- Pi case bắt đầu transcript 1:12:07. Không có version/commit PDF; mô tả tools/permissions gắn với bài giảng, không audit Pi hiện hành. Branching conversation không rollback filesystem. Không cài/chạy Pi.

## Bổ sung

Ví dụ CSV, latency giả định, summary contract, ablations và sáu exercises là tự biên soạn. Các mệnh đề về chất lượng cần được người học thử trên workload thật; không báo thử nghiệm đã chạy.
