# Transcript tách nhiễu — Lecture 3

Giữ nguyên lời ASR, không hiệu đính audio. Bỏ nhãn phân cảnh, chuỗi thời gian giao diện tiếng Việt và metadata cuối file; không tự sửa BERT/BART, trunk/chunk, cobalt/ColBERT hay [INAUDIBLE]. Dòng raw đếm từ 1. Mốc cuối 01:16:26 không có lời; lời cuối ở 01:16:19.

- **00:00** (raw L4): OK. Welcome to lecture 3.

- **00:08** (raw L5): Today, we are going to cover RAG and agents.

- **00:12** (raw L6): So I will start this lecture by giving you a quick overview of the projects, since we already got a lot of questions.

- **00:21** (raw L7): Overall, I think the general rule of thumb for projects is that we really hope that you can pick a topic that you are very, very excited yourself.

- **00:31** (raw L8): So think about questions, such as what task does your agent do? What research questions drive it?

- **00:39** (raw L9): What kind of data or API we have to support it? And which agent frameworks you are going to use?

- **00:47** (raw L10): And more importantly, how would you evaluate that? So those are some kind of guiding principles.

- **00:54** (raw L11): And then related to this, just to go a little bit deeper here, the goal of this course, or the goal of the course project,

- **01:03** (raw L12): is to help you to enable you to design, build, and evaluate agent systems of your own.

- **01:10** (raw L13): And the focus here, we encourage you to think about building agents, you're retrieval, tool use, memory, multi-agent systems,

- **01:19** (raw L14): different optimization harness, the data agents use or the evaluation and how to make agents safe.

- **01:27** (raw L15): So a lot of topics around that would be really good candidates for project.

- **01:32** (raw L16): One thing I do want to highlight here is about the rigorous evaluation.

- **01:37** (raw L17): So in the end, we are going to see the demo presentation from you all.

- **01:42** (raw L18): A demo that works once, just like it only happened to work during the final presentation will not score highly.

- **01:49** (raw L19): We really want you to think about the rigor behind your system. Think about the task, where does your data come from?

- **01:57** (raw L20): What counts as success here? Think about how to really grade or evaluate your agents.

- **02:05** (raw L21): You can think about LLM-as-judge, different rubrics, human ratings, feasibility check, or just like a mixture of many of them.

- **02:14** (raw L22): In terms of how to report the results, think about different type of tasks.

- **02:19** (raw L23): It shouldn't just work on one single user or one single data point.

- **02:23** (raw L24): Baselines you can incorporate, and more importantly, where your agents fail. So those are some dimensions to think about.

- **02:33** (raw L25): To give you some kind of sample or example topics.

- **02:37** (raw L26): So if you read this long list, there are a lot of exciting topics you can look at, such as evaluating agents, cost, latency, safety, beyond the task success.

- **02:49** (raw L27): You can think about how to adapt agents to new environments, new tools, new APIs, new UIs.

- **02:57** (raw L28): Robustness of agents to prompt injection adversary attack. Why agents misuse tools.

- **03:05** (raw L29): Learning tool use. Learning a lot of capabilities for agents from limited data. Interpreting agent behaviors.

- **03:13** (raw L30): Long tail, long horizon edge cases related to agents. Human-agent or agent-agent teaming.

- **03:21** (raw L31): How can we get a group of agents to work well with each other and get agents and human workers to work together?

- **03:28** (raw L32): Multi-agent systems around memory, planning, oversight, reward hacking.

- **03:33** (raw L33): We'll have some lectures about safety later this quarter.

- **03:39** (raw L34): If you read the website, we do offer some kind of example ideas.

- **03:44** (raw L35): In the very beginning of designing this course, we really hope that students could build agents to make your life at Stanford much easier.

- **03:53** (raw L36): So you can think about building agents that could read the syllabus and then put the deadlines to your calendar automatically.

- **04:00** (raw L37): You can think about course schedule optimizer for next quarter.

- **04:04** (raw L38): You can think about research paper discovery and summarization agent. Campus event aggregator and recommendation system.

- **04:12** (raw L39): Coding agent specialized for one specific code base, framework or language, as well as rigorous evaluations around the failures and the artifacts.

- **04:26** (raw L40): So a lot of topics you can choose from.

- **04:29** (raw L41): One manual recommendation here that actually turn out to be very important is you should always consider the availability of data,

- **04:39** (raw L42): agenetic frameworks, computation, compute, and evaluation.

- **04:44** (raw L43): Missing any of them may lead your project to be not successful. Some final recommendations here.

- **04:52** (raw L44): So start earlier and work on it every week rather than just rushing in the final week.

- **05:00** (raw L45): Get your data first.

- **05:01** (raw L46): Make sure what kind of application you want to focus on, where you should get the data.

- **05:07** (raw L47): We recommend that you have a very clear, well-defined research question. Novel creative questions are highly recommended.

- **05:17** (raw L48): You probably see that there is one sentence that I bold it here is results should teach us something.

- **05:25** (raw L49): So I think you should use this as a guiding principle.

- **05:28** (raw L50): When you build something, when TAs or myself read it, what are we learning from your project?

- **05:35** (raw L51): Present and visualize your results very well, and more importantly, come talk to us during office hours, and we will be very happy to help.

- **05:46** (raw L52): Any quick questions about projects?

- **05:48** (raw L53): Since the content is very clear now, I'm going to move to the content Today.

- **05:59** (raw L55): We are going to focus on RAG.

- **06:01** (raw L56): I will first start with a motivation for RAG, and then we will go deep into the RAG pipeline.

- **06:08** (raw L57): We will talk about some very detailed building components, such as how you do indexing, how to do retrieval, and agenetic RAG, as well as some failure mode here.

- **06:20** (raw L58): Let's get started.

- **06:22** (raw L59): The learning objective, as I wrote here, is by the end of this class, you should

- **06:28** (raw L60): know how the pipeline is built, where it breaks, what to index, and how to index, and how to search it.

- **06:36** (raw L61): This lecture is related to your homework 1.

- **06:40** (raw L62): Let's start with one example here that many of you probably recognize.

- **06:46** (raw L63): If you ask an LLM when office hours are least crowded, and I think you will get something

- **06:54** (raw L64): like this, where it tells you that, try the Wednesday afternoon sessions. Midweek office hours are usually quietest.

- **07:04** (raw L65): And it looks fine. It's a guess from the prior knowledge. There's nothing behind it.

- **07:10** (raw L66): Now, if you give the same model with the queue log that we have recorded in terms of how many people show up to office hours,

- **07:19** (raw L67): it actually read that Tuesday at 4:00 PM had a 14 people waiting and the Thursday at 9:00 only had a three.

- **07:27** (raw L68): So it tells you that you should go to Thursday morning office hours with those numbers. The differences here is not about the fluency.

- **07:35** (raw L69): I think both answers are fluent here. The difference is actually about the evidence.

- **07:40** (raw L70): The second response here, it actually tells you the actual data together with the modal response.

- **07:47** (raw L71): So the answer is something that you can actually check.

- **07:52** (raw L72): So the idea behind the RAG or the design principle behind the RAG is that we do not want the models to memorize everything.

- **08:00** (raw L73): Instead, we want them to think about finding the relevant information just in time at the moment where the model need it.

- **08:10** (raw L74): And retrieval is actually a mechanism that achieves such goal here. Two things I want you to remember.

- **08:18** (raw L75): First is that this is a dynamic process, which means that when the facts change, you update the index, not the weights.

- **08:27** (raw L76): And then it's also very interpretable because the model can point out where the document they fetch the information.

- **08:36** (raw L77): And this gave you citations, and it means that human, if we want, we can actually go there and verify the answer.

- **08:46** (raw L78): So I want to start with a very classic setup.

- **08:52** (raw L79): Earlier days, people are working on open-domain question answering.

- **08:56** (raw L81): And there are two stage that's very similar to the RAG we are talking about today. If you have a question, come in here.

- **09:04** (raw L82): There is going to be a document retriever that runs over all possible Wikipedia pages and then fetch a handful of articles.

