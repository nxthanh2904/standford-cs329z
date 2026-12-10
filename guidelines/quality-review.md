# Tiêu chí nghiệm thu

Trước khi báo hoàn thành một bài:

- Đối chiếu tất cả phần nội dung kỹ thuật quan trọng trong slide và transcript; phần bỏ qua phải có lý do.
- Kiểm tra thuật ngữ, tên công trình, dữ kiện, công thức và phạm vi của số liệu.
- Xác nhận phần bổ sung có nguồn và không bị trình bày thành lời giảng.
- Kiểm tra link nội bộ, anchor, liên kết raw và nguồn bên ngoài khi có thể.
- Kiểm tra bố cục đọc, màn hình nhỏ, bàn phím và chế độ in nếu có môi trường trình duyệt. Nếu chưa xem được giao diện, báo rõ giới hạn.
- Với thay đổi tài liệu Markdown đơn thuần, rà soát nội dung và đường dẫn là đủ; không dựng test hoặc cài bộ công cụ nặng chỉ để kiểm tra văn bản.
- Báo rõ file đã tạo, phần đã xử lý và phần chưa xác minh. Không nói đã có HTML khi mới có kế hoạch hay tài liệu quy trình.
- Cập nhật trạng thái và danh mục bài trong `README.md` theo kết quả thực tế.

## Kiểm tra cấu trúc và build

- `content/` là nguồn giáo trình; build phải sinh được trang bài và mục lục mà không sửa raw.
- Chạy `python scripts/build_site.py`, sau đó `python scripts/build_site.py --check` để rà link nội bộ, anchors và assets.
- Chạy build lại và kiểm tra kết quả không thay đổi khi đầu vào không đổi.
- Đối chiếu SHA-256 với `notes/raw-source-manifest.json` sau các thao tác di chuyển raw.
- Lưu kết quả và giới hạn kiểm tra trong `notes/lecture-NN/review.md`. Phân biệt kiểm tra tĩnh, quan sát screenshot và kiểm tra tương tác thực sự.
- Chỉ gọi một bài hoàn thiện khi có giáo trình và bản HTML đã rà soát; tài liệu raw được cung cấp chưa đồng nghĩa nội dung đã biên soạn.
