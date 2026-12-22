# Review — Lecture 17: Safety and Risks

Ngày 22/12/2026. Yêu cầu của người dùng là đọc PDF và transcript trong docs/lecture-17, biên soạn bài 17 với nhiều slide và hình minh họa, dùng từ dễ hiểu cả cho người chưa làm AI Engineering.

## Phạm vi nội dung

- Trích text toàn bộ 64 trang PDF, tách 650 đoạn lời có timestamp đến 01:16:59, đọc lời ASR theo 14 phân cảnh. Xem tám contact sheet chứa toàn bộ 64 trang và đọc riêng những sơ đồ, bảng số, biểu đồ cần kiểm chi tiết. Chưa nghe hiệu đính audio.
- 13 phần giáo trình, dùng tình huống trợ lý văn phòng của Lan để diễn giải quyền, rủi ro, hành động, cách kiểm chứng. 52 hình slide nguyên trang từ PDF và bốn sơ đồ HTML tiếng Việt. Hình có caption hướng dẫn đọc, alt, trang nguồn, credit, liên kết trang PDF và nút phóng to. Có tám bài tập có đáp án đóng/mở và một bài tổng hợp threat model.
- [Source map](source-map.md) đối chiếu các phần với trang PDF/timestamp và ghi lý do gộp 12 trang tiêu đề, chuyển phần, biểu đồ lặp hoặc trang chủ yếu văn bản. [Research](research.md) lưu phạm vi mở nguồn và chi tiết đính chính. Giải thích đúng khác biệt probing/action leakage, 15%/16% aptitude, tỷ lệ bấm pop-up theo môi trường, mẫu số trajectory-level collusion, separate reward, utility và giới hạn threat model CaMeL, các điểm dưới đường chéo ở activation probe.
- Các số liệu mô phỏng thủ công và bài tập được gắn nhãn Diễn giải hoặc Bài tập tự học. Đồng bộ glossary, concept map, references, mục lục và README. Raw được chụp SHA-256 khi bắt đầu.

## Kiểm tra

| Kiểm tra | Kết quả |
| --- | --- |
| Build và `--check` | Sinh 10 bài, 3 trang knowledge và mục lục. 14 HTML qua kiểm thẻ, ID, link nội bộ, anchor và assets. Build lặp cho cùng bytes. |
| Integrity | 435/436 mục manifest đạt SHA-256, đủ 54/54 mục của bài 17 (52 ảnh và hai raw). Sai khác duy nhất ở PDF Lecture 3 đã được ghi nhận từ trước, khiến hai lệnh trả exit code 1. |
| Trang chủ | 10 buổi đã biên soạn, 9 đang chờ. Đã mở từ mục Lecture 17 tới trang học. Favicon logo Stanford được khai báo trên đủ 14 trang và liên kết local qua kiểm build. |
| Slide | Tải đủ 52 ảnh 1600 × 901 px. Đã mở từng hình bằng Enter, đóng luân phiên bằng Escape hoặc nút Đóng hình (Enter), xác nhận đúng ảnh và focus trở lại nút mở. |
| Bài tập | Tám đáp án đều mở/đóng được bằng Enter. |
| Bố cục | Edge headless ở 360/390/768/980/1440 px không tràn ngang toàn trang. Đã dùng bàn phím mở mục lục mobile và đi tới Collusion. Quan sát ảnh chụp slide và chú thích ở desktop, mobile. |
| In và no JS | Giả lập CSS print, kiểm ẩn sidebar/nút ảnh, mở đáp án trước in và khôi phục sau in. Khi tắt script vẫn có đủ 13 phần và tám đáp án, đã thử mở một đáp án bằng bàn phím. |

Chi tiết máy đọc được ở [build-review.json](build-review.json) và [browser-review.json](browser-review.json). Chưa hiệu đính audio, tự chạy model/benchmark, thử screen reader hoặc rà từng trang PDF in.