- **09:14** (raw L83): And then the document reader takes those articles and extract the answer. So here, you can see the particular number here.

- **09:23** (raw L84): The division of labor is actually the whole point here.

- **09:27** (raw L85): The retriever basically narrowed down millions of articles into a few.

- **09:32** (raw L86): And then the reader does the very fine grained processing on those few candidates.

- **09:38** (raw L87): You need to have both in order to get the task down here.

- **09:44** (raw L88): So if you go a little bit deep into the retriever reader framework, so let's just try to formulate them a little bit.

- **09:52** (raw L89): You have a large collection of documents, D here. This could be D1, D2, DN here. N is, in general, very big.

- **10:00** (raw L90): It could be millions of documents. And you do have a question. We want the model to output an answer here, A.

- **10:09** (raw L91): So if you use this formulation, what the retriever does is that it actually tries to retrieve key top ranked passages here.

- **10:18** (raw L92): Key [INAUDIBLE] very small, like 100, 50, or 10.

- **10:23** (raw L93): And then your reader is going to read those top passages here and then return you a specific answer.

- **10:31** (raw L94): Very earlier days, the way how we implement retriever is actually a very standard TF-IDF processing.

- **10:40** (raw L95): This is through a fixed module.

- **10:42** (raw L96): And then the reader is actually where a lot of the earlier neural network efforts were about.

- **10:48** (raw L97): So you can have your reader as a neural reading comprehension model.

- **10:52** (raw L98): This could be trained on SQuAD, which refers to Stanford Question Answering dataset or other type of question answering data sets.

- **11:02** (raw L99): Today, you can also use a zero-shot LLMs, ChatGPT to do this kind of reader function.

- **11:09** (raw L100): So this is the very classic retriever reader framework.

- **11:14** (raw L101): And now this comes to our main focus today called the Retrieval Augmented Generation, RAG, here.

- **11:22** (raw L102): Let's just walk through this figure from left to right before I unpack many of the components here.

- **11:29** (raw L103): So let's say we have a specific query x.

- **11:32** (raw L104): The query x actually goes into what we call a query encoder q(x) here.

- **11:39** (raw L105): The vector actually runs against the document index with algorithms such as Maximum Inner Product Search, MIPS.

- **11:48** (raw L106): This is the nonparametric process. And then you got those top K documents.

- **11:54** (raw L107): The top K documents will then go through this kind of generator p theta here, which is what we call a parametric part.

- **12:02** (raw L108): And then we can marginalize over the documents to get the output.

- **12:07** (raw L109): So the important detail here is that this is actually an end-to-end training pipeline.

- **12:13** (raw L110): The gradient is going to flow back through the generator and to the query encoder.

- **12:20** (raw L111): The frozen part of this process is actually the document index because it's huge. We are not going to learn them all the time.

- **12:29** (raw L112): This is also the same model behind the many different tasks.

- **12:33** (raw L113): So if you are curious about the question answering, fact verification, even generating jeopardy-ish questions, I think this is a framework to use.

- **12:43** (raw L114): A lot of follow-up work was also built on top of ideas of RAG.

- **12:49** (raw L115): So this is a very quick intro to RAG.

- **12:55** (raw L116): Having known that why we need a RAG, I'm now going to go through the detailed process.

- **13:00** (raw L117): What the retriever does, what the generator does, and then how are we going to train those two components together.

- **13:08** (raw L118): So RAG, you can think about them as two components. As I mentioned there is this retriever.

- **13:15** (raw L119): So basically, you have your context x, and then you want to return the top-K documents for a specific query x.

- **13:25** (raw L120): The generator is going to write the answer one token at a time giving the query x, and then what you have retrieved so far that's relevant to the current query.

- **13:36** (raw L121): So the high-level idea here can be really decomposed as for my query x, what is the answer y here?

- **13:45** (raw L122): And then you can actually decompose them into two components. First, how can we get a z pz give you x.

- **13:52** (raw L123): Second component is once you have x and z, how should we generate y here?

- **13:58** (raw L124): So this is a very high-level process.

- **14:02** (raw L125): One manual thing here that I do want to mention is the actual process of RAG actually had two variants here.

- **14:11** (raw L126): One is called a RAG sequence.

- **14:13** (raw L127): That is, you pick one passage and then you generate the whole answer with it.

- **14:19** (raw L128): RAG token means that every time we are going to reweight the passage at every token

- **14:24** (raw L129): of the answer, so you do not fix a passage for the entire answer generation.

- **14:32** (raw L130): Let's go a little bit deeper here.

- **14:34** (raw L131): So once you have this kind of retriever and generator, we need to train this architecture.

- **14:40** (raw L132): This is actually done in a joint training fashion, where we jointly train the retriever and generator to really just minimize the negative log-likelihood here.

- **14:51** (raw L133): This should be very familiar to many of you.

- **14:55** (raw L134): Basically, you have a ground truth answer, and then you have a generated answer. We are going to see whether they match. That's the key idea here.

- **15:02** (raw L135): Now let's go a little bit deeper into how retriever is learned and how to even represent a retriever and generator.

- **15:13** (raw L136): So in the classic RAG fashion, the retriever is a dense passage retriever here, DPR.

- **15:23** (raw L137): We basically, are going to use two BERT encoders here. BERT was used frequently earlier days.

- **15:31** (raw L138): So basically, what it does is that we are going to pass the passage and question to different BERT encoder here so we get a query encoder.

- **15:43** (raw L139): We also get a document encoder. And then we look at the inner product of those two vectors.

- **15:51** (raw L140): This is basically the score we are going to use to rank documents.

- **15:57** (raw L141): Those passage vectors, they can be computed at once and then stored in index. So this often is an offline.

- **16:05** (raw L142): So at query time, we only encode the question and then run this MIPS search to get the top-K.

- **16:14** (raw L143): So basically, the document part is what we can actually process offline.

- **16:20** (raw L144): Then this exponential basically just turns the score into a distribution over different retrieved passages here.

- **16:28** (raw L145): And then that's what some on the right slice is about. The generator part.

- **16:35** (raw L146): Again, this is a design choice. You can actually try different type of setups.

- **16:40** (raw L147): I'm going to use BERT which is an earlier encoder-decoder architecture as an illustration here.

- **16:46** (raw L148): But you can use any kind of sequence to sequence model here. The input is very simple.

- **16:53** (raw L149): We basically concatenate the question and then retrieve the pathogen, and then we feed them into the encoder.

- **16:59** (raw L150): And then we let the decoder write the answer one token at each time. There is no special architecture for retrieval.

- **17:08** (raw L151): And then the retrieve the passage is just an extra text in the context.

- **17:14** (raw L152): And this is also why RAG can easily transfer it to modern LLMs, where we do the same thing just with a prompt.

- **17:24** (raw L153): So let's look at some of the RAG performance. Again, this is a little bit more earlier days.

- **17:30** (raw L154): Today, I think model performance on those data sets are much higher.

- **17:36** (raw L155): There were like two or four data sets that we use frequently.

- **17:41** (raw L156): Natural questions is from Google, TriviaQA, WebQuestions, and Curated Trec here.

- **17:48** (raw L157): You can see that compared to just simple DPR or the earlier algorithm, RAG-based fashion actually lead to a lot of boost here.

- **18:00** (raw L158): When you also give the output to humans to let humans read for the answers from RAG

- **18:06** (raw L159): versus from earlier BERT or other systems, which one is better?

- **18:11** (raw L160): And you can see that from a factuality or specificity perspective, RAG is really the better most of the time.

- **18:20** (raw L161): So I think it basically points out the key contribution of RAG.

- **18:25** (raw L162): That is, it literally does better grounding compared to a lot of the systems we have because the retrieved content is really doing the work for us.

- **18:37** (raw L163): So what I just went through is a very classic first RAG paper.

- **18:42** (raw L164): And RAG actually has evolved significantly in the last few years.

- **18:49** (raw L165): The very left side is the naive RAG fashion, where you can see user query, documents.

- **18:55** (raw L166): We do index, we do retrieval, and then we can query the model to answer it.

- **19:01** (raw L167): You can also add some kind of components there to make RAG more sophisticated and more powerful.

