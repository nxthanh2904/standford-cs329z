# Nghiên cứu và đính chính — Lecture 18

Đối chiếu ngày 17/12/2026 theo giờ người dùng. Bảng ghi phạm vi đã đọc trên nguồn gốc. Các paper dưới đây được dùng để kiểm tra định nghĩa, cách đo hoặc nhận định được nêu cụ thể trong bài. Số liệu ứng với thiết lập lúc công bố.

| Nguồn và phiên bản | Phạm vi đối chiếu | Nhận định đưa vào bài |
| --- | --- | --- |
| Chen và cộng sự, Evaluating Large Language Models Trained on Code (2021) · [arXiv](https://arxiv.org/abs/2107.03374) | PDF, phần 2.1, công thức 1, bảng HumanEval | 164 bài, chấm bằng test, công thức estimator tổ hợp và ý nghĩa lấy trung bình trên task. |
| Yang, Prabhakar, Narasimhan và Yao, InterCode (2023) · [arXiv](https://arxiv.org/abs/2306.14898) | PDF, mô tả environment, §4, Fig. 2, Table 3 và phần so sánh số lượt | Code là action, execution output là observation. Try Again nhận output và dừng khi reward đạt 1 hoặc hết lượt. ReAct và Plan & Solve có quy ước dừng khác. GPT-4 InterCode-Bash All 34,0% → 48,5% với tối đa 10 lượt Try Again. |
| Jimenez và cộng sự, SWE-bench (2023, ICLR 2024) · [arXiv](https://arxiv.org/abs/2310.06770) | PDF, Fig. 1, task construction, Baselines, Evaluation | 2.294 instance từ 12 repo Python, dựng từ issue/PR và kiểm fail-to-pass cùng pass-to-pass. Baseline BM25 chọn file rồi sinh patch trực tiếp. |
| OpenAI, Introducing SWE-bench Verified (2024) · [thông báo](https://openai.com/index/introducing-swe-bench-verified/) | Giới thiệu và phần human validation | Tập con 500 instance đã rà độ rõ yêu cầu, test và điều kiện dựng môi trường. |
| Yang và cộng sự, SWE-agent (NeurIPS 2024) · [arXiv](https://arxiv.org/abs/2405.15793) | PDF, ACI và context (§3), main results, Table 3, Figures 5–8 | Phân biệt action/observation, search, viewer, lint và context. Full GPT-4 Turbo 1,31% RAG / 12,47% SWE-agent. Lite 11,00% shell-only / 18,00% SWE-agent. Bảng ablation là Lite, biểu đồ action là tập đã giải được. |
| Zhang và cộng sự, AutoCodeRover (2024) · [arXiv](https://arxiv.org/abs/2404.05427) | PDF, abstract và sơ đồ workflow trong slide | AST, truy vấn lớp/phương thức, lặp lấy context và SBFL khi có test. |
| Wang và cộng sự, OpenHands (bản ICLR 2025) · [arXiv](https://arxiv.org/abs/2407.16741) | PDF, abstract và §2/Fig. 2 | Agent abstraction, event stream, runtime, tool terminal và browser. |
| Xia và cộng sự, Agentless (2024) · [arXiv](https://arxiv.org/abs/2407.01489) | PDF, abstract và mô tả localization/repair/validation | Quy trình ba pha và localization phân cấp. Không coi call graph là một pha mặc định. |
| Antoniades và cộng sự, SWE-Search (2024) · [arXiv](https://arxiv.org/abs/2410.20285) | Abstract và sơ đồ tree search trên slide 69 | Tìm kiếm cây và đánh giá để chọn hướng mở rộng trong lúc xử lý issue. |
| Ehrlich và cộng sự, CodeMonkeys (2025) · [trang nghiên cứu](https://scalingintelligence.stanford.edu/pubs/codemonkeys/) | Trang dự án, README và abstract của nhóm | Tạo nhiều patch ứng viên bằng test-time compute, rồi chọn một patch để giao. |
| SWE-agent contributors, mini-SWE-agent · [README v2](https://github.com/SWE-agent/mini-swe-agent) | Mở đầu, agent class và thành phần môi trường, model, runner trong README | Khoảng 100 dòng là mô tả agent core, không phải kích thước toàn bộ dự án. Không lấy claim leaderboard của README để suy rộng. |
| Xia và cộng sự, Live-SWE-agent (2025) · [arXiv](https://arxiv.org/abs/2511.13646) | Abstract và sơ đồ slide 71 | Bắt đầu từ scaffold tối giản rồi thay đổi implementation lúc chạy. |
| Yao và cộng sự, τ-bench (2024) · [arXiv](https://arxiv.org/abs/2406.12045) | Abstract | So trạng thái database cuối của cuộc hội thoại với trạng thái mục tiêu. |
| Merrill và cộng sự, Terminal-Bench 2.0 (2026) · [arXiv](https://arxiv.org/abs/2601.11868) · [dự án](https://www.tbench.ai/) | Abstract bản 2.0, mô tả và định danh bản trên trang dự án | 89 task được tuyển chọn, môi trường, solution và test. Không dùng điểm của paper như leaderboard hiện tại. |
| Zhao và cộng sự, Commit0 (2024) · [arXiv](https://arxiv.org/abs/2412.01769) · Ding và cộng sự, NL2Repo-Bench (2025) · [arXiv](https://arxiv.org/abs/2512.12730) · Yang và cộng sự, ProgramBench (2026) · [arXiv](https://arxiv.org/abs/2605.03546) | Abstract, slide 80 và [trang ProgramBench](https://programbench.com/) | Điểm khác biệt giữa repo khung, yêu cầu ngôn ngữ tự nhiên và hành vi của executable. Không dùng % trên slide để xếp hạng chéo ba bộ. |
| Chan và cộng sự, MLE-bench (2024) · [arXiv](https://arxiv.org/abs/2410.07095) · Starace và cộng sự, PaperBench (2025) · [arXiv](https://arxiv.org/abs/2504.01848) · Rank và cộng sự, PostTrainBench (2026) · [trang dự án](https://posttrainbench.com/) | Abstract hai paper đầu, mục tiêu và ràng buộc trên trang PostTrainBench, slide 79 | Tác vụ ML engineering, tái lập nghiên cứu, và post-training trong giới hạn tài nguyên. |
| Yao và cộng sự, SWEeper-Bench (2026) · [arXiv](https://arxiv.org/abs/2610.14096) · [README nhóm tác giả](https://github.com/zlab-princeton/sweeper-bench) | Abstract, mô tả task trong README, so với slide 82 | Task có yêu cầu mở, dùng repo và chấm lỗi tương tác. Mô tả SWE-sweep trong giáo trình bám slide 82 và 01:20:48–01:21:45; chưa xác minh paper gốc riêng. |
| Balog và cộng sự, DeepCoder (2016/2017) · [arXiv](https://arxiv.org/abs/1611.01989) · Alon và cộng sự, code2vec (2018/2019) · [arXiv](https://arxiv.org/abs/1803.09473) · Feng và cộng sự, CodeBERT (2020) · [arXiv](https://arxiv.org/abs/2002.08155) | Abstract và các hình 21–24 | DeepCoder hướng dẫn search, code2vec dùng các path trong AST, CodeBERT dùng dữ liệu code và ngôn ngữ tự nhiên. |
| Lin và cộng sự, NL2Bash (2018) · [ACL Anthology](https://aclanthology.org/L18-1491/) · Ren và cộng sự, CodeBLEU (2020) · [arXiv](https://arxiv.org/abs/2009.10297) · Fried và cộng sự, InCoder (2022) · [arXiv](https://arxiv.org/abs/2204.05999) | Abstract và so với slide 23–29, lời giảng 17:10–20:46 | NL → lệnh Bash, similarity có AST/data-flow, và infilling dùng ngữ cảnh hai phía. |

## Các điểm cần đọc theo điều kiện thí nghiệm

- Slide 29 ghi BLEU ở biểu đồ factorial. Lời giảng nhắc CodeBLEU như một ví dụ của lớp metric similarity. Giáo trình giữ nhãn BLEU của hình và giải thích CodeBLEU ở slide 25. Ví dụ dấu chấm phẩy bị thiếu trong Python ở 22:26 không được dùng làm minh họa.
- Slide 40–41 phát biểu rộng về tương tác. Bài giữ kết quả đo theo model, dataset và chế độ cụ thể. Có ô không đổi ở từng filesystem. Chênh lệch Try Again còn phản ánh thông tin điều kiện dừng và nhiều cơ hội thử.
- Bảng ablation Lite có baseline 18,0%, nhưng khác điều kiện với full SWE-bench. Q&A đề cập lặp thử trong phân tích, còn paper có hình pass@k trên sáu run của Lite. Bài không diễn giải các ô ablation thành trung bình của đúng năm run. Các nhãn lỗi ở hình 8 được gán tự động.
- Tuyên bố về xu hướng post-training trên nhiều harness được giữ ở mức giả thuyết và đặt thành câu hỏi đo được. Không dùng giai thoại về phần mềm bị lộ, số 98% trong lời giảng, tỷ lệ 60% ở phiên bản Terminal-Bench khác hoặc các claim model card để mô tả hiện trạng.
- Đã mở [trang Stanford CS329Z](https://cs329z.stanford.edu/) và đối chiếu entry Lecture 18 trong metadata đã lưu của repo. Video dùng đường dẫn đã có trong course outline. Phạm vi bài dựa trên raw người dùng cung cấp. Chưa đối chiếu audio, chưa tái lập benchmark, và chưa chạy các framework/model.

## Đối chiếu cho lượt cập nhật theo hai file góp ý

Truy cập và đối chiếu ngày 17/12/2026.

| Nguồn | Phạm vi đã đọc | Chi tiết sử dụng |
| --- | --- | --- |
| [Python 3 CSV documentation](https://docs.python.org/3/library/csv.html) | `csv.reader`, `csv.writer` và `newline` | Reader mặc định trả danh sách chuỗi. Dùng `newline=""` khi ghi và đọc. Đoạn Python trong bài được chạy với ba hàng kiểm tra. |
| [Yao và cộng sự, ReAct (2022/ICLR 2023)](https://arxiv.org/abs/2210.03629) | Tên, abstract và so slide 5–7 | Reasoning and Acting, dùng phản hồi môi trường cho bước tiếp theo. Giáo trình mô tả thông tin có thể kiểm tra từ trace. |
| [Yang và cộng sự, SWE-agent, arXiv v3](https://arxiv.org/html/2405.15793v3) | §4, §5.1, Table 1, Table 3, Figures 7–8 và PDF đối chiếu slide 61–63 | `gpt-4-1106-preview` trên SWE-bench Lite (300 nhiệm vụ), file viewer 30 dòng 14,3%, 100 dòng 18,0%, cả tệp 12,7%. `$ Avg. Cost` của paper là chi phí suy luận API trung bình trên các ca giải được. Công thức tính trên mọi lần chạy là phần diễn giải bổ sung và dùng ví dụ giả định. |
| [Git worktree documentation](https://git-scm.com/docs/git-worktree) | Mô tả working tree liên kết với repo | Worktree thêm thư mục làm việc liên kết. Ranh giới quyền của tiến trình do hệ điều hành hoặc sandbox thực thi. |
| [NIST SP 800-190 (2017)](https://csrc.nist.gov/pubs/sp/800/190/final) | Tổng quan application container security và isolation | Cách ly container là một phần của cấu hình bảo mật môi trường. |
| [OWASP LLM01:2025](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) · [OWASP LLM06:2025](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) | Mô tả rủi ro và các biện pháp về nội dung đầu vào, giới hạn quyền và phê duyệt | Registry/test do Agent đọc là dữ liệu đầu vào. Kiểm quyền ở môi trường thực thi và duy trì phê duyệt cho hành động có ảnh hưởng lớn. |
