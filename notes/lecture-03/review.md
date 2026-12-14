# Review — Lecture 3

Biên soạn ngày 13/12/2026. Bản giáo trình có 18 phần: định hướng/project, motivation, RAG gốc, modular pipeline, chunking, contextual/late chunking, structured index, ANN/HNSW, BM25, DPR, metrics, hybrid/rerank, ColBERT, Agentic RAG, failure analysis, bài tập và nguồn.

## Phạm vi nguồn và hình

- Đọc text toàn bộ 63 trang và 653 đoạn lời transcript, từ 00:00 đến 01:16:19; mốc 01:16:26 trống. Lưu text slide, transcript tách nhiễu có dòng nguồn, JSON segments, inventory/hashes và script tái tạo extraction/render.
- Xem 41 trang có hình/bảng/cơ chế qua contact sheets render trực tiếp từ PDF. Không tuyên bố đã xem riêng toàn bộ 63 trang hoặc nghe video. YouTube chỉ truy cập được title/body giao diện; chưa có audio để hiệu đính ASR.
- 41 PNG toàn trang tại assets, scale 1,5, giữ attribution, không crop mất điều kiện. Mỗi hình đặt cạnh luận điểm, có alt/caption/link đúng trang PDF, nút phóng to và hướng dẫn đọc. Hash, kích thước và vùng render lưu trong slide-crops.json.
- Source map ghi phạm vi trang/timestamp và lý do gộp: logistics/overview không nhúng; trang 12/17–19/24/28/40 gộp vào hình cơ chế hoặc ví dụ cụ thể. Bài tập/trace mới dùng văn bản và bảng, không gán cho giảng viên.
- Research ghi chính xác nguồn đã đọc §/abstract. Làm rõ BART/BERT, RAG marginalization và frozen index, preprocessing cost, metric failure, IDF variant, PQ, HNSW vs GraphRAG, số liệu lịch sử và phạm vi latency.

## Kiểm tra

- Build và `--check` PASS: 3 bài + mục lục, 4 trang HTML; cấu trúc tags/IDs, local links, anchors và assets hợp lệ. SHA-256 đúng cho 110 raw/ảnh, gồm hai file raw Lecture 3 đã thêm vào manifest chung. Dùng Python authoring có sẵn trong `%TEMP%/cs329z-authoring-python` vì lệnh `python` của hệ điều hành chỉ trỏ Windows Store alias.
- Build lặp cho toàn bộ HTML giống hệt. Kiểm đích Markdown local trong README/knowledge/notes bài 3, 653 ánh xạ lời transcript về dòng raw và các phép tính nDCG/RRF. Kết quả ở [static-review.json](static-review.json). Script kiểm tĩnh tạm ở `%TEMP%/cs329z-lecture03/validate.py`.
- Edge headless qua Playwright, mở HTML bằng `file://`: tải/giải mã đủ 41 ảnh, mở viewer đúng ảnh và đóng đủ 41 lượt (luân phiên nút đóng/Escape); Enter mở viewer và focus quay về nút khi đóng. Summary đáp án đóng/mở bằng Enter. Không có JS page error.
- Không tràn ngang toàn trang ở 360/390/768/1440px. Lượt đầu phát hiện bảng failure tràn 360px; đã bọc năm bảng trong `.table-wrap` có nhãn và `tabindex` để cuộn cục bộ theo layout sẵn có, rồi chạy lại kiểm tra PASS. Không sửa CSS/JS dùng chung.
- Mục lục mobile chuyển đúng anchor; trang chủ mở được Lecture 3; sidebar PDF trỏ đúng `lecture03.pdf`. Không có transcript href trong bài, có hai link YouTube đúng video ID.
- Tắt JavaScript: đủ 18 sections, hình và metric text còn, controls viewer ẩn, đáp án mở bằng native details, không tràn trang ở 390px. CSS print ẩn nút và giữ hình; thử beforeprint/afterprint mở rồi phục hồi trạng thái đáp án. Chưa xuất/rà từng trang PDF in hoặc mở print dialog thật.
- Đã xem screenshot Contextual Retrieval desktop 1440px và mobile 390px. Kết quả có cấu trúc ở [browser-review.json](browser-review.json); script tái chạy ở [check_browser.py](check_browser.py), screenshots tạm ở `%TEMP%/cs329z-lecture03/`. Screenshot chỉ hỗ trợ quan sát; kết quả tương tác nêu trên lấy từ thao tác và assertions riêng.
- Builder được sửa nhỏ để ưu tiên `slides.pdf` hoặc dùng PDF duy nhất trong thư mục bài nếu tên khác; khi nhiều PDF và không có `slides.pdf`, báo lỗi rõ. Hai trang bài cũ không đổi nội dung khi rebuild. README, glossary, concept map và references đã cập nhật theo bài thực sự đọc.
- `git diff --check` không có lỗi whitespace; cảnh báo CRLF/LF là thông báo chuẩn hóa của Git. Thư mục `.vscode/` có sẵn không sửa.

## Giới hạn

Chưa hiệu đính audio hoặc giải quyết mọi [INAUDIBLE]; chưa đọc full text mọi paper (xem research). Chưa chạy model, learned retriever, ANN benchmark, train Self-RAG/Search-R1 hay tái lập số liệu trên slide. Corpus A–E, metrics/RRF/MaxSim và trace là minh họa tính tay. Chưa kiểm screen reader, trình duyệt khác Edge hoặc rà toàn bộ bản in. Không thay raw, không đổi tên file người dùng, không thêm dependency/API cho người đọc. Pillow chỉ được cài trong môi trường Python authoring tạm để tạo contact sheets; không là yêu cầu đọc bài. Không commit/push/công khai tài liệu trong lượt này.