- **19:08** (raw L168): In the middle column, you can see that pre retrieval, you can actually do something like query routing or query rerouting-- query expansion.

- **19:19** (raw L169): You can actually provide a lot of rich context for your query to make it easily processable.

- **19:26** (raw L170): And then post the retrieval, you can also do-- maybe you tried a different approach to do the retrieval. So maybe you want to combine them. You want to rerank them.

- **19:34** (raw L171): You want to summarize them. You want to fuse them together.

- **19:37** (raw L172): So there are a lot of techniques you can actually introduce to make RAG better.

- **19:44** (raw L173): I think more recently, this more modular RAG on the right part actually goes one step further.

- **19:53** (raw L174): It breaks everything into modules, search, routing, rewrite, rerank, memory, and fusion.

- **20:00** (raw L175): And then you can compose them into patterns such as retrieve and then read or iterative retrieve and then read.

- **20:09** (raw L176): So this is just what we have today.

- **20:12** (raw L177): I think you can do a lot of design choices on top of those different components.

- **20:18** (raw L178): Before we move to the specific index, any quick question here?

- **20:23** (raw L180): For this library showing that RAG performing better than the other models, when something like that is proposed for the first time, they also think of how much faster or slower it is to get that result?

- **20:33** (raw L181): Yeah, great question.

- **20:35** (raw L182): The question is, in addition to performance comparison, do we have any benchmarking of speed and memory and even cost?

- **20:44** (raw L183): So in later in this lecture, I will mention some of the different components in terms of latency and others when we compare those methods.

- **20:53** (raw L184): I do think this is a very key difference.

- **20:56** (raw L185): This is why when I was talking about, like, for the document index, this is something we can actually process offline.

- **21:03** (raw L186): When we have more of encoders that I'm going to talk about, you will see that some of them you can actually pre-compute them.

- **21:10** (raw L187): Some of the other like BERT encoders, you really cannot pre-compute them because you need to put the context and document in the same matrix and then do attention mechanism.

- **21:21** (raw L188): So this is going to be a big consideration as we move along.

- **21:27** (raw L189): We're using API models like say ChatGPT or more frontier models.

- **21:35** (raw L190): Is that already implemented within them?

- **21:38** (raw L191): Or do we need to add on more extra [INAUDIBLE] instructions within the engine?

- **21:46** (raw L192): Yeah.

- **21:47** (raw L193): The question is, for modern models, are we going to still do RAG explicitly? Or is it already built in with them?

- **21:56** (raw L194): So the answer is RAG as a principle, it can always work even for frontier models.

- **22:04** (raw L195): Let me give you one example.

- **22:05** (raw L196): Let's say you [INAUDIBLE] a company, and the company is for specific financial services.

- **22:10** (raw L197): All the data, all the specific database are just not public online.

- **22:14** (raw L198): So in that situation, it's really hard for the model to know everything.

- **22:18** (raw L199): Then when you use the model there, you can give them access to certain local database.

- **22:24** (raw L200): In this way, RAG still applies there, and you can use any kind of frontier models here in this perspective.

- **22:32** (raw L201): I think if it's really just about the general internet search, I think since GPT-4, many of the models already support that.

- **22:40** (raw L202): So if you're asking a question of what's the weather today in [INAUDIBLE], it actually can go fetch some of the existing database and answer you the question.

- **22:53** (raw L203): OK, maybe last question.

- **22:55** (raw L204): I'm wondering the retriever inside RAG, do we still use BERT behind the scenes as a model approach, or we're having better options?

- **23:06** (raw L205): Yeah.

- **23:07** (raw L206): So I will go detailed in terms of different approach of how we encode it.

- **23:13** (raw L207): So I use BERT as one example here, but we all know that the field has changed dramatically. BERT now is viewed as very historical.

- **23:22** (raw L208): So we are going to move to more modern methods just in a few slides. OK, I'm going to continue.

- **23:31** (raw L210): I always love the questions. Now, I want to go one layer deeper. This is actually a technique called indexing.

- **23:39** (raw L211): Basically, when you want to do retrieval, you need to have the unit where you can provide embeddings for the unit.

- **23:46** (raw L212): And then how do we make sure that each trunk here carries enough context to be found?

- **23:54** (raw L213): So going back to what makes a good retrieval. So still embedding is very popular.

- **24:01** (raw L214): If you think about static word examples such as Word2Vec or GloVe, which we covered at CS224N, here you are going to get embedding for each word, for each token.

- **24:15** (raw L215): You can also get a contextual embedding, such as [INAUDIBLE] BERT. You can also use different architecture here.

- **24:21** (raw L216): Basically, this token representation is going to take care of the context.

- **24:26** (raw L217): So if you have a word, like a bank, in this contextual fashion, you are going to encode the financial connotation versus-- bank on its own may have different meanings.

- **24:41** (raw L218): You can also use the passage as a unit here. You can do sentence BERT. You can do DPR that I mentioned earlier.

- **24:48** (raw L219): You can also try different architecture here. Then the unit here is not a word. It's not a token.

- **24:54** (raw L220): It's actually a segment of text. You can also have multi-modal information here.

- **25:02** (raw L221): For example, CLIP.

- **25:03** (raw L222): This actually provides both encodings for text and image tokens.

- **25:09** (raw L223): Here you put a text and image into the shared space.

- **25:14** (raw L224): You can also go towards multi-modal, where you have both audio, image, and text.

- **25:21** (raw L225): So this is just one specific example. We can also go a bit deeper, graph.

- **25:28** (raw L226): You can have node to vector, like node2vec.

- **25:31** (raw L227): You can have different graphic neural network-- graph neural network encoder here, GNN.

- **25:37** (raw L228): And then your embedding is going to capture the node information or the relation between different node.

- **25:45** (raw L229): This page is just to show you that the reason why RAG or a lot of the design principles behind the RAG

- **25:51** (raw L230): are still powerful is because they do apply to a lot of tasks, as we will see in the next 10 minutes.

- **26:01** (raw L231): One thing that I do want to mention here is that in order to make the retrieval good, in addition to have a good embedding representation per chunk, you also need a similarity metric.

- **26:14** (raw L232): In general, people just use cosine or inner product here, and the simple approach actually work very well.

- **26:23** (raw L233): So now let's think about the chunking process here. This is a basic unit in retrieval.

- **26:29** (raw L234): And you can imagine, if I have a really, really long document, how can I segment them into different pieces?

- **26:37** (raw L235): The first approach is very simple, let's just do a fixed size segmentation. You can just segment it based on size.

- **26:44** (raw L236): I'm going to have 100 to 500 tokens per segment.

- **26:48** (raw L237): If the segment is very small, then the vector does not have enough context.

- **26:53** (raw L238): If the segment is very large, then a vector may carry or average many, many topics. That's also not good.

- **27:02** (raw L239): So we want something in the middle and that in the middle needs to be well configured.

- **27:08** (raw L240): You may also want to think about that, OK, if I have this segment and that segment, how should I preserve information shared between them?

- **27:17** (raw L241): This is a technique called overlap.

- **27:19** (raw L242): In general, we are going to have 10% to 20% of the tokens overlap, so those two intervals will have some overlap with each other.

- **27:29** (raw L243): In this way, we can actually preserve some of the context or sentence boundary information.

- **27:36** (raw L244): Beyond that, you can also do some kind of semantic segmentation, where you can just be like, I'm going to just use this one sentence as one unit or this one paragraph as one unit.

- **27:47** (raw L245): Those are different design choices.

- **27:50** (raw L246): Beyond that, you can also do something even more sophisticated.

- **27:54** (raw L247): For example, people do this context-enriched chunking, where each segment actually carry additional metadata

- **28:02** (raw L248): or summaries from this particular segment. Today, you can also get our LLMs to help.

- **28:10** (raw L249): This is what we call AI-driven dynamic trunking. You can use LLMs to detect natural break points.

- **28:18** (raw L250): So in this way, you get something that's very, very semantically meaningful.

- **28:24** (raw L251): Let me show you one example here just to see how it really works. Let's say you are curious about the grading and the deadline.

