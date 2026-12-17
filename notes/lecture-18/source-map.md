# Source map — Lecture 18 · Coding & Software Agents

Trang PDF đếm từ 1. Mốc lời giảng quy về `HH:MM:SS` và đối chiếu được với số dòng raw trong [bản tách định dạng](transcript-clean.md). Tên nền tảng và thuật ngữ được chuẩn hóa ở giáo trình theo slide hoặc nguồn gốc.

| Chủ đề | Trang PDF | Transcript | Nội dung và cách dùng hình | Điểm cần kiểm chứng |
| --- | --- | --- | --- | --- |
| Định nghĩa và vòng lặp | 1–11 | 00:00:00–00:07:22 | Trang 7 cho thấy model, giao diện và trạng thái terminal/filesystem. Lời giảng dùng ProgramBench để minh họa quan sát tuần tự. Bài dùng trace CSV tự biên soạn để đọc từng action và observation. | Định nghĩa terminal là quy ước của buổi học. Action có thể đổi state dù stdout trống. |
| Compiler và program synthesis | 12–19 | 00:07:27–00:13:40 | Trang 15 đối chiếu formal spec với input/output examples. Trang 18 minh họa tạo ứng viên từ hai cây biểu thức. | Compiler biến đổi code có sẵn. Chứng minh chỉ bảo đảm theo đặc tả và giả định được dùng. |
| Naturalness và neural code | 20–27 | 00:13:44–00:21:00 | Naturalness, program induction/synthesis, code2vec (22), NL2Bash, CodeBERT và CodeBLEU (25). Lời giảng bổ sung fill-in-the-middle. | NL2Bash là ánh xạ mô tả sang lệnh, không có vòng phản hồi terminal như InterCode. CodeBLEU có AST và data-flow. |
| Chấm theo thực thi | 28–33 | 00:21:05–00:28:04 | Hình factorial (29) và đoạn paper pass@k (33). Thêm ví dụ tính tay để phân biệt khả năng lấy mẫu với khả năng chọn patch. | Slide 29 ghi BLEU cho ví dụ, lời giảng nhắc CodeBLEU gần đó. Slide 32 dùng cách diễn đạt dễ nhầm giữa số lẻ và chỉ số. Ví dụ dấu chấm phẩy trong Python không dùng làm ví dụ lỗi cú pháp. |
| Interaction và reward | 34–41 | 00:28:07–00:37:42 | Vòng lặp với môi trường (39), bảng Bash (40), đường theo số lượt (41). Q&A 00:30:53–00:34:05 về outcome/process reward và τ-bench. | Try Again và ReAct là hai cấu hình riêng trong paper. Điều kiện kết thúc của Try Again dựa vào reward; khác biệt điểm còn phản ánh thông tin phản hồi và ngân sách. |
| Task ở cấp repo | 42–50 | 00:37:49–00:43:11 | Issue/PR, snapshot, patch và verifier (46); phạm vi 12 repo (48). Nêu localization, apply rate và % resolved từ 49. | Phiên bản full/Lite/Verified và test subset khác nhau. Baseline gốc sinh patch trực tiếp với retrieval; không giả định tất cả có terminal trong lúc giải. |
| ACI và lỗi dây chuyền | 51–60 | 00:43:17–00:53:45 | Tóm tắt BM25 baseline, stdout rỗng và CLI; hình editor/lint (58), search (59), lịch sử rút gọn (60). | Chuyện xóa file lặp là giai thoại. Linter bắt lớp lỗi cụ thể. Nêu cải tiến harness, post-training và pre-training như ba cấp can thiệp. |
| Đo harness và đọc trace | 61–64 | 00:53:51–01:00:37 | Main results (61), ablation (62), biểu đồ hành động và nhóm lỗi (63). Q&A 00:56:25–00:58:08 về chi phí và chạy lặp. | 1,31% → 12,47% cùng họ model nhưng khác cả hệ thống; shell-only có so sánh riêng trên Lite. Số lượt chạy nêu trong Q&A không gán cho từng ô của bảng. |
| Workflow, tool platform, search | 65–69 | 01:00:37–01:07:37 | AutoCodeRover (66), OpenHands (67), Agentless (68), SWE-Search (69); CodeMonkeys trong lời giảng. | AST dùng trong AutoCodeRover; Agentless paper dùng phân cấp tệp → lớp/hàm → vùng code. Ý tưởng call graph từ lời giảng không gán thành bước bắt buộc. |
| Harness gọn và thay đổi lúc chạy | 70–73 | 01:07:44–01:13:53 | mini-SWE-agent đối chiếu bằng README; live-SWE-agent (71). Liên hệ giả thuyết model học được một phần hành vi trước đây do scaffold hỗ trợ. | Khoảng 100 dòng nói về phần agent core. Tuyên bố về huấn luyện nội bộ, code leak và điểm model card trong lời nói chưa xác minh. |
| Eval mở rộng phạm vi | 74–81 | 01:13:58–01:20:45 | Timeline/score snapshot (76), biến thể SWE-bench (77), Terminal-Bench (78), MLE-bench/PaperBench/PostTrainBench (79), Commit0/NL2Repo/ProgramBench (80). Trang 81 ghi nhận nhánh security ở mức phân loại mục tiêu đánh giá. | Các bản Terminal-Bench khác tập task; dùng mô tả paper 2.0 cho số lượng cụ thể. Gần ngày đánh giá chỉ là tín hiệu giảm rủi ro contamination. |
| Proactivity và kết bài | 82–84 | 01:20:48–01:22:17 | Hình SWE-sweep và SWEeper-bench (82); agent xác định việc cần sửa từ trạng thái repo. Bài tập thêm chi phí false positives. | Chấm khả năng tìm lỗi và khả năng sửa. Giữ nhánh đánh giá phòng thủ ở mức chỉ số và hành vi quan sát được. |

