# Điền khung khóa học vào trang chủ — 14/12/2026

## Nguồn và phạm vi đọc

Nguồn: Stanford CS329Z, [Class Schedule — Fall 2026](https://cs329z.stanford.edu/index.html#schedule), đọc toàn bảng schedule ngày 14/12/2026. Đối chiếu metadata với [schedule.json của website](https://github.com/cs329z/cs329z.github.io/blob/66530abdde1b2ebf6b8214c3d5f959d2f7395e13/data/schedule.json), commit `66530abdde1b2ebf6b8214c3d5f959d2f7395e13` ngày 04/12/2026. Không dùng tham số tracking trong liên kết người dùng gửi.

Đã đọc tên, mô tả chủ đề, ngày, nhóm nội dung và danh sách nguồn gợi ý cho các buổi. Không mở/đọc lại toàn bộ slide, video hoặc 57 readings trong lượt này; việc liệt kê không mở rộng phạm vi nghiên cứu của từng lecture. Không đưa bảng deadlines vào vì nhiệm vụ là khung bài học cho tự học. Ngày được giữ theo lịch lớp Fall 2026, không quy đổi thành hạn tự học. Final Demo Day giữ giờ Pacific như nguồn.

## Ánh xạ và cách sinh trang

- Lưu metadata trong `knowledge/course-outline.json`, gồm URL nguồn, commit, ngày truy cập, 22 entries. Có 19 buổi được đánh số theo thứ tự nguồn; slide filenames khớp lecture01–13, 15, 17–19. Andrew Ng là buổi 14, SWE-bench là buổi 16 theo vị trí; không tự tạo URL PDF cho hai buổi không có slide link.
- Hai ngày nghỉ 23/11, 25/11 và Final Demo Day 09/12 là sự kiện riêng, không tính là lecture cần biên soạn. Nhóm theo 11 tuần và Cuối khóa, giữ đúng thứ tự ngày.
- Tên bài/readings và URL lấy từ nguồn. Mô tả tiếng Việt là lời diễn giải mới, không phải transcript hoặc giáo trình Stanford đã dịch. Nhóm chủ đề English được giữ trong metadata từng dòng.
- Builder kết hợp lịch với `content/lecture-*.md`: hiện 3 bài có trang đọc, 16 buổi còn lại không có link HTML giả. Lecture 4 có raw trong workspace nên hiện thêm trạng thái có tài liệu; không xử lý hoặc đưa raw vào nội dung của lượt này.
- Không gọi mạng khi build/đọc website. Slide, video, code và readings ngoài repo cần mạng khi người đọc mở. Không thêm link transcript.

## Thiết kế

Áp dụng frontend-design cho phần danh mục, giữ ngôn ngữ hình ảnh hiện tại: xanh `#1739bf`, chữ `#17294d`, muted `#52627a`, nền `#edf3fc`/trắng, đường kẻ `#cbd7ec`; Segoe UI/Arial. Dùng nhóm tuần và số buổi để thể hiện thứ tự thực, không thêm thẻ trang trí. Mỗi dòng gồm số buổi, ngày/chủ đề, tên/mô tả, nguồn và trạng thái; mobile chuyển trạng thái xuống dưới. Readings mở bằng native details để danh mục dễ quét, hoạt động khi tắt JavaScript. Điều hướng tuần dùng anchor tĩnh. Hero và Agent loop giữ nguyên.

## Kiểm tra thực tế

[Script kiểm](check_course_outline.py) chạy với Python authoring có sẵn, Playwright và Edge headless qua `file://`. [Kết quả](course-outline-browser-review.json):

- Đủ 19 buổi, 3 bài đã biên soạn, 16 chưa biên soạn, 3 sự kiện, 57 mục readings. Mỗi dòng khớp tên/ngày/tóm tắt và URL trong metadata. Không kiểm HTTP status hoặc nội dung của từng URL đích.
- Mở/đóng readings của mọi buổi có readings bằng Enter; kiểm số nguồn và URLs trong từng buổi. Mọi nút nhảy tuần hoạt động qua bàn phím. Agent loop cũ vẫn chuyển bước bằng Enter.
- Không tràn trang ở 360/390/768/1440px, cả khi mở readings. Đã xem screenshot desktop/mobile ở `%TEMP%/cs329z-course-outline`.
- Tắt JavaScript vẫn đủ 19 buổi, ba link bài học và mở readings native. Print media hiện nội dung readings, ẩn điều hướng tuần. Chưa rà phân trang PDF in hoặc dùng screen reader.
- Không có JS page error/request HTTP/HTTPS khi mở và thao tác trang. Các liên kết ngoài chỉ được so với metadata, không tải trong bài kiểm.
- Kiểm logic builder với giả định thêm content Lecture 4: số lượng tự đổi thành 4/15. Bài đã xuất bản nhưng thiếu trong outline bị báo lỗi thay vì âm thầm mất khỏi danh mục.

Build và `--check` kiểm tags/IDs/liên kết nội bộ/anchors/assets của 7 HTML đạt; bước integrity vẫn báo PDF Lecture 3 khác manifest như review trước. Không sửa raw/manifest. Kết quả build lặp và đối chiếu metadata cuối lượt được ghi bên dưới.

## Kết quả cuối lượt

Đối chiếu tự động 22 entries với JSON nguồn ghim commit: tiêu đề, theme, slide/video/code URLs và các nhóm readings/additional khớp. Build hai lần cho cùng hash của cả 7 HTML. `build` và `--check` đều trả exit code 1 sau phần kiểm cấu trúc đạt, do PDF Lecture 3 không khớp manifest. `git diff --check` đạt. Xem [JSON kết quả build](course-outline-build-review.json). Không thay đổi giáo trình, raw hoặc manifest trong lượt này; chưa commit/push phần khung trang chủ.

## Thu gọn danh sách theo phản hồi người dùng

Giữ số buổi, tên và trạng thái trong dòng mặc định; đưa ngày/chủ đề, mô tả, trạng thái raw và nguồn vào native `details`. Tên ba bài đã biên soạn là liên kết vào bài, bỏ liên kết hành động lặp lại. Phần giải thích lịch/nguồn ở đầu danh mục cũng thu gọn. Giảm khoảng cách giữa nhóm tuần và kích thước số buổi; không cắt tên bằng dấu ba chấm. Mỗi dòng desktop đo 72px ở Edge 1440px.

Đã chạy lại kiểm tương tác cho đủ 19 phần Chi tiết, đóng/mở bằng Enter, rồi mở/đóng readings lồng bên trong; mọi metadata và URL vẫn giữ nguyên. Kiểm bố cục ở 360/390/768/1440px cả khi đóng/mở. Tắt JavaScript vẫn mở chi tiết/readings; CSS print mở nội dung để in. Không có JS error hoặc request ngoài. Đã xem screenshot desktop/mobile khi thu gọn và mobile khi mở một bài; chưa kiểm screen reader hoặc phân trang PDF. JSON kiểm trình duyệt được cập nhật cùng script. Lỗi integrity PDF Lecture 3 vẫn giữ nguyên.