- **28:33** (raw L252): And then on my screen, this is the example. Grading the project milestone is due week 6. This is actually raw information.

- **28:40** (raw L253): Check out our website for correct information.

- **28:43** (raw L254): So if you are going to only do fixed-size trunking, this is actually what you have.

- **28:47** (raw L255): You will just have these different segments of the original document.

- **28:53** (raw L256): If you do fixed-size with overlap, you will see that some of those information are actually overlap with each other.

- **29:01** (raw L257): This is a low-level representation behind the scene.

- **29:04** (raw L258): And then if you want to do semantic segmentation just based on headings of our website, then you get the entire block here.

- **29:13** (raw L259): So this example is just to illustrate that different segmentation technique actually matters when it comes to this very low-level representation for your retrieval unit.

- **29:24** (raw L260): If you are paying attention to the field, actually one of the widely used technique today is called contextual retrieval.

- **29:35** (raw L262): So if you read this query, what was the revenue growth for ACME Corp in Q2 2023?

- **29:43** (raw L263): And this is actually the perfect segment we are going to find from the corpus.

- **29:47** (raw L264): But if you read this result, this is actually not a very intuitive because which company-- is this the company here?

- **29:57** (raw L265): Which quarter are we talking about? This segment does not really carry much information.

- **30:04** (raw L266): Our query actually asks for this specific company, specific culture, specific year, and all of those information are just not there in my retrieve the content here.

- **30:15** (raw L267): So how about we can actually have a mechanism to put those words back.

- **30:20** (raw L268): So on the right, what if the retrieve the segment for me is actually those words highlighted in yellow here and then followed by the original segment content?

- **30:31** (raw L269): If we can have this, now we have both the company and the timing information in the text.

- **30:38** (raw L270): And then my vector index or my keyword index can now just match with each other. So if we could have this, that's amazing.

- **30:47** (raw L271): How can we achieve that? This is a technique proposed by Anthropic.

- **30:54** (raw L272): So basically, for each segment, we are going to run a prompt over the whole document

- **31:01** (raw L273): and get back around 50 to 100 tokens of the context and then prepend it to the segment themselves.

- **31:11** (raw L274): And then we can index this contextualized segment twice.

- **31:15** (raw L275): First time we'll just run them through an embedding model, where we can get their vector representation.

- **31:22** (raw L276): The other is that we are going to put it into a BM25 here to get their sparse index.

- **31:30** (raw L277): Probably, you noticed that we actually did it twice. Why do we need both of them?

- **31:35** (raw L278): In practice, we actually want to use both because embeddings, in general, give us semantic meaning match.

- **31:42** (raw L279): However, TF-IDF/BM25, despite being a very classic traditional metric, they are actually very, very powerful.

- **31:52** (raw L280): They can help us with exact numbers.

- **31:55** (raw L281): And then you can just take the best of both worlds and then merge them.

- **32:00** (raw L282): One thing I do want to mention, as you can imagine, that is, if you are going to give a prompt

- **32:09** (raw L283): and then to add this additional context, then you basically need to pay a cost per search per segment.

- **32:17** (raw L284): And then this is actually something quite expensive just to think about. Now comes to the exciting moment.

- **32:27** (raw L285): How do you really achieve this kind of context? Well, you write a prompt. And this is actually what it will look like.

- **32:35** (raw L286): You basically tell the model that here is the trunk we want to situate within the whole document.

- **32:42** (raw L287): Please give a short sufficient context to situate this trunk with the overall document. So you basically write a prompt.

- **32:50** (raw L288): And then the LLM actually scan the entire documents, give you a summary of the context. Nothing sophisticated is here.

- **32:59** (raw L289): And I think now you really leverage the overall context. And then you also have the specific segment. You combine both of them.

- **33:07** (raw L290): Now, we are good.

- **33:11** (raw L291): Compared to a lot of the classic approach, researchers show that contextual embeddings actually reduce retrieve failure rate.

- **33:22** (raw L292): So this metric, I'm going to mention it in a few slides later, but they quantify this failed retrieval at 20.

- **33:31** (raw L293): That is, if you look at the top 20 results, how many of them fail?

- **33:37** (raw L294): And then you can see that compared to embedding, contextual embedding, actually drop the error rate from 5.7 to 3.7.

- **33:47** (raw L295): And then this is a combination, the hybrid approach. It also drops from 5 to 2.9.

- **33:54** (raw L296): So it's actually pretty useful.

- **33:59** (raw L297): And also, I think you already noticed that having both embedding, like, [INAUDIBLE] embeddings

- **34:07** (raw L298): and also BM25, the combination of them actually give us much better performance.

- **34:13** (raw L299): So this is about a more of modern approach of doing retrieval.

- **34:19** (raw L300): The last thing that I, or maybe not the last, one of the last thing I'm going to mention here is this technique called the late chunking here.

- **34:29** (raw L301): So let's just look at the picture.

- **34:31** (raw L302): The naive segmentation I talked so far is that you have a long document. And then we segment them into different components.

- **34:39** (raw L303): And then for each component, we are going to get their embeddings. And that's going to be the unit we use for retrieval.

- **34:46** (raw L304): So late chunking was asking, well, if you do this segmentation, you really lose the idea of the entire document?

- **34:55** (raw L305): Because if you take each of them separately, you only get to see the information there.

- **35:00** (raw L306): How can we actually get to know some kind of document level semantics?

- **35:05** (raw L307): So then you can do this late chunking, where later literally means that we do the segmentation later in the process.

- **35:13** (raw L308): We got the LLM document. And we are going to pass it to any embedding model. And then you already get a rich embedding information.

- **35:23** (raw L309): And then on top of that, we are going to do segmentation.

- **35:26** (raw L310): In this way, the segments actually carry some document level information.

- **35:32** (raw L311): So this is why you get a richer information from this kind of segmentation.

- **35:38** (raw L312): Just to quickly show you, I think if you look at the naive versus late chunking here,

- **35:45** (raw L313): you definitely see much better performance from this kind of document-level enrichment.

- **35:52** (raw L314): One thing that I'm going to point out is if you notice this trend here,

- **35:59** (raw L315): so the improvement from late trunking is actually the largest when your chunk size is small.

- **36:07** (raw L316): This makes sense because if the size, the segment size is already very big, then this late trunking is not going to add a lot of information.

- **36:17** (raw L317): If the size is very small, then this embedding from the document is going to bring in a lot of value.

- **36:24** (raw L318): So this is something to think about from a practical perspective. Now let's go a step further.

- **36:32** (raw L320): This is actually a very interesting topic, even just for a very specific component called indexing.

- **36:40** (raw L321): Well, we all learned data structures or algorithms. So far it's very sequential. We just cut them into smaller pieces.

- **36:48** (raw L322): What if we can actually make them more hierarchical, tree-based? We can leverage very nice properties of structures.

- **36:58** (raw L323): So this is actually a research from Stanford called the RAPTOR here.

- **37:03** (raw L324): Basically, what we are going to do is that for questions whose answer is spread across the document, a single segment may not be very helpful.

- **37:14** (raw L325): So how about we actually take a hierarchical approach here? We can build a tree, bottom-up. First, we will embed each segment.

- **37:23** (raw L326): And then we can cluster them. We summarize them.

- **37:26** (raw L327): And we can then just embed the summaries and repeat until we have a root, like a tree here.

- **37:35** (raw L328): And then at the query time, we just retrieve across all levels. And a detailed question may match the leaf node.

- **37:43** (raw L329): And then a higher level thematic semantical question will match summary node that's one layer up.

- **37:54** (raw L330): If you read a specific example here. Let's see for Cinderella. We have two questions. What is the central theme of the story?

- **38:02** (raw L331): And how did she find a happy ending?

- **38:05** (raw L332): So if you read these arrows here, DPR, you can see that it only retrieves those specific leaf node here.

- **38:13** (raw L333): But then in the RPATOR example, it actually-- the boxes we highlighted actually

- **38:19** (raw L334): find those higher level box to represent the information, especially for the second question, how did she find the happy ending?

