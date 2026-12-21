# Nghiên cứu đối chiếu — Lecture 09

Ngày truy cập các nguồn dưới đây: **21/12/2026**. Tài liệu chính là PDF và transcript do người dùng cung cấp. Số liệu trong giáo trình lấy từ hình PDF đã xem ở 1600px khi cần đọc chi tiết, không chạy lại benchmark, và chỉ gắn với thiết lập được trình bày.

| Nguồn (phiên bản) | Phạm vi đọc và ý được xác minh |
| --- | --- |
| Lu et al., [Fantastically Ordered Prompts](https://arxiv.org/abs/2104.08786), v2 03/03/2022 | Abstract về ảnh hưởng thứ tự few-shot theo model và tập dò. Công thức và bảng lấy trực tiếp slide 15–18. Credit slide 15/18 dẫn paper GPT-3; paper đúng là 2104.08786. Entropy chỉ dùng chọn thứ tự theo heuristic. |
| Zelikman et al., [STaR](https://arxiv.org/abs/2203.14465), v2 20/05/2022 | Abstract: sinh rationale, nếu sai thử lại có đáp án, fine-tune lời giải dẫn tới đáp án đúng. |
| Khattab et al., [DSPy](https://arxiv.org/abs/2310.03714), v1 05/10/2023 | Abstract về module và tự bootstrap demonstrations; bảng Dev/Test GSM8K từ slide 22. |
| Chengrun Yang et al., [OPRO](https://arxiv.org/abs/2309.03409), v3 15/04/2024 | Abstract: lịch sử lời giải và giá trị làm input cho vòng đề xuất mới. Điểm 71,8/80,2/74,5 lấy từ slide 3,25 và tên scorer PaLM 2-L từ caption bảng. |
| Opsahl-Ong et al., [MIPRO](https://arxiv.org/html/2406.11695v2), v2 06/10/2024 | Abstract, phần đề xuất/chấm minibatch, TPE. Paper MIPRO, bài giảng trình bày MIPROv2. Không kiểm API phiên bản mới hoặc chạy DSPy. |
| Yuksekgonul et al., [TextGrad](https://arxiv.org/abs/2406.07496), v1 11/06/2024 | Abstract: feedback ngôn ngữ tự nhiên trên computation graph, mượn abstraction PyTorch; Q&A slide 64/39:39–40:08 phân biệt đạo hàm. |
| Agrawal et al., [GEPA](https://arxiv.org/html/2507.19457v2), v2 14/02/2026 | Abstract, §3/3.1, Algorithm 2, Fig 5 và §4 Table 1–3/quan sát rollout. Ma trận thắng theo từng instance và lọc ứng viên; merge có điều kiện; xác nhận baseline 53,03, GEPA 65,22, Merge 66,36 trên GPT-4.1 Mini, HotpotQA GEPA 69 so với Merge 65,67. Phân biệt validation với test, rollout và chi phí; độ lớn gain không phổ quát. |
| Li Siyan et al., [PAPILLON](https://arxiv.org/abs/2410.17127), v3 25/03/2025 | Abstract: privacy-conscious delegation, model local và API, benchmark PUPA có PII. Slide 66 ghi prompt baseline của GEPA khác Papillon gốc. Điểm cây 67 là metric tác vụ, không phải đảm bảo riêng tư. |
| Raoof et al., [OpenThoughts-Agent](https://arxiv.org/abs/2606.24855), v1 23/06/2026 | Abstract: pipeline dữ liệu và Qwen3-32B fine-tune với 100K mẫu, trung bình 44,8 qua bảy benchmark. Quy trình và xu hướng trên slide 75–77; nhận xét chọn teacher/kiểm trace dựa lời giảng, không tái lập. |
| Chen et al., [FireAct](https://arxiv.org/abs/2310.05915), v1 09/10/2023 | Abstract về huấn luyện sau trên nhiều task và prompting strategy, thử QA có Google Search API; số EM slide 79 từ bảng báo cáo. |
| Shao et al., [DeepSeekMath](https://arxiv.org/html/2402.03300), v3 27/04/2024 | Abstract, §4.1.1–4.1.3 (outcome/process supervision). GRPO bỏ value model, reward chuẩn hóa theo nhóm; outcome supervision dùng cùng advantage trên các token, vẫn tối ưu ở mức token. Giải thích clipping áp dụng lên ratio xác suất, không phải clip toàn bộ reward. |
| DeepSeek-AI, [DeepSeek-R1](https://arxiv.org/html/2501.12948v2), v2 04/01/2026 | Phụ lục so PPO/GRPO, Figure 4 dùng DeepSeek-Coder-V2-Lite (16B MoE, 2,4B active), PPO λ=1 gần GRPO hơn λ=0,95. Slide 94 mô tả pipeline. |
| Kevin Lu/Thinking Machines Lab, [On-Policy Distillation](https://thinkingmachines.ai/blog/on-policy-distillation/), 27/10/2025 | Introduction, Implementation (reverse KL, illustration, pseudocode). Student rollout, teacher scoring trên cùng prefix; logprob student trừ teacher, advantage âm của ước lượng reverse KL. Tín hiệu thưa của RL là outcome reward trong ví dụ. Không yêu cầu teacher weights trực tiếp nếu API scoring hỗ trợ; các token cần tương thích. |
| Yang et al., [Qwen3 Technical Report](https://arxiv.org/html/2505.09388v1), v1 14/05/2025 | Abstract, Table 21 và đoạn Effectiveness and Efficiency: cùng checkpoint off-policy distilled Qwen3-8B, hai nhánh RL và on-policy distillation dùng math/code queries, số GPU-hours 17.920 và 1.800. |
| Zhang et al., [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954), v3 12/03/2026 | Abstract: archive, sửa code, benchmark, safeguards, ablation exploration và self-improvement. Sơ đồ/curve 107–109. |
| Lee et al., [Meta-Harness](https://arxiv.org/abs/2603.28052), v1 30/03/2026 | Abstract: proposer truy cập source, scores, traces của các ứng viên trước qua filesystem; bảng TerminalBench-2 từ slide 111. |
| Andrej Karpathy, [Autoresearch](https://github.com/karpathy/autoresearch) | README repo, phần metric val_bpb và budget 5 phút. Vòng lặp và thí nghiệm lịch sử ở slide 113–115; không chạy repo. |
| Soylu, Potts, Khattab, [BetterTogether](https://aclanthology.org/2024.emnlp-main.597/), EMNLP 2024 | Abstract về xen kẽ prompt/weight optimization trên ba model, ba task. Thuật toán/bảng ở slide 118. |

Các điểm ASR chưa hiệu đính: transcript phát âm sai ISO, tên thuật toán/loài hoa, số model giả định; giữ nguyên lời ASR trong bản tách. Dùng thuật ngữ từ slide/paper để biên soạn, không thay text raw. Slide 43 có lỗi nhãn và rationale về iris, nên không nhúng riêng và không dùng như kiến thức thực vật. Slide 123 có navigation SAS/MAS từ bài cũ; phần tổng kết bám trang 124.

Các số liệu giả lập (email, prompt, bảng Pareto, advantage, chi phí) do giáo trình xây dựng; đã ghi nhãn Diễn giải/Bài tập tự học. Các paper chỉ đọc phạm vi nêu trên, không khẳng định đã đọc full text của tất cả.