## Review ngôn ngữ cho dev chưa chuyên AI — 13/12/2026

- Đọc phần thuyết minh, bảng, chú thích hình, câu hỏi và đáp án trong cả 18 phần. Bản cũ pha tiếng Anh dày nhất ở mô tả pipeline, GraphRAG, đánh giá và bảng chẩn đoán lỗi, gây khó theo dõi dù cơ chế đã có ví dụ.
- Thêm hướng dẫn đọc và nghĩa của query, corpus, chunk/passage, index, candidate, evidence, citation; giải thích milestone/late days trong ví dụ giả định để không đòi người đọc biết quy định lớp.
- Viết lại luồng chuẩn bị/tìm kiếm, cách đọc công thức RAG gốc, Late Chunking, RAPTOR/GraphRAG, ANN, BM25, DPR và các chỉ số bằng thao tác cụ thể. Giữ số liệu, công thức và ví dụ A–E.
- Viết lại các đoạn Self-RAG/CRAG/Search-R1, bảng chẩn đoán, log cần nộp và đáp án bài tập. Đổi các câu rút gọn như “Stale index/version scope” thành “Chỉ mục cũ hoặc chọn sai phạm vi phiên bản”; giải thích retrieved-token masking bằng phần token được loại khỏi mục tiêu huấn luyện.
- Giữ rõ: RAG gốc khác ghép tài liệu vào prompt; Late Chunking khác Late interaction; ANN recall khác gold evidence recall; Hit khác Recall; reranker không khôi phục bằng chứng ngoài danh sách; nguồn cần đúng lớp/kỳ và thực sự hỗ trợ nhận định.

### Kiểm tra sau biên tập

- Build sinh 7 HTML và bước kiểm tags/IDs/local links/anchors/assets đạt. Cả build và `--check` vẫn thoát lỗi ở SHA-256 của `docs/lecture-03/lecture03.pdf` so với manifest đã có; không cập nhật hash để bỏ qua sai khác.
- Đối chiếu với bản chụp nguồn trước lượt này: IDs, đường dẫn/kích thước ảnh, toàn bộ code fences, khối pre/công thức và nội dung code inline cũ được giữ; một số alt/caption được sửa ngôn ngữ. Tất cả liên kết nguồn HTML cũ vẫn còn. Cả 6 raw giữ nguyên bytes; kiểm độc lập 110 mục trong manifest có 109 khớp, chỉ PDF nêu trên sai khác.
- Edge headless qua `file://`: đủ sections/hình (bài 1: 14/26, bài 2: 15/37, bài 3: 18/41); không tràn ngang toàn trang ở 360/390/768/1440px. Enter trên mọi link mục lục tới đúng ID. Mỗi bài thử một viewer bằng Enter/Escape và kiểm focus quay về nút; thử mở/đóng một khối đáp án bằng bàn phím. Lượt này không thử lại toàn bộ 104 viewer.
- Kiểm demo vòng lặp bài 1 (bước tiếp/reset), bài 2 (Top-k, Top-p, lấy mẫu/reset; KV mặc định 4 GiB, gấp đôi N ra 8 GiB rồi reset). Không có JS page error.
- Tắt JavaScript: nội dung các phần còn và không tràn ở 390px; nút viewer ẩn. CSS print ẩn sidebar và giữ article. Build lặp giữ nguyên toàn bộ HTML; `git diff --check` không có lỗi whitespace.
- Đã xem screenshot hướng dẫn đọc trên mobile của cả ba bài, lưu tạm trong `%TEMP%/cs329z-language-review/`. Kết quả máy đọc được ở [language-review-2026-12-13.json](../language-review-2026-12-13.json).

### Phạm vi và giới hạn

Đây là lượt biên tập ngôn ngữ toàn bài, không phải đọc lại toàn bộ PDF/audio hoặc kiểm chứng lại mọi nguồn ngoài. Các giải thích thêm được gắn nhãn Diễn giải; không bổ sung benchmark hoặc coi ví dụ là kết quả chạy model thật. Chưa thử nghiệm đọc hiểu với dev thực tế, chưa kiểm screen reader/trình duyệt khác Edge hay rà từng trang PDF in.


## Lab tương tác offline — 14/12/2026

Search/read/cite kho A–E có số dòng; lexical search, lọc metadata và rubric bốn điều kiện. Không chạy BM25 hoặc model. Đã sinh HTML và thử tương tác trên Edge qua file://, reset/bàn phím, 360/390/768/1440px, phần đọc khi tắt JavaScript và controls ẩn ở print media. Mỗi bài thử lại một viewer bằng Enter/Escape; không rà toàn bộ hình/demo cũ. Chi tiết ở [review ba lab](../practice-labs-review-2026-12-14.md) và [JSON kiểm trình duyệt](../practice-labs-review-2026-12-14.json). Kiểm tags/IDs/liên kết/assets đạt; integrity vẫn báo PDF Lecture 3 lệch manifest như đã ghi trước, raw/manifest giữ nguyên. Chưa thử screen reader, model thật, người học thực tế hoặc rà từng trang PDF in.
