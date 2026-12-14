# Research — Lecture 3

## Đối chiếu GitHub khóa học — 14/12/2026

Đọc công thức/corpus nhỏ và test chính trong `tests/test_bm25.py`, toàn `tests/test_search_docs.py` và `tests/fixtures/doc_questions.json` Assignment 1, commit `95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3`. IDF assignment có `+1` bên trong log, khác biến thể slide 41; không phải lỗi cần thay công thức slide. Search/read contract và nhóm `superseded` có thể bổ sung lab kiểm context và nguồn hiện hành. Chưa chạy retrieval hoặc xác nhận chất lượng/latency. Xem [nguồn và đề xuất](../github-course-review-2026-12-14.md). Chưa sửa content.

Truy cập 13/12/2026. Nguồn ngoài dùng để làm rõ cơ chế và các điểm lệch nguồn; không phải review toàn bộ tài liệu hay thử model. Phần lớn giáo trình dựa trên raw được cung cấp. Không cập nhật bảng latency/benchmark thành kết quả hiện hành.

| Nguồn / phiên bản | Phạm vi thực đọc | Nhận định hỗ trợ / giới hạn |
| --- | --- | --- |
| [CS329Z chính thức](https://cs329z.stanford.edu/) · lịch Fall 2026 | Schedule Lecture 3 và readings | Chủ đề RAG, lịch 30/09; không xác minh ngày thu hình |
| [YouTube người dùng cung cấp](https://www.youtube.com/watch?v=psLc-46GqY0) | Tiêu đề truy cập được, body không có transcript qua web | Diyi Yang, Lecture 3; không có media trực tiếp để hiệu đính audio |
| Lewis et al. [RAG](https://arxiv.org/html/2005.11401v4), NeurIPS 2020 / arXiv v4 12/04/2021 | Abstract, §2.1–2.4, đoạn setup §3 | Marginalization sequence/token; BART; query encoder và generator fine-tune, document encoder/index frozen. Không tái lập Tables |
| Karpukhin et al. [DPR](https://aclanthology.org/2020.emnlp-main.550/), EMNLP 2020 | Abstract và metadata | Dual encoder và kết quả trong open-domain QA; loss/hard negatives trong bài đối chiếu slide 44, không tuyên bố đã đọc full PDF |
| Anthropic [Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval), 19/09/2024 | Implementation, methodology, improvements và reranking | Context thêm khi preprocessing, dense + BM25; metric nguồn nói 1−recall@20, khác Failed@k=1−Hit@k ở slide 45; baseline embedding 5.7%, hybrid 5.0%, contextual embedding 3.7%, contextual hybrid 2.9%. Không kiểm chứng độc lập tập eval/vendor |
| Günther et al. [Late Chunking](https://arxiv.org/html/2409.04701v2), v2 02/10/2024 | Abstract, §3 và Algorithm 1, mô tả §3.1 | Transformer trên text dài rồi pool theo span; cần token-level output, giới hạn context; không chỉ chia một vector; không benchmark lại |
| Sarthi et al. [RAPTOR](https://arxiv.org/abs/2401.18059), v1 31/01/2024 | Abstract và metadata | Embed–cluster–summarize đệ quy; năm slide 2025 không phải năm arXiv đầu tiên |
| Edge et al. [GraphRAG](https://arxiv.org/abs/2404.16130), v2 19/02/2025, v1 2024 | Abstract và metadata | Entity graph, community summaries, partial→global responses; không suy rộng sang mọi GraphRAG variant |
| Malkov & Yashunin [HNSW](https://arxiv.org/abs/1603.09320), v4 14/08/2018 | Abstract và metadata | Random hierarchy, proximity graph, logarithmic scaling trong mô tả; không chứng minh worst-case hoặc thử tham số |
| Khattab & Zaharia [ColBERT](https://arxiv.org/abs/2004.12832), v2 04/06/2020 | Abstract và metadata | Independent encoders, late interaction, offline doc encoding; MaxSim và bảng dùng slide 51–54, chưa đọc full paper Tables |
| Asai et al. [Self-RAG](https://arxiv.org/abs/2310.11511), v1 17/10/2023; slide dẫn 2024 | Abstract và metadata | Train reflection tokens và on-demand retrieval; không bảo đảm critique đúng |
| Yan et al. [CRAG](https://arxiv.org/abs/2401.15884), v3 07/10/2024 | Abstract và metadata | Lightweight evaluator, web search, decompose–recompose; confidence không phải ground truth |
| Jin et al. [Search-R1](https://arxiv.org/abs/2503.09516), v5 05/08/2025 | Abstract và metadata | RL multi-turn search, retrieved-token masking, outcome reward. Kiến trúc slide 60 là mức overview; chưa đọc/triển khai PPO/GRPO hoặc tái lập kết quả |

## Những đính chính đặt cạnh nội dung

1. RAG-Token giữ tập top-K từ query input trong formulation gốc; tổng qua passage ở từng token khác việc chạy search lại mỗi token.
2. Transcript 16:40 ghi BERT cho generator; slide 19 và paper §2.3 là BART. Không sửa raw hay âm thầm viết lại ASR.
3. Negative log-likelihood tối ưu xác suất target sequence; không phải trực tiếp tối ưu Exact Match.
4. Contextual Retrieval là preprocessing, không mặc định chạy LLM cho từng chunk ở mỗi query. Failed@k theo slide 45 và 1−Recall@k theo blog chỉ trùng trong trường hợp thích hợp, ví dụ đúng một gold passage mỗi query.
5. BM25 dùng IDF log-odds như slide 41; nhiều implementation có biến thể, không quy mọi hệ thống phải có IDF âm. Không khẳng định implementation cụ thể khi chưa mở tài liệu của nó.
6. PQ nén representation, không đồng nhất với giảm số chiều; HNSW ANN recall khác gold evidence Recall@k. Latency bảng slide 54 khác hardware/scope, không so tốc độ bằng tỷ số trực tiếp.


## Tích hợp lab — 14/12/2026

Đã tích hợp nguồn Assignment 1 đã đối chiếu ở trên vào phần thực hành mới. Search/read/cite kho A–E có số dòng; lexical search, lọc metadata và rubric bốn điều kiện. Không chạy BM25 hoặc model. Dữ liệu và bộ chấm là ví dụ tự biên soạn. Xem [review và phạm vi nguồn](../practice-labs-review-2026-12-14.md), [references chung](../../knowledge/references.md#code-tham-khao-cho-ba-lab-offline). Không chạy assignment hoặc mở rộng phạm vi xác minh PDF/audio.
