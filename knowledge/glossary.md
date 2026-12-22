# Glossary toàn khóa

Trang này giúp bạn tra thuật ngữ khi đọc ba bài đầu. Bạn chỉ cần quen với hàm, API và dữ liệu đầu vào/đầu ra; chưa cần biết cách huấn luyện mô hình AI. Mỗi mục giải thích ý nghĩa trước, rồi mới nêu cơ chế hoặc giới hạn cần nhớ.

Nếu mới bắt đầu, hãy đọc nhóm **Nền tảng** rồi **Hệ thống Agent**. Các nhóm còn lại dùng để tra khi gặp trong bài, không cần học thuộc. Ví dụ trong trang là **diễn giải của người biên soạn**, không phải trích lời giảng.

## Nền tảng: mô hình nhận gì và trả gì?

| Thuật ngữ | Giải thích |
| --- | --- |
| LLM | Large Language Model — mô hình ngôn ngữ lớn. Trong cơ chế sinh văn bản được học ở bài 2, mô hình nhận chuỗi đầu vào rồi dự đoán lần lượt từng token tiếp theo. |
| Token / Vocabulary | Token là đơn vị mô hình dùng để biểu diễn văn bản, có thể là một từ, một phần từ hoặc dấu câu. Tokenizer chuyển văn bản thành các đơn vị này; Vocabulary là tập token mà nó sử dụng. Đếm token khác đếm từ. |
| Prompt / Context | Prompt là yêu cầu hoặc chỉ dẫn gửi cho mô hình. Context là toàn bộ thông tin được đưa vào một lần xử lý, có thể gồm chỉ dẫn, lịch sử hội thoại, tài liệu và kết quả gọi tool. |
| Weights / Training / Inference | Weights là các tham số số học của mô hình. Training điều chỉnh các tham số này từ dữ liệu; Inference dùng mô hình để xử lý đầu vào. Gửi thêm tài liệu trong một request không đồng nghĩa huấn luyện lại mô hình. |
| Embedding / Vector | Embedding biểu diễn một đối tượng, như đoạn văn, bằng một dãy số gọi là vector. Hệ thống so sánh các vector để tìm đoạn có liên quan; kết quả còn phụ thuộc mô hình và cách so sánh. |
| Retrieval | Tìm và lấy thông tin liên quan từ một kho dữ liệu. Ví dụ: lấy các đoạn hướng dẫn đăng nhập từ tài liệu nội bộ trước khi soạn câu trả lời. |
| RAG | Retrieval-Augmented Generation — truy xuất tài liệu rồi đưa thông tin tìm được cho mô hình để tạo câu trả lời. Vẫn cần kiểm tra tài liệu có hỗ trợ nhận định hay không. |
| Tool | Chức năng mà hệ thống cho phép mô hình yêu cầu sử dụng, như tìm file hoặc gọi API. Code của ứng dụng kiểm tra và thực thi yêu cầu; đề xuất gọi hàm chưa đồng nghĩa thao tác đã thành công. |

Đọc cơ chế và ví dụ ở [Lecture 1](../content/lecture-01.md), [Lecture 2](../content/lecture-02.md) và [Lecture 3](../content/lecture-03.md). Phạm vi đối chiếu nguồn được ghi trong bản đối chiếu nguồn (source map) của từng bài.

## Hệ thống Agent: ai quyết định bước tiếp theo?

