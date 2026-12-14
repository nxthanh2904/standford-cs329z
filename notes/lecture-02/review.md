# Review — Lecture 2

Ngày: 11/12/2026. Bản biên soạn đầu tiên. Kết quả build và kiểm tra giao diện được ghi bổ sung sau khi chạy, không suy ra từ kế hoạch.

## Nội dung và chứng cứ

- Đã biên soạn 15 phần từ 176 trang PDF và 728 đoạn lời giảng tách từ raw, tới 01:17:47. Có mục tiêu, giải thích cơ chế, ví dụ xuyên suốt, giới hạn, Q&A, ngộ nhận và bài tập có đáp án/rubric.
- Xem hình đại diện quan trọng theo danh sách ở source map; không tuyên bố xem riêng mọi trang animation. Render 20 hình full-page dùng trong bài, caption/alt và nút phóng to, có manifest SHA-256.
- Raw không chỉnh sửa. Transcript sạch chỉ bỏ giao diện/metadata/thời gian lặp; giữ ASR và `[INAUDIBLE]`, lưu số dòng nguồn. Chưa nghe audio.
- Đính chính Temperature, cơ số log ở loss; làm rõ scaling √d_k, LayerNorm, FFN, complexity prefill/decode, Linear Attention và state-space; không gán ví dụ mới cho giảng viên.
- Nghiên cứu ghi đúng phạm vi abstract/section đã đọc. Chưa tái lập training, benchmark, latency hay chất lượng model; bảng ablation là kế hoạch, không có số giả.
- Không kiểm chứng độc lập metadata ngày thu/đăng, vụ email, model recipes và Harness Tax; giữ giới hạn tại content, source map và research.

## Kiểm tra kỹ thuật

- Chạy build và `--check`: PASS cho 3 trang HTML (mục lục, bài 1, bài 2), tags, IDs, links, anchors và assets. Dùng layout bài học và image viewer hiện có; vòng review cuối sửa nhãn số bài chờ biên soạn trong template mục lục.
- SHA-256: PASS cho 40 file trong raw/image manifests, gồm 4 raw và 36 ảnh của hai bài. Build lặp lại cho SHA-256 các HTML giống hệt khi đầu vào không đổi.
- Kiểm tra 56 liên kết Markdown local trong README, knowledge, notes bài 2 và giáo trình bài 2: tất cả đích tồn tại. Liên kết ngoài đã mở đọc theo phạm vi trong research; không thực hiện crawl tất cả URL được nhúng trong raw slide.
- Kiểm tra extraction: 729 dòng có timestamp trong vùng transcript, gồm 728 đoạn có lời/nội dung và một dòng trống 01:17:49 (raw L1049) được bỏ. Tất cả đoạn có raw line; giữ hai phát biểu chung timestamp nếu có. Đã chuẩn hóa phút/giờ thành hai chữ số.
- Kiểm tra số học bằng Python: `-log10(.0124)=1.9065783`; `-ln(.0124)=4.3900588`. Bảng ablation chưa được chạy với model thật.
- Playwright điều khiển Edge headless, mở trực tiếp file HTML: không có JS error. Sau ép tải ảnh lazy và đợi decode, cả 20 ảnh có naturalWidth > 0. Lần kiểm ban đầu ngay khi mở trang còn 19 ảnh lazy chưa tải; không coi đó là file ảnh lỗi.
- Đã mở và đóng đủ 20 image dialogs. Kiểm tra riêng Enter mở dialog, Escape đóng, nút đóng hoạt động. Kiểm tra mục lục trên mobile mở/đóng và link chuyển tới `#context-engineering`; trang chủ có link bài 2.
- Không có tràn ngang toàn trang tại 360, 390, 768, 1440px. Đã xem screenshot desktop 1440px, mobile 390px và section Context Engineering trên mobile. Bảng đặt trong vùng cuộn riêng bằng markup hiện có.
- Tắt JavaScript: vẫn có đủ 15 sections và không tràn trang mobile. Mở/đóng đáp án bằng details hoạt động; trước in mở các đáp án, sau in phục hồi trạng thái.
- Đã xem screenshot print CSS, tạo PDF A4 bằng Edge headless và kiểm tra text cuối tài liệu có mục nguồn. Chưa rà trực quan từng trang PDF hoặc thử máy in thật. Ảnh kiểm tra/PDF đặt tạm ngoài repo trong `%TEMP%/cs329z-lecture02-review`; không phải deliverable được theo dõi trong Git.
- Cập nhật README, glossary, concept map và references cho bài 2. Không thay đổi `.vscode/` sẵn có, không di chuyển raw. Người dùng yêu cầu commit và push sau review ở lượt tiếp theo.

