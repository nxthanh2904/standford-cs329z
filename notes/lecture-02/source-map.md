# Source map — Lecture 2: LLMs for Builders

Ngày biên soạn: 11/12/2026. Đã đọc text 176 trang theo thứ tự, toàn bộ lời giảng tách được 00:00–01:17:47 (728 đoạn). Đã xem trực tiếp 32 trang quan trọng qua ảnh render: 20, 37, 48, 60, 61, 78, 84, 88, 90, 99, 103, 109, 114, 116–118, 122–123, 133, 135–136, 144, 153, 155, 158, 163–164, 166, 169, 171–173. Các trang dựng hình nối tiếp được đối chiếu text và hình đại diện ở cuối chuỗi; chưa xem riêng mọi khung hình.

## Kiểm kê

- Raw: [slides.pdf](../../docs/lecture-02/slides.pdf), 176 trang; [transcript.txt](../../docs/lecture-02/transcript.txt), bản sao trang YouTube, không phải phụ đề đã hiệu đính.
- Trang đầu slide: “LLMs for Builders”, tên Diyi Yang, Michael Ryan, John Yang. Người nói tự giới thiệu Michael; phần mô tả raw ghi Michael Ryan.
- Metadata mô tả raw: thu hình 28/09/2026, đăng 11/11/2026. Chưa kiểm chứng độc lập hai ngày này; không dùng làm dữ kiện kỹ thuật.
- `docs/lec2/` có mặt nhưng không có file được tìm thấy; không di chuyển hay xóa.
- Bản tách: [slides-extracted.md](slides-extracted.md), [transcript-clean.md](transcript-clean.md), [transcript-segments.json](transcript-segments.json). Script [prepare_sources.py](prepare_sources.py) chỉ đọc raw, cần PyMuPDF cho người biên soạn. 20 hình full-page, tọa độ/hash tại [slide-crops.json](slide-crops.json).

## Đối chiếu nội dung

Mốc thời gian căn cứ lời giảng, không chỉ chapter trong mô tả. Các số trang là trang PDF từ 1.

