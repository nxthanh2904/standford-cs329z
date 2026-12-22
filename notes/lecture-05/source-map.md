# Đối chiếu nguồn bài 5

Đọc PDF theo trang từ 1 đến 132, lập contact sheet toàn bộ và xem chi tiết các sơ đồ, biểu đồ, code và lịch quan trọng. Transcript 731 đoạn có lời từ 00:00 đến 01:17:04 (dòng cuối 01:17:09 chỉ có timestamp). Cả 7 phân cảnh đã đọc. Giữ nguyên ASR và lại đối chiếu thuật ngữ với slide. [Bản trích slide](slides-extracted.md) chỉ chứa text layer, code/charts nhiều trang là ảnh. [Bản transcript sạch](transcript-clean.md) có số dòng raw và timestamp.

| Khái niệm / phần bài | Slide PDF | Transcript | Vai trò hình và nội dung |
| --- | --- | --- | --- |
| 1. Framework, abstraction, ba trụ cột | 1–13 | 00:00–04:15 | 4 so sánh backprop thủ công và PyTorch; 12 ba trụ cột. Sơ đồ liên hệ data/system/eval bằng lịch hẹn. |
| 2. Framework landscape | 14–20 | 04:23–09:09 | 16 giữ toàn bộ spectrum và hai lớp reliability/observability. Phân biệt control flow. Q&A 08:13–08:55. |
| 3. DSPy signature | 21–28 | 09:15–20:14 | 22 bộ ba abstraction, 26–27 so đầu ra tự do với typed signature, 28 ExtractEvent. Sơ đồ phiếu lịch và adapter. Q&A về định dạng, fallback, docstring, nhiều ngày trong email. |
| 4. DSPy modules | 29–34 | 20:15–26:28 | 30 ChainOfThought, 32 ghép các module và Python logic, 34 TinyCal sau khi ghi lịch. Emoji minh họa lời gọi thứ hai; quy ước mặc định 60 phút của demo. |
| 5. Optimizers | 35–44 | 26:30–35:40 | 37 ví dụ gold label, 39 exact match và feedback, 40 GPT-5.4 Nano, 41 Gemma 3 12B baseline, 43 after, 44 prompt mới. Giảng viên nêu 50 email (30 train/20 test), 11/20 → 20/20; Q&A chi phí, cache, overfit, prompt lạ. |
| 6. ReAct và RLM | 45–51 | 35:48–42:14 | 47 kết quả lịch Agent, 49 Thought–Act–Obs, 50 môi trường code RLM. Slide 50 ghi nhầm credit ReAct; đính chính bằng paper RLM. Q&A về model, prompt có sẵn, hộp thư như biến. |
| 7. LangGraph | 52–77 | 42:22–55:28 | 56 graph hoàn chỉnh, 64 graph đơn, 70 nhánh điều kiện, 71 hai output (có lịch / không có lịch), 58 agent loop, 75 lịch đã dời. State update, routing, có thể gọi DSPy trong node, model khác nhau. |
| 8. Harness | 78–89 | 55:43–01:02:11 | 80 kiến trúc, 82–85 các lựa chọn thiết kế Mini-SWE-agent, OpenHands, Pi, OpenClaw (snapshot theo bài), 86 HarnessTax (đọc hai metric), 87–88 Meta-Harness (search loop và hai benchmark). Sơ đồ lịch sử, phân biệt context và môi trường. |
| 9. Temporal và durable execution | 90–117 | 01:02:18–01:06:21 | 92 METR (human time, 50%, log), 98 client/server/worker/queue/history, 102 workflow code, 106 timeline, 109 attempt 1–3, 111 retry timeline, 117 timer. Slide 113–117 là backup, không giải thích code trực tiếp trong lớp; dùng tài liệu chính thức bổ sung replay/idempotency. |
| 10. Observability | 118–122 | 01:06:21–01:07:45 | 119 MLflow, 120 LangSmith, 121 Langfuse. Giải thích log, trace, span, metric; trace giả lập và bài phân tích timezone. |
| 11. Best practices | 123–132 | 01:07:53–01:17:04 | 125 phát hiện và phục hồi lỗi, 126 Shepherd (can thiệp và ba ứng dụng), 128 domain eval, 129 giới hạn abstraction và dependency. Sơ đồ Build–Run–Evaluate–Improve. |
| 12. Tự học, 13. Nguồn | Các phần trên | Tổng hợp | Tình huống và đáp án tự biên soạn. |

## Lựa chọn trang minh họa

47 ảnh nguyên trang được render ở chiều rộng 1600px, metadata SHA-256/kích thước/vùng trang trong [slide-crops.json](slide-crops.json). 16 sơ đồ tiếng Việt bằng HTML được đặt gần nội dung giải thích, dùng text thực để đọc và reflow trên màn hình nhỏ. Thêm 3 hình PNG tự biên soạn bằng Pillow (1440 × 820) minh họa email → phiếu lịch, lịch trước/sau khi dời và timeline retry. Chúng có caption, alt và nút phóng to.

Các trang 1–3, 5–9, 13, 17–21, 23–25, 29, 31, 33, 35–36, 38, 42, 45–46, 48, 51–55, 57, 59–63, 65–69, 72–74, 76–79, 81, 89–91, 93–97, 99–101, 103–105, 107–108, 110, 112–116, 118, 122–124, 127, 130–132 được gộp vào giải thích hoặc không nhúng. Lý do gồm tiêu đề/chuyển phần/logistics, logo, các trạng thái animation trước khi hoàn chỉnh, code chuẩn bị hoặc chạy có kết quả đã được thể hiện ở slide được chọn, recap. Slide 17 về stars/job listings không dùng làm bằng chứng độ phổ biến hiện tại. Không sao chép giá credits demo thành giá hiện hành, không hướng dẫn sử dụng subscription qua đường không rõ điều khoản.

Các screenshot code bị cắt sẵn bởi slide gốc được giữ nguyên, phần giáo trình diễn giải ý chính. Các mốc lời giảng/ảnh backup có thể khác ví dụ cụ thể (slide 37 ví dụ haircut, lời giảng nhắc thesis committee). Tên model và số điểm theo ảnh và lời giảng, chưa chạy notebook. Trích dẫn sai trên slide 50 được ghi rõ cạnh ảnh.