## Review trước commit — 11/12/2026

- Rà lại nội dung, công thức, nhãn phần biên soạn thêm và giới hạn nghiên cứu; không có kết quả benchmark tự chạy bị trình bày thành sự thật.
- Sửa liên kết Lecture 1 trong bài 2 để mở trang HTML; các liên kết notes/raw vẫn trỏ đúng tài liệu đối chiếu.
- Sửa nhãn bộ đếm trang chủ từ “bài có tài liệu nguồn” thành “bài chờ biên soạn”, đúng nghĩa `PENDING_COUNT`.
- Làm rõ JSON mẫu là bản ghi đầu ra, không phải JSON Schema.
- Chuẩn hóa khoảng trắng cuối dòng trong bản trích slide và script tái tạo để staged diff sạch; chỉ xử lý notes, không thay bytes PDF.
- Kiểm tra lại sau sửa: build/`--check` PASS, build lặp giống hệt, 56 đích Markdown local tồn tại, 728 đoạn transcript khớp dòng raw, 40 SHA-256 đúng.
- Edge headless: cả 20 ảnh tải và mở/đóng được; Enter/Escape và nút đóng hoạt động; không tràn trang tại 360/390/768/1440px. Link Lecture 1 đã mở đúng HTML, trang chủ dẫn tới bài 2, mục lục mobile đổi anchor đúng. Nội dung khi tắt JavaScript vẫn đủ 15 phần; print ở viewport desktop mở và phục hồi trạng thái đáp án đúng. Không có JS error.
- Loại `.vscode/settings.json` sẵn có khỏi commit vì nằm ngoài phạm vi Lecture 2. Nhánh `main` đồng bộ `origin/main` tại lúc fetch trước commit; chỉ dùng push thông thường.

## Giới hạn còn lại

Chưa hiệu đính audio hoặc xác minh các câu hỏi `[INAUDIBLE]`; chưa xem riêng toàn bộ 176 khung hình. Chưa benchmark model/harness, chưa kiểm tra trình duyệt khác Edge hoặc dùng screen reader. Các giới hạn nguồn và điều kiện của kết quả nghiên cứu được giữ trong bài, không gán trạng thái “đã tái lập”.


## Cập nhật liên kết — 12/12/2026

- Bỏ liên kết transcript khỏi bài học và template/builder, giữ nguyên file nguồn. README bỏ liên kết transcript trong bảng bài học.
- Thêm video YouTube do người dùng cung cấp vào nhóm nút đầu bài và phần nguồn. URL giữ nguyên video ID, bỏ tham số feature.
- Build và --check PASS: 3 trang HTML, local links/anchors/assets hợp lệ, SHA-256 của 40 file raw/ảnh đúng. Build lặp ở lượt bỏ transcript cho kết quả giống hệt.
- HTMLParser xác nhận hai liên kết video đúng ID ở mỗi bài và không còn liên kết transcript.
- Chưa phát video hoặc kiểm tra giao diện bằng trình duyệt trong các lượt chỉnh liên kết này.


## Review nội dung và tăng sử dụng slide — 12/12/2026