- **38:27** (raw L335): I think you need to figure out who is she, what is the happy ending, et cetera. So that requires multiple layers of semantic processing.

- **38:38** (raw L336): If you follow this kind of data structure, we now talk about sequence. We talk about tree.

- **38:45** (raw L337): Let's go a step further into graph.

- **38:48** (raw L338): So you can also think about how to really make sure that we really leverage this high-level information,

- **38:56** (raw L339): since some questions are not about one specific paragraph or even not one document.

- **39:04** (raw L340): They need to be synthesized across many documents. No specific trunk or segment will give you that answer.

- **39:12** (raw L341): So then what if we can actually build a knowledge graph first?

- **39:17** (raw L342): At indexing time, we just segment the documents, ask LLMs to get all the entities and then the relationship between them.

- **39:25** (raw L343): We can then connect them into a graph.

- **39:27** (raw L344): So now you can actually do graph clustering, different community detection algorithm here.

- **39:33** (raw L345): At query time, we do not search segments.

- **39:38** (raw L346): We are going to ask each community, each cluster summary to answer the question and then merge those partial answers into a global answer.

- **39:47** (raw L347): So this is actually how you could do graph rank. To summarize, this is the last page here.

- **39:56** (raw L348): In terms of graph rank, I think, the reason why this is powerful is because you can really index across rich modalities.

- **40:05** (raw L349): Not only text, image, you can even apply that to biology structures,

- **40:12** (raw L350): molecules, social network, citation network, knowledge graph.

- **40:17** (raw L351): So this is why the design principle behind the RAG can be really, really generalizable.

- **40:24** (raw L352): OK, I think there was a question. Yeah.

- **40:27** (raw L354): So with these more complex structures, where we're not actually comparing against every chunk,

- **40:34** (raw L355): does it get harder to answer some questions that are really specific because it's not actually looking at the level that actually is encoding the information?

- **40:42** (raw L356): Does that makes sense? Yeah.

- **40:43** (raw L357): So the question is about why we need this very sophisticated segmentation approach.

- **40:50** (raw L358): The reason is that if you think about the very earlier chunky segmentation, they are very localized.

- **40:58** (raw L359): They do not take care of the broader document information. This is why we want a contextual retrieval.

- **41:04** (raw L360): And then sometimes, you may also need to know multiple segments in order to derive the answer.

- **41:12** (raw L361): This is why we need to put them into a tree structure so that we can get some higher level.

- **41:18** (raw L362): Graph means that maybe it's not even within the same document.

- **41:22** (raw L363): You probably need like 10 documents to figure out how the public perceive a specific topic.

- **41:28** (raw L364): For question like that, you want to really look over many different documents. It's more from a community perspective.

- **41:35** (raw L365): This is why you want to actually maybe segments them based on some kind of themes, topics, and then do this kind of question-answering with that.

- **41:45** (raw L366): So as we go more and more sophisticated, it's actually designed to answer more higher level questions rather than exact answer match.

- **41:56** (raw L367): However, you can imagine, going back to some of the earlier questions, different chunking algorithm also carry with cost.

- **42:03** (raw L368): This is why today, if you think about the commercial or a lot of the large scale QA systems,

- **42:11** (raw L369): they still prefer some of the earlier techniques that I mentioned, since it's very fast. It covers majority of the questions we have.

- **42:20** (raw L370): Yes?

- **42:21** (raw L371): During the query time, how do you choose which [INAUDIBLE] need to take into the question, or are all of the [INAUDIBLE]?

- **42:29** (raw L372): Yeah.

- **42:29** (raw L373): So this is, again, think about it from-- the question is, how do we choose which community to focus?

- **42:36** (raw L374): Again, this is going to be a design choice. You can define a relevant score here.

- **42:42** (raw L375): If my question is which sport should I look at this weekend, or which game should I look at?

- **42:48** (raw L376): And then you may want to fetch those clusters that talk about the sports, talk about games, et cetera.

- **42:55** (raw L377): So you can define some kind of relevancy estimation and use that.

- **42:59** (raw L378): And then instead of only looking at the one cluster output, you can actually aggregate partial answers from multiple clusters to answer your question.

- **43:09** (raw L379): [INAUDIBLE] retrieval, you need to use L1 to append the context. So here, how important is the quality of the LLM?

- **43:18** (raw L380): So if you're using a very cheap LLM, does that affect the quality a lot? Yeah.

- **43:24** (raw L381): The question is, is a choice of LLM sensitive to the setup here? And how should we think about that?

- **43:32** (raw L382): So the LLM definitely needs to be somewhat capable, but it does not need to be state of art.

- **43:38** (raw L383): You are going to do a parental analysis in terms of the accuracy of the retrieval, the quality of the retrieval, and then the cost of LLMs or the speed of LLMs.

- **43:48** (raw L384): And then you make a design choice based on that.

- **43:51** (raw L385): In general, the LLM people use here are quite, I would say small, capable, rather than a very large commercial API based models.

- **44:01** (raw L386): Yes?

- **44:02** (raw L387): So I'm wondering, is there an office where it goes back to the original source ground truth?

- **44:11** (raw L388): Because I imagine, like during the whole processing, there might be errors, and errors would be magnified throughout the whole process.

- **44:21** (raw L389): Is there a way to tell [INAUDIBLE] actually is the right thing? Yeah, great question.

- **44:26** (raw L390): So the question is that if you think about a RAG, the design pattern may suffer from compound errors, where the error may cascade along the pipeline.

- **44:36** (raw L391): And then if we made a wrong, let's say, retrieval in the first place, there's no way you are going to get a good answer in the end.

- **44:43** (raw L392): So this is actually one of the limitations of the RAG approach.

- **44:47** (raw L393): As we move more towards agenetic RAG, we will add some additional components, such as self-reflection or critique,

- **44:56** (raw L394): et cetera So we'll add some additional components to make sure we do not suffer from that. But in practice, this is still a concern.

- **45:04** (raw L395): OK, I will continue. So we now finish chunking, which is a very exciting topic actually.

- **45:13** (raw L396): Now, we are going to a little bit higher level to the vector search here.

- **45:18** (raw L398): So if you think about the top-K selection for RAG, you are provided with a query vector, and you want to get the top-K segments.

- **45:28** (raw L399): You can definitely do an exact search.

- **45:30** (raw L400): This is going to be a very brute force process, where if you have N documents and then d dimension, your complexity is all O Nd here.

- **45:41** (raw L401): N is, in general, I don't know, millions of records.

- **45:45** (raw L402): So it's going to be very, very expensive if you do exact search. Again, you can actually use approximate algorithm here.

- **45:55** (raw L403): People use Approximate Nearest Neighbor like ANN here. You treat a little bit record with a lot of speed.

- **46:02** (raw L404): So we do not need to search everything. We only need to search for a small region.

- **46:09** (raw L405): Different techniques have been proposed, such as IVF here.

- **46:13** (raw L406): You basically cluster the index, and you only do search probe in a nearest neighbor region.

- **46:21** (raw L407): You can also do quantization here. You can compress each vector into a quantized version.

- **46:28** (raw L408): So it's going to be a much shorter code. You reduce the dimension of d here.

- **46:33** (raw L409): One approach I'm going to show you here is called HNSW, Hierarchical Navigable Small World.

- **46:42** (raw L410): This is actually one of the widely used approach.

- **46:45** (raw L411): I will share the high-level idea here, but I'm happy to talk about the details.

- **46:50** (raw L412): So what this does is that since it's really hard to do exact search, what if we arrange the information at different layers?

- **47:01** (raw L413): So different layers.

- **47:03** (raw L414): First, all vectors we have will be in layer 0, so they are all at the bottom.

- **47:08** (raw L415): As you move a little bit higher level, you have fewer and fewer samples.

- **47:14** (raw L416): So when we do search, we actually search from the top here. And then you can greet the hope towards the query.

- **47:22** (raw L417): If you cannot find the answer, let's see, at layer 2, you go to layer 1. If you cannot find the answer here, you go to layer 0.

- **47:29** (raw L418): And at each layer, you are just doing a nearest neighbor search.

- **47:33** (raw L419): So this hierarchical representation enable us to do very fast.