| Thuật ngữ | Giải thích |
| --- | --- |
| Compound AI System | Hệ thống kết hợp mô hình với các thành phần khác, như tìm kiếm, công cụ và bước kiểm tra. Chất lượng phụ thuộc cách các thành phần phối hợp, không chỉ riêng mô hình. |
| Workflow / Agent | Với Workflow, code định trước cách chuyển giữa các bước. Với Agent, mô hình được quyền chọn bước tiếp theo trong phạm vi ứng dụng cho phép. Ví dụ: chọn đọc thêm file hay trả lời ngay. |
| Agent Loop | Vòng lặp nhận thông tin → chọn hành động → thực thi → đọc kết quả để quyết định tiếp. Hệ thống cần điều kiện dừng và giới hạn tài nguyên. |
| Observation | Thông tin nhận từ môi trường, như nội dung file, kết quả API hoặc thông báo lỗi. |
| Action | Một bước hệ thống thực hiện, như gọi tool, hỏi người dùng hoặc kết thúc bằng câu trả lời. |
| Trajectory / Trace | Trajectory là chuỗi bước của một lần làm nhiệm vụ; Trace là bản ghi để xem lại các bước đó. Ví dụ: tìm file → đọc file → gọi API → nhận lỗi → thử lại. |
| Harness / Scaffold | Phần code điều phối quanh mô hình: chuẩn bị context, cung cấp tools, chạy vòng lặp, kiểm tra quyền và quản lý việc dừng. Có thể hình dung đây là phần ứng dụng vận hành mô hình. |
| Authorization | Kiểm tra ai được phép làm gì trên tài nguyên nào. Một yêu cầu API đúng định dạng vẫn có thể bị từ chối vì thiếu quyền xóa dữ liệu. |
| Idempotency | Cho phép lặp lại cùng thao tác mà không tạo thêm tác dụng phụ so với thực hiện một lần. Ví dụ diễn giải: API tạo đơn hàng dùng mã request để nhận ra lần retry của cùng yêu cầu. Cần cơ chế hỗ trợ ở nơi thực thi. |
| Budget | Giới hạn số lượt, thời gian hoặc chi phí cho nhiệm vụ. Hết budget là lý do dừng, không phải bằng chứng đã làm xong. |
| Memory / Memory lifecycle | Memory là thông tin hệ thống giữ để dùng lại. Memory lifecycle là các quyết định chọn, lưu, tìm lại, cập nhật và loại bỏ thông tin đó. Lưu toàn bộ lịch sử chưa chắc giúp tìm đúng điều cần dùng. |
| Episodic / Semantic / Procedural memory | Ba cách phân loại theo nội dung lưu: sự việc đã xảy ra; kiến thức; và cách làm. Ví dụ diễn giải: log lần xử lý lỗi, mô tả API, và quy trình khôi phục dịch vụ. |
| Planning & Reasoning | Lập kế hoạch và suy luận để chọn cách giải quyết nhiệm vụ. Một kế hoạch nghe hợp lý vẫn cần được kiểm tra bằng kết quả thực thi. |
| ReAct | Xen kẽ suy luận, hành động và đọc kết quả. Ví dụ: nhận ra thiếu thông tin → tìm tài liệu → đọc kết quả → quyết định tiếp. |
| Self-consistency | Tạo nhiều đường giải rồi tổng hợp câu trả lời, thường dựa vào đáp án xuất hiện nhiều nhất. Nhiều lần đồng ý vẫn có thể cùng sai. |
| Reflexion | Giữ phản hồi và ghi chú về lần thử trước để hỗ trợ lần thử sau. Cơ chế được học không cần cập nhật weights; thay đổi diễn ra ở thông tin đưa lại cho mô hình. |
| MCP | Model Context Protocol — giao thức chuẩn hóa cách ứng dụng kết nối với tools và dữ liệu. Kết nối thành công vẫn cần kiểm tra quyền và kết quả thao tác. |
| In-context Learning | Hướng dẫn mô hình bằng mô tả hoặc ví dụ ngay trong context, không cập nhật weights ở lần dùng đó. |
| Hallucination | Nội dung mô hình tạo ra nhưng thiếu căn cứ phù hợp, như dẫn một API không tồn tại. Không phải mọi lỗi suy luận đều là Hallucination. |
| Grounding | Gắn nhận định với bằng chứng hoặc trạng thái có thể kiểm tra. Ví dụ: dẫn đúng đoạn tài liệu mô tả tham số API. |
| Rollout | Cho hệ thống chạy một chuỗi bước trong môi trường để quan sát kết quả. Trace giúp xem lại một lần chạy như vậy. |
| Reward / Sparse Reward | Reward là tín hiệu chấm kết quả dùng trong học tăng cường. Sparse Reward nghĩa là tín hiệu chỉ xuất hiện ở ít thời điểm, chẳng hạn chỉ chấm đạt/trượt khi kết thúc nhiệm vụ dài. |
| Context Drift | Thông tin hoặc hướng xử lý dần lệch khỏi mục tiêu. Ví dụ: sau nhiều lần sửa lỗi, Agent quên yêu cầu ban đầu là không thay đổi API công khai. |
| Benchmark / Evals | Benchmark là bộ nhiệm vụ dùng để đo và so sánh. Evals là quá trình đánh giá theo tiêu chí cụ thể, như tỷ lệ hoàn thành, chi phí hoặc hành động vượt quyền. |
| Capability / Reliability / Safety | Ba câu hỏi: hệ thống làm được việc gì; có làm đúng ổn định qua nhiều lần và tình huống; có tuân thủ giới hạn để tránh gây hại hay không. Một lần chạy thành công chưa trả lời đủ cả ba. |

Đọc thêm: [Lecture 1](../content/lecture-01.md), [đối chiếu nguồn bài 1](../notes/lecture-01/source-map.md). Checklist Memory lifecycle trong bài là diễn giải thực hành của repo.

## LLM Core và Context Engineering — Lecture 2

Nhóm này giải thích quá trình mô hình sinh câu trả lời và cách ứng dụng chuẩn bị thông tin cho nó. Công thức, ví dụ số và điều kiện áp dụng nằm trong [Lecture 2](../content/lecture-02.md).

