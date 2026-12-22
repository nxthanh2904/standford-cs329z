# Nghiên cứu bổ sung — Lecture 05

Ngày đối chiếu 22/12/2026. Tài liệu chính là PDF/ASR người dùng cung cấp. Dùng web tool mở nguồn nhưng gặp lỗi giải mã phản hồi; dùng HTTP trực tiếp để đọc text HTML của trang gốc, không dựa vào đoạn search. Phạm vi dưới đây chỉ là abstract hoặc các phần văn bản liên quan của tài liệu web, không tuyên bố đọc full paper, chạy code, model/API hay benchmark. Những mô tả cụ thể của open-source harness và dashboard theo snapshot slide.

| Nguồn | Phiên bản/phạm vi đã đọc | Nhận định được dùng |
| --- | --- | --- |
| Khattab et al., [DSPy](https://arxiv.org/abs/2310.03714), ICLR 2024 | arXiv abstract và metadata | Module khai báo nhiệm vụ, composable pipeline, compiler tối ưu theo metric với dữ liệu. Các ví dụ Predict/CoT/adapter/GEPA chi tiết dựa trên demo. |
| Yao et al., [ReAct](https://arxiv.org/abs/2210.03629), ICLR 2023 | Abstract | Suy luận và hành động xen kẽ, lấy phản hồi môi trường. |
| Zhang et al., [Recursive Language Models](https://arxiv.org/abs/2512.24601) | Abstract và metadata | Prompt dài là phần của môi trường, model có thể đọc, chia và gọi đệ quy model trên đoạn nhỏ. Slide 50 ghi credit 2210.03629 (ReAct); đính chính, không sửa ảnh. |
| LangChain, [Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api), [Overview](https://docs.langchain.com/oss/python/langgraph/overview), [Agents](https://docs.langchain.com/oss/python/langchain/agents) | Các phần text web về shared state, nodes, edge, reducer, agent tool loop, persistence; không khóa SDK version | Graph đọc cập nhật state, cạnh thường/điều kiện, vòng lặp model/tool. Reducer/cơ chế hợp nhất quan trọng khi nhiều cập nhật. Runtime hỗ trợ durable execution với persistence phù hợp. |
| Arena.ai, [HarnessTax](https://arena.ai/blog/coding-agents-harness-tax), 2026 | Phần mở đầu, thiết kế thí nghiệm | 21 cặp từ 7 model/3 harness, 30 task mẫu mỗi SWE-bench Lite và Terminal-Bench 2.0, ba lần chạy mỗi task/cặp, tối đa 100 turns. Chi phí có thể khác dù pass rate tương tự. Hình slide 86 là Terminal-Bench 2; 72,2% với Pi/Codex cho Opus 4.8 và chi phí 0,76/0,85 USD. Không tổng quát hóa. |
| Lee et al., [Meta-Harness](https://arxiv.org/abs/2603.28052), 2026 | Abstract; hình 1–2 trên slide | Agent tìm trên mã harness, điểm và execution trace đã ghi. Biểu đồ trái phân loại text, phải TerminalBench-2 với Haiku 4.5; 37,6% từ hình. |
| METR, [Time Horizons](https://metr.org/time-horizons/) | Định nghĩa, cách ước tính từ human expert task duration và logistic curve | 50% human-time horizon là thời lượng nhiệm vụ theo người mà agent ước tính đạt 50% xác suất thành công; không phải wall-clock của AI. Slide 92 Time Horizon 1.1 là snapshot. |
| Temporal, [Workflows](https://docs.temporal.io/workflows) | Text trang về Event History, replay, determinism, Activities | Replay dựa trên event đã lưu, kết quả activity đã ghi được dùng lại; external I/O/model ở activity. |
| Temporal, [Activities](https://docs.temporal.io/activities) | Text trang về worker poll task queue, idempotent activity, timeout/recovery | Activity có thể thất bại, retry; cần chống side effect trùng theo mã thao tác được bảo đảm ở hệ thống đích. Không hứa exactly-once. |
| Yu et al., [Shepherd](https://arxiv.org/abs/2605.10913), 2026 | Abstract và hình 1 trên slide | Reversible structured execution traces, meta-agent can thiệp, revert, fork. CooperBench 28,8%/54,7% thuộc pair coding. Hình (b) LiveCodeBench, (c) TerminalBench-2. Abstract mô tả riêng counterfactual optimization trên Terminal-Bench 2.0; bài không trộn số giữa hai phạm vi. |

Các URL DSPy docs cũ đã thử đọc trả trang chuyển hướng; không dùng nội dung các trang đó làm chứng cứ phiên bản hiện tại. Không đưa thông tin giá, quyền subscription, GitHub stars lên thành khẳng định hiện hành. Liên kết video/code theo course-outline có sẵn.

## Điểm cần kiểm chứng khi tái lập

- Demo 50 email tổng hợp, 30 train/20 test; cần notebook, data, model/adapter version, cache, seed và metric chính xác để tái lập. Metric cắt giờ/phút và không chấm tên hoặc timezone. Prompt GEPA trên slide 44 quy ước UTC, có thể không hợp nghiệp vụ. Không suy rằng 100% tương đương 100% thành công cập nhật lịch.
- Screenshot log có thời gian từ cache, không dùng làm latency thực.
- Mini-SWE-agent, OpenHands, Pi, OpenClaw thay đổi nhanh. Bài trình bày lựa chọn kiến trúc trên slide, chưa kiểm mã hiện hành.
- Shepherd có thể phục hồi các trường trạng thái được biểu diễn trong substrate; external side effects cần thiết kế riêng.