- **47:38** (raw L420): I think here like all N hops here log N, sorry. This is the HNSW.

- **47:46** (raw L421): If you are curious, OK, how is this actually constructed? I recommend that you read the algorithm yourself.

- **47:54** (raw L422): It's actually a very interesting random algorithm here.

- **47:58** (raw L423): You basically insert a vector at each time, and then you pick its top layer at random.

- **48:04** (raw L424): Most node will stay at layer 0, and then few node will reach the top.

- **48:09** (raw L425): And then you basically link it at each layer, the nearest neighbors and then the heuristic link across to another cluster

- **48:18** (raw L426): so that the gradient walk across those different layers can happen.

- **48:22** (raw L427): And then you do not trap a specific node in a specific layer. So you can basically construct a layered representation.

- **48:29** (raw L428): And then when you do the search, you go from the top layer to middle layer to the bottom layer.

- **48:36** (raw L429): So this actually concludes our indexing. This is, again, a very specific component behind the RAG.

- **48:45** (raw L431): And then I'm now going to go towards retrieval.

- **48:49** (raw L432): This is actually a component that answers a lot of the questions about why we need a DPR.

- **48:56** (raw L433): Do we still need a BERT? What are some kind of other choices here? So first, let's talk about different type of retrievers.

- **49:05** (raw L434): I already mentioned those terms. You already see DPR. You can do sentence vectors.

- **49:11** (raw L435): You can also do word-overlap, BM25. You can use neural systems. You can use LLMs.

- **49:18** (raw L436): Those are just like a different type of retrievers we can have. So let's look at the BM25.

- **49:26** (raw L437): This is, again, the most widely used approach. Very, very classic.

- **49:31** (raw L438): It's from 1990s, and it's still the baseline that every retriever paper reports today.

- **49:38** (raw L439): I'm going to show you the results. This is literally a TF-IDF-ish setup. So nothing is very sophisticated here.

- **49:48** (raw L440): We are just going to go through this one-by-one.

- **49:51** (raw L441): So if you read this kind of score, BM25 score here, it's literally two components.

- **49:58** (raw L442): You have IDF, you have the TF here.

- **50:03** (raw L443): So f qi D refers to how often a specific word in the query qi occurs in the document.

- **50:11** (raw L444): And then you do some kind of normalization here.

- **50:14** (raw L445): And then IDF is going to look at how nqi here refers to the docs that contain qi.

- **50:22** (raw L446): So basically, the second piece is just like a term frequency with some kind of length normalization here.

- **50:30** (raw L447): And then with those two terms, we just get to the BM25.

- **50:37** (raw L448): I'm not going to go deep into those different parameter choices here. There are different variants of this.

- **50:44** (raw L449): The good thing about BM25 is that there is no training, no vector, and it's very hard to beat on exact term representation.

- **50:55** (raw L450): So I want to provide you some kind of intuitions because if you look at this, it definitely feels like, OK, this is so complicated.

- **51:04** (raw L451): How did they come up with qi here? What exactly is doing with this kind of IDF?

- **51:10** (raw L452): So instead walk you through with the terms, let's look at some intuitions behind this. So IDF, let's just take them as a whole.

- **51:19** (raw L453): If you read the left side, so the x-axis is a document frequency. That is how often a term occurs in document.

- **51:28** (raw L454): And then the y-axis, we plot the IDF score. So as you can see, BM25 here, this line.

- **51:38** (raw L455): It definitely has two shapes.

- **51:43** (raw L456): So when it is less than 50% of the document, the term has a positive value.

- **51:50** (raw L457): When a term occurs, more than half of the documents it actually receive a negative value. So this is actually what we want.

- **51:57** (raw L458): We want to find the things that's very unique to the query. So this is the intuition behind IDF score here.

- **52:05** (raw L459): The term frequency.

- **52:06** (raw L460): In the earlier thing, you see this big box here refers to term frequency. It has some kind of normalization with k1 here.

- **52:16** (raw L461): So let's just look at what k1 is doing.

- **52:18** (raw L462): If k1 is very small, like 0.5 here, so that's the bottom line, versus k1 is 5,

- **52:25** (raw L463): which is the top line, this literally tells us about the term frequency saturation.

- **52:32** (raw L464): You can see that each term actually starts at 1 here for a single mission.

- **52:38** (raw L465): And then a higher k1 one will give more credits for repeats before it flattens.

- **52:45** (raw L466): Small k1 here is nearly binary, so the word is there or it is not. So if you look at this, it converge very earlier.

- **52:54** (raw L467): It basically quantify is the word there or it did not. So IDF decides which words matters.

- **53:01** (raw L468): And then the saturation actually stops any word from being dominating in the output.

- **53:08** (raw L469): So this is just a very classic, as I mentioned, a very fast approach to process information.

- **53:17** (raw L470): Now, if we go to this DPR stage, Dense Passage Retrieval here.

- **53:22** (raw L471): In the offline, what we do is that for different passages, we pass them through an encoder.

- **53:28** (raw L472): This could be BERT or Roberta or other type of architecture here. You get different vectors.

- **53:35** (raw L473): You store them into your vector index.

- **53:39** (raw L474): During the online fashion, whenever we get a query, we pass it to a query encoder. And then we can do the dot product.

- **53:47** (raw L475): And then you do the top K here. So this is a neural approach.

- **53:52** (raw L476): One thing I do want to mention is that the passage encoder and the query encoder, they are two separate BERT's here.

- **54:00** (raw L477): A quiz you need to answer yourself is which side is expensive? Is it this one or is this one?

- **54:07** (raw L478): When it's done offline, when it's done online.

- **54:11** (raw L479): One minor thing that I do want to mention is that if you want to go deep, you can also see how we train DPR here.

- **54:20** (raw L480): So what we do is that once you get the representation from the question encoder, the passage encoder, we do an inner product similarity here.

- **54:30** (raw L481): And then you can just pass them into a normalization here. So the loss function here is what we call a contrastive loss.

- **54:39** (raw L482): That is, the negative log softmax of the positive retrievals against the negatives.

- **54:45** (raw L483): So that's referred as the p plus here versus p minus. So think about the idea.

- **54:52** (raw L484): The idea is that we want to promote those correct search to be closer.

- **54:59** (raw L485): And then we want to penalize those incorrect or less relevant search.

- **55:05** (raw L486): So one of the key design question here is, where do the negatives come from?

- **55:11** (raw L487): I think you can use the other passages in the same batch since you do batch processing, which-- this

- **55:18** (raw L488): is what we call in-batch negative, or you can use BM25 hard negatives.

- **55:24** (raw L489): That is, the passage that matches the questions words but do not contain the answer. So you give it a really hard negative here.

- **55:33** (raw L490): And those hard negatives are what teach the model to go beyond just word overlap.

- **55:39** (raw L491): So you can see that the right line here, this shows how the gradient updates both encoders.

- **55:46** (raw L493): So this is the architecture behind the DPR. I'm going to show you more equations.

- **55:52** (raw L494): But they literally means how we do the evaluation, since some people may get confused as we have so many, many different metrics whenever it comes to RAG.

- **56:04** (raw L495): Let's start with a very simple one, hit@k.

- **56:08** (raw L496): Again, as the name mentions, it basically means that if I look at the top key positions, is that content relevant or not?

- **56:17** (raw L497): So you basically use this index function and then look at whether the passage is relevant or not.

- **56:26** (raw L498): And then you do a normalization. So this is very straightforward, hit@k.

- **56:30** (raw L499): Failed@k. Again, same. You just look at, is this relevant?

- **56:38** (raw L500): Or is this not? This is the metric we mentioned earlier for context retrieval. And it basically complements hit@k here.

- **56:46** (raw L501): A much more common metric, but look a little bit scary, but let's unpack them.

- **56:57** (raw L502): So this is called the NDCG@k.

- **57:00** (raw L503): And then in order to understand this, let's look at the DCG here.

- **57:06** (raw L504): It basically means that for the current list, if I look at the top K passages, this is relevance.

- **57:14** (raw L505): And then you basically discount them by their rank position.