| Khái niệm | Slide | Transcript | Ý chính | Ví dụ / Q&A | Điểm cần kiểm chứng / cách xử lý | Bổ sung |
| --- | --- | --- | --- | --- | --- | --- |
| LLM stack, mục tiêu | 1–6 | 00:00–03:58 | Engineering → Adaptation → Applications; học cơ chế để thiết kế agent | Phạm vi CS336/224N/329Z | Sơ đồ do giảng viên đề xuất, không chuẩn phân tầng bắt buộc | Không |
| Autoregressive LM | 7–13 | 04:04–07:43 | Xác suất chuỗi là tích xác suất có điều kiện | Generative/discriminative: dự đoán từng token là phân lớp nhưng cả chuỗi là generative | Token khác word; tránh ranh giới tuyệt đối | Không |
| Sampling | 14–23 | 07:47–15:56 | Greedy, top-p, top-k, Temperature, beam | Q&A vocabulary, thay Temperature, beam scoring, rollout RL | Slide 20 nói chia probabilities rồi normalize: phép đó không đổi phân phối. Dùng softmax(logits/T); T>0; giới hạn T→0 | Labonne, phần background/decoding |
| Transformer | 24–60 | 16:04–28:26 | Embedding, position, QKV, mask, heads, FFN, blocks, LM head | Q&A bias, weights vs activations, causal mask vs position | LayerNorm không đơn thuần biến thành unit vector; FFN có nonlinearities; attention chia √d_k, không phải d_k | Vaswani §3–4 |
| Full/linear/hybrid | 61–91 | 28:37–35:59 | Parallel prefill, chi phí n², state recurrent và hybrid | Needle retrieval, model/harness fit | Q/K bị đảo trong lời nói 31:33–31:41, dùng hình 78 và paper. Mamba thuộc state-space, không đồng nhất với kernel Linear Attention. Không biến “faster” thành bảo đảm mọi workload | Katharopoulos §3 |
| Loss và pretraining | 92–107 | 36:05–42:32 | Cross-entropy; text extraction, filtering, dedup, data mixing | DCLM, math corpus, Pile | Slide 99: 1.907 tương ứng -log10(0.0124); -ln ≈4.390. 1.4% ở slide 103 là số document trong pipeline này | Tính số độc lập; không xác minh lại pipeline bằng chạy dữ liệu |
| Midtraining | 108–111 | 42:32–44:07, 51:52–52:34 | Chuyển mixture về domain đích; ranh giới tên gọi mềm | Q&A phân biệt giai đoạn | Nhận xét giảng viên về distribution, không chuẩn phổ quát | Không |
| SFT/RLHF/RLVR | 112–116 | 44:09–47:31 | Demonstrations, preference model, reward kiểm chứng | Preferences đổi, sycophancy, đạo đức lao động | Các nhận định về lao động giữ là vấn đề được nêu trong bài, không gán vụ việc cụ thể. RLVR phụ thuộc verifier | Ouyang abstract |
| SWE-smith, long horizon | 117–118 | 47:36–52:34 | Tạo environment/bug/task/trajectory kiểm được | Q&A long-context extension khác nhiệm vụ kéo dài; synthetic data và diversity | Slide/paper hỗ trợ 40.2% Pass@1; bỏ số baseline “~9%” nói không chắc. Không gọi đây là thí nghiệm repo | SWE-smith abstract v2 |
| Prefill/decode | 119–135 | 52:42–57:33 | Roofline, prompt xử lý song song, output tuần tự, KV cache | TTFT/TPOT | O(1) sequential depth không phải O(1) FLOPs; bottleneck thường gặp chứ không tuyệt đối | Diễn giải từ bài |
| Speculative decoding | 136–137 | 57:33–59:54 | Draft nhỏ đề xuất, target kiểm tra song song | Q&A reject tại token khác greedy target | Sampling ngẫu nhiên cần acceptance/correction để giữ distribution; không phải nhận mọi token có xác suất cao | Leviathan §2 |
| Test-time scaling | 138–148 | 01:00:00–01:04:51 | Reasoning dài hơn, repeated sampling, self-consistency | Áo $80 tăng/giảm 25%; reward token penalty; multi-teacher distillation | Minh họa áo không là bằng chứng model thật; mẫu đồng thuận không là ground truth. Không công bố bảng xếp hạng hiện hành từ slide 142/144 | Không dùng API/model recipe hiện hành |
| Structured I/O | 149–159 | 01:05:02–01:10:01 | Contract; mask token/FSM; signatures; classifier/action scoring | Sarah contact; Toolformer call | Signature mô tả contract, mức enforce tùy adapter/runtime. System One là tên gọi trong bài, không xác minh bí mật sản phẩm | SGLang abstract v2 |
| Context engineering | 160–170 | 01:10:17–01:15:15 | Chọn system/history/memory/tools/files; tránh bloat, retrieval, prefix ổn định, eval | OOLONG cần classify + aggregate, harness comparison | Slide 164 xu hướng theo từng series, không mọi đường giảm đều. Không lặp “gần 100% → 10%” như số chính xác. Harness Tax không được dùng để xếp hạng model hiện hành | OOLONG abstract v2; Anthropic |
| Compaction/RLM | 171–173 | 01:15:15–01:17:17 | Giữ critical state; tài liệu ngoài context trong environment, gọi đệ quy từng phần | Sự cố email là giai thoại được kể; chart RLM task cụ thể | Chưa xác minh vụ email hay tái lập benchmark. RLM không miễn phí, vẫn cần coverage/aggregation đúng | RLM abstract v3 |
| Kết thúc | 174–176 | 01:17:25–01:17:47 | Tóm tắt và chuyển sang retrieval | Không có Q&A cuối | Không tạo trang Lecture 3 khi chưa có nguồn | Không |

## Phạm vi gộp hoặc không mở rộng

