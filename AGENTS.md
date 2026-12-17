# Hướng dẫn làm việc trong repo

## Mục tiêu

Biên soạn Stanford CS329Z thành giáo trình tự học tiếng Việt từ slide, transcript và nghiên cứu có dẫn nguồn. Giữ thuật ngữ chuyên ngành bằng tiếng Anh; giải thích cơ chế, ví dụ, giới hạn và cách tự kiểm chứng.

Hướng dẫn áp dụng toàn repo. AGENTS.md ở thư mục con, nếu có, bổ sung hướng dẫn trong phạm vi đó. Đọc [README.md](README.md) để biết trạng thái thực tế; raw được cung cấp chưa có nghĩa bài đã biên soạn.

## Đọc theo công việc

| Công việc | Hướng dẫn |
| --- | --- |
| Đọc slide, xử lý transcript, viết giáo trình | [authoring.md](guidelines/authoring.md) |
| Kiểm chứng hoặc bổ sung nguồn | [research.md](guidelines/research.md) |
| Giao diện, hình slide, tương tác | [ui-ux.md](guidelines/ui-ux.md) |
| Rà soát và bàn giao | [quality-review.md](guidelines/quality-review.md) |

## Nơi chỉnh sửa

- `docs/lecture-NN/`: raw, giữ nguyên bytes; không sửa khi làm sạch. Tên và vị trí đã chuẩn hóa theo yêu cầu người dùng.
- `notes/lecture-NN/`: bản trích xuất, transcript sạch, source map, research, review; ghi rõ giới hạn xử lý.
- `content/lecture-NN.md`: nguồn giáo trình duy nhất để sửa nội dung; Markdown kết hợp HTML cho bảng, figure, details và mô phỏng.
- `knowledge/`: glossary, concept map, references dùng chung; cập nhật theo bài thực sự đã đọc.
- `site/`: HTML được sinh bằng build; không sửa trực tiếp `site/index.html` hoặc `site/lectures/*.html`.
- `site/assets/`: CSS, JavaScript, ảnh; hình slide hiển thị tại chỗ, có caption và nút phóng to.
- `scripts/templates/lecture.html`: layout; `scripts/build_site.py`: sinh trang và rà liên kết.

## Luồng công việc

1. Kiểm kê raw; đọc cả slide và transcript, xem hình/bảng quan trọng.
2. Lưu bản trích, bản sạch và source map; không sửa ASR bằng suy đoán.
3. Nghiên cứu khi cần, lưu nhận định được hỗ trợ, phiên bản, ngày và phạm vi đọc.
4. Sửa giáo trình trong content; cập nhật knowledge khi liên quan.
5. Chạy `python scripts/build_site.py`; kiểm tra giao diện phù hợp với thay đổi.
6. Lưu kết quả và giới hạn vào review từng bài; cập nhật README theo thực tế.

## Nguyên tắc

- Tiếp tục công việc đã giao, tự quyết định những lựa chọn nhỏ có thể suy ra; tôn trọng phạm vi từng lượt.
- Rà ngôn từ trên toàn bài, gồm phần giải thích, chú thích hình, câu hỏi và đáp án. Giữ thuật ngữ chuyên ngành bằng tiếng Anh và giải nghĩa bằng tiếng Việt ở lần xuất hiện đầu tiên.
- Khi sửa theo review, đối chiếu từng yêu cầu với bài hiện tại và nguồn gốc liên quan. Ghi các điểm đã xử lý, bằng chứng kiểm tra và phần còn mở vào `notes/lecture-NN/review.md`.
- Phân biệt Nội dung bài giảng, Diễn giải, Nghiên cứu bổ sung, Bài tập tự học. Không gán ví dụ mới cho giảng viên.
- Không bịa số liệu, nguồn, kết quả thử nghiệm hoặc trạng thái hoàn thành. Ghi rõ điểm chưa rõ và bất đồng nguồn.
- Không di chuyển raw thêm, xóa dữ liệu người dùng, đẩy Git hoặc công khai tài liệu nếu chưa được giao.
- Không thêm API trả phí, tài khoản, backend hoặc framework nặng. Người đọc không cần cài công cụ build.
- Chỉ báo đã kiểm tra những gì thực sự làm; screenshot không thay thế kiểm tra tương tác.
