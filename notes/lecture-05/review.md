# Rà soát Lecture 05 — Frameworks & Orchestration

Ngày 22/12/2026. Biên soạn từ PDF 132 trang và 731 đoạn ASR có lời (00:00–01:17:04). Người đọc mục tiêu gồm cả người không làm AI Engineering. Đọc toàn bộ text layer, contact sheet theo thứ tự 132 trang, hình và code quan trọng ở độ phân giải 1600px, cả 7 phân cảnh transcript. Chưa hiệu đính theo audio.

## Đối chiếu yêu cầu

| Yêu cầu | Kết quả và bằng chứng |
| --- | --- |
| Đọc tài liệu bài 5 và cập nhật giáo trình | [Nội dung 13 phần](../../content/lecture-05.md), [HTML](../../site/lectures/lecture-05.html). Bao phủ 5 chủ đề lớn trong buổi học (engineering, DSPy/LangGraph, harness, orchestration/telemetry, best practices) và thực hành. [Source map](source-map.md) đối chiếu trang/timestamp, ghi các trang gộp/bỏ. |
| Dùng nhiều slide gốc | 47 PNG nguyên trang đặt tại luận điểm. Các hình có caption hướng dẫn, alt, số trang và link PDF đúng trang, zoom. [Manifest ảnh](slide-crops.json) lưu vùng, scale, kích thước, SHA-256. |
| Bổ sung hình và sơ đồ | 3 PNG tự biên soạn tiếng Việt (email sang phiếu lịch, lịch trước/sau khi dời và timeline retry), 16 sơ đồ HTML (data/system/eval, phổ tự chủ, adapter, workflow, tối ưu, ReAct, shared state, harness, queue/history, idempotency, trace, vòng engineering...). Ba PNG cũng có caption, alt và zoom. |
| Người đọc không chuyên | Giải thích từ LLM, framework, abstraction và orchestration; ví dụ email → phiếu lịch → chọn tool → cập nhật lịch → retry → kiểm tra. Đọc hình code bằng mục đích từng bước; bảng so sánh công cụ và 3 nhóm bài tập có đáp án. Không cần cài framework/API. |
| Dữ kiện và phạm vi nguồn | [Research](research.md). Chỉ sử dụng abstract và phần liên quan của tài liệu web, số liệu demo/benchmark có bối cảnh. Đính chính credit slide 50; phân biệt human task duration và agent runtime; 11/20 = 55%, 20/20 = 100%, tăng 45 điểm phần trăm; metric chỉ chấm ngày, giờ/phút và thời lượng. Giữ khác biệt giữa ASR và ảnh backup (ví dụ email và số lần retry). |
| Chất lượng thuật ngữ | Đã rà từ phần mở đầu đến câu trả lời, giữ thuật ngữ tiếng Anh và giải nghĩa. Dùng None, timezone, deterministic replay, idempotency và permission trong ví dụ. Thông tin phiên bản harness và dashboard theo snapshot slide. Glossary/concept map/references và README cập nhật. |

## Kiểm tra kỹ thuật

| Hạng mục | Kết quả thực tế |
| --- | --- |
| Build và links | Chạy `python scripts/build_site.py` (Python 3.12 executable đã cài trong user profile) hai lần, sinh 11 bài, 3 knowledge pages và mục lục; `--check` xác nhận 15 HTML pages, tag/ID/link/anchor/assets nội bộ. Hai lần build cho nội dung HTML byte-identical. |
| Tính toàn vẹn | Kiểm tra độc lập cả 485 entry raw/slide, 484 khớp. Cả 49 entry bài 5 (2 raw, 47 slide) khớp toàn bộ; hash 3 PNG tự biên soạn được ghi trong build-review. |
| Giới hạn kiểm tra toàn repo | Builder trả exit code 1 ở bước integrity vì PDF bài 3 đã lệch manifest từ trước: expected `7122e4166f03337c4ff9763646506fd25b30979c076b7649fa7fb07117bf5fab`, actual `ccd38d2a4604428b7e2574eafe00908ae55c375d010f2e138f9d1a968f1cce16`. Git HEAD chứa chính bytes actual (6.655.565 byte); không chỉnh raw hoặc manifest bài 3. Đây là blocker kiểm tra integrity toàn repo, không chặn HTML bài 5. |
| Browser | Microsoft Edge headless, mở trực tiếp HTML qua file URI. 50/50 ảnh decode, đủ caption/alt; mở 50/50 dialog và đóng bằng nút/Escape; kiểm keyboard Enter, focus phục hồi, mở/đóng đáp án, menu mobile, home hiển thị đã biên soạn. Không có pageerror. |
| Desktop/mobile | 360, 390, 768 và 1440px không có tràn ngang toàn trang; không ảnh nào vượt viewport. Xem trực tiếp screenshot desktop hình email và mobile hình dời lịch, dialog mobile. Hình slide có nhiều chữ và dialog trên điện thoại vẫn cần zoom trình duyệt hoặc mở PDF gốc để đọc chi tiết. |
| Print và JS tắt | Giả lập media print và sự kiện before/afterprint; sidebar, nút phóng to ẩn; đáp án mở khi in và khôi phục sau đó. JS tắt vẫn có 13 sections, 16 HTML diagrams, đáp án mở được. Chưa render kiểm từng trang PDF in hoặc screen reader. |

Chi tiết máy đọc được trong [build-review.json](build-review.json) và [browser-review.json](browser-review.json). Transcripts và raw giữ nguyên. Chưa tái lập demo live hoặc benchmark, chưa chạy model hay API. Không công khai/đẩy Git.
