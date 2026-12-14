# Lecture 1 — Review sau quy hoạch

## Tích hợp Engineering Extension — 11/12/2026

- Đã đọc và đối chiếu cả bốn file contribution do người dùng cung cấp với giáo trình hiện tại. Tích hợp có chọn lọc vào `content/lecture-01.md`: Harness và trạng thái dừng, memory lifecycle, authorization/timeout/retry/idempotency, Hybrid, rubric Evals, calculator p^n và Bài tập 4. Không thêm trang HTML độc lập hoặc lặp lại phần Reasoning đã có.
- Các mục mới dùng nhãn Diễn giải, Nghiên cứu bổ sung hoặc Bài tập tự học. Giữ ví dụ xuyên suốt Agent học tài liệu; fixture lab là diễn giải giả lập, không gán cho Stanford. Nguồn bổ sung và phạm vi đọc ghi trong research; không đọc lại toàn bộ raw hoặc nghe lại video ở lượt này.
- Tạo `labs/lecture-01/mini_agent.py` và README: giữ ghi nhận gói contribution, đổi tình huống PostgreSQL sang search/read ghi chú. Sửa shallow copy bằng deepcopy; chặn decision chứa cả tool/final; xử lý lỗi model, giữ trace yêu cầu bị từ chối và tool lỗi; kiểm tra budget và ghi rõ budget đếm lượt model, gồm final.
- Đã chạy luồng mặc định: hai tool calls search/read, ba model calls, trạng thái model_finished. Chạy 10 unittest đều qua, gồm không thực thi tool bị từ chối, arguments không hợp lệ, budget, decision sai dạng, lỗi model/tool, adapter sửa nested history và final không có bằng chứng. Không coi test này là đo chất lượng LLM hay chống prompt injection.
- Build và `--check` qua: 2 HTML, cấu trúc, IDs, local links/anchors/assets và SHA-256 của 20 raw/ảnh. Build lặp lại cho cùng bytes toàn bộ site. Dùng Python 3.12 tạm và Markdown đã có ngoài repo (run_build.py nạp packages); lệnh Python trực tiếp ban đầu chưa tìm thấy Markdown trong môi trường portable, không phải lỗi nội dung build.
- Kiểm tra Edge headless/CDP mở file trực tiếp: giữ 14 section và 16 figure slide; không tràn ngang ở 1440/390/320px. Calculator mặc định 35.85%, đổi bằng ArrowRight, cập nhật output; kiểm tra 0%, 100% và xác suất nhỏ hiển thị `< 0.01%`. Đã đổi cả hai tham số, kích hoạt cập nhật qua input event của xác suất và kiểm tra lại demo ReAct next/reset cùng dialog phóng to hình.
- Đã xem screenshot calculator/Evals desktop và mobile; sửa CSS kế thừa `.js-only` khiến controls ban đầu xếp ngang, kiểm tra lại sau sửa. Kiểm tra no-JS: ẩn sliders, giữ kết quả mặc định, noscript và nội dung lab. Print media ẩn controls, giữ kết quả. Đường dẫn tải lab được kiểm tra trong DOM; file đích được builder xác nhận tồn tại, chưa thử luồng tải file qua browser.
- Giới hạn: chưa kiểm tra browser khác, screen reader hay PDF in thực tế. Lab chỉ có allowlist cho tool không arguments; chưa có timeout, retry, memory qua phiên, authorization theo danh tính hoặc evaluator độc lập. Không gọi API, không đo benchmark/cost/latency thực tế. Screenshot và script browser lưu tạm ngoài repo.

## Cập nhật giao diện trang chủ — 11/12/2026

Bổ sung sau phản hồi điều hướng: template bài học có nút “Về mục lục khóa học” ngay trên tiêu đề, hiện ở cả desktop/mobile và dẫn tới `../index.html`. Nút là liên kết HTML dùng được khi tắt JavaScript, ẩn khi in. Đã build và kiểm tra liên kết bằng builder; chưa kiểm tra riêng thay đổi nhỏ này bằng trình duyệt.