- **57:18** (raw L506): So you basically get how relevant they are with regard to their ranking.

- **57:23** (raw L507): So this gives you a more accurate description of the relevance.

- **57:28** (raw L508): And then since you have ground truth, the IDCG here refers to, if you look at your ground truth

- **57:34** (raw L509): retrieval and then give them the relevant score and ranking, what is the ideal situation? And then you do a normalization here to refer to the outcome.

- **57:44** (raw L510): So again, NASA is really new. We are just trying to walk through the metrics here.

- **57:52** (raw L511): I have two more metrics before we finish. So the next one is called a MRR here.

- **57:59** (raw L512): This is also a widely used metric.

- **58:02** (raw L513): So you literally just going to look at the rank of the specific first relevant query, and then where is the rank.

- **58:10** (raw L514): And then you do the average across all queries. Recalk@k is also intuitive.

- **58:17** (raw L515): If you look at the top retrieved content, did we find those in the top K. And then across all the relevant passage we have for that query.

- **58:29** (raw L516): So this is a lot of the metrics. You may encounter some of those in your implementation.

- **58:36** (raw L517): With those contexts, now let's look at the results. So DPR is also a very powerful technique.

- **58:45** (raw L518): When researchers compared with BM25, you can see that it actually outperforms 4 out of 5 data sets.

- **58:54** (raw L519): This is the met-- I think-- yes, so here the contrastive loss is actually trained with two parts.

- **59:03** (raw L520): The in impact negative, as I mentioned, as well as BM25 hard negatives. So this is a trained DPR.

- **59:10** (raw L521): And you can see the results compared to BM25 and then the combination of both of them.

- **59:18** (raw L522): So single here refers to training the DPR only using individual data set.

- **59:24** (raw L523): And then multi means that you are going to combine different data sets to train the DPR. Two more interesting things that I want to highlight.

- **59:33** (raw L524): So on this figure, you can see that the top K accuracy, how it evolve over different training sites here.

- **59:43** (raw L525): It turns out that only 1,000 annotated pairs. You can actually train a DPR much better than BM25 here.

- **59:53** (raw L526): And then, again, more training examples help. So you see this higher line here.

- **59:59** (raw L527): With no extra pre-training, DPR with 1,000 or 2000 ORQA pairs

- **01:00:08** (raw L528): actually beats like a REALM, which is a earlier system from Google that trains the entire pipeline end-to-end.

- **01:00:15** (raw L529): So this is indeed a very, very powerful technique.

- **01:00:18** (raw L530): So last thing that I want to mention here related to this kind of retrieval.

- **01:00:26** (raw L531): The two approach that I mentioned to you so far, BM25.

- **01:00:32** (raw L532): They cannot handle semantic paraphrase-ish scenarios.

- **01:00:37** (raw L533): And then DPR, they will miss very exact match, such as specific code numbers, product IDs, et cetera.

- **01:00:47** (raw L534): The reality is that we want to take the best of both worlds. So what if we can do a hybrid search.

- **01:00:54** (raw L535): We can run both retrievers and then fuse them through their rank list.

- **01:01:01** (raw L536): And then one technique that you will come across is called the reciprocal rank function.

- **01:01:08** (raw L537): It gives you an approach to merge positions instead of raw scores because the score of ranking actually cannot be combined easily.

- **01:01:17** (raw L538): So we are going to think about how to merge positions here.

- **01:01:22** (raw L539): So again, this approach, know per corpus tuning and works with any number of retrievers.

- **01:01:30** (raw L540): I'll stop here in case there are any questions.

- **01:01:34** (raw L541): In this slide that you showed where you're doing a dot product between the query vector and the position vectors to retrieve the top K passages, what is the result?

- **01:01:44** (raw L542): Is it the index of those passages? Yeah.

- **01:01:47** (raw L543): So usually, you look at the index of those passages, but use the index to get their actual embeddings.

- **01:01:55** (raw L544): A lot of the embeddings for each segments, passage are already processed offline.

- **01:02:00** (raw L545): So you use the index to get their embeddings and then do the inner product there.

- **01:02:04** (raw L546): Any other questions here?

- **01:02:10** (raw L547): I think those are a lot of the metrics, but they literally are more from an illustrative perspective.

- **01:02:15** (raw L548): So you can use them to understand tables and results.

- **01:02:20** (raw L549): If there is no more question, I'm going to go a little bit deeper here in terms of encoder.

- **01:02:28** (raw L550): So this lecture literally contains everything you need to know about the retrieval. So it really contains many, many different components.

- **01:02:38** (raw L552): So I would really divide a lot of the representation process into two parts.

- **01:02:45** (raw L553): First, you can have what we call a bi-encorder. You query and passage. They are encoded separately.

- **01:02:53** (raw L554): You can also think about what if we could have a cross-encoder?

- **01:02:57** (raw L555): That is, instead of these two separate encoders for my query, for my passage, I'm going to do this cross-encoder.

- **01:03:05** (raw L556): The query and passage go through the model together and we do full attention across both, and then we use the results to do some further processing.

- **01:03:16** (raw L557): Similarly to late trunking, we also have late interaction here. And this page is actually very important.

- **01:03:23** (raw L558): So I want to decompose it a little bit.

- **01:03:26** (raw L559): So the very left side, this is you have a query, you have a document. You do information processing of them separately.

- **01:03:34** (raw L560): And then you look at their inner product. Now, think about what may go wrong in the process.

- **01:03:41** (raw L561): Second is that I'm going to maintain a big matrix here, query and document. And then I process everything together.

- **01:03:50** (raw L562): Third is that what if I just concatenate the query and document together, pass it through a transformer or any network, and do it together?

- **01:04:00** (raw L563): The last one is I pass the query through a network-- I pass the document through a network,

- **01:04:07** (raw L564): and then I do some inner product there in an interesting way, and then I got an output.

- **01:04:15** (raw L565): So now think about what are the pros and cons of each setup? Anyone want to give it a try?

- **01:04:23** (raw L566): Yes. [INAUDIBLE] small cluster lost.

- **01:04:30** (raw L567): Also, you lost your source for the-- but it doesn't care about the [INAUDIBLE] the sequence.

- **01:04:37** (raw L568): [INAUDIBLE]

- **01:04:38** (raw L569): is more complex.

- **01:04:43** (raw L570): It take more time for each query [INAUDIBLE], especially for [INAUDIBLE].

- **01:04:50** (raw L571): Yeah. That's a beautiful answer.

- **01:04:58** (raw L572): So just to repeat. So the left side is actually very fast.

- **01:05:02** (raw L573): Actually, the most complicated one is probability of B and C here, especially for C, since you need to put the document and the query together in the same matrix.

- **01:05:12** (raw L574): And then D is actually somewhere in the middle.

- **01:05:15** (raw L575): One thing you do need to remember is that documents, we have a lot of documents.

- **01:05:20** (raw L576): So documents and representations in general, if we can process them offline, we prefer that. So you also need to think about decoupling of them.

- **01:05:28** (raw L577): So the fashion we have in C, you really cannot pre-compute many of them in advance, versus D and A, you can actually easily just get this blue part pre-processed.

- **01:05:42** (raw L578): And then later you just do a query at inference time and then their product calculation there.

- **01:05:49** (raw L579): So this is actually the key difference here.

- **01:05:52** (raw L580): The later interaction I'm going to mention for this cobalt here refers to that we are going to keep one vector per token, and we will encode the query and the passage still independently.

- **01:06:05** (raw L581): But then we do an interaction only at the scoring time. And then this is actually what we call a maxim here.

- **01:06:13** (raw L582): For each token in the query, we are going to find the token in the document that match this token the most.

- **01:06:22** (raw L583): And then we take that score and we add it across all the query terms. So this is actually the score we used here.

- **01:06:31** (raw L584): Just to zoom in a little bit, so you have both the query encoder, document encoder.

- **01:06:38** (raw L585): The document encoder is something we can process offline.

- **01:06:41** (raw L586): And then each time, we are going to take each specific token, find which token match them best from the document encoder

- **01:06:50** (raw L587): and then do this for every single token there in the query.

