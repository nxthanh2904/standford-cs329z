# Source map — Lecture 09: Optimization

Nguồn: PDF 125 trang (Diyi Yang, Michael Ryan, John Yang trên trang bìa), transcript ASR 741 đoạn có lời, 00:00–01:20:24. Đọc text trích xuất toàn PDF, xem contact sheets cả 125 trang; transcript đọc theo 18 phân cảnh. Video gốc theo metadata lịch khóa học: https://youtu.be/e_m99aR7_3Q. Không xác định độc lập ngày thu âm hoặc hiệu đính audio.

| Phần giáo trình | PDF | Transcript | Vai trò hình, ví dụ và giới hạn |
| --- | --- | --- | --- |
| 1. Điều kiện tối ưu | 1–12 | 00:00–10:26 | Trang 3 đáp án poll, 8 ba trụ cột, 9 last mile, 11 lợi ích. Trang 10 tóm tắt điều kiện qua ví dụ email. Gộp mục tiêu 4–6, bỏ logistics 2 và trang chuyển 7,12. |
| 2. Few-shot | 13–22 | 10:27–21:45 | 14–22: prompt dịch, permute, global/local entropy, bảng, CoT, STaR, DSPy và bảng so sánh. Trang 15/18 credit nhầm GPT-3 paper; xác minh nguồn Lu et al. Bảng là kết quả lịch sử. |
| 3. OPRO | 23–25 | 21:46–27:48 | 24–25 vòng lặp metaprompt và GSM8K; 25:11 Q&A lặp nhiều lần do stochasticity. |
| 4. MIPROv2 | 26–63 | 27:49–38:01 | 26 tổng quan; 32–34 sai/đúng và demo; 38,40,45,47 grounding; 50,55,57,62,63 chọn, chấm, cập nhật, kết quả. Các trang 27–31,35–37,39,41–44,46,48–49,51–54,56,58–61 là tiêu đề/trạng thái trung gian; giải thích đủ bốn grounding inputs, minibatch, full evaluation. ASR nhầm ISO và dev/train; đối chiếu paper. Trang 43 có lỗi chính tả và rationale đáng ngờ, không sử dụng làm kiến thức phân loại hoa. |
| 5. TextGrad và GEPA | 64–69 | 38:02–51:25 | 64 feedback bằng chữ, 65 sơ đồ thuật toán GEPA, 66 kiến trúc Papillon, 67 lịch sử biến đổi, 68 bảng GPT-4.1 Mini. Pareto chỉ lọc lúc chọn cha, paper Algorithm 2. Q&A diversity, local optimum, seed chưa kiểm chứng. Trang 69 diễn giải lại. |
| 6. SFT | 70–79 | 51:26–58:17 | 72 cross-entropy, 73 instruction, 74 teacher→student, 75 trace terminal, 76 pipeline, 77 scaling, 78 FireAct và 79 bảng EM. 70–71 chuyển phần. |
| 7. RL/PPO/GRPO | 80–95 | 58:18–01:09:37 | 81–84 vòng RL, verifier, hai kiến trúc và PPO; 88,92–95 GRPO, advantage, objective, DeepSeek-R1 pipeline/curve. 85–87 và 89–91 là tích lũy chú thích, tóm tắt bằng bảng. Đính chính clipping ratio, GRPO outcome per-output nhưng update per-token, có process supervision. |
| 8. On-policy distillation | 96–104 | 01:09:38–01:15:42 | 97 cờ vua, 98 phép toán, 99 sampling, 100 reverse KL, 101 đá tan, 102 sơ đồ và 103 số liệu Qwen3, 104 bảng. Đối chiếu teacher logprobs trên prefix của student; không khẳng định hội tụ chung. |
| 9. Optimization with Agents | 105–116 | 01:15:43–01:18:48 | 107–111 DGM và Meta-Harness; 113,115 autoresearch. Trang 114 prompt rất dài, tóm lược quy trình trong 113; 105,106,112,116 chuyển/tổng kết. Dùng eval độc lập và ngân sách. |
| 10. Chọn chiến lược | 117–125 | 01:18:49–01:20:24 | 118 BetterTogether, 119 đường cong rollout, 121–122 điều kiện. 120 lặp 77; 123 còn nhãn SAS/MAS của bài trước; 124 tóm tắt và 125 thông báo. |
| 11. Tự học | Toàn bộ | Toàn bộ | Diễn giải mới: email lịch hẹn giả lập, dữ liệu train/dev/test, bảng Pareto, reward và chi phí. Không chạy các model/benchmark trong paper. |

Các bảng/đồ thị quan trọng sẽ đọc ở bản render 1600px; số liệu chỉ lấy khi nhãn/điều kiện rõ. Nguồn ngoài, phạm vi đọc và đính chính ghi trong research.md. Các ví dụ lịch hẹn mở rộng từ ví dụ email được giảng viên nhắc ở 07:43–08:36, dữ liệu và phép chấm là do giáo trình đặt.
