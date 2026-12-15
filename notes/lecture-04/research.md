# Research — Lecture 4

Đối chiếu 14–15/12/2026. Nguồn chính là PDF 68 trang và lời ASR; đã xem 32 trang hình qua contact sheets, trong đó 29 trang được nhúng. Chưa nghe audio, chạy APIs, fine-tune hoặc tái lập benchmark. Tài liệu ngoài chỉ hỗ trợ phạm vi đã đọc dưới đây.

| Nguồn / tác giả | Phiên bản và URL | Phạm vi thực đọc | Nhận định được hỗ trợ |
| --- | --- | --- | --- |
| Toolformer — Schick và cộng sự | 2023, v1, https://arxiv.org/abs/2302.04761 | Abstract và metadata | Học quyết định khi/what/arguments/result từ ít demonstrations. Pipeline và công thức chi tiết lấy từ slide 24–28 đã xem. |
| Gorilla — Patil và cộng sự | 2023, v1, https://arxiv.org/abs/2305.15334 | Abstract và metadata | Model kết hợp retriever, thích ứng documentation changes; không kiểm độc lập đầy đủ training recipe. |
| ToolLLM — Qin và cộng sự | 2023, v2, https://arxiv.org/abs/2307.16789v2 | Abstract và metadata | 16.464 APIs, 49 categories; tạo instruction/solution paths; ToolBench, ToolLLaMA và API retriever khác vai trò. |
| τ-bench — Yao và cộng sự | 2024, v1, https://arxiv.org/abs/2406.12045 | Abstract và metadata | User/tool/policy interaction, final database state và consistency metric pass^k. Công thức đối chiếu slide PDF 64. |
| MCP contributors | Spec 2025-11-25, https://modelcontextprotocol.io/specification/2025-11-25/server/tools | Tools: capability, listing, calling, error handling | tools/list, tools/call, inputSchema, pagination; protocol error khác execution error. Không khẳng định phiên bản mới nhất. |
| OpenAPI Initiative | OAS 3.1.1, 24/10/2024, https://spec.openapis.org/oas/v3.1.1.html | Giới thiệu, định nghĩa interface description; không toàn bộ 4.000+ dòng | HTTP APIs có thể có machine-readable contracts; REST không đồng nghĩa chỉ có docs viết cho người. |

## Đính chính và giới hạn nguồn

- PDF page khác số in trong deck từ một số trang; toàn giáo trình dùng page từ 1.
- Transcript 08:42 gộp citation tables với Lost in the Middle. Chưa truy nguyên độc lập paper citation bảng PDF 9; không xác nhận hai bảng thuộc cùng paper chỉ từ tên Liu/năm 2023. Citation không hỗ trợ claim khác với nguồn bị bịa hoàn toàn.
- ASR `GPT-3-Turbo` ở khoảng 05:35 được trình bày theo nhãn GPT-3.5-Turbo trên slide; không coi số liệu là hiện hành. Không sửa raw hoặc lời ASR trong clean file.
- Transcript khoảng 32:25 nói 14.000 rồi tính trên 1.400; không tái sử dụng ví dụ mâu thuẫn này. Phép nhân PDF 20 được kiểm bằng số nguyên: 17423×892=15541316.
- Toolformer usefulness là min của hai baseline trừ loss có response, không phải max. Ví dụ 2,5;2,1;0,8 cho 1,3. Các losses là ví dụ trên slide, không kết quả được repo đo.
- Toolformer học trên dữ liệu có API calls trước inference; không tự fine-tune mỗi khi dùng calculator trong một conversation.
- ToolkenGPT details dựa slide PDF 32–35 và transcript; chưa mở full paper. Không gán mọi training weight cho toàn model.
- “Mỗi API mới bắt buộc retrain” là giản lược ở đoạn chuyển bài: runtime descriptions/retrieval cho phép dùng API mới mà không nhất thiết cập nhật weights.
- ToolLLM slide 61 ghi 6000+ trong khi tiêu đề 16k; abstract v2 ghi 16.464 APIs. Không tự đoán 6000+ là số services vì chưa đủ chứng cứ.
- AST matching là phương pháp chấm/kiểm cấu trúc, không tự là nguyên nhân Gorilla ít hallucinate. AST hợp lệ không chứng minh đúng task, quyền hoặc runtime outcome.
- REST/function calling/MCP có thể cùng có trong một stack; GET/POST/PUT/DELETE không là toàn bộ HTTP methods. MCP vẫn dùng JSON Schema.
- `ttlMs` trong ví dụ tools/list PDF 53 không được coi là trường chuẩn bắt buộc của MCP version được đọc. JSON-RPC payload thường do SDK/client tạo; không phải giao model tạo toàn bộ envelopes.
- Inbound authentication và outbound credentials tách biệt, nhưng vẫn cần authorization theo caller/tool/resource. Mẫu FastMCP trong PDF 55–56 chưa chạy hoặc audit; không cung cấp như code production đã kiểm.
- Snapshot BFCL tháng 11/2025 và các biến thể tau ở slide 65–66 chỉ là bối cảnh bài; không cập nhật ranking, không dùng APIs thật.
- pass@k và pass^k tính theo task rồi average. Ví dụ C(5,2), C(3,2) được kiểm tính tay và chương trình authoring; không giả independence để thay estimator thực nghiệm.

## Nội dung bổ sung tự biên soạn

Calendar example, schema, trace, idempotency discussion, six exercises và đáp án là diễn giải kỹ thuật. Không phải service của Stanford hoặc thử nghiệm có kết quả. Không truy cập calendar, gửi dữ liệu, dùng API trả phí hoặc sửa raw.
