# Review trang tài liệu đồng hành — 13/12/2026

## Thay đổi

- Build sinh `site/knowledge/glossary.html`, `concept-map.html`, `references.html` từ ba file nguồn trong `knowledge/`; dùng template riêng và CSS đọc chung. Không sửa HTML đầu ra bằng tay.
- Trang chủ và liên kết knowledge trong bài học mở HTML. Liên kết từ knowledge tới giáo trình cũng mở trang bài học; liên kết notes giữ nguyên để đối chiếu.
- Có điều hướng qua lại, mục lục heading, nút về khóa học, bảng cuộn ngang hỗ trợ focus và CSS in. Không tải script bài học vào trang knowledge.
- Ba khối Mermaid hiện có được sinh thành danh sách quan hệ có mũi tên bằng HTML tĩnh, giữ nhãn và hướng từng cạnh. Renderer chỉ hỗ trợ cú pháp `flowchart TD` với cạnh `-->` và nhãn node trong `[]` hiện có; báo lỗi khi gặp cú pháp khác. Đây là cách đọc từng quan hệ, không phải layout Mermaid đầy đủ.

## Kiểm tra thực hiện

- Chạy build và `--check` bằng Python authoring có sẵn ở `%TEMP%/cs329z-authoring-python/python.exe` (lệnh `python` trên PATH là Windows Store alias). Cấu trúc tags/IDs, links/anchors và assets của **7 trang HTML đạt**.
- Cả hai lệnh vẫn thoát lỗi ở bước integrity: `docs/lecture-03/lecture03.pdf` khác SHA-256 trong manifest hiện có. Chưa xác định nguyên nhân; không sửa raw hoặc manifest. Không tuyên bố toàn bộ build/check PASS.
- Edge headless, mở `file://`: click đủ ba liên kết resources trên trang chủ, xác nhận đúng trang và H1; nút về mục lục hoạt động. Không tràn ngang toàn trang ở 360/390/768/1440px cho cả ba trang.
- Focus mục lục rồi Enter chuyển đúng anchor trên cả ba trang. Concept map có đủ ba figure và không còn code block Mermaid.
- Tắt JavaScript: nội dung cả ba trang vẫn hiện và không tràn ở 390px. CSS print ẩn sidebar, giữ sơ đồ. Không có JS page error.
- Sau khi thêm focus cho vùng bảng: kiểm lại Glossary và References ở 360px, focus vào vùng bảng được và không tràn trang. Build lặp cho SHA-256 của toàn bộ HTML giống hệt; `git diff --check` không có lỗi whitespace (có thông báo chuẩn hóa CRLF/LF).
- Đã xem screenshot toàn trang Concept map ở 390px, lưu tạm `%TEMP%/cs329z-knowledge-mobile.png`; sơ đồ xuống dòng theo nhóm quan hệ. Screenshot không thay thế các thao tác kiểm điều hướng/bàn phím ở trên.

## Giới hạn

Chưa kiểm screen reader, trình duyệt khác Edge hoặc từng trang PDF in. Không kiểm lại nguồn nghiên cứu/nội dung chuyên môn trong lượt sửa điều hướng này. Các kết quả kiểm toàn vẹn raw trong review cũ là lịch sử; kết quả hiện tại có sai khác PDF nêu trên.

## Review ngôn ngữ cho dev chưa chuyên AI — 13/12/2026

Phạm vi: đọc toàn bộ ba file `knowledge/glossary.md`, `concept-map.md`, `references.md` và sửa tại nguồn. Chưa rà ngôn ngữ toàn bộ `content/lecture-*.md`. Dùng giáo trình và phạm vi đối chiếu đã có làm căn cứ; không tuyên bố đã mở/kiểm chứng lại toàn bộ paper hoặc cập nhật phiên bản nguồn trong lượt này.

### Nhận xét và chỉnh sửa

- Bản cũ dùng thuật ngữ để giải thích thuật ngữ: “scores trước softmax”, “encode query/passage”, “probability mass”. Bản mới giải thích thao tác bằng tiếng Việt, đưa nghĩa cơ bản trước cơ chế; giữ tên English để tra tài liệu gốc.
- Thêm nhóm nền tảng cho LLM, Token, Context, Weights/Training/Inference, Embedding, Retrieval, RAG và Tool. Giải thích các chữ viết tắt, thêm những khái niệm xuất hiện ở bản đồ như Workflow/Agent, MCP, Evals và ba chiều đánh giá.
- Giữ các phân biệt kỹ thuật: context khác cập nhật weights; KV Cache khác kho tri thức; JSON hợp lệ khác đúng ý nghĩa/quyền; Hit khác Recall; bước xếp hạng lại không lấy lại bằng chứng ngoài danh sách ứng viên.
- Ví dụ bám công việc dev: API, log, tests, retry tạo đơn hàng, sửa lỗi đăng nhập; ghi rõ đây là diễn giải của người biên soạn. Không gán ví dụ cho giảng viên hoặc mô tả như kết quả chạy thật.
- Concept map có phần giải thích trước từng sơ đồ, ví dụ xuyên suốt trong từng bài, hướng dẫn đọc mũi tên và câu hỏi tự kiểm tra. Đổi cạnh từ Hybrid Attention → Context Engineering thành Autoregressive LM → Context Engineering để không gợi ý Hybrid Attention là điều kiện cần để học/chọn context. Đây là bản đồ chủ đề, không phải chuỗi bước bắt buộc.
- References có bảng chọn nguồn theo câu hỏi, giải thích abstract/metadata/§/phiên bản; thay câu ghi chú pha nhiều tiếng Anh bằng mô tả cụ thể, giữ phạm vi đọc và phiên bản nguồn. Các liên kết URL thuần của bảng bài 1 được đổi thành liên kết Markdown để mở trực tiếp trên HTML.
- Sửa phần mở đầu còn ghi chỉ bao quát bài 1–2 trong khi đã có bài 3. README ghi đúng phạm vi ba trang, không tuyên bố đã rà toàn khóa.

Đây là rà soát biên tập theo đối tượng đọc, chưa có thử nghiệm đọc hiểu với dev thực tế. Chưa coi câu ngắn hoặc ít thuật ngữ là bằng chứng người đọc đã hiểu; các ví dụ/câu hỏi tự kiểm tra giúp người đọc tự phát hiện phần cần quay lại bài giảng.

### Kiểm tra sau khi sửa ngôn ngữ

- Build và `--check`: cấu trúc/liên kết của 7 trang đạt; vẫn thoát lỗi ở SHA-256 của PDF Lecture 3 như đã ghi ở trên. Không thay raw/manifest. Build lặp giữ nguyên SHA-256 toàn bộ HTML.
- Edge headless với JavaScript tắt: cả ba trang không tràn ngang ở 360/390/768/1440px; Enter trên từng liên kết mục lục tới được ID tương ứng; một H1 mỗi trang, đủ ba sơ đồ, sidebar ẩn và article hiện khi áp dụng CSS print.
- Đã xem screenshot đầu trang Glossary ở 390px và References ở 1440px, lưu tạm tại `%TEMP%/cs329z-glossary-language-mobile.png` và `%TEMP%/cs329z-references-language-desktop.png`. Tiếng Việt hiển thị đúng; mục lục phản ánh các nhóm đọc mới. Chưa rà từng trang in.
- `git diff --check` không có lỗi whitespace; thông báo CRLF/LF là cảnh báo chuẩn hóa của Git.