- Áp dụng skill `frontend-design`: giao diện xanh cobalt/trắng, sơ đồ Agent loop làm điểm nhấn, danh mục dạng hàng và phần hướng dẫn tự học. Chỉ trang chủ dùng `home.css` và `home.js`; nội dung và giao diện trang bài 1 giữ nguyên.
- Tách nguồn trang chủ thành `scripts/templates/index.html`; builder sinh danh mục từ giáo trình và thư mục raw, không tạo trang học cho bài chưa biên soạn. Chỉ hiện link raw khi file tồn tại.
- Chuyển động dùng CSS và Web Animations API có sẵn, không phụ thuộc CDN. Hiệu ứng mở trang/vòng tín hiệu hữu hạn; đổi bước phát animation ngắn, hủy animation trước khi đổi bước tiếp và khi giảm chuyển động. Không lưu dữ liệu trình duyệt.
- Build và `--check` qua: 2 HTML, cấu trúc, IDs, liên kết/anchors/assets và SHA-256 của 20 raw/ảnh. Build lặp lại cho cùng bytes toàn bộ site; JS qua `node --check`; `git diff --check` không có lỗi khoảng trắng.
- Kiểm tra Edge headless bằng CDP khi mở file trực tiếp: chiều rộng 1440, 820, 540, 390 và 320px đều không tràn ngang. Đã xem screenshot toàn trang desktop 1440px và mobile 390px; sửa khoảng cách bộ đếm bài trên mobile sau khi xem.
- Tương tác thực qua trình duyệt: chọn trực tiếp ba bước, nút bước tiếp và quay vòng; Tab tới nút kế và Enter kích hoạt; chỉ một nút có `aria-pressed=true`. Với `prefers-reduced-motion`, tín hiệu bị ẩn và animation core dừng. Khi tắt JavaScript, nội dung chính và giải thích dự phòng vẫn hiện. Kiểm tra CSS print được áp dụng và ẩn nút hành động.
- Giới hạn: chưa kiểm tra các browser khác, screen reader hoặc bản PDF in thực tế. Screenshot lưu tạm ngoài repo, không phải tài liệu nguồn. Các kiểm tra lần này không phải rà soát lại nội dung bài giảng.

## Phạm vi

Đã chuyển dự án từ một HTML lớn ở root sang nguồn giáo trình Markdown và site tĩnh. Nội dung tiếng Việt, thuật ngữ English, 14 phần, Q&A, bài tập, 16 hình slide và khả năng đọc offline được giữ. Bài 2 chỉ chuyển raw; chưa được đọc/bóc tách để biên soạn.

## Chứng cứ và kiểm tra

- Bốn file raw của bài 1 và 2 được so SHA-256 trước/sau chuyển vị trí, bytes không đổi. Ánh xạ trong [raw-source-manifest.json](../raw-source-manifest.json).
- 16 JPEG được giải mã trực tiếp từ Base64 cũ thành assets, không render/nén lại. Mỗi ảnh có SHA-256 và tọa độ cắt trong [slide-crops.json](slide-crops.json).
- [transcript-clean.md](transcript-clean.md): 587 đoạn có lời và timestamp, giữ các chương; loại nội dung trang YouTube ngoài bài giảng và tiền tố hiển thị thời gian tiếng Việt. Chưa sửa hết lỗi ASR; cần dùng source map khi biên soạn lại.
- [slides-extracted.md](slides-extracted.md): văn bản 71 trang. Hình slide không thể thay thế bằng text extraction; các phần hình quan trọng đã được xem trong bước biên soạn trước.
- Build Markdown sinh lại trang bài học và mục lục. Kiểm tra cấu trúc HTML, IDs, local links, anchors, CSS/JS/images và SHA-256 bằng `scripts/build_site.py --check`.
- Build lần hai trên cùng đầu vào cho cùng bytes của toàn bộ file trong site.
- Đã kiểm tra 31 liên kết Markdown nội bộ, 14 section bài học và đủ 16 figure slide sau khi chuyển.
- Đã chạy chế độ `--check` riêng sau build: hai trang HTML và SHA-256 của 20 file raw/ảnh đều qua.
- Đã xem screenshot trang mục lục và trang bài học trên Edge. Với viewport desktop 1440px có đủ 14 section và 16 hình; với mobile emulation 390px, document không tràn ngang và mục lục ban đầu thu gọn. Code dài cuộn trong vùng riêng.
- Đã kiểm tra tương tác trên Edge: mở/đóng dialog ảnh; demo ReAct chuyển bước và reset đúng trạng thái. Không coi những kiểm tra này là bảo đảm trên mọi browser.
- Môi trường hiện tại không có Python hoạt động trên PATH; dùng Python 3.12 tạm thời ngoài repo với Markdown 3.11.4 để chạy đúng script build/kiểm tra đã lưu. Người biên soạn trên máy khác dùng hướng dẫn cài trong README.

## Quyết định nội dung giữ nguyên

- Không trình bày những con số từ chart như leaderboard hiện hành.
- Giữ chú thích phân biệt Attack Success và Task Success ở ví dụ pop-up.
- Giữ phân biệt Reflexion với cập nhật weights và Knowledge Distillation.
- Nguồn nghiên cứu vẫn giữ phạm vi đọc đã ghi trước đó: paper ở mức abstract/metadata; không phát sinh xác minh sâu hơn chỉ do chuyển thư mục.

## Giới hạn

- Kiểm tra tĩnh không chứng minh mọi tương tác đúng trong mọi browser. Screenshot desktop/mobile chỉ cho phép đánh giá phần hiển thị được chụp.
- Không thực hiện thí nghiệm benchmark, gọi API hoặc huấn luyện mô hình.
- Raw đã chuẩn hóa đường dẫn theo yêu cầu; không nên đổi tên thêm trong các bước biên soạn thông thường.
- Hai thư mục raw cũ đã được gỡ sau khi xác minh chúng rỗng; thao tác không đệ quy và giới hạn trong workspace. Thư mục `docs/lec2/` rỗng sẵn có được giữ lại, không thuộc nguồn đã chuyển.


## Cập nhật liên kết — 12/12/2026

