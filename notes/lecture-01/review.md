# Lecture 1 — Review sau quy hoạch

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
