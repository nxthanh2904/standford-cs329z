# Source map — Lecture 3: RAG + Agents

Đọc ngày 13/12/2026: text toàn bộ 63 trang PDF, toàn bộ 653 đoạn lời transcript; xem trực tiếp 41 trang hình/bảng/cơ chế được render toàn trang. Số trang dưới đây luôn là vị trí PDF từ 1, không dùng số in trên slide (lệch từ PDF 21). Diyi Yang ghi ở trang 1, tên video khớp link người dùng. Lịch chính thức ghi Lecture 3 ngày 30/09/2026; đây là lịch học, chưa chứng minh ngày thu hình/đăng video. Không có file video/audio trong repo; chưa nghe hoặc xem video YouTube, không suy đoán các câu [INAUDIBLE].

| Khái niệm / vị trí content | Trang PDF | Transcript | Ý chính, ví dụ / Q&A | Điểm kiểm chứng / bổ sung |
| --- | --- | --- | --- | --- |
| Định hướng, project / dinh-huong | 1–9 | 00:00–06:36 | Nhiệm vụ, data trước, baseline, nhiều test, failure analysis; demo một lần không đủ | Logistics trang 2/7 chỉ tóm tắt, không dùng deadline như thông tin hiện hành |
| Động lực / why-rag | 10–11 | 06:40–08:46 | Queue log thay phỏng đoán; update index, có evidence | Queue log là ví dụ slide, không phải lịch office hours thực tế |
| Retriever–reader, RAG / pipeline | 12–19 | 08:52–17:14 | Thu hẹp corpus, marginalization, DPR, BART | ASR 16:40 ghi BERT; slide 19 và Lewis §2.3 ghi BART. RAG §2.4 freeze document encoder/index; phân biệt với DPR standalone |
| Benchmark và modular RAG / rag-variants | 20–21 | 17:24–23:22 | QA EM khác human judgment; chi phí offline/online; frontier model vẫn cần private data | Không khẳng định model API nào tự có search. Lewis NeurIPS 2020, arXiv v4 2021 |
| Embedding, chunking / chunking | 23–25 | 23:31–29:24 | Đơn vị token/chunk, overlap, cấu trúc; ví dụ grading | Khoảng 100–500 / 10–20% là điểm thử trong slide, không bảo đảm không mất câu |
| Contextual Retrieval / contextual | 26–29 | 29:35–34:13 | ACME mất company/time, thêm context trước index dense + BM25 | Đọc Anthropic mục implementation/methodology: preprocessing, failure = 1−recall@20. Không đồng nhất với slide 45; 5.0→2.9 khác 5.7→2.9 |
| Late chunking / late-chunking | 30–31 | 34:19–36:24 | Encode trước, pool theo span sau; hiệu quả tùy chunk size | Đọc Günther v2 §3: cần token embeddings, không cắt một vector đã pool |
| RAPTOR, GraphRAG / structured-index | 32–35 | 36:32–45:04 | Tree summaries; entity graph/community summaries; Q&A chi phí, lựa chọn community, lỗi tích lũy | RAPTOR arXiv v1 2024, slide ghi 2025; abstracts RAPTOR/GraphRAG xác nhận cơ chế, không tái lập kết quả |
| ANN, HNSW / vector-search | 36–38 | 45:18–48:36 | Exact O(Nd), IVF/PQ, search nhiều tầng và randomized build | PQ nén mã không nhất thiết giảm số chiều; log N là trực giác scaling, không bảo đảm mọi tập dữ liệu. HNSW abstract v4 |
| BM25 / bm25 | 40–42 | 48:45–53:08 | IDF, TF saturation, length normalization | Giữ IDF log-odds âm trong slide; không tự thay bằng biến thể log(1+…). Trục DF là số/tỷ lệ documents chứa term |
| DPR / dpr | 43–44 | 53:17–55:46 | Offline doc vectors, online query, contrastive loss, hard negatives | Slide đối chiếu với ACL abstract; standalone train hai encoders khác freeze trong RAG gốc |
| Metrics / metrics | 45–48 | 55:52–01:00:15 | Hit, failure, MRR, Recall, nDCG; DPR 4/5, training size | Dùng linear gain như slide; case R rỗng phải quy ước. 1.000 pairs là thiết lập lịch sử, không sample complexity chung |
| Hybrid, rerank / hybrid | 49–50 | 01:00:18–01:03:16 | RRF merge ranks; bi vs cross; Q&A passage IDs | Tách hằng c=60 khỏi top-k. Index trả IDs/scores rồi fetch text, không đưa vector cho reader như evidence |
| ColBERT, tradeoff / colbert | 51–54 | 01:03:16–01:08:16 | MaxSim, offline per-token, latency/storage | Khattab/Zaharia abstract, slide 54 khác phần cứng, end-to-end vs rerank; không xếp ms thành benchmark công bằng |
| Agentic RAG / agentic | 56–61 | 01:08:18–01:14:28 | Ba quyết định; Self-RAG, CRAG, Search-R1 | Đọc abstracts; phân biệt reflection tokens huấn luyện với prompt tự phê bình; retrieved token masking Search-R1 |
| Failure modes / failures | 63 | 01:14:33–01:16:19 | Retrieval, reader, loop; conflicts, injection, stopping | No stopping rule có trên slide nhưng không triển khai dài trong transcript; bài thêm trace và budget, gắn Diễn giải |

## Phạm vi xử lý

- Giữ bytes/tên/vị trí raw; hash ở `source-inventory.json`, transcript có raw_line trong `transcript-segments.json`. Mốc 01:16:26 trống không tính là lời.
- Nhãn phân cảnh của raw chỉ để điều hướng, không gán cho lời giảng. ASR gốc giữ nguyên; giải thích tên đúng trong giáo trình khi slide hỗ trợ.
- Trang chuyển phần 3/9/15/22/39/55/62 gộp. Trang 17–19 trình bày bằng công thức/văn bản cạnh kiến trúc 14/16 và DPR 43/44; trang 12 gộp với framework 13; trang 24 được minh họa cụ thể bằng 25; trang 28 prompt gộp vào quy trình 27. Trang 40 chỉ danh sách loại retriever, thay bằng các phần BM25/DPR/ColBERT. Không nhúng logistics.
- 41 hình được chọn theo vai trò: motivation, architecture, chunking, contextual/late chunking, tree/graph, ANN, scoring/training, metrics, empirical limits, agent loop/failure. Mỗi hình có hướng dẫn đọc, caption, attribution, link trang và viewer. Bài tập/ví dụ mới dùng văn bản/bảng vì không có slide nguyên bản tương ứng.
- Các mốc là khoảng chủ đề của transcript, không khẳng định đồng bộ chính xác frame/audio. Chưa hiệu đính audio, chưa tái lập benchmark.


## Lab tương tác bổ sung — 14/12/2026

Vị trí: [phần thực hành mới](../../content/lecture-03.md#lab-rag). Search/read/cite kho A–E có số dòng; lexical search, lọc metadata và rubric bốn điều kiện. Không chạy BM25 hoặc model. Đây là Bài tập tự học do repo biên soạn từ Assignment 1, không phải lời giảng gốc. Không có trang slide/timestamp mới; không đọc lại PDF/audio hoặc thêm hình. Nguồn và phạm vi đọc ở [review chung](../practice-labs-review-2026-12-14.md).
