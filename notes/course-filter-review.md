# Review bộ lọc bài học — 15/12/2026

Yêu cầu: bỏ các tuần trên mục lục, thêm bộ lọc chọn bài đã biên soạn.

- Builder xuất một danh sách 19 buổi theo thứ tự nguồn, không còn week headings/jump links. Metadata ngày/nguồn vẫn nằm trong Chi tiết. Theo yêu cầu bổ sung, Final Project Demo Day và các ngày nghỉ không còn xuất hiện trong danh sách ở bất kỳ chế độ lọc nào; builder chỉ lấy các mục có lecture_id.
- Bộ lọc native select: tất cả 19 bài hoặc 7 bài đã biên soạn, có label, số kết quả live và data-status do builder tính từ content. Không phụ thuộc danh sách số bài hard-code trong JavaScript.
- Bộ lọc chỉ hiện khi JavaScript khởi tạo; không JS vẫn có đầy đủ bài và details gốc. Không lưu lựa chọn hoặc tải dữ liệu ngoài.
- Style theo palette/chữ và danh sách gọn hiện có; có focus, touch target 44px và dòng báo kết quả xuống hàng trên mobile. Không thay layout trang bài học.
- Đã kiểm Edge headless qua file://: lọc all/ready, số lượng, ẩn pending/events, trả về all, đổi select bằng bàn phím, mở/đóng đủ details/readings, nguồn đúng buổi và Agent loop cũ. Không pageerror hoặc network requests.
- Không tràn ngang ở 360/390/768/1440px khi thu gọn, mở readings hoặc lọc. Đã xem screenshot chế độ lọc ở mobile/desktop. Dòng desktop tối đa 72px khi thu gọn.
- In: ẩn select, giữ đúng subset đã chọn, hiển thị kết quả và readings. Chưa kiểm từng trang PDF in hoặc screen reader.
- Build sinh 7 bài, 3 knowledge pages và index; tags/IDs/local links/anchors/assets của 11 HTML đạt. Integrity vẫn exit 1 do sai khác PDF Lecture 3 đã ghi nhận từ trước; không sửa raw/manifest trong lượt UI này.
- Kết quả máy: [course-filter-review.json](course-filter-review.json). Script kiểm: [check_course_outline.py](check_course_outline.py).

Nguồn sửa: scripts/build_site.py, scripts/templates/index.html, site/assets/css/home.css và site/assets/js/home.js; site/index.html sinh bằng builder.

## Cập nhật 22/12/2026

- Theo yêu cầu người dùng, mặc định select chọn “Đã biên soạn”. Khi mở trang chủ có JavaScript, 11 bài đã biên soạn hiển thị và dòng thông báo có số lượng tương ứng. Có thể chọn “Tất cả bài học” để xem 19 bài. Khi JavaScript tắt, toàn bộ lịch vẫn đọc được.
- Cập nhật template, build lại và bổ sung kiểm tra giá trị mặc định trong script browser hiện có. Edge kiểm tra đạt ở 360/390/768/1440px, chuyển hai chế độ, thao tác bàn phím, in và no-JS. Kết quả trong [course-filter-review.json](course-filter-review.json).
- Build lặp cho HTML giống hệt, kiểm tra 15 trang HTML và liên kết đạt; lỗi integrity PDF bài 3 đã có từ trước vẫn trả exit 1. Xem [course-filter-build-review.json](course-filter-build-review.json).