- **01:06:56** (raw L588): So again, this is a lot of content to remember.

- **01:07:01** (raw L589): But the high-level idea is that ColBERT actually works pretty well.

- **01:07:07** (raw L590): If you can see that compared to a lot of the approach we mentioned earlier, it's definitely give you much higher number compared to BM25 and a lot of the baselines.

- **01:07:19** (raw L591): On this page, you can also see latency get mentioned here and the different type of recall.

- **01:07:26** (raw L592): To summarize this part. So there are different choices when you build a RAG, especially if your application domain is very diverse.

- **01:07:37** (raw L593): You work with graph data. You work with image data. You work with different documents.

- **01:07:43** (raw L594): A document on social media is going to be very different than a financial document that contains a lot of specific entities.

- **01:07:51** (raw L595): So if you look at this, we need to think about their precompute whether we can do them offline. The query latency.

- **01:08:00** (raw L596): What situations is best for which specific retriever? And then where do they fail or break?

- **01:08:06** (raw L597): And then this table actually give you some summarization based on the empirical results in the two papers we just mentioned.

- **01:08:16** (raw L598): Any quick questions here?

- **01:08:18** (raw L600): If not, we are going to finish up with the agentic RAG.

- **01:08:28** (raw L601): So far, if you look at the RAG that I mentioned, it's a lot probability, models, encoding, index, et cetera.

- **01:08:38** (raw L602): But we have AI and agents right now.

- **01:08:41** (raw L603): So everything so far feels like they are not really have the initiative to do something because the system cannot decide

- **01:08:51** (raw L604): whether to retrieve, what to ask, and when to stop.

- **01:08:57** (raw L605): What if we could actually make retrieval an action that the agent takes. So there will be three decisions they need to make.

- **01:09:04** (raw L606): Retrieval answer directly. Do I need extra information or not? What query to issue if I need to search additional information?

- **01:09:13** (raw L607): Whether the result is good enough that I should stop. So this is more from agenetic perspective to leverage RAG.

- **01:09:21** (raw L608): And I'll share some of the widely used agenetic RAG system here. The first one is called self RAG.

- **01:09:29** (raw L609): So how about we teach one model to retrieve, critique, and then generate here?

- **01:09:35** (raw L610): You can just give them some spatial reflection tokens along with the text.

- **01:09:40** (raw L611): So if you look at this specific example, how did the US states get their names?

- **01:09:47** (raw L612): Step one, we are going to retrieve on demand.

- **01:09:49** (raw L613): The model starts writing and emits a retrieval token here when it decides that it needs evidence to answer your question.

- **01:10:01** (raw L614): Step two here, it actually generates a segment for each retrieved passage in parallel.

- **01:10:08** (raw L615): In step 3, it actually critique each response or each segment. And is the passage relevant?

- **01:10:16** (raw L616): Is a segment supported? You ask a lot of questions here. It then ranks the segments and keeps the best.

- **01:10:23** (raw L617): So decisions 1 and 3 are actually trained here into a generator itself.

- **01:10:30** (raw L618): The cost is the training pipeline with the critique labeled data. So these are the parts we need to have it writing.

- **01:10:38** (raw L619): So through this process, you basically combine this RAG design principle with a lot of the self-critique, self-reflect natures of agentic systems.

- **01:10:49** (raw L620): CRAG actually push it further or take a very different approach.

- **01:10:56** (raw L621): How about we do not touch the generator and we put an evaluator between the retriever and the generator?

- **01:11:04** (raw L622): This evaluator is going to grade and retrieve the documents and give us a score, a confidence score which map to an action.

- **01:11:13** (raw L623): If the score says this is correct, then we'll keep them. We can still refine them, split them into different parts.

- **01:11:22** (raw L624): If it tells us that this is incorrect, then we need to throw them away, rewrite the query, and search the web again.

- **01:11:29** (raw L625): So there is more like a judge there. If the query is very ambiguous here, then you need to do both.

- **01:11:37** (raw L626): So this design is really like a plug play on any kind of RAG stack we can implement.

- **01:11:45** (raw L627): It answers a decision 3 with a separate very lightweight model.

- **01:11:51** (raw L628): And it does not need to touch the generator at all.

- **01:11:56** (raw L629): So with more and more reasoning capabilities, people are also looking at, can we use R1-ish thinking to improve the search process?

- **01:12:08** (raw L630): So this is a recent work called search-R1.

- **01:12:11** (raw L631): Instead of hand-designing the loop, how about we learned with RL.

- **01:12:17** (raw L632): So this is actually a real trajectory from a search process. The question is, who is older here?

- **01:12:25** (raw L633): And the model thinks, search, read what comes back, and then think again, search again, and eventually answer your question.

- **01:12:34** (raw L634): It actually searched three times and refine the query each time.

- **01:12:39** (raw L635): And then no one needs to write this plan on how the agents should work.

- **01:12:44** (raw L636): So remember the difference between workflow and agents here.

- **01:12:48** (raw L637): So one thing to point out here is that a lot of the passage we are going to retrieve may get chunked here.

- **01:12:57** (raw L638): So the trees that you see here does not actually reflect the detailed process.

- **01:13:05** (raw L639): So how do we train it? We're not going to go deep into PPO and GRPO here.

- **01:13:11** (raw L640): We will have some lectures later this course, but I only want you to look at the architecture and pay attention to the search module.

- **01:13:20** (raw L641): So the entire process here is very similar to a classic PPO or GRPO instance.

- **01:13:27** (raw L642): We only add those two additional components here.

- **01:13:30** (raw L643): So whenever you are going to get a policy, we will do search first. So that's the only component we add there.

- **01:13:39** (raw L644): Nothing else here. So basically, during a rollout, the policy generates text.

- **01:13:44** (raw L645): And every time it will emit a search query, and that hit the search engine.

- **01:13:49** (raw L646): And then the results come back into the context as some information tokens. The reward is going to be very classic as other type of reward.

- **01:13:58** (raw L647): It's only the outcome. Is the final answer correct or not?

- **01:14:03** (raw L648): So this is how you could potentially do it with search R1. The process actually works pretty well.

- **01:14:12** (raw L649): Researchers show that compared to R1, SFT, RAG, search-R1, search-R1 actually have much better performance in the process.

- **01:14:24** (raw L650): So this is actually what we have for the agentic RAG.

- **01:14:28** (raw L651): So RAG as a design principle, you can actually use it in many, many settings.

- **01:14:33** (raw L653): This is why when agenetic systems come out, we can still use similar principle here.

- **01:14:40** (raw L654): The last two minutes, I'm going to show you some kind of failure mode here. This actually goes back to some of the question asked earlier.

- **01:14:49** (raw L655): RAG is powerful. Some people would say that a RAG is out of date today.

- **01:14:54** (raw L656): Others would say that it's really hard to anticipate what may go wrong with RAG. So here we break them into three parts.

- **01:15:03** (raw L657): The retrieval part, how rag would fail?

- **01:15:06** (raw L658): You can imagine maybe it didn't catch the right evidence, maybe the embedding, the offline documents we have are just so out of date.

- **01:15:15** (raw L659): Maybe the search actually look at some content which we should not look at.

- **01:15:22** (raw L660): So all of those questions may happen at the retrieval side. From a reader side, there may be lost in the middle.

- **01:15:31** (raw L661): Models may get distracted. Evidence we may conflict with each other.

- **01:15:36** (raw L662): That is, when RAG go outside to fetch evidence, they actually get two evidence. They do not agree with each other.

- **01:15:44** (raw L663): So how should we think about that?

- **01:15:46** (raw L664): From a loop, like retriever generator-perspective, there may be compound errors.

- **01:15:53** (raw L665): That is some mistake happened earlier may affect later decisions.

- **01:16:00** (raw L666): There may even be prompt injections in the search process.

- **01:16:05** (raw L667): What if bad actors actually added something to your search documents and then really attack your entire pipeline?

- **01:16:13** (raw L668): So those are all the issues we can or we are going to mention about RAG later.

- **01:16:19** (raw L669): With that, this is all what we are going to cover for today's class. Thank you all and happy to take more questions.
