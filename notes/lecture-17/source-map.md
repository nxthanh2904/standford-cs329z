# Source map — Lecture 17: Safety and Risks

Đối chiếu 22/12/2026. Diyi Yang, PDF 64 trang, ASR 650 đoạn lời đến 01:16:59. Số trang PDF bắt đầu từ 1. Mốc thời gian theo transcript, chưa nghe lại audio. Các ví dụ trợ lý email/lịch họp, bảng phân quyền, phép tính và bài tập là diễn giải do giáo trình biên soạn.

| Phần giáo trình | Trang PDF | Transcript | Ý chính, hình dùng tại chỗ và lưu ý |
| --- | --- | --- | --- |
| 1. Vì sao Agent thay đổi rủi ro | 1–4, 10–11 | 00:00–03:50, 08:14–10:56 | 3 (tin sự cố), 4 (GitHub MCP), 10 (5 nguyên nhân), 11 (bề mặt rủi ro). Trang 1–2 là tiêu đề/mục tiêu, chuyển thành định hướng tiếng Việt. Replit là database/dữ liệu sản xuất theo ảnh, lời ASR gọi code base. |
| 2. Sự cố OpenAI/Hugging Face | 5–9 | 03:51–08:09, 14:29–17:06, 01:04:00–01:05:18 | 5–8 cho chuỗi diễn biến, kênh liên lạc, mật độ và phân công. 9 lặp biểu đồ theo thời gian và hai khái niệm đã giải thích. Đối chiếu báo cáo METR, giới hạn suy luận về quá trình train và động cơ. |
| 3. Threat modeling và STRIDE | 12–14 | 11:06–14:24 | 12 (quy trình bốn bước), 14 (STRIDE); trang 13 là ba câu hỏi được diễn giải bằng bảng. |
| 4. Accidents — Wrong objective | 16–20 | 17:11–23:44 | 16–20: bốn failure mode, game/tay robot, lỗ hổng benchmark, ImpossibleBench và generalization từ SFT. |
| 5. Wrong action và privacy | 21–25 | 23:53–30:39 | 21–25: dọn file quá tay, database, Messenger, probing theo seed/vignette/trajectory, CDI. Q&A 26:11–26:55 về xác nhận có chọn lọc. |
| 6. Wrong context và wrong report | 26–29 | 30:48–39:51 | 26–29: đa lượt, CodeClash, hóa đơn bịa, bốn loại báo cáo. Q&A về tính lịch sử benchmark và tệp trung gian. ASR nhầm admission thành automation/animation, 35/65; hình 29 cho 65 đã đọc. |
| 7. Attacks — Prompt injection | 31–37 | 39:59–51:24 | 31–37: luồng authority, indirect injection, memory/tool/environment, web, UI pop-up, AgentDojo, PoisonedRAG. Slide 35 có hai tỉ lệ 92,7% và 73,1%, giới hạn phát biểu 90%+. Q&A về system prompt và khám phá rủi ro. |
| 8. Misuse và misalignment | 39–43 | 51:33–57:05 | 40–43: AgentHarm, tỷ lệ từ chối/điểm tác vụ, thử nghiệm insider threat. Trang 39 là danh sách chữ được diễn giải. Tách stress test công ty hư cấu khỏi xác suất triển khai. |
| 9. Collusion | 44–48 | 57:12–01:03:28, 01:04:00–01:05:18 | 45–48: protocol 10 episode, 5 lượt, 1.000 ký tự, trajectory-level collusion, hai cách vi phạm và kiểm soát memory/reward. Trang 44 chứa nhận xét mạng xã hội, chỉ dùng như giả thuyết trong lời giảng. Reward separate trên slide là phán quyết của đối tác về mình. |
| 10. Defense by design | 50–57 | 01:05:23–01:13:59 | 51–57: adaptive attack, đánh giá 12 defense, Action-Selector, Plan-Then-Execute, Dual LLM, CaMeL và utility/security. Trang 50 là danh sách chữ được giải thích trong bài. |
| 11. Phát hiện, giám sát và bài toán mở | 58–64 | 01:14:09–01:16:59 | 58–62, 64: ToolEmu, privacy simulation, R-Judge, CoT monitor, activation probe, oversight. Trang 62 có điểm dưới đường chéo (Gemma); lời ASR khái quát quá rộng. |
| 12. Thực hành | Tổng hợp | Tổng hợp | Diễn giải: threat model, 8 câu hỏi/bài tập, đáp án và cách kiểm tra. |
| 13. Nguồn | 1–64 | 00:00–01:16:59 | Liên kết nguồn gốc, nghiên cứu theo phạm vi đọc và glossary. |

Các trang 15, 30, 38, 49, 63 là slide chuyển phần lặp mục lục nên gộp vào cấu trúc bài. 52 hình toàn trang được render từ PDF. Bảng/biểu đồ, sơ đồ và hình tình huống xuất hiện cạnh khái niệm tương ứng, với chú thích và số trang. Đọc text toàn PDF/transcript, xem 8 contact sheets toàn bộ PDF và xem riêng các hình có số liệu/nhãn cần đính chính. Xem [research](research.md) để biết phạm vi đối chiếu ngoài.
