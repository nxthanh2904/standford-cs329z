# Review — Lecture 8

Biên soạn và rà ngày 14–15/12/2026. Giáo trình: `content/lecture-08.md`; HTML sinh bằng builder tại `site/lectures/lecture-08.html`.

## Phạm vi đã làm

- Kiểm kê PDF 92 trang và transcript 737 đoạn có lời, từ 00:00 đến 01:18:45. Tách nhãn thời gian lặp, giữ lời ASR và số dòng raw; không tự sửa đoạn không rõ.
- Đọc text PDF/transcript; xem contact sheets 45 trang đã render. Không khẳng định đã xem mọi chi tiết nhỏ của tất cả 92 trang hình PDF. Không suy benchmark numbers từ text thiếu hình.
- Viết 19 sections, 35 hình slide toàn trang có caption/alt/credit/page link và hướng dẫn đọc. Giữ các hình gần luận điểm; hình trùng/trang chuyển phần/logistics không nhúng lại. Chi tiết từng trang trong source-map.
- Có mục tiêu học, nền tảng thuật ngữ cho dev, cơ chế, ví dụ xuyên suốt tự biên soạn, giới hạn/ngộ nhận, Q&A và 7 exercises có đáp án tách trong details.
- Đối chiếu nguồn ngoài ở phạm vi research.md ghi, ghi rõ mismatch và slide-only material; không gán ví dụ mới cho giảng viên.
- Raw không sửa, không đổi tên hoặc di chuyển. SHA-256 trước xử lý ở inventory; baseline mới được thêm vào manifest mà không reset entry cũ.

## Kiểm tra website

- Builder đã sinh 7 lessons, 3 knowledge pages và index; **11 HTML pages đạt** tags, IDs, local links, anchors và assets. Build và `--check` vẫn exit 1 ở integrity cũ của `docs/lecture-03/lecture03.pdf`, không che hoặc reset baseline.
- Build lặp: SHA-256 cả 11 HTML không đổi. Kết quả toàn repo: `notes/new-lectures-build-review.json`.
- Riêng bài này đã tải đủ và mở/đóng **35 hình** trên Edge headless qua `file://`: ảnh viewer khớp ảnh gốc, Escape/nút đóng, Enter và trả focus. Có caption/alt/credit và link PDF page.
- Đã thử đáp án bằng bàn phím; đáp án vẫn mở được với JavaScript tắt. Thử mục lục mobile tới anchor thật. Không có link mở transcript trên trang học.
- Không tràn ngang tại 360/390/768/1440px. Đã xem screenshots đại diện mobile/desktop; screenshots riêng không thay cho các tương tác đã thử. Các bảng dài có vùng cuộn riêng.
- Print: thử computed styles và beforeprint/afterprint, đáp án mở khi in, nút ảnh ẩn; chưa rà từng trang của PDF in.
- Không có pageerror JavaScript trong lượt kiểm. Trang chủ có đúng 7 link bài đã biên soạn, gồm đủ 4 bài mới.
- SHA-256 **8 raw và 164 ảnh mới** đều khớp; raw của bài này khớp inventory chụp trước xử lý. Audit toàn bộ 282 entries đạt 281, chỉ PDF Lecture 3 sai khác từ trước. Kết quả: `notes/integrity-review-2026-12-15.json`.
- Parser coverage: không mất dòng timestamp có lời; chỉ bỏ markers cuối rỗng/UI. Đã kiểm phép nhân và ví dụ tổ hợp minh họa bằng số nguyên.
- Bằng chứng từng bài: `browser-review.json`; tổng hợp `notes/new-lectures-checks.json`. Không tuyên bố kiểm screen reader, mọi trình duyệt hoặc live external tools.

## Rà nội dung trọng tâm

Phân biệt orchestration/communication/coordination, parallel tool calls với multiple control loops; handoff context là thiết kế implementation; branch không thay workspace isolation, local tests không thay integration tests. C compiler case chỉ có trong slide/đọc thêm; behavioral figures và nguồn thời sự ghi mức đối chiếu thực tế.

## Giới hạn

Chưa nghe audio/video, hiệu đính toàn bộ ASR, đọc full text mọi paper, chạy frameworks/API/model, tái lập benchmarks hoặc thử với người học thực tế. Các số tính tay/ví dụ không phải kết quả model. Không audit bảo mật các sản phẩm được nói tới. Không công khai, push Git hoặc thay đổi tài liệu raw.