- Bỏ liên kết transcript khỏi bài học và template/builder, giữ nguyên file nguồn. README bỏ liên kết transcript trong bảng bài học.
- Thêm video YouTube do người dùng cung cấp vào nhóm nút đầu bài và phần nguồn. URL giữ nguyên video ID, bỏ tham số feature.
- Build và --check PASS: 3 trang HTML, local links/anchors/assets hợp lệ, SHA-256 của 40 file raw/ảnh đúng. Build lặp ở lượt bỏ transcript cho kết quả giống hệt.
- HTMLParser xác nhận hai liên kết video đúng ID ở mỗi bài và không còn liên kết transcript.
- Chưa phát video hoặc kiểm tra giao diện bằng trình duyệt trong các lượt chỉnh liên kết này.


## Review nội dung và tăng sử dụng slide — 12/12/2026

- Rà mạch cơ chế, ví dụ, sự phân biệt nội dung nguồn/diễn giải và giới hạn; chi tiết lựa chọn hình và các điểm kỹ thuật cần giữ đúng ở [slide-usage-review.md](slide-usage-review.md). Đây là review theo học liệu trong repo, không xác minh lại toàn bộ nghiên cứu ngoài hoặc audio.
- Bài hiện có 26 hình. Hình mới có hướng dẫn đọc và câu hỏi; mọi hình, cả cũ lẫn mới, có kích thước, alt, nút phóng to và link tới đúng trang PDF. Giữ bytes ảnh cũ và raw.
- Build/--check PASS: 3 HTML, local links/anchors/assets, SHA-256 của 67 raw/ảnh. Kiểm tra metadata của từng figure, không còn transcript href; render/build lặp không đổi. Script render và script chuẩn bị nguồn parse được.
- Edge headless: tải/giải mã và mở/đóng đủ 26 ảnh; đóng bằng nút hoặc Escape; Enter mở ảnh mới và focus quay về nút sau đóng. Không có JS page error. Không tràn ngang ở 360/390/768/1440px; đã xem screenshot mẫu desktop 1440px và mobile 390px (bài 1: Semantic Memory; bài 2: Attention).
- Tắt JavaScript: hình mới và hướng dẫn vẫn hiển thị. CSS print: hình còn hiển thị, nút phóng to ẩn. Chưa xuất/rà từng trang PDF in; chưa thử screen reader hoặc trình duyệt khác Edge. Kết quả có cấu trúc ở [slide-browser-review.json](slide-browser-review.json).
- Thêm quy tắc lựa chọn, vị trí, cách giải thích và kiểm tra slide trong CLAUDE.md; authoring.md dẫn tới quy tắc này.

## Review ngôn ngữ cho dev chưa chuyên AI — 13/12/2026

- Đọc phần thuyết minh, bảng, chú thích hình, câu hỏi và đáp án trong cả 14 phần, theo đối tượng dev biết API/file/tests nhưng chưa học AI chuyên sâu. Bản cũ nhìn chung có mạch ví dụ rõ, nhưng dùng Modeling, Observation, Reward, Harness và nhiều từ khác trước khi giải thích.
- Thêm điểm bắt đầu cho người mới: LLM, Prompt, Context, Tool và phân biệt mô hình đề xuất với code thực thi. Hướng dẫn theo ví dụ Agent học tài liệu; phần lịch sử và nghiên cứu có thể đọc lại sau.
- Viết lại các đoạn về Memory lifecycle, Self-consistency, Reflexion, Tool Call, rubric Evals và lab bằng thao tác cụ thể. Giải thích các từ như heuristic, allowlist, timeout, budget, trace, fixture; thêm nghĩa tiếng Việt cho các tiêu đề rủi ro.
- Ví dụ trước/sau: “linguistic feedback và memory … RL cập nhật weights” → phản hồi bằng ngôn ngữ và thông tin lưu lại, phân biệt thay context với cập nhật tham số. “Claim có nguồn thực sự hỗ trợ / tổng claim…” → số nhận định được nguồn hỗ trợ / tổng nhận định cần bằng chứng.
- Giữ rõ: Workflow/Agent khác quyền quyết định luồng; yêu cầu gọi tool chưa phải thao tác thành công; model kết thúc khác nhiệm vụ đạt rubric; phản hồi của Reflexion không mặc nhiên là huấn luyện weights.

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

Theo dấu model input, tool calls và transcript với bốn script cố định; budget 3 đếm cả final. Kiểm dự đoán và reset. Đã sinh HTML và thử tương tác trên Edge qua file://, reset/bàn phím, 360/390/768/1440px, phần đọc khi tắt JavaScript và controls ẩn ở print media. Mỗi bài thử lại một viewer bằng Enter/Escape; không rà toàn bộ hình/demo cũ. Chi tiết ở [review ba lab](../practice-labs-review-2026-12-14.md) và [JSON kiểm trình duyệt](../practice-labs-review-2026-12-14.json). Kiểm tags/IDs/liên kết/assets đạt; integrity vẫn báo PDF Lecture 3 lệch manifest như đã ghi trước, raw/manifest giữ nguyên. Chưa thử screen reader, model thật, người học thực tế hoặc rà từng trang PDF in.