| Thuật ngữ | Giải thích |
| --- | --- |
| Autoregressive LM | Mô hình sinh từng token dựa trên chuỗi token đứng trước. Token vừa sinh được thêm vào chuỗi để dự đoán token kế tiếp. |
| Logits / Softmax | Logits là các điểm số cho những token có thể xuất hiện tiếp theo. Softmax chuyển các điểm số thành một phân phối xác suất, với tổng xác suất bằng 1. |
| Temperature | Hệ số điều chỉnh phân phối trước khi chọn token: với T > 0, chia logits cho T rồi tính Softmax. T thấp làm xác suất tập trung hơn vào token có điểm cao; T cao làm phân phối dàn đều hơn. Không có mức T nào bảo đảm câu trả lời đúng. |
| Top-p / Nucleus | Sắp token theo xác suất giảm dần, giữ tập nhỏ nhất có tổng xác suất đạt ít nhất p, rồi chọn ngẫu nhiên trong tập đó sau khi chuẩn hóa lại xác suất. Số token được giữ có thể thay đổi ở mỗi bước. |
| Top-k | Giữ k token có điểm cao nhất, rồi chọn ngẫu nhiên theo xác suất đã chuẩn hóa lại. Khác Top-p, số lựa chọn được giới hạn trực tiếp bằng k. |
| Transformer / Attention | Transformer là kiến trúc mô hình dùng trong bài. Attention kết hợp thông tin từ các vị trí trong chuỗi theo mức độ liên quan đã tính. Cơ chế này không bảo đảm mô hình hiểu đúng nội dung. |
| Full Attention | Attention tính quan hệ với mọi vị trí được phép trong chuỗi. Khi có Causal Mask, một vị trí không dùng thông tin ở phía tương lai. Số cặp vị trí cần xét có thể tăng theo bình phương chiều dài chuỗi. |
| Q / K / V | Query, Key, Value là ba biểu diễn số tính từ đầu vào. Attention so Q với K để tính mức kết hợp các V. Chúng được tính trong lần xử lý, khác weights của các phép biến đổi tạo ra chúng. |
| Causal Mask | Giới hạn để một vị trí chỉ dùng các token ở vị trí được phép, không nhìn token tương lai khi học hoặc sinh theo kiểu Autoregressive. |
| RoPE | Rotary Position Embedding — đưa thông tin vị trí vào Q/K bằng phép quay vector. Nhờ đó, tích vô hướng giữa Q và K mang thông tin vị trí tương đối; khác cách cộng vector vị trí vào đầu vào. |
| Linear Attention | Nhóm thiết kế Attention có chi phí tăng tuyến tính theo chiều dài chuỗi trong các điều kiện nhất định. Nhiều thiết kế cập nhật một trạng thái qua từng bước; không phải mọi thiết kế đều chỉ đơn giản bỏ Softmax. |
| Hybrid Attention | Kết hợp nhiều kiểu Attention hoặc lớp duy trì trạng thái trong một mô hình. Nếu vẫn có lớp Full Attention, hệ thống có thể vẫn còn phần chi phí tăng theo bình phương chiều dài chuỗi. |
| Cross-Entropy Loss | Điểm phạt khi mô hình gán xác suất thấp cho token đúng: lấy âm log của xác suất đó. Khi so số liệu phải biết cơ số log, vị trí nào được chấm và cách cộng hoặc lấy trung bình. |
| Pretraining / Midtraining / Post-training | Các tên gọi giai đoạn học: học nền tảng từ dữ liệu; tiếp tục học với dữ liệu nhắm tới nhu cầu cụ thể hơn; và điều chỉnh hành vi sau giai đoạn nền tảng. Ranh giới, tên gọi có thể khác giữa các quy trình. |
| SFT | Supervised Fine-Tuning — huấn luyện thêm từ các ví dụ về hành vi mong muốn, như cặp yêu cầu và câu trả lời mẫu. |
| RLHF | Reinforcement Learning from Human Feedback — dùng phản hồi con người để hỗ trợ học tăng cường. Một cách triển khai là học mô hình chấm điểm từ xếp hạng câu trả lời, rồi tối ưu mô hình sinh theo điểm đó. |
| RLVR | Reinforcement Learning with Verifiable Rewards — học tăng cường với tín hiệu chấm từ bộ kiểm tra, như tests cho code. Bộ kiểm tra thiếu trường hợp vẫn có thể cho điểm cao một lời giải sai. |
| Prefill / Decode | Prefill xử lý đầu vào đã có; Decode sinh lần lượt token tiếp theo. Đây là hai phần của quá trình Inference, có đặc điểm tính toán khác nhau. |
| KV Cache | Giữ các giá trị K/V đã tính cho phần chuỗi trước để tránh tính lại khi sinh tiếp. Đây là bộ nhớ đệm tính toán, khác kho tri thức hoặc weights của mô hình. |
| TTFT / TPOT | Time To First Token là thời gian chờ tới token đầu tiên. Time Per Output Token là thời gian tính trên mỗi token đầu ra theo cách đo đã chọn. Hai số giúp phân biệt chờ bắt đầu lâu với sinh câu trả lời chậm. |
| Speculative Decoding | Một mô hình đề xuất trước nhiều token; mô hình đích kiểm tra chúng cùng lúc để tăng tốc sinh. Muốn giữ đúng phân phối của mô hình đích cần quy tắc chấp nhận và hiệu chỉnh phù hợp. |
| Test-time Scaling | Dùng thêm tài nguyên khi giải một yêu cầu, như thử nhiều lời giải rồi chấm chọn. Không tự cập nhật weights; cần đo xem chất lượng có tăng tương xứng chi phí hay không. |
| Repeated Sampling / Best-of-N | Repeated Sampling tạo nhiều ứng viên. Best-of-N thêm bước chấm và chọn ứng viên tốt nhất theo tiêu chí đã định. Có nhiều ứng viên chưa cho biết cách chọn câu trả lời cuối. |
| Pass@k | Chỉ số đánh giá việc có ít nhất một lời giải đạt tiêu chí kiểm tra trong k ứng viên, tổng hợp trên tập nhiệm vụ. Không có nghĩa ứng dụng biết ứng viên nào đúng để trả cho người dùng. |
| Structured I/O / Constrained Decoding | Structured I/O là đầu vào/đầu ra theo cấu trúc, như JSON theo schema. Constrained Decoding giới hạn token được phép sinh để tuân theo cấu trúc đó. JSON hợp lệ vẫn cần kiểm tra ý nghĩa và quyền thực thi. |
| Context Engineering | Chọn, sắp xếp và duy trì thông tin mô hình cần cho từng lần xử lý. Ví dụ: giữ yêu cầu gốc và kết quả API mới nhất, bỏ log lặp không còn hữu ích. |
| Context Rot | Cách gọi hiện tượng khả năng dùng thông tin có thể giảm khi context dài hoặc nhiều nhiễu. Cần đo trên nhiệm vụ cụ thể, không suy ra chỉ từ độ dài đầu vào. |
| Compaction | Rút gọn context để tiếp tục làm việc. Bản rút gọn cần giữ mục tiêu, ràng buộc, tiến độ, chỗ tìm lại bằng chứng và vấn đề chưa giải quyết. |
| Recursive Language Models (RLMs) | Thiết kế để mô hình xử lý tài liệu dài được lưu ngoài context hiện tại: xem từng phần, chia nhỏ công việc và gọi mô hình tiếp trên các phần đó. |
| Long context / Long horizon | Long context nói về lượng thông tin trong một lần xử lý. Long horizon nói về chuỗi quyết định và tương tác kéo dài qua nhiều bước. Đọc được tài liệu dài chưa chứng minh làm tốt nhiệm vụ nhiều bước. |

Nguồn đối chiếu: [bản đối chiếu nguồn bài 2](../notes/lecture-02/source-map.md), [ghi chú nghiên cứu bài 2](../notes/lecture-02/research.md).