## Minh họa tự biên soạn

| Hình trong giáo trình | Cơ chế làm căn cứ | Chi tiết giả lập |
| --- | --- | --- |
| Từ đề xuất của model đến kết quả bộ chấm | Slide 7 và 46, SWE-agent §3 | Sơ đồ đặt ACI trong harness, cho thấy environment thực thi và bộ chấm nhận patch. |
| Theo dấu một lần sửa lỗi CSV | Slide 7–11, vòng action và observation | Hai kịch bản sáu bước, log terminal, timeout, retry và dừng. Dòng CSV trước/sau sửa và ngân sách năm lần gọi là dữ liệu minh họa. |
| Nhóm nào có ít nhất một lời giải đạt? | Slide 33, estimator pass@k của HumanEval | Điều chỉnh `n`, `c`, `k` và xem đường xác suất. Ví dụ mặc định giữ hai lời giải đạt trong năm mẫu. Ba mốc `k = 1, 2, 3` tương ứng 40%, 70%, 90%. |
| Hai patch đều sửa CSV. Patch nào qua bộ chấm? | Slide 46, test FAIL_TO_PASS và PASS_TO_PASS | Cây repo giả lập, CSV kiểm ba ca biên và JSON kiểm hồi quy. Cả hai patch áp được, patch B làm mất đăng ký JSON. |
| Tỷ lệ resolved khi đổi cửa sổ xem tệp | Slide 62, SWE-agent §4 và Table 3 | Biểu đồ vẽ lại ba số đo file viewer với GPT-4 Turbo trên SWE-bench Lite. Bảng gốc vẫn ở cạnh để tra các nhóm ablation khác. |

Sandbox, bảng chẩn đoán từ trace, chi phí trên mỗi nhiệm vụ giải được và lab CSV là phần biên soạn theo review. Slide 57–63 là điểm nối cho cấu trúc phản hồi và cách đọc lỗi. Nguồn về quyền và cách ly được lưu trong [research](research.md).
