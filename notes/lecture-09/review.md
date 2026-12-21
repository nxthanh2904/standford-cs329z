# Review — Lecture 09: Optimization

Ngày 21/12/2026. Yêu cầu người dùng là đọc tài liệu trong `docs/lecture-09`, cập nhật bài 9, ưu tiên slide và hình minh họa, diễn đạt dễ hiểu cả với người chưa làm AI Engineering.

## Nội dung và nguồn

- PDF 125 trang, transcript ASR có 741 đoạn lời từ 00:00 đến 01:20:24. Trích text toàn PDF, xem contact sheets của cả 125 trang và xem riêng các sơ đồ, bảng, công thức cần đọc kỹ ở 1600px. Đọc transcript theo 18 phân cảnh. Bản tách giữ lời ASR và số dòng raw; chưa hiệu đính âm thanh.
- Biên soạn 12 phần trong [content/lecture-09.md](../../content/lecture-09.md), đi từ ba trụ cột optimization, few-shot, OPRO, MIPROv2, TextGrad, GEPA đến SFT, PPO/GRPO, on-policy distillation, tối ưu bằng Agent và chọn chiến lược. Dùng một tình huống giả lập trợ lý lịch hẹn để giải thích từ đầu bài. Định nghĩa các thuật ngữ ở chỗ sử dụng, giải thích công thức bằng số nhỏ, giữ các phần toán nâng cao trong mục có tên riêng.
- Nhúng 69 slide toàn trang (1600 × 900 pixel, tổng dung lượng khoảng 16,1 MB) và năm sơ đồ HTML minh họa bằng tiếng Việt. Mỗi ảnh có số trang PDF, alt, caption giải thích, nút phóng to và link tới trang gốc. Bổ sung bảng đầu vào–đầu ra, so sánh phương pháp, Pareto, reward, tám bài tập có đáp án thu gọn. Dữ liệu mẫu và phép tính do giáo trình tự biên soạn.
- Kiểm tra 18 nguồn nghiên cứu và tài liệu gốc ở phạm vi ghi trong [research.md](research.md). Đính chính credit của slide 15/18, phân biệt PaLM 2-L scorer và tên model optimizer ở bảng OPRO, giải thích TPE dựa theo paper, Pareto selection theo Algorithm 2, outcome/process GRPO, clipping trên tỷ lệ xác suất, teacher scoring trên prefix của student. Xác minh hai nhánh Qwen3-8B từ cùng checkpoint off-policy đã huấn luyện, phạm vi thí nghiệm PPO/GRPO dùng DeepSeek-Coder-V2-Lite.
- [Source map](source-map.md) ghi vị trí PDF/timestamp, vai trò từng nhóm hình và lý do gộp các khung animation trùng, trang tiêu đề, trang chuyển phần và logistics. Đồ thị slide 120 trùng 77, slide 123 còn navigation bài trước. Không đưa những trang đó vào nội dung. Các bảng/đồ thị giữ nguyên attribution từ PDF; hướng dẫn đọc cạnh hình ghi điều kiện và phạm vi kết quả.
- Đồng bộ knowledge (glossary, concept map, references), mục lục và README. File raw giữ nguyên bytes; manifest lưu SHA-256 baseline của hai file bài 9.

## Kiểm tra

| Kiểm tra | Kết quả |
| --- | --- |
| Build và `--check` | Sinh 9 bài, 3 trang knowledge và mục lục. Cả 13 HTML qua kiểm thẻ, ID, link nội bộ, anchor và asset. Build lặp cho cùng bytes. |
| Integrity | 381/382 mục manifest đạt SHA-256, gồm đủ 71/71 mục của bài 9 (69 ảnh và 2 raw). Sai khác duy nhất ở PDF Lecture 3 đã được ghi nhận từ trước, khiến hai lệnh trả exit code 1. |
| Trang chủ | 9 buổi đã biên soạn, 10 đang chờ. Đã mở từ mục Lecture 09 tới trang học. |
| Slide | Tải đủ 69 ảnh đúng kích thước. Đã mở từng hình bằng Enter, đóng luân phiên bằng Escape hoặc nút Đóng hình (Enter), xác nhận ảnh đúng và focus quay lại nút mở. |
| Tự học | Đã mở và đóng đủ tám đáp án bằng Enter, thử mở một đáp án khi tắt JavaScript. |
| Mobile / desktop | Edge headless mở file local, thử 360/390/768/980/1440 px không tràn ngang toàn trang. Mở mục lục mobile và đi tới GEPA bằng bàn phím. Quan sát ảnh chụp tiêu đề trên desktop, hình GEPA và bảng Pareto trên mobile, dialog ảnh trên mobile. |
| Print / no JS | Giả lập CSS print, xác nhận ẩn sidebar và nút hình, mở đáp án trước in và khôi phục trạng thái sau in. Khi tắt script, đủ 12 phần và tám đáp án, nút phóng to ẩn, đáp án vẫn mở được. |
| Kết quả tính tay | 80,2−71,8=8,4 điểm phần trăm; 66,36−53,03=13,33 điểm; GRPO mean 0,50, độ lệch chuẩn 0,25 và advantage ±1; GPU-hours 17.920/1.800≈9,96; chi phí trên email đúng 1,25 và ≈0,89. |

Chi tiết kiểm tra máy đọc được ở [build-review.json](build-review.json) và [browser-review.json](browser-review.json). Chưa nghe kiểm transcript gốc, tự chạy model/benchmark, kiểm screen reader hoặc từng trang PDF in. Trên mobile dialog hiển thị ảnh phù hợp chiều rộng màn hình, các sơ đồ/bảng dày chữ vẫn có thể cần zoom trình duyệt hoặc mở PDF gốc.