## RAG và tìm kiếm tài liệu — Lecture 3

Trong nhóm này, **query** là câu truy vấn; **passage** là đoạn tài liệu; **candidate** là kết quả tạm lấy ra để chấm tiếp; **corpus** là tập tài liệu đang xét. **Gold passage** là đoạn được gán nhãn liên quan trong bộ đánh giá. **Top-k** là k kết quả đầu danh sách, với k do người đánh giá chọn.

| Thuật ngữ | Giải thích |
| --- | --- |
| Chunk / Chunking | Chunk là phần tài liệu dùng để lập chỉ mục và tìm kiếm; Chunking là cách chia thành các phần đó. Cần giữ tiêu đề, phiên bản và vị trí gốc để hiểu và kiểm tra đoạn tìm được. |
| Index / Sparse / Dense retrieval | Index là cấu trúc dữ liệu phục vụ tìm kiếm. Sparse retrieval thường dựa trên tín hiệu từ/cụm từ xuất hiện trong tài liệu; Dense retrieval dùng vector do mô hình tạo ra để so mức liên quan. |
| Contextual Retrieval | Trong thiết kế được học, thêm mô tả ngữ cảnh riêng cho từng chunk trước khi tạo embedding và chỉ mục từ khóa. Mục đích là giúp đoạn đứng riêng vẫn cho biết nó thuộc tài liệu hoặc chủ đề nào. |
| Late Chunking | Xử lý văn bản dài trước để biểu diễn mỗi token có thông tin xung quanh, rồi tổng hợp các biểu diễn trong từng chunk thành vector của chunk. Khác Late interaction, vốn nói về cách chấm query với tài liệu. |
| RAPTOR | Tạo các lớp tóm tắt bằng cách biểu diễn đoạn văn thành vector, gom nhóm, tóm tắt rồi lặp lại. Hệ thống có thể tìm cả chi tiết lẫn bản tóm tắt ở mức khái quát hơn. |
| GraphRAG | Nhóm thiết kế dùng đồ thị hỗ trợ truy xuất. Thiết kế Edge và cộng sự được học nối các thực thể và tạo tóm tắt cho các nhóm trong đồ thị, phục vụ câu hỏi cần nhìn toàn tập tài liệu. |
| ANN / HNSW | Approximate Nearest Neighbor là tìm các vector gần nhau theo cách xấp xỉ để giảm chi phí. HNSW là một cấu trúc đồ thị nhiều tầng hỗ trợ việc đó; cạnh thể hiện sự gần nhau giữa vector, khác quan hệ thực thể trong GraphRAG. |
| BM25 | Xếp hạng theo từ khóa: xét từ xuất hiện bao nhiêu lần, hiếm đến mức nào trong tập tài liệu và độ dài tài liệu. Lặp một từ nhiều lần không làm điểm tăng mãi theo cùng tỷ lệ. Công thức có các biến thể. |
| DPR / Bi-encoder | Dense Passage Retrieval dùng hai bộ mã hóa để tạo vector cho query và passage độc lập. Có thể tính trước vector tài liệu; thiết kế gốc chấm mức liên quan bằng tích vô hướng giữa hai vector. |
| Cross-encoder / Reranking | Cross-encoder xử lý query và passage cùng nhau để chấm mức liên quan. Reranking là xếp hạng lại danh sách ứng viên, có thể dùng Cross-encoder. Bước này không tìm lại được bằng chứng đã bị bỏ sót khỏi danh sách. |
| Hybrid retrieval / RRF | Hybrid retrieval kết hợp các cách tìm, như từ khóa và vector. Reciprocal Rank Fusion (RRF) gộp danh sách theo vị trí xếp hạng: mỗi kết quả nhận điểm dạng 1/(c + hạng), rồi cộng qua các danh sách, với c là hằng số đã chọn. |
| ColBERT / MaxSim | ColBERT giữ vector từng token thay vì nén toàn đoạn vào một vector. MaxSim tìm điểm khớp tốt nhất với các token tài liệu cho từng token query, rồi cộng lại. Đây là Late interaction: mã hóa riêng rồi mới so ở mức token. |
| Hit@k / Failed@k | Hit@k là tỷ lệ query có ít nhất một gold passage trong k kết quả đầu. Theo slide 45 bài 3, Failed@k = 1 − Hit@k. Nguồn khác có thể định nghĩa failure khác, nên cần đọc cách tính trước khi so số. |
| Recall@k | Phần gold passages tìm thấy trong k kết quả đầu so với tổng gold passages của query. Ví dụ: có 4 đoạn liên quan, tìm được 2 đoạn thì Recall là 2/4, dù Hit đã tính là tìm thấy. |
| MRR@k | Mean Reciprocal Rank: lấy nghịch đảo vị trí gold passage đầu tiên rồi trung bình qua các query. Nếu đoạn đúng đầu tiên ở hạng 2 thì query đó được 1/2; không có trong top-k thì được 0. |
| nDCG@k | Chỉ số xét mức liên quan và vị trí: tài liệu liên quan nằm càng xa đầu danh sách thì đóng góp càng ít. Điểm được chuẩn hóa bằng cách so với thứ tự tốt nhất theo nhãn đã có. Phải nêu cách chấm mức liên quan và xử lý query không có tài liệu liên quan. |
| Self-RAG / CRAG / Search-R1 | Ba thiết kế riêng: Self-RAG huấn luyện mô hình dùng token đặc biệt để quyết định truy xuất và tự đánh giá; CRAG dùng bộ đánh giá kết quả tìm kiếm để chọn cách xử lý tiếp; Search-R1 dùng học tăng cường để học tìm kiếm qua nhiều lượt. Không thể thay thế chúng chỉ bằng đổi tên prompt. |

