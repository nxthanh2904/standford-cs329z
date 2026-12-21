# Review phần giới thiệu trang chủ — 21/12/2026

Theo yêu cầu người dùng, phần đầu trang giới thiệu khóa học Engineering AI Agents của Stanford, nội dung trang web cung cấp và mục đích đọc trước, tra cứu, ôn tập. Nút chính và phần Cách học khuyến khích xem video bài giảng gốc để theo dõi lời giải thích chi tiết của giảng viên.

- Nguồn mô tả khóa học và URL dựa trên metadata đã lưu ở `knowledge/course-outline.json`. Builder lấy liên kết video bài 1 và lịch chính thức từ metadata. Khung khóa học vẫn có 19 buổi, trong đó có 8 bài đã biên soạn. Builder nhận diện thêm raw của bài 9 hiện có trong repo.
- Sửa `scripts/templates/index.html`, `scripts/build_site.py` và `site/assets/css/home.css`, sinh lại `site/index.html` bằng builder.
- Đã chạy build hai lần và `--check` bằng Python trong môi trường biên soạn tạm. HTML trang chủ có SHA-256 giống nhau sau hai lần build. Kiểm tra tags, IDs, local links, anchors và assets của cả 12 trang đạt. Bước integrity vẫn báo sai khác PDF Lecture 3 đã ghi nhận trước đó.
- Đã mở trang chủ bằng Edge headless qua file local; xem ảnh chụp màn hình ở 390 và 1440px. Kiểm tra tràn ngang ở 360, 390, 768, 821, 1024 và 1440px đạt. URL của hai liên kết nguồn khớp metadata; thử nút tới danh mục bằng Enter, Agent loop bằng Space, bộ lọc 8/19 bài, hiển thị phần giới thiệu khi in và khi tắt JavaScript. Lượt kiểm cuối không có lỗi JavaScript trên trang.
- Chưa kiểm phát video trên YouTube, từng trang PDF sau khi in hoặc screen reader. Lỗi integrity có sẵn nằm ngoài phạm vi chỉnh phần giới thiệu trang chủ.

## Cập nhật điều hướng theo yêu cầu người dùng

- Chuyển nút chính thành “Xem bài học”, dẫn đến `#bai-hoc`. Nội dung giới thiệu và hướng dẫn trong danh mục ưu tiên học trên web. Liên kết video gốc được giữ ở phần Chi tiết của từng buổi có nguồn video.
- Đã build lại hai lần, SHA-256 trang chủ giống nhau. Kiểm tra cấu trúc và liên kết 12 HTML đạt. Kiểm tra integrity tiếp tục báo sai khác PDF bài 3.
- Trên Edge, thử Enter để mở danh mục rồi vào trang bài 1, đối chiếu toàn bộ liên kết video trong danh mục với metadata, kiểm tra kích thước 360–1440px, bộ lọc, Agent loop, chế độ in và tắt JavaScript. Không có lỗi JavaScript trong lượt kiểm.
