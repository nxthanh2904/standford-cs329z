# Research — Lecture 2

## Đối chiếu GitHub khóa học — 14/12/2026

Đọc toàn `tests/test_compaction.py` Assignment 1, commit `95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3`. Hỗ trợ checklist: giới hạn mỗi input, giữ yêu cầu hiện tại, transcript không bị rút gọn, xử lý tool result lớn hơn budget và giữ thông tin khi chưa cần compact. Test live kiểm giữ ràng buộc, khác deterministic tests về cấu trúc. Chưa chạy test, xác minh tokenizer/API hoặc sửa giáo trình. Xem [nguồn và đề xuất](../github-course-review-2026-12-14.md).

Truy cập 11/12/2026. Nguồn ngoài để làm rõ cơ chế và giới hạn; không tái lập benchmark. Không gọi việc mở abstract là đọc full paper. Các trang HTML full text chỉ đọc các mục nêu bên dưới.

| Nguồn / tác giả / phiên bản | Phạm vi đã đọc | Hỗ trợ sử dụng trong bài |
| --- | --- | --- |
| [Attention Is All You Need](https://arxiv.org/html/1706.03762v7), Vaswani et al., 2017, arXiv v7 (2023) | Abstract; §3.1–3.5 và §4 trên HTML | QKV, scaling √d_k, causal masking, heads, FFN, position, sequential depth khác tổng phép tính. Không dùng BLEU làm kết quả mới |
| [Transformers are RNNs](https://arxiv.org/html/2006.16236v3), Katharopoulos et al., 2020 v3 | Abstract; §3.1–3.4, nhất là §3.2–3.3 | Feature map, associativity, state S và normalization Z; ví dụ bỏ softmax trong lecture là đơn giản hóa. Không khẳng định mọi variant tương đương full softmax |
| [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/html/2211.17192v2), Leviathan, Kalman, Matias, 2023 v2 | Abstract; §2.1–2.3, Algorithm 1 | Draft/target; acceptance và phân phối hiệu chỉnh giữ target distribution. Không dùng con số speedup làm dự báo cho agent |
| [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155), Ouyang et al., 2022 v1 | Abstract và metadata | Demonstrations → SFT → rankings → RLHF; model vẫn sai. Chi tiết ba giai đoạn còn đối chiếu slide 114, không đọc toàn bộ paper |
| [SWE-smith](https://arxiv.org/abs/2504.21798v2), John Yang et al., 2025 v2 | Abstract, metadata; sơ đồ/bảng trên slide 117–118 | Tạo môi trường Python, sinh bug phá test, dữ liệu trajectory; 40.2% Pass@1 SWE-bench Verified của SWE-agent-LM-32B trong nghiên cứu. Không xác minh baseline ~9% hay tái lập training |
| [SGLang](https://arxiv.org/abs/2312.07104v2), Zheng et al., 2024 v2 | Abstract, metadata; hình FSM trên slide 153–154 | Compressed finite-state machine cho structured decoding và reuse KV; không kiểm chứng API phiên bản hiện hành |
| [Oolong](https://arxiv.org/abs/2511.02817v2), Bertsch et al., 2025, v2 (05/10/2026) | Abstract, metadata; trực tiếp hình trên slide 163–164 | Long-context classification + aggregation khác tìm một needle. Revision v2 sau metadata thu hình của bài; không giả định chart lecture thuộc v2. Không trộn số abstract hiện tại với chart lecture |
| [Recursive Language Models](https://arxiv.org/abs/2512.24601v3), Zhang, Kraska, Khattab, 2025, v3 (11/05/2026) | Abstract, metadata; sơ đồ slide 172 và chart 173 | Prompt nằm trong external environment, examine/decompose/recursive calls. Không khẳng định chart cũ và số abstract v3 cùng cấu hình |
| [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents), Anthropic Engineering, 29/09/2025 | Nội dung bài web: định nghĩa, anatomy, retrieval, long-horizon/compaction | Quản trị toàn bộ context qua nhiều lượt, chọn thông tin và giữ state. Thiết kế ví dụ/ablation là diễn giải repo, không kết quả thử nghiệm của Anthropic |
| [Decoding Strategies in Large Language Models](https://huggingface.co/blog/mlabonne/decoding-strategies), Maxime Labonne, 29/10/2024 | Background, Greedy, Beam, Top-k và Nucleus trên bài web; không chạy code | Logits → Temperature → softmax, top-k/top-p. Đính chính lời trên slide 20. Không sử dụng code API hiện hành hoặc kết quả sinh mẫu của bài blog |

## Những điều được kiểm tra bằng phép tính

- `-log10(0.0124) ≈ 1.907`, `-ln(0.0124) ≈ 4.390`: slide 99 thiếu chỉ rõ cơ số, không phải cùng giá trị với natural-log loss.
- Nếu chia mọi p_i cho T rồi normalize, `(p_i/T) / Σ(p_j/T) = p_i`; do đó không thể diễn giải đó là Temperature sampling.
- Áo trong ví dụ slide 140: `80 × 1.25 × 0.75 = 75`.

## Giới hạn

Bài blog Decoding Strategies có chỗ mô tả T trong khoảng 0–1 và code nucleus có điều chỉnh riêng. Giáo trình chỉ dùng công thức logits/T và cơ chế probability mass đã đối chiếu với bài giảng; không xem giới hạn 0–1 là định nghĩa toán học, không sao chép implementation đó. T>1 vẫn có ý nghĩa theo công thức và hình slide 20.

Chưa kiểm chứng độc lập những nhận định về model release cụ thể, chi phí dịch vụ, Harness Tax, nguồn lao động hoặc vụ xóa email. Chỉ dùng chúng dưới nhãn nội dung/giới hạn bài giảng, không làm khuyến nghị hiện hành. Chưa nghe audio để hiệu đính transcript. Hình và số trang thuộc PDF người dùng cung cấp, không sửa raw.

## Bổ sung từ review người dùng — 13/12/2026

Đọc file HTML review độc lập người dùng cung cấp, đối chiếu với content hiện tại. Không coi nhận xét kế thừa trong review là bằng chứng đã kiểm chứng toàn bộ bài.

| Nguồn | Phạm vi đọc trong lượt này | Hỗ trợ / giới hạn |
| --- | --- | --- |
| Su et al., [RoFormer v5](https://arxiv.org/html/2104.09864v5), 08/11/2023; truy cập 13/12/2026 | Abstract, §2.2, §3.1–3.2 | Cộng positional embedding và xoay Q/K theo vị trí; không dùng benchmark của paper hoặc tuyên bố đọc toàn bộ |
| Chen et al., [Evaluating Large Language Models Trained on Code v2](https://arxiv.org/html/2107.03374v2), 14/07/2021; truy cập 13/12/2026 | Abstract và §2.1 | Pass@k là metric functional correctness, phân biệt generation với selection; không chạy HumanEval |
| Katharopoulos et al., [Transformers are RNNs v3](https://arxiv.org/html/2006.16236v3); truy cập lại 13/12/2026 | §3.1–3.3 | Đối chiếu QKV, feature map, normalization và recurrent state; ví dụ 2×2 vẫn là đại số bỏ normalization |

Các ví dụ QKV, state, budget và memory calculator là phép tính do người biên soạn đặt. KV memory tính dữ liệu K và V theo layer/head/token/precision; không phải measurement GPU hoặc mô hình allocator/runtime. Không thêm API, benchmark hay số đo model thật. Không hiệu đính audio, không mở rộng phạm vi đọc paper cũ ngoài các mục nêu trên.


## Tích hợp lab — 14/12/2026

Đã tích hợp nguồn Assignment 1 đã đối chiếu ở trên vào phần thực hành mới. Chọn trong sáu khối context có kích thước quy ước, giữ transcript; đáp án đủ yêu cầu là 9/10 đơn vị. Không đếm token thật. Dữ liệu và bộ chấm là ví dụ tự biên soạn. Xem [review và phạm vi nguồn](../practice-labs-review-2026-12-14.md), [references chung](../../knowledge/references.md#code-tham-khao-cho-ba-lab-offline). Không chạy assignment hoặc mở rộng phạm vi xác minh PDF/audio.