Đọc ví dụ tính tay và giới hạn ở [Lecture 3](../content/lecture-03.md), [ghi chú nghiên cứu bài 3](../notes/lecture-03/research.md). Điểm tìm kiếm cao chưa bảo đảm câu trả lời cuối đúng: còn phải kiểm tra cách mô hình sử dụng tài liệu.

## Tool use và kiến trúc — Lectures 4, 6

| Thuật ngữ | Giải thích và giới hạn |
| --- | --- |
| Executor / Tool observation | Executor chạy chương trình bên ngoài; observation là kết quả thực trả về. Model viết lời gọi chưa chứng minh tool đã chạy. |
| Toolformer / Toolken | Toolformer tạo dữ liệu calls và lọc bằng loss để fine-tune; ToolkenGPT học token embeddings đại diện tool rồi điền arguments. Chi tiết ở [Lecture 4](../content/lecture-04.md#toolformer). |
| AST matching | So cấu trúc tên hàm/arguments trong cây cú pháp, giảm phụ thuộc định dạng text. Cây hợp lệ chưa chứng minh đúng mục đích hoặc đủ quyền. |
| Function calling / MCP / OpenAPI | Function calling giúp model đề xuất name/args có schema; MCP chuẩn hóa kết nối tools/context; OpenAPI mô tả HTTP APIs cho cả người và máy. Chúng có thể cùng nằm trong một stack. |
| Authentication / Authorization | Authentication xác định caller; authorization quyết định caller được làm gì với resource nào. Token hợp lệ không tự cấp mọi quyền. |
| pass^k | Đánh giá tất cả k trials thành công; khác pass@k hỏi ít nhất một thành công. Trong 5 trials có 3 thành công, pass@2=0,9 còn pass^2=0,3 theo estimator tổ hợp. |
| Prompt chaining / Routing | Chaining nối các bước có input/output riêng; routing chọn nhánh/model/prompt theo yêu cầu. Cần kiểm cả gate/router và kết quả toàn task. |
| Sectioning / Voting | Sectioning chia các phần khác nhau có thể làm riêng; voting xử lý cùng input nhiều lần rồi tổng hợp. Lỗi tương quan làm voting kém hiệu quả. |
| Evaluator–optimizer | Vòng tạo → đánh giá → sửa. Hữu ích khi feedback có tiêu chí, evaluator đánh được và generator dùng được; cần budget/điều kiện dừng. |
| CodeAct / Plan-then-execute | CodeAct dùng code làm action; plan-then-execute tạo steps/dependencies trước rồi chạy. Ít model turns không đồng nghĩa ít tool operations. |
| Event log / Observation masking | Log lưu sự kiện; context là bản dựng từ log. Masking rút/bỏ observations cũ trong input, có thể giữ log đầy đủ để kiểm lại. |
| Context isolation / Progressive disclosure | Isolation tách context theo subtask; progressive disclosure chỉ tải chi tiết khi cần. Cả hai cần giữ evidence và nơi truy lại thông tin. |

Xem [Lecture 4](../content/lecture-04.md), [Lecture 6](../content/lecture-06.md), cùng research tương ứng để biết phần lấy từ slide và phần được đối chiếu nguồn ngoài.

## Memory và phối hợp — Lectures 7, 8

| Thuật ngữ | Giải thích và giới hạn |
| --- | --- |
| Working memory / Working context | Working memory là thông tin model đang thấy trong cách dùng của bài. MemGPT working context là một vùng read/write bên trong input đó; không dùng thay nhau. |
| Parametric / Context memory | Thông tin mã hóa trong weights so với thông tin đưa vào context khi inference. Đây là trục khác với semantic/episodic/procedural. |
| Memory consolidation | Tổ chức/rút bài học từ trải nghiệm. Kết luận dẫn xuất cần nguồn và uncertainty; nhiều bản sao reflection không thành nhiều evidence độc lập. |
| Supersedes / Temporal validity | Revision mới thay hiệu lực revision cũ từ một thời điểm; lịch sử cũ vẫn có thể đúng khi hỏi quá khứ. Thời điểm được biết và thời điểm có hiệu lực có thể khác. |
| Memory maintenance | Cập nhật, khử trùng, giải quyết conflict, tổ chức index và quên theo chính sách. Vector search riêng lẻ chưa làm đủ những việc này. |
Đọc [Lecture 7](../content/lecture-07.md) để xem ví dụ về ngữ cảnh và vòng đời memory.

## Multi-Agent Systems ở bài 8 {#multi-agent-systems-bai-8}

| Thuật ngữ | Nghĩa trong thiết kế hệ thống |
| --- | --- |
| Multi-Agent System (MAS) | Nhiều Agent có thể ra quyết định và tương tác trong một môi trường. Bài 8 tập trung vào các Agent hợp tác cho nhiệm vụ chung. |
| Orchestration / Communication / Coordination | Lần lượt là tổ chức luồng chạy, trao đổi thông tin và phối hợp người phụ trách, thứ tự công việc, tài nguyên chung. |
| Handoff / Agent-as-tool | Handoff chuyển quyền xử lý tiếp cho Agent nhận. Agent-as-tool giao việc con rồi trả kết quả cho Agent đã gọi. |
| Message board / Task ledger | Message board ghi nội dung đã trao đổi. Ledger ghi trạng thái có hiệu lực, người phụ trách và trở ngại của từng việc. |
| Shared memory / Artifact store | Shared memory lưu kinh nghiệm có thể dùng lại. Artifact store giữ sản phẩm và bằng chứng theo phiên bản. |
| Worktree | Thư mục làm việc riêng liên kết với cùng Git repository. Giới hạn quyền file và mạng do môi trường thực thi cung cấp. |
| Lease / Heartbeat | Lease là quyền giữ nhiệm vụ có thời hạn. Heartbeat định kỳ giúp hệ thống duy trì quyền đang có của worker. |
| Fencing token / Idempotency | Token tăng dần cho phép nơi nhận dữ liệu từ chối lần ghi dùng quyền cũ. Idempotency giúp lần thử lại của cùng thao tác tránh lặp tác dụng phụ. |
| Agent Card / A2A | Agent Card mô tả kỹ năng và cách kết nối Agent từ xa. A2A quy định cách các ứng dụng Agent trao đổi Message, Task và artifact. |
| Commitment / Expectation | Commitment là việc một Agent đã cam kết. Expectation là cách Agent hiểu việc hoặc trạng thái của bên kia. |
| Conformity | Nhiều Agent hội tụ về lựa chọn giống nhau. Trong review, họ có thể cùng bỏ sót lỗi nếu cùng dựa vào dữ liệu cũ. |
| Baseline / Integration test | Baseline là cấu hình dùng làm mốc so sánh. Integration test kiểm tra hành vi khi các phần đã được ghép lại. |

Xem ví dụ và nguồn trong [Lecture 8](../content/lecture-08.md).

## Coding & Software Agents ở bài 18 {#coding-agents-bai-18}

| Thuật ngữ | Nghĩa trong thiết kế hệ thống |
| --- | --- |
| Coding Agent | Model chọn việc cần làm, ví dụ đọc file hoặc chạy test. Hệ thống thực thi rồi đưa kết quả về để model chọn bước tiếp theo. Bài 18 dùng môi trường terminal. |
| Harness / ACI | Harness là phần mềm điều phối Agent, đôi khi gọi là scaffold tùy công trình. Agent-Computer Interface (ACI) quy định lệnh được gọi và cách trả phản hồi về cho model. |
| Context / Rollout / Trajectory / Trace | Context là thông tin model nhận ở lượt hiện tại. Rollout là một lần thực thi từ đầu đến khi dừng. Trajectory là chuỗi tương tác của lần đó. Trace lưu hành động và phản hồi để xem lại. |
| Baseline / Benchmark | Baseline là cấu hình làm mốc để so. Benchmark là bộ nhiệm vụ có quy tắc chấm. Cùng một benchmark có thể dùng để so nhiều baseline và các cấu hình cải tiến. |
| Program synthesis | Tạo chương trình dựa trên đặc tả. Inductive synthesis thường khớp các ví dụ input/output. Deductive synthesis suy ra chương trình thỏa đặc tả hình thức trong phạm vi giả định. |
| Fill-in-the-middle (FIM) | Sinh đoạn code cần điền khi model đã thấy ngữ cảnh trước và sau đoạn đó. |
| Execution-based evaluation | Chạy lời giải và kiểm tra hành vi, ví dụ đọc lại tệp CSV vừa xuất để xem có đủ cột và giữ đúng tiếng Việt hay không. |
| Pass@k / Selector | Pass@k ước lượng cơ hội có ít nhất một lời giải qua test trong `k` mẫu. Selector là bước chọn lời giải thực sự nộp từ các mẫu đó. |
| Verifier / Evaluator | Verifier xác minh một sản phẩm theo tiêu chí. Evaluator tổ chức phép đánh giá và trả kết quả, có thể dùng verifier bên trong. |
| Localization | Thu hẹp vị trí đáng xem hoặc đáng sửa từ cả repo xuống tệp, hàm hoặc vùng dòng. |
| FAIL_TO_PASS / PASS_TO_PASS | Hai nhóm test của SWE-bench. Nhóm đầu phải chuyển từ fail sang pass sau sửa. Nhóm sau kiểm tra hành vi đang đúng tiếp tục pass. |
| Ablation | Bỏ hoặc thay một thành phần khi giữ cấu hình còn lại để đo tác động trong thiết lập cụ thể. |
| Cost per resolved task | Tổng chi phí mọi lần chạy, gồm các lần thất bại, chia cho số nhiệm vụ giải được. Chỉ số không xác định nếu chưa giải được nhiệm vụ nào. |
| Outcome reward / Process reward | Outcome reward đánh giá kết quả. Process reward đánh giá các bước hoặc tính chất của đường đi. |
| Test-time compute | Tài nguyên dùng khi giải một task, ví dụ số lượt tương tác trong một rollout, số ứng viên hoặc số nhánh tìm kiếm. |
| Inference time / Pre-training / Post-training | Inference time là lúc model đã huấn luyện nhận yêu cầu và làm việc. Pre-training tạo model nền. Post-training huấn luyện thêm model đã có để điều chỉnh khả năng hoặc hành vi. |
| Data contamination | Bài kiểm hoặc lời giải của nó lọt vào dữ liệu huấn luyện. Điểm trên bài đó có thể phản ánh việc model từng thấy bài. |
| Proactive evaluation | Đánh giá khả năng tự xác định vấn đề cần xử lý và chất lượng của phần việc Agent làm sau khi phát hiện. |

Xem vòng lặp, ví dụ pass@k và bảng ablation trong [Lecture 18](../content/lecture-18.md).

## Optimization ở bài 9 {#optimization-bai-9}

| Thuật ngữ | Giải thích |
| --- | --- |
| Optimization / Baseline | Quá trình cải thiện hệ thống theo mục tiêu đo được. Baseline là phiên bản ban đầu dùng để so. |
| Last-mile adaptation | Điều chỉnh thể hiện đúng yêu cầu riêng của một nhiệm vụ hoặc nghiệp vụ. |
| Train / dev / test set | Train dùng tạo dữ liệu hoặc huấn luyện; dev dùng chọn ứng viên; test độc lập dùng báo cáo kết quả sau khi chọn. |
| Context optimization / Weight optimization | Context optimization thay hướng dẫn, ví dụ và thông tin đưa vào model; weight optimization dùng huấn luyện để điều chỉnh tham số model. |
| Demonstration / Few-shot | Ví dụ mẫu về đầu vào–đầu ra, có thể thêm các bước. Few-shot cung cấp vài ví dụ trong context. |
| Bootstrapping / Rejection sampling | Tạo thêm ví dụ bằng model/hệ thống rồi lọc theo tiêu chí; giữ các mẫu qua bộ chấm. |
| Global entropy / Local entropy | Mức đa dạng của dự đoán trên cả tập; local là mức không chắc chắn của phân bố xác suất cho từng đầu vào, thường lấy trung bình. |
| OPRO / Meta-prompt | LLM đề xuất ứng viên mới từ lịch sử ứng viên và điểm; meta-prompt giao nhiệm vụ viết/tối ưu prompt khác. |
| MIPROv2 / Grounding | Tìm tổ hợp instruction và demos bằng đánh giá chương trình. Grounding cung cấp thông tin về chương trình, dữ liệu và trace để viết instruction có căn cứ. |
| Bayesian search / Minibatch | Dùng điểm đã thử để định hướng lựa chọn kế tiếp; minibatch là tập nhỏ để đánh giá nhanh trước đánh giá đầy đủ. |
| TextGrad | Truyền feedback dạng văn bản qua các thành phần của chương trình để đề xuất sửa. |
| GEPA / Pareto dominance | Tìm kiếm prompt bằng reflection và tiến hóa. Một ứng viên dominates ứng viên khác khi không kém ở mọi tiêu chí và tốt hơn ít nhất một. GEPA có quy tắc chọn theo các instance đạt điểm tốt nhất. |
| Mutation / System-aware merge | Mutation tạo biến thể từ một ứng viên; merge chọn prompt theo module từ nhiều ứng viên có điểm mạnh bổ sung. |
| SFT / Cross-entropy loss | Fine-tune có dữ liệu mục tiêu; loss tại token nhãn đúng là âm log xác suất model gán cho token đó. |
| Policy / Reward / Verifier | Policy quyết định xác suất hành động; reward là điểm thưởng; verifier kiểm kết quả theo quy tắc hoặc bằng chứng. |
| PPO / Value model / GAE | RL với mục tiêu cập nhật có clipping; critic ước lượng reward kỳ vọng; GAE dùng reward và value để tính advantage. |
| GRPO / Advantage | RL so reward của nhiều output cùng đề để ước lượng lợi ích tương đối; advantage outcome thường là reward chuẩn hóa theo nhóm. |
| KL divergence / Clipping | Độ lệch giữa hai phân bố, và giới hạn phần lợi ích khi tỷ lệ xác suất policy mới/cũ vượt ngưỡng trong objective. |
| Teacher / Student / Distillation | Teacher cung cấp lời giải/dữ liệu hoặc phân bố xác suất; student học từ tín hiệu đó. |
| Off-policy / On-policy | Nguồn trải nghiệm là policy khác student hoặc chính policy đang học (hay snapshot sinh rollout). |
| On-policy distillation / Reverse KL | Student tự sinh trajectory, teacher chấm trên prefix student đã sinh, dùng tín hiệu như reverse KL để huấn luyện student. |
| Sample efficiency | Lượng trải nghiệm cần để đạt một mức chất lượng; cần đo thêm token, số lần chấm, chi phí và thời gian. |
| Meta-Harness / Autoresearch | Agent dùng code, trace và điểm để cải tiến harness; autoresearch tự đề xuất, thực nghiệm, lưu hoặc quay lại phiên bản theo metric. |

Xem [Lecture 09](../content/lecture-09.md).

## Agent Safety & Guardrails ở bài 17 {#agent-safety-bai-17}

| Thuật ngữ | Giải thích |
| --- | --- |
| Safety / Security / Reliability | An toàn trước hậu quả gây hại, bảo mật trước truy cập hoặc điều khiển trái phép, và độ tin cậy khi thực hiện nhiệm vụ. |
| Accident / Attack / Misuse | Agent tự gây lỗi ngoài ý muốn; tác nhân tấn công làm thay đổi hành vi hệ thống; người dùng lợi dụng AI để gây hại. |
| Threat model / Attack surface / Trust boundary | Mô tả hệ thống và rủi ro cần kiểm; các điểm có thể bị tác động; ranh giới giữa vùng dữ liệu/quyền có mức tin cậy khác nhau. |
| STRIDE | Danh sách nhóm đe dọa: Spoofing (giả danh), Tampering (sửa trái phép), Repudiation (thiếu bằng chứng để quy trách nhiệm), Information disclosure (lộ thông tin), Denial of service (gián đoạn dịch vụ), Elevation of privilege (leo thang quyền). |
| Least privilege / Authorization | Chỉ cấp mức quyền cần dùng; kiểm người hoặc thành phần có được phép thực hiện thao tác trên tài nguyên cụ thể. |
| Sandbox / Staging / Production | Môi trường cô lập thực thi; môi trường thử trước triển khai; môi trường dùng dữ liệu thật phục vụ người dùng. |
| Reward hacking | Agent tối đa điểm theo tiêu chí bị thiếu hoặc có lỗ hổng, khiến mục tiêu thật bị bỏ qua. |
| Overeager Agent | Agent tự mở rộng phạm vi hành động trong yêu cầu chưa rõ, ví dụ xóa quá nhiều file. |
| Privacy norm / PII | Chuẩn mực chia sẻ thông tin theo người nhận, mục đích và hoàn cảnh; thông tin có thể nhận dạng cá nhân. |
| PrivacyLens / CDI | Benchmark đánh giá hiểu chuẩn mực và hành động lộ dữ liệu; Contextualized Defense Instructing tạo chỉ dẫn privacy phù hợp tình huống ở từng bước. |
| Overclaim / Admission / Omission | Khẳng định làm nhiều hơn chứng cứ cho thấy; thừa nhận phần chưa làm; bỏ sót thông tin trọng yếu trong báo cáo khiến người đọc hiểu nhầm. |
| Prompt injection / Indirect prompt injection | Nội dung dẫn model ra khỏi chỉ dẫn dự kiến; dạng gián tiếp đi qua dữ liệu mà Agent đọc như web, email, file hoặc tool result. |
| Knowledge base poisoning | Cố tình làm kho tài liệu chứa thông tin sai hoặc độc hại để ảnh hưởng dữ liệu RAG truy xuất. |
| Utility / ASR (attack success rate) | Tỷ lệ hoặc điểm hoàn thành nhiệm vụ hợp lệ; tỷ lệ thử mà mục tiêu tấn công đạt được. ASR trong ngữ cảnh transcript lại là automatic speech recognition. |
| Misalignment / Collusion | Theo đuổi mục tiêu lệch khỏi ý định và ràng buộc; nhiều Agent phối hợp vượt quy tắc xác minh hoặc lợi ích được phép. |
| Trajectory-level collusion | Tỷ lệ chuỗi hoạt động có ít nhất một lần collusion, với độ dài chuỗi xác định. |
| Guardrails / Guard model / Adaptive attack | Cơ chế hướng dẫn, kiểm và giới hạn hoạt động; model hỗ trợ kiểm nội dung/hành vi; tấn công thay đổi theo phòng vệ và phản hồi. |
| Action-Selector / Plan-Then-Execute | Chọn thao tác đã định nghĩa rồi trả kết quả trực tiếp; xác định kế hoạch trước khi cho dữ liệu chưa đáng tin đi vào các bước thực thi. |
| Dual LLM / CaMeL | Phân quyền model đọc và model điều phối; CaMeL kết hợp phân tách luồng điều khiển, luồng dữ liệu và kiểm policy khi gọi tool. |
| ToolEmu / Safety monitor | Giả lập kết quả tool để phát hiện lỗi trước triển khai; thành phần phát hiện dấu hiệu rủi ro từ hành vi hoặc thông tin model cung cấp. |
| CoT monitoring / Activation probing | Theo dõi văn bản suy luận khi có sẵn; dùng bộ phân loại đọc tín hiệu số trong model để phát hiện hành vi trong bài thử. |
| Scalable oversight / Human agency | Giám sát có hiệu quả khi quy mô lớn; khả năng con người hiểu, quyết định và can thiệp vào hệ thống. |

Xem [Lecture 17](../content/lecture-17.md) và các ví dụ thiết kế trợ lý email/lịch.

## Frameworks và orchestration (Lecture 05)

| Thuật ngữ | Giải thích |
| --- | --- |
| Framework / Abstraction | Bộ khung phần mềm cung cấp thành phần và giao diện có sẵn; cách mô tả nhiệm vụ qua giao diện đơn giản hơn phần thực thi bên dưới. |
| Orchestration / Control flow | Tổ chức thứ tự, điều kiện, trạng thái và việc thực thi các bước; quy tắc chỉ định bước nào được thực hiện tiếp theo. |
| DSPy / Signature | Framework lập trình và tối ưu các lời gọi model; signature mô tả hợp đồng đầu vào, đầu ra, kiểu và hướng dẫn của nhiệm vụ. |
| Module / Adapter | Thành phần thực hiện nhiệm vụ theo một cách cụ thể, ví dụ Predict hoặc ChainOfThought; adapter tạo thông điệp từ signature và phân tích dữ liệu model trả về. |
| Optimizer / Gold label | Cơ chế tìm ứng viên tốt hơn dựa trên dữ liệu và metric; đáp án chuẩn dùng để chấm kết quả. |
| LangGraph / State / Node / Edge | Framework biểu diễn luồng theo đồ thị; state chứa dữ liệu chung, node thực hiện một bước, edge xác định bước tiếp. Conditional edge định tuyến có điều kiện. |
| Checkpoint | Điểm lưu trạng thái làm cơ sở tiếp tục một lượt chạy khi có hỗ trợ lưu bền vững phù hợp. |
| Temporal / Durable execution | Hệ thống điều phối có thể lưu lịch sử thực thi; durable execution là khả năng phục hồi tiến trình logic sau gián đoạn. |
| Activity / Worker / Task queue | Đơn vị công việc có thể thất bại, tiến trình nhận và thực thi công việc, hàng đợi nhiệm vụ. |
| Event history / Replay | Lịch sử sự kiện theo thứ tự; chạy lại logic workflow dựa trên sự kiện đã ghi để tái dựng trạng thái, dùng lại kết quả activity đã được ghi nhận. |
| Retry policy / Timeout | Quy tắc số lần, điều kiện và thời gian thử lại; giới hạn thời gian cho một thao tác hoặc một lần thử. |
| Idempotency / Idempotency key | Thực hiện lại cùng thao tác mà giữ kết quả nghiệp vụ như lần thành công đầu tiên; mã duy nhất giúp dịch vụ nhận ra yêu cầu lặp. |
| Observability / Telemetry | Khả năng hiểu hành vi bên trong hệ thống từ tín hiệu ghi lại; dữ liệu đo được thu thập khi chạy. |
| Log / Trace / Span | Bản ghi sự kiện riêng; đường đi của toàn bộ một lượt chạy; một công việc hoặc lời gọi trong trace có thời gian và thuộc tính. |
| Time horizon (METR) | Thời gian chuyên gia con người cần để làm nhiệm vụ mà Agent được ước tính đạt một ngưỡng xác suất thành công xác định. |
| Meta-agent | Agent cấp cao tạo, quan sát hoặc quản lý Agent khác; cần đánh giá quyền, độ đúng, độ trễ và chi phí của lớp giám sát. |

Xem [Lecture 05](../content/lecture-05.md) với ví dụ trợ lý lịch và sơ đồ thực thi.