- Rà mạch cơ chế, ví dụ, sự phân biệt nội dung nguồn/diễn giải và giới hạn; chi tiết lựa chọn hình và các điểm kỹ thuật cần giữ đúng ở [slide-usage-review.md](slide-usage-review.md). Đây là review theo học liệu trong repo, không xác minh lại toàn bộ nghiên cứu ngoài hoặc audio.
- Bài hiện có 37 hình. Hình mới có hướng dẫn đọc và câu hỏi; mọi hình, cả cũ lẫn mới, có kích thước, alt, nút phóng to và link tới đúng trang PDF. Giữ bytes ảnh cũ và raw.
- Build/--check PASS: 3 HTML, local links/anchors/assets, SHA-256 của 67 raw/ảnh. Kiểm tra metadata của từng figure, không còn transcript href; render/build lặp không đổi. Script render và script chuẩn bị nguồn parse được.
- Edge headless: tải/giải mã và mở/đóng đủ 37 ảnh; đóng bằng nút hoặc Escape; Enter mở ảnh mới và focus quay về nút sau đóng. Không có JS page error. Không tràn ngang ở 360/390/768/1440px; đã xem screenshot mẫu desktop 1440px và mobile 390px (bài 1: Semantic Memory; bài 2: Attention).
- Tắt JavaScript: hình mới và hướng dẫn vẫn hiển thị. CSS print: hình còn hiển thị, nút phóng to ẩn. Chưa xuất/rà từng trang PDF in; chưa thử screen reader hoặc trình duyệt khác Edge. Kết quả có cấu trúc ở [slide-browser-review.json](slide-browser-review.json).
- Thêm quy tắc lựa chọn, vị trí, cách giải thích và kiểm tra slide trong CLAUDE.md; authoring.md dẫn tới quy tắc này.

## Áp dụng review người dùng — 13/12/2026

- Đầu vào: file độc lập `C:/Users/ACER/Downloads/lecture-02-review.html`. Tiếp nhận góp ý theo đối chiếu content; không coi review đó là nghiệm thu toàn bộ slide/transcript. Chỉ sửa nguồn giáo trình và assets/template/builder, HTML sinh qua build.
- Sửa câu mở đầu quá tuyệt đối; tách Repeated Sampling, Best-of-N, Self-Consistency, verifier và Pass@k. Bổ sung RoPE có nguồn RoFormer, phạm vi nghiên cứu ở research.md. Glossary/references và source map được cập nhật.
- Thêm vòng lặp sinh token, QKV số, state Linear Attention 2×2, vòng lặp optimizer, trace Prefill/Decode và công thức memory. Tăng trực giác bằng tính tay, không thêm slider state tĩnh. Giữ 37 hình; không thay raw hoặc bytes ảnh.
- Tích hợp decoding playground và KV calculator trong bài, có reset, nhãn, mốc tự kiểm tra và bài tập có đáp án. JavaScript chỉ được nạp khi trang có demo; dùng CSS theo phạm vi controls. Không API, CDN, backend hoặc dependency mới cho người đọc.
- Mở rộng ví dụ A–E về evidence/grounding/semantics, budget và batch/RLM; không tạo trích dẫn giả cho mô tả dữ liệu tóm tắt. Không chép các khối lặp từ file review thành một bài thứ hai.
- Build và `--check` PASS: 3 HTML, tags/IDs/local links/anchors/assets; SHA-256 đúng cho 67 raw/ảnh. Build lặp cho HTML giống hệt. `node --check` PASS cho script demo; `git diff --check` không có lỗi whitespace.
- Playwright với Edge headless, mở HTML qua file URL: PASS Top-k/Top-p (kể cả ngưỡng đúng 0,75), sampling, Greedy, T=0,2/T=2, chọn token và reset. Thử Enter kích hoạt nút, ArrowRight đổi temperature; kiểm kết quả cập nhật. KV: mặc định 4 GiB, N gấp đôi 8 GiB, thêm B gấp đôi 16 GiB, đổi precision; phát hiện rỗng/0/âm/phân số/vượt max, reset hoạt động.
- Không có JS page error. Không tràn ngang toàn trang hoặc input demo tại 360/390/768/1440px. Đã xem screenshot decoding mobile 390px và KV desktop 1440px. Enter mở slide 37, Escape đóng và focus quay về nút. Lượt này kiểm một viewer đại diện; không thử lại toàn bộ 37 dialog.
- Tắt JavaScript: đủ 15 sections, mốc kết quả tĩnh hiện, controls ẩn và không tràn ngang ở 390px. CSS print: controls ẩn, giải thích/mốc tĩnh còn; đã xem screenshot KV ở print media, chưa xuất/rà PDF từng trang. Chưa thử screen reader hoặc trình duyệt khác Edge.
- Kết quả browser có cấu trúc ở [demos-browser-review.json](demos-browser-review.json). Script kiểm và screenshot tạm ở `%TEMP%/cs329z-lecture02-demos*`. Đây là kiểm tra giao diện và phép tính, không benchmark chất lượng/latency model. Chưa hiệu đính audio hoặc đọc lại toàn bộ 176 trang.
- README phản ánh phần bổ sung. Không commit/push hoặc công khai tài liệu trong lượt này; `.vscode/` có sẵn không sửa.