Các trang chuyển phần, lịch sử N-gram/RNN/LSTM và animation dựng Attention được gộp để giữ mạch đọc; giảng viên cũng không đi sâu lịch sử. Hình benchmark chỉ minh họa điều kiện thí nghiệm tại bài giảng, không khuyến nghị mua/chọn sản phẩm theo thứ hạng. Các recipe model ở 90, 142–144 được tóm tắt ở mức ý tưởng hybrid/reward/budget/distillation; chưa kiểm tra độc lập paper/release tương ứng. Slide 105 là mẫu dữ liệu, không sao chép toàn bộ forum/article vào giáo trình. Không xác nhận nguyên nhân sự cố email bằng nguồn mạng xã hội. Tất cả ví dụ agent kiểm kê bản tin, bảng ablation và bài tập trong giáo trình là biên soạn thêm.


## Bổ sung hình tại chỗ — 12/12/2026

Đối chiếu vị trí và vai trò từng hình mới tại [slide-usage-review.md](slide-usage-review.md). Hình được xem trực tiếp từ PDF gốc; hướng dẫn đọc và câu hỏi cạnh hình là Diễn giải, không gán cho giảng viên. Giữ các đính chính và giới hạn nguồn hiện có. Metadata render và integrity ở slide-crops.json; có thể tái tạo các hình bổ sung bằng `notes/render_additional_slides.py`. Không mở rộng phạm vi xác minh paper hoặc audio trong lượt review này.

## Bổ sung theo review người dùng — 13/12/2026

| Vị trí giáo trình | Nguồn đối chiếu | Thay đổi / phạm vi |
| --- | --- | --- |
| Lead và mục 2–3 | Nội dung cũ mục 11; slide 8, 20; transcript sạch phần sampling trong source map | Giới hạn phát biểu về quyết định Agent; thêm vòng lặp và decoding playground. Phân phối 4 token tự đặt, không là model output |
| Mục 4 | Hình slide 30 được xem lại trực tiếp; transcript 18:06–18:38; RoFormer §2.2, §3.2 | Phân biệt cộng position và RoPE; thêm QKV số với hai key hợp lệ. Không thay hình nguồn |
| Mục 5 | Công thức hiện có, hình slide 70/78 trong bài; Transformers are RNNs §3.1–3.3 | Ví dụ state 2×2 và bài tập thay value; dùng phép tính thay slider để thấy rõ cập nhật |
| Mục 6–8 | Công thức loss và mô tả training hiện có | Nối forward/loss/gradient/optimizer, SFT/RLVR với A–E; không mô phỏng training |
| Mục 9 | Hình slide 133 được xem lại trực tiếp; transcript sạch 55:04–56:09 | Trace token x/y tự đặt, công thức dữ liệu KV và calculator; phân biệt token vừa chọn với token đã cache |
| Mục 10 | Đọc lại transcript sạch 01:04:05–01:04:51, raw L912–920; Chen et al. §2.1 | Tách generation, selection, aggregation, metric; giữ verifier là ví dụ trong lecture |
| Mục 11–14 | Ví dụ A–E và rubric hiện có; RLM abstract đã đối chiếu ở lượt phân tích | Thêm grounding/semantics, budget số giả định, RLM so với batch; bài tập mới có đáp án |

Giữ 37 hình cùng bytes/caption/attribution. Không thêm ảnh cho ví dụ tự biên soạn; các bảng/trace/phép tính là minh họa mới cạnh hình gốc hiện có. Không đọc lại toàn bộ 176 trang hoặc nghe audio trong lượt này. Raw không sửa.


## Lab tương tác bổ sung — 14/12/2026

Vị trí: [phần thực hành mới](../../content/lecture-02.md#lab-compaction). Chọn trong sáu khối context có kích thước quy ước, giữ transcript; đáp án đủ yêu cầu là 9/10 đơn vị. Không đếm token thật. Đây là Bài tập tự học do repo biên soạn từ Assignment 1, không phải lời giảng gốc. Không có trang slide/timestamp mới; không đọc lại PDF/audio hoặc thêm hình. Nguồn và phạm vi đọc ở [review chung](../practice-labs-review-2026-12-14.md).
