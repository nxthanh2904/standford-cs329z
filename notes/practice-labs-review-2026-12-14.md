# Review ba lab thực hành — 14/12/2026

## Phạm vi và thiết kế

Thêm ba section trong content, CSS có phạm vi `.practice-*`, JavaScript `practice-labs.js`; builder chỉ tải script khi bài có `data-practice`. Không thêm dependency cho người đọc, mạng hoặc lưu trữ. Mỗi bài có nhãn Bài tập tự học, đáp án, cách làm khi tắt JavaScript/in và liên kết test chính thức ghim commit.

Áp dụng skill frontend-design, giữ palette hiện có: nền `#f5f7fa`, giấy `#fff`, chữ `#1d2939`, xanh `#244e77`, đỏ `#8c2536`, đường phân cách `#dce3eb`; Segoe UI/Arial cho tiếng Việt và Consolas cho code. Đoạn đọc giữ chiều rộng hiện có. Điểm nhấn là hai luồng input/sự kiện của Agent; ở mobile xếp dọc. Compaction đặt log cố định trước context được chọn; RAG đặt nguồn trước search/read và phần trả lời. Không thêm animation. Các phân chia phục vụ quan sát trạng thái, giữ nội dung học liền mạch trong bài hiện tại.

## Nguồn và giới hạn biên soạn

Kế thừa đối chiếu ở [GitHub review](github-course-review-2026-12-14.md). Mở lại nguồn ghim commit Assignment 1: phần mở đầu/docstring Agent loop và search/read, file compaction đã đọc toàn bộ ở lượt nghiên cứu. Không đọc lại PDF, transcript hoặc audio và không thay hình. Vì đây là ví dụ mới tự biên soạn, dùng văn bản/điều khiển/bảng thay vì trích hình slide không mô tả tình huống này.

- Lecture 1: script quyết định cố định; budget 3 đếm cả final. Nhánh read lỗi có thể tiếp tục nhưng hết lượt trước final; model_finished không đồng nghĩa task_success. Không mô phỏng model chọn quyết định thật.
- Lecture 2: sáu khối context soạn sẵn, chi phí là đơn vị minh họa; đáp án giữ 9/10. Không có tokenizer, tự tóm tắt hoặc đo GPU. Checklist không chứng minh model thật sẽ nhớ/dùng đúng thông tin.
- Lecture 3: corpus A–E có ba dòng mỗi nguồn; lexical search đếm từ khác nhau, lọc metadata trước xếp hạng. Đọc nguồn và trích dẫn được theo dõi riêng; bốn điều kiện chấm cố định. Không triển khai BM25, embedding, LLM, phân quyền hoặc phân trang tài liệu dài.

## Kiểm tra

[Script kiểm trình duyệt](check_practice_labs.py) chạy bằng Python authoring có sẵn tại `%TEMP%/cs329z-authoring-python`, Playwright và Edge headless, mở HTML bằng `file://`. [Kết quả máy đọc được](practice-labs-review-2026-12-14.json).

- Qua bốn tình huống trace, kiểm cả dự đoán sai/đúng, input trước observation, giới hạn lượt và reset; Enter chạy nút.
- Qua các lựa chọn thiếu mục tiêu, yêu cầu, ID, evidence; đủ 9/10, vượt budget với output lớn, reset. Transcript không đổi; Space chọn checkbox.
- Qua RAG tìm nguồn sai kỳ, lọc đúng phạm vi, đọc/cite A/B, đáp án đúng/sai và thiếu evidence, query rỗng/không khớp/HTML/tiếng Việt hoa, k=1 và reset. Input dùng textContent; không tạo HTML từ query.
- Không tràn ngang ở 360/390/768/1440px, link mục lục tới section. Mỗi bài thử một viewer cũ bằng Enter/Escape và focus quay về nút. Không thử lại toàn bộ 104 viewer hoặc toàn bộ demo cũ.
- Tắt JavaScript: controls ẩn, bài tập/đáp án và nguồn RAG còn đọc được; mở details bằng thao tác native. Print media: controls ẩn, phần tĩnh còn. Không rà từng trang PDF in hoặc dùng screen reader.
- Không có JS page error hoặc request HTTP/HTTPS trong các luồng thử. Không gọi model hoặc tái lập assignment.

Đã xem screenshot desktop lab Agent và mobile lab RAG; ảnh ghi trong `%TEMP%/cs329z-practice-labs`. Screenshot bổ trợ, không thay cho kiểm tương tác bên trên. Chưa thử với người học thực tế hoặc trình duyệt khác Edge.

Build sinh 3 lecture, 3 knowledge và index; kiểm tags/IDs/local links/anchors/assets đạt. Bước SHA-256 vẫn báo `docs/lecture-03/lecture03.pdf` khác manifest, đã có từ review trước; giữ nguyên raw/manifest. Ghi kết quả `--check`, build lặp và kiểm raw/ảnh cuối lượt trong phần bàn giao bên dưới.

## Bàn giao

`build_site.py` và `--check` đều qua kiểm 7 trang về cấu trúc/liên kết, rồi trả exit code 1 ở integrity. Đối chiếu đủ 110 entry raw/ảnh: 109 khớp, chỉ PDF Lecture 3 khác hash đã lưu. Không đổi raw hoặc manifest để bỏ qua lỗi. Build lặp cho bytes của cả 7 HTML giống hệt; `node --check` cho script mới và `git diff --check` đạt. Chi tiết ở [kết quả build](practice-labs-build-2026-12-14.json).

Lượt kiểm trình duyệt cuối đạt toàn bộ nhánh trong JSON, không có lỗi JS hoặc request mạng. Đã xem thêm screenshot desktop lab compaction. Index tự nhận thư mục raw Lecture 4 người dùng vừa thêm và hiển thị bài chờ biên soạn; không tạo giáo trình Lecture 4 trong lượt này.