## Review ngôn ngữ cho dev chưa chuyên AI — 13/12/2026

- Đọc phần thuyết minh, bảng, chú thích hình, câu hỏi và đáp án trong cả 15 phần. Vấn đề chính là nhiều đoạn trộn cơ chế, ký hiệu và giới hạn trong cùng câu, với các từ chưa được giải nghĩa như logits, activations, projections, coverage và verifier.
- Viết lại phần mở đầu theo công việc xây ứng dụng. Thêm hướng dẫn đọc cho dev: Training/Inference, weights, vector/ma trận, đi theo năm bản tin; có thể đọc riêng lượt kiến trúc và huấn luyện.
- Giải thích cách đọc tích/tổng xác suất, Softmax, Q/K/V, chuyển vị, d_k, outer product, vòng lặp optimizer và các biến của công thức bộ nhớ trước khi yêu cầu tính. Giữ công thức và ví dụ số.
- Làm rõ bằng tiếng Việt các đoạn Roofline, Speculative Decoding, SFT/RLHF/RLVR, Structured I/O, quản trị context và batch/RLM. Đổi nhãn hiển thị ở KV calculator sang tiếng Việt, giữ ID và logic JavaScript.
- Ví dụ trước/sau: “negative log probability model gán cho y” → âm log của xác suất mô hình gán cho token đúng; “coverage, duplicate” → mức bao phủ, bản ghi trùng; “ablation” → thử thay một yếu tố để đo ảnh hưởng.
- Giữ rõ: xác suất token khác độ đúng; Q/K/V khác weights; mask khác position; chi phí cả chuỗi khác một token Decode; schema/grounding/semantic validation kiểm các điều khác nhau.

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

Chọn trong sáu khối context có kích thước quy ước, giữ transcript; đáp án đủ yêu cầu là 9/10 đơn vị. Không đếm token thật. Đã sinh HTML và thử tương tác trên Edge qua file://, reset/bàn phím, 360/390/768/1440px, phần đọc khi tắt JavaScript và controls ẩn ở print media. Mỗi bài thử lại một viewer bằng Enter/Escape; không rà toàn bộ hình/demo cũ. Chi tiết ở [review ba lab](../practice-labs-review-2026-12-14.md) và [JSON kiểm trình duyệt](../practice-labs-review-2026-12-14.json). Kiểm tags/IDs/liên kết/assets đạt; integrity vẫn báo PDF Lecture 3 lệch manifest như đã ghi trước, raw/manifest giữ nguyên. Chưa thử screen reader, model thật, người học thực tế hoặc rà từng trang PDF in.
