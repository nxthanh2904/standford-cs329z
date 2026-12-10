# Tiêu chuẩn giao diện

- Ưu tiên HTML/CSS/JavaScript tĩnh; dùng đường dẫn tương đối, mở trực tiếp từ máy, không phụ thuộc CDN cho nội dung cốt lõi.
- Đặt `lang="vi"`, UTF-8 và viewport; dùng heading có thứ bậc, vùng điều hướng và vùng nội dung chính rõ ràng.
- Có mục lục khóa học, mục lục trong bài và anchor ổn định. Chỉ liên kết như nội dung đã có khi file đích thực sự tồn tại.
- Ưu tiên chiều rộng đoạn đọc khoảng 65–80 ký tự, chữ nội dung ít nhất 16px, khoảng dòng thoáng và tương phản rõ.
- Đọc tốt trên desktop và điện thoại; bảng/code dài có cuộn ngang trong vùng riêng.
- Nội dung chính vẫn hiển thị khi JavaScript tắt. Tương tác hỗ trợ học phải dùng được bằng bàn phím và có nhãn rõ.
- Có CSS in để xuất PDF: không cắt mất nội dung chính, không để menu che văn bản.
- Chỉ thêm sơ đồ, bảng hoặc tương tác khi giúp hiểu kiến thức; không biến bài học thành landing page chứa nhiều thẻ tóm tắt nhưng thiếu giải thích.
- Nếu lưu tiến độ hay ghi chú, thông báo rõ dữ liệu chỉ lưu trong trình duyệt và có thể mất khi đổi máy hoặc xóa dữ liệu.

## Tổ chức site và hình slide

- `site/index.html` là mục lục khóa học, `site/lectures/lecture-NN.html` là trang bài học.
- CSS, JavaScript và hình dùng đường dẫn tương đối tới `site/assets/`; không cần web server để đọc.
- Hình slide hiển thị trực tiếp cạnh giải thích, có alt text, số trang, caption và chức năng phóng to. Không bắt người đọc mở PDF để hiểu luận điểm chính.
- Giữ pixel của ảnh đã trích khi chuyển chỗ, tránh nén JPEG lại. Lưu nguồn và crop coordinates trong `notes/lecture-NN/slide-crops.json`.
- Theo cấu trúc mới, ảnh là file trong assets thay vì Base64 nội tuyến. Khi chia sẻ phải gửi cả thư mục site/assets; muốn truy cập raw và notes offline cần giữ nguyên repo.
- Layout chung nằm ở `scripts/templates/lecture.html`. Không tải script bài học vào trang không có các phần tử mà script yêu cầu.
