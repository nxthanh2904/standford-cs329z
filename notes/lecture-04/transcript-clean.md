# Transcript tách định dạng — lecture-04

Giữ nguyên lời ASR, chưa nghe/hiệu đính audio; không sửa tên riêng bằng suy đoán. Dòng là số dòng raw từ 1. Chỉ bỏ nhãn thời gian lặp và tiêu đề giao diện.

**00:00 · dòng 3** Today, our topic is going to be around tool use.

**00:09 · dòng 4** With that, let's go to our content today.

**00:13 · dòng 5** First, I'm going to wrap up a RAG that we covered last week in five minutes.

**00:18 · dòng 6** And then we are going to move towards tool use, particularly around the why we need to consider tool use for agents, what are tools,

**00:28 · dòng 7** and how to get models to learn what type of tool to use.

**00:34 · dòng 8** And then how can we actually scale to many, many different types of tools we have?

**00:39 · dòng 9** We'll then shift from how to teach model to do it, to how to have a standard that people can use

**00:46 · dòng 10** different type of tools, from a standard interface aspect, where we'll cover REST, function calling, and MCP.

**00:55 · dòng 11** The last part of this lecture will cover many different type of function call and tool use datasets and evaluations.

**01:03 · dòng 12** So hopefully, by the end of this lecture, you'll understand why we need the tools, how models learn to call them, and how tools are exposed

**01:12 · dòng 13** through standard interface and how tool use as validated.

**01:17 · dòng 14** So with that, coming back to what we were talking about last week. So I talk about the RAG.

**01:25 · dòng 15** RAG is more from a design principle perspective, where in the process of answering a question or working on a task,

**01:35 · dòng 16** we can actually do retrieval and then use those retrieved content to better facilitate the current task. So that's RAG.

**01:43 · dòng 17** And in addition to many of the algorithms we have learned, I want you all to pay attention to issues with RAG, because this is where RAG actually fails.

**01:54 · dòng 18** On the retrieval side, as we mentioned, maybe agents actually access some information which they should not have access to.

**02:04 · dòng 19** So that's called the permission leak.

**02:06 · dòng 20** On the reader side, there is this phenomenon called lost in the middle, which I will cover in the next few pages.

**02:13 · dòng 21** Distraction-- agents get distracted by very similar but irrelevant content.

**02:19 · dòng 22** The real world also has a lot of conflicting knowledge, so agents may fetch information that covers different aspects.

**02:29 · dòng 23** For queries such as, "is drinking milk good for my health," you may get articles that talk about the benefits.

**02:36 · dòng 24** There are also a lot of articles talk about drawbacks.

**02:40 · dòng 25** So how would an agent actually takes care of this conflicting evidence is actually a big challenge.

**02:47 · dòng 26** On the loop side, so if you think about the RAG, it's like retrieve and then read and then generate.

**02:53 · dòng 27** So this is actually a compounding system.

**02:57 · dòng 28** Some of the errors or mistakes agents made earlier may also lead to issues in the later stage.

**03:05 · dòng 29** And then more importantly, we will cover this detail later this quarter is around the prompt injection.

**03:12 · dòng 30** That is, what if bad actors actually decided to inject something negative or malicious in the retrieved documents.

**03:22 · dòng 31** And this actually will destroy or influence your RAG system.

**03:27 · dòng 32** So I want to go deep into one part here called the lost in the middle, which is actually a very big issue RAG used to suffer from.

**03:38 · dòng 33** So let's get started. So this is a very simple setup.

**03:44 · dòng 34** If you read this example, the prompt basically says that, let's write a high-quality answer for the given question using only the provided the search results.

**03:54 · dòng 35** And then what we are going to do is that we give you many document here-- Document 1, Document 2, Document 3.

**04:01 · dòng 36** And then the question is supposed to read all this content and then retrieve the right document and then do the question answering.

**04:10 · dòng 37** So here, you can see that Document 2 is correct, as I bolded them here.

**04:15 · dòng 38** So the question now is, if this is how we do it, why don't we just give a question answering system a lot of documents?

**04:25 · dòng 39** We can literally give the internet here, if the context window permits.

**04:31 · dòng 40** And also what happens if we have instead of three, but many, many, many documents?

**04:37 · dòng 41** And also, what if the position of the correct document is not 2?

**04:42 · dòng 42** It's actually 13, 43, or just like somewhere in the sequence? Would that change the RAG results?

**04:52 · dòng 43** So the answer is yes. And this is a very classic "lost in the middle" results.

**04:59 · dòng 44** So if you look at this trend, many of them is more this kind of U-shape, where

**05:06 · dòng 45** if the correct document is in the top or in the most recent or the last position of your sequence, models are very likely to use them well.

**05:17 · dòng 46** But if the correct document is somewhere in the middle of the sequence, you actually get worse performance here.

**05:26 · dòng 47** So this is actually very surprising.

**05:28 · dòng 48** This is also what we call a position bias when we think about RAG. In the bottom, I show you some numbers.

**05:35 · dòng 49** So basically, without the RAG, you just do closed book QA, GPT-3-Turbo here got a results like 56%.

**05:45 · dòng 50** And then if you could give them the relevant document, you can actually boost this number to 88%, which is pretty high. This is why RAG is useful.

**05:54 · dòng 51** But then if you look at it in the middle part, we actually really just degrade to even without search.

**06:02 · dòng 52** So this is quite surprising.

**06:04 · dòng 53** And the correct answer is actually in the context, but models actually ignore it.

**06:14 · dòng 54** So this is the very classic "lost in the middle" phenomenon.

**06:21 · dòng 55** So the same paper, but I'm going to instead of thinking about the positions, let's look at how many documents we can retrieve and how does that affect the results.

**06:31 · dòng 56** So the yellow line here is the system the authors build, that is, how often the answer is somewhere in the retrieved set.

**06:41 · dòng 57** And you can see that it slowly grows to about 90% at around 50 documents here.

**06:49 · dòng 58** And I think the other lines here are reader accuracy.

**06:53 · dòng 59** Most of the reader actually saturates after 10 to 20 documents, and around like 50% to 60% here.

**07:01 · dòng 60** And some even go down here.

**07:04 · dòng 61** So the gap between the yellow and the rest the evidence that models actually cannot use.

**07:10 · dòng 62** So more retrieved documents do not mean better results.

**07:15 · dòng 63** So you need to pick this carefully and then rerank, et cetera.

**07:20 · dòng 64** So all of this is trying to share with you that even for an algorithm or design principle as simple as RAG,

**07:28 · dòng 65** it may suffer from certain issues, such as "lost in the middle" or such as they cannot actually use all the retrieved documents there.

**07:40 · dòng 66** If we go this a little bit deeper, the reason why people like RAG is earlier days, as model hallucinates, we want the evidence, we want citations.

**07:52 · dòng 67** If they tell us that coffee is not good for our health, they may need to give us the article that supports that.

**07:59 · dòng 68** This is a mechanism called a citation.

**08:02 · dòng 69** And this is actually an earlier approach to deal with hallucination.

**08:06 · dòng 70** But the interesting part here is that because citation is also generated by LLMs, citation itself can also be hallucinated.

**08:17 · dòng 71** That is, you were supposed to get a citation to support your answer, but your citation itself is also wrong.

**08:26 · dòng 72** This is why you probably have heard of the lawyer situation, where they use LLMs to write a court case where they

**08:34 · dòng 73** were presented with very convincing instance, but it turned out to be a hallucination.

**08:42 · dòng 74** If you quantify this from a rigorous perspective, on my screen, those two tables actually are from the original "lost in the middle" paper.

**08:53 · dòng 75** And they actually look at the different search engines, Bing, Perplexity, and YouChat here, if you

**09:01 · dòng 76** look at the perceived utility from users, from a 1 to 5, it's actually pretty high-- 4.5, 4.48.

**09:09 · dòng 77** So users think of the results from RAG as of high quality and fluent.

**09:17 · dòng 78** If you look at the citation correctness here, so the left side is the citation precision and the right side is citation recall.

**09:26 · dòng 79** So this is a number from 1 to 100.

**09:29 · dòng 80** You can see that while the precision is only 75, which means that the other 25, other 1/4 is actually fake

**09:39 · dòng 81** or hallucinated content, which means that if you get four references there, one of them is wrong.

**09:46 · dòng 82** And same if you look at the recall. This is also pretty low here.

**09:52 · dòng 83** And I think that this actually reveals a big issue of a lot of the RAG that is even if we can get the right content,

**10:00 · dòng 84** the generation may still indicates issues.

**10:06 · dòng 85** This is also a phenomena that I want to connect with research community.

**10:10 · dòng 86** So LLM citations and hallucinations is actually a big topic.

**10:16 · dòng 87** Last year, a team was looking at NeurIPS, which is a big machine learning conference.

**10:22 · dòng 88** A lot of the papers getting accepted there, and they check how many of those papers actually contain hallucinated citations.

**10:33 · dòng 89** And it turns out that there was at least 100 new hallucinations in Europe's proceedings.

**10:39 · dòng 90** And this is the paper many of us read to get to know algorithms, to know a field. But we start to see this.

**10:47 · dòng 91** Not only with research papers, we also start to see this hallucination of citations in student research project and the course project.

**10:56 · dòng 92** So make sure whatever you submit represents your standard and quality.

**11:02 · dòng 93** This year, ICLR conference, which I served as a program chair, we also encounter a lot of hallucinated reference.

**11:11 · dòng 94** So as a result, there was a conference-level action to do desk reject based on hallucinated reference.

**11:20 · dòng 95** So all of this is just to let you know that those content may look very authoritative, may have a citation or link,

**11:28 · dòng 96** but it's a little bit unclear whether they are correct.

**11:34 · dòng 97** So the last piece of information I want to present here, because this is a really neat algorithm, it's called a "Needle in a Haystack" here.

**11:43 · dòng 98** So if you look at this figure, the x-axis is actually the context length.

**11:49 · dòng 99** So here, it ranges from 1 to 200K context. The model being tested here is a very earlier model, Claude 2.1.

**11:59 · dòng 100** And then you can see on the y-axis, imagine we have one correct fact, just one correct fact in a long document.

**12:10 · dòng 101** And then what if we are going to vary the document length along the x-axis, where the facts actually sits somewhere in the middle.

**12:18 · dòng 102** And then we can ask for that from a QA perspective.

**12:22 · dòng 103** A good RAG system is supposed to read all the documents and tell me the correct answer.

**12:29 · dòng 104** And then I think the interesting thing happens is that as the context gets longer, you can see that, first from a color perspective, we seem to have more red color here.

**12:40 · dòng 105** Red means the model got it wrong. Green means that the model gets the results.

**12:45 · dòng 106** And then you can see that shorter context here are almost green. As the context gets long, red spreads.

**12:53 · dòng 107** And most of those actually focus on the top or the middle here. The bottom seems to be pretty good.

**13:00 · dòng 108** That is, as long as the correct answer is what I just read, then I can get it right.

**13:06 · dòng 109** But if it happens several documents away from me, I cannot get it right.

**13:13 · dòng 110** So this is actually very surprising because for the first time, we see that despite that the model can handle a 200K

**13:22 · dòng 111** token context, it cannot reliably use it.

**13:28 · dòng 112** So if we do the same kind of "needle in a haystack" test with GPT-4, this is actually a very performative model.

**13:38 · dòng 113** And here the context window is 128K here.

**13:42 · dòng 114** So first, we see that seems great because the color we see here is mostly green here.

**13:49 · dòng 115** But you also see that there are some kind degrade here, especially around 73K, we start to see some kind of red or yellow color here.

**14:02 · dòng 116** And if you look at this box that we highlighted, I think most of those facts, they are around like 10% to 15% during that range.

**14:13 · dòng 117** And same story as before, the facts at the top and the bottom survive.

**14:19 · dòng 118** But then the middle at the longer context is actually where this kind of RAG systems fail.

**14:25 · dòng 119** So it is the same story-- lost in the middle. So this is a quick overview of many of the issues with RAG.

**14:35 · dòng 120** Despite that, I think it's still a very cool design principle because it gives model the capability to use external knowledge that's not memorized by the model.

**14:46 · dòng 122** So still a very good principle for us to think about when building agents.

**14:51 · dòng 123** Any quick questions before we move to tool use?

**14:56 · dòng 124** Sorry, I might have missed it, but is there any intuition for why that happens?

**15:02 · dòng 125** Yes. So I think there are several reasons if you think about this.

**15:12 · dòng 126** First is that, if you think about it from an attention

**15:18 · dòng 127** perspective, especially when some information is

**15:27 · dòng 128** in an earlier stage of the sequence, it's just a little bit harder to take care of this kind of long-range dependency.

**15:34 · dòng 129** Second, I think, is that this seems to be an artifact or position bias that we have observed

**15:41 · dòng 130** that maybe when there are a lot of information, just as shortcuts that humans may make, we tend to put a lot of attention

**15:50 · dòng 131** on what happened yesterday, but tend to forget what happened earlier last week. So you seem to observe this.

**15:58 · dòng 132** And I think that this is indeed an indication that models cannot actually reliably use the context.

**16:05 · dòng 133** We will see more and more of those when we go to the memory component as well. Yes?

**16:13 · dòng 134** If you want to retrieve external knowledge, is there any alternative route? Or you have to use RAG?

**16:21 · dòng 135** I didn't hear your first sentence. If you have to?

**16:24 · dòng 136** If you have to use external knowledge, is there any alternative? Yes. So this is what I was trying to summarize.

**16:32 · dòng 137** So I showed you an artifact or an issue with RAG. But that does not mean that a RAG is not good on its own.

**16:40 · dòng 138** So I think as an overall general principle, especially if you have external knowledge doing a retrieval fact sheet, this is actually one type of tool use as well.

**16:49 · dòng 139** So retrieval itself is also a tool use. So it's still a very powerful approach.

**16:55 · dòng 140** And when you need external data, I would still recommend that to go ahead with RAG.

**17:00 · dòng 141** However, just as large language model being a very interesting technology, there are promise of it.

**17:07 · dòng 142** There are also issues that we need to pay attention to.

**17:10 · dòng 143** So what I would recommend is that for your task, you go ahead with RAG, and then you do a lot of the ablations

**17:16 · dòng 144** or just like validity check just to make sure that, OK, I do not suffer from this.

**17:22 · dòng 145** And this seems to be not only correct, but also I'm not influenced by this kind of precision bias,

**17:29 · dòng 146** or in the process all the retrieved content are secure, and there is no bad actors injection of bad content.

**17:40 · dòng 147** OK, with that, let's continue. So we need to talk about tools.

**17:46 · dòng 148** And as I just mentioned, retrieval is also one type of tool use. Before that, I want to give you more examples of earlier days.

**17:56 · dòng 149** This is, again, around the GPT-4 stage.

**17:59 · dòng 150** So at that time, if you ask questions such as, "Who is the current president of United States?" the model will be like, I don't know.

**18:09 · dòng 151** If you ask them what's the day of the week, is it today?

**18:13 · dòng 152** It cannot help you answer that despite that, they can solve very hard math problems.

**18:19 · dòng 153** Something interesting occurred, that is, as Professor Yejin Choi mentioned in her talk, when it comes to multiplication, so here,

**18:29 · dòng 154** let's just ask GPT-4 a very simple question-- multiply 999 by 867.

**18:36 · dòng 155** And then you get an answer here, but it's not correct.

**18:42 · dòng 156** So overall, you start to notice that it's so interesting.

**18:47 · dòng 157** It's very capable technology, but then their accuracy for multiplication is only 59% accuracy.

**18:55 · dòng 158** Their performance on ME or other kind of score is probably much higher than this.

**19:01 · dòng 159** If you argue like, OK, maybe GPT-4 was not a very capable, this figure is using o1, which is a pretty strong reasoning model that's supposed to be much smarter and capable with math.

**19:14 · dòng 160** So let's do the same task.

**19:16 · dòng 161** But then you also see this trend-- when we increase the number of digits in the multiplication, even when it's only like 4, you start to observe that things start to get red here.

**19:29 · dòng 162** Red means failure.

**19:32 · dòng 163** So you see that we start to have worse and worse performance in multiplication. Multiplication is not a hard task.

**19:40 · dòng 164** As long as you learn how to do A times B, usually humans can actually do the generalization to multiple digits easily.

**19:49 · dòng 165** But this seems to be an issue with earlier models. And this trend is actually very general.

**19:57 · dòng 166** Like here on my screen, similar bag, you see that not only for multiplication, for puzzles,

**20:05 · dòng 167** like solving puzzles or even doing dynamic programming, as the situation gets more complex, model performance starts to get worse.

**20:15 · dòng 168** That is, maybe models only know how to solve easy problems, not harder problems.

**20:21 · dòng 169** This is not a bug in one particular model.

**20:24 · dòng 170** And I think the pattern here is that those models seem pretty good when the problem is small, and then

**20:31 · dòng 171** the accuracy actually drop as the number of steps that needs to be used to actually grow here.

**20:39 · dòng 172** So this is actually maybe a component that, what if we can actually delegate that to something else? Because the model seems still capable.

**20:49 · dòng 173** They just cannot handle very complicated task. This actually leads me to the introduction of tools here.

**20:59 · dòng 175** So here I summarize why LLMs on its own is actually not good enough, and why we actually need tool use.

**21:07 · dòng 176** First, as I showed you, for this relatively longer sequence multiplication, models seem to struggle.

**21:16 · dòng 177** And this is true with multi-step logic deduction, exact or very verifiable settings.

**21:23 · dòng 178** The other thing related to what's the weather today in Palo Alto, if the model didn't see that in the training corpus, it's really hard for them to get them right.

**21:35 · dòng 179** So you can imagine that the long-tail effects or post-cutoff events or private, preparatory, or external data, models seem to struggle with it.

**21:49 · dòng 180** The other thing is that model seems to do well with text, code, math.

**21:56 · dòng 181** But we also have a lot of API database, like non-language interface. We also have the physical world.

**22:04 · dòng 182** We may also have some kind of live states that we want to get out of.

**22:11 · dòng 183** So this is actually what agents can do for you.

**22:14 · dòng 184** If they cannot do like three digits by three digits, maybe we can give them a calculator here.

**22:21 · dòng 185** If they cannot write dynamic programming easily, maybe we can get them to write code instead.

**22:28 · dòng 186** We can also give them symbolic solvers, verifiers that we have from other research field.

**22:34 · dòng 187** In terms of content that they never see in the training corpus, we can give them retrieval, RAG, web search.

**22:43 · dòng 188** We can let them access news feed, today's news, live APIs.

**22:48 · dòng 189** They can also do some kind of RAG over a company-specific corpus. This is more like an internal corpus here.

**22:56 · dòng 190** For a lot of non-language interface, maybe we can enable agents to use function calls, APIs, MCPs.

**23:05 · dòng 191** They can use browsers. They can work with robots, et cetera.

**23:10 · dòng 192** So this is why having tool use is going to really enable agents to do a lot on top of LLMs.

**23:19 · dòng 193** I think in earlier days, there was a lot of debate on what really defines an agent, what is agenetic system and what is not.

**23:27 · dòng 194** And one big factor is actually whether the system knows how to use tools.

**23:33 · dòng 195** And this is actually a really big differentiator there. So what are tools?

**23:40 · dòng 196** We do not need a formal definition here, but just to separate this with a lot of the real-world tools we

**23:49 · dòng 197** have, such as a car, here we are talking about a large language model tool use.

**23:56 · dòng 198** You can view them as a function interface to a computer program that runs externally to the LLM,

**24:04 · dòng 199** where the LLM actually generates the function calls and inputs parameters, arguments, in order to use the tool.

**24:12 · dòng 200** This is probably a little bit abstract, and I want to mention two words here, first, "external."

**24:20 · dòng 201** For a lot of the tool use, the model does not need to do the task themselves.

**24:25 · dòng 202** It only needs to write down the tool use arguments, and then some external program will do it.

**24:33 · dòng 203** So this is why it's external. We will see some of the examples later.

**24:38 · dòng 204** The second word that I want to highlight here is "function interface." So a lot of the tools we are going to see is not like, OK, here's a car.

**24:47 · dòng 205** What we are going to see is that it's a text string with a name, with a signature, with some kind of parameters or arguments.

**24:54 · dòng 206** So this is actually what we want the models to learn to use.

**24:58 · dòng 207** It's actually a very interesting setup because LLMs, in general, are trained to deal with text.

**25:06 · dòng 208** So if we could put tool use also in a similar textual format, maybe it would work better.

**25:12 · dòng 209** So on this figure, you can see that one of the tool uses, if we want to know what's the time right now,

**25:20 · dòng 210** they can actually use get_time time to access the real world and figure out that it's 3:00 PM right now.

**25:26 · dòng 211** And then similarly, they can do some calculations.

**25:30 · dòng 212** Instead of doing this very complicated math that's going to fail, it gives it to an external calculator here and then it can get the correct result.

**25:41 · dòng 213** So this table actually gives you a wider range of examples in terms of tool use.

**25:47 · dòng 214** I already talked about knowledge access or computation activities.

**25:52 · dòng 215** They can also interact with the real world, such as get the weather, get the location, look at your calendar, and use your email.

**26:04 · dòng 216** They can deal with non-text modalities such as, maybe they will call image generation tool to generate a meme for your specific task.

**26:16 · dòng 217** Otherwise, you are going to rely on the model themselves to do image generation.

**26:21 · dòng 218** But now you can actually delegate it to external image generation tool.

**26:26 · dòng 219** So the last column here is actually something I think open tool use to a wider range of domains.

**26:35 · dòng 220** Not only this kind of very ready-to-use tools such as calculator or get the weather API, we also have models that we have trained in the past.

**26:47 · dòng 221** We may have really good machine translation systems.

**26:50 · dòng 222** Maybe there's a dictionary that someone maintains, and it's just awesome to explain the meaning of a word in your favorite language.

**26:57 · dòng 223** And then a lot of those external tools or systems, models that we have built, they can also be used as a tool here.

**27:05 · dòng 224** So the definition of tool is actually very broad.

**27:09 · dòng 225** OK, so again, let's look at one last example here before I go deep into tool use.

**27:15 · dòng 226** So our familiar multiplication example here. What is 17,423 times 892?

**27:27 · dòng 227** I do not know the answer, but models also do not. However, they can actually write it down in this format.

**27:35 · dòng 228** So the one that I highlighted here in yellow is actually a specific tool call here.

**27:41 · dòng 229** So you can see that it's not like some other format. It's actually in text.

**27:46 · dòng 230** It uses this specific indicator to let the models know that here, you need to call a calculator here

**27:55 · dòng 231** to calculate this kind of digits multiplication. And the same on the right.

**28:02 · dòng 232** So you can see, "how is the weather today?" It's actually pretty hot.

**28:06 · dòng 233** And then the model is going to call check_weather and then look at some external dashboard or database.

**28:13 · dòng 234** And then tells us that, oh, it's sunny today. So this is how they do the tool call.

**28:18 · dòng 235** And then internally, it's all these kind of arguments or a string here.

**28:25 · dòng 236** So before we talk about how to really enable models to learn how to use tools, any questions so far?

**28:36 · dòng 237** So maybe a decade ago, we had all these interface definition languages and all the distributed objects stuff all about type checking in order to make sure that we could get an interface call right.

**28:48 · dòng 238** And it seems like all your examples were strings. So now we've blown away type checking.

**28:55 · dòng 239** And now we're to semantic questions. So how do you deal with versioning of the semantics?

**29:01 · dòng 240** Is that all just both sides have to make it right? It doesn't seem like it's caller makes right. Doesn't seem like it's callee makes right.

**29:09 · dòng 241** How do you deal with that? Yeah, great question.

**29:12 · dòng 242** So we will briefly hint about that when we come to the standard interface as well. The short answer is that models suffer from that.

**29:21 · dòng 243** So you can imagine, because you rely on AI to generate a string with that specified input, arguments, functions, things like that, it's

**29:30 · dòng 244** very likely since they can already hallucinate citations, they can also hallucinate that stream, which means that if you're going to do external type check and things like that, they fail.

**29:40 · dòng 245** So this is actually a big failure of tool use, which we are going to cover later. Yeah?

**29:46 · dòng 246** So when it calls a function, will also be possible that itself will write Python code and then creates this tool itself?

**29:55 · dòng 247** Or how does it? Yeah, so good question.

**29:59 · dòng 248** In case I didn't hear you clearly, I think you are asking whether the models actually can come up with tools themselves on the fly. The answer is yes.

**30:07 · dòng 249** So in addition to a lot of the widely used tools that I'm going to share, you can also imagine if the model is intelligent enough,

**30:16 · dòng 250** they realize that in order to do this task, it will be much easier if I generate an interface so that I can just do everything on the interface.

**30:24 · dòng 251** Then, that's actually generating the tool on the fly. This is actually very possible. And there has been research showing that.

**30:31 · dòng 252** But again, since it's going to be a new tool, you suffer from all the issues that I talk about, such as hallucinations.

**30:39 · dòng 253** Or maybe this tool is actually not generated by the model, but the model memorized someone else's tool.

**30:45 · dòng 254** And then as a result, it gives it here to you. OK, we are going to continue.

**30:52 · dòng 255** In the next 15 minutes, we are going to learn a little bit of math. So I want to give a warning first.

**30:58 · dòng 257** So the question that I want to share here is, so far I tell you why we need the tools and then what a tool is-- so if you think about it from a model perspective, how does the model know when to use a tool?

**31:13 · dòng 258** How does the model know what kind of tool to use? It feels like a lot of decisions we need to make.

**31:19 · dòng 259** And I think many of us that have learned machine learning, if you figure out that there is a question that we need to decide whether to do it, which tool to use,

**31:29 · dòng 260** this is actually a very classic kind of machine learning question.

**31:33 · dòng 261** So what I'm going to show next is, let's teach models to use tools.

**31:40 · dòng 262** So the title here is literally what I have been saying, that is large language models, they can teach themselves to use tools.

**31:49 · dòng 263** So let's be a little bit slow here.

**31:52 · dòng 264** The system I'm going to share with you is called a Toolformer, earlier from Matlab.

**31:59 · dòng 265** It basically trains large language model to decide which API tool to use, when to use them,

**32:06 · dòng 266** what arguments I'm going to generate to pass, and how to better incorporate those results.

**32:13 · dòng 267** So we have four stages here.

**32:16 · dòng 268** On the right, this is actually what a tool call looked like in earlier days. So I'll just use the shorter example here.

**32:25 · dòng 269** So out of the 14,000 participants, 400 passed the test.

**32:34 · dòng 270** So here, in order for the model to know that the next token is 29%, they actually need to do some calculation.

**32:44 · dòng 271** So what's happening in a hypothetical string is that we now insert this two-argument string here so that the model

**32:54 · dòng 272** knows that here, I need to do a calculation of 400 divided by 1,400 here, which is 0.29.

**33:03 · dòng 273** And then they use the 0.29 as the next token.

**33:06 · dòng 274** And similarly here, if you look at the first one, The New England Journal of Medicine is a registered trademark of?

**33:14 · dòng 275** So at this stage, it feels like good timing for models to use a QA system.

**33:20 · dòng 276** The QA system is going to ask, who is the publisher?

**33:24 · dòng 277** And then you get Massachusetts Medical Society, and then the model generates the MMS here.

**33:31 · dòng 278** So now let's figure out, when should I ask this question? Why is it here, not here?

**33:39 · dòng 279** And then, why is the QA not a translation? So those are the questions we need the models to learn.

**33:47 · dòng 280** So before I talk about what's going to happen, I'll show you that in Toolformer, the first system

**33:53 · dòng 281** that the learn how to use tools, or maybe the first of many systems, actually only work with five tools.

**34:01 · dòng 282** Today, our agents can actually use thousands of tools, but this is actually an earlier idea.

**34:07 · dòng 283** So there was only five systems we provide-- a QA system, a calculator here, a search engine, a translation system, a calendar.

**34:18 · dòng 284** And this is all what we have, only five tools. So now think about a method. So what would be a good training?

**34:27 · dòng 285** I already showed you some of the examples earlier, such as this very slightly different format that are very different than natural language.

**34:38 · dòng 286** But it's also certain type of thing that's related to natural language. So what if we can actually create a dataset?

**34:46 · dòng 287** The dataset is going to be that kind of string that I showed you.

**34:52 · dòng 288** So every real sentence will have some kind of augmented format with API calls.

**34:59 · dòng 289** And then what if we can actually train a model on top of that?

**35:03 · dòng 290** Then at inference stage, my model knows when to generate such tokens, how to parse the results.

**35:12 · dòng 291** So we literally turn that into a learning problem here. On my screen, you probably saw that I showed you this.

**35:20 · dòng 292** This is a very earlier model called the GPT-J here. So we are going to fine-tune a small model.

**35:27 · dòng 293** Now I'm going to show you how we actually decide how to really train this kind of system.

**35:33 · dòng 294** So to take a step back, what I want to have is, I want to have a regular text string,

**35:40 · dòng 295** and I want to insert a few tool calls in this string to make it look like the format I shared earlier.

**35:47 · dòng 296** And then I'm going to train a model on top of that.

**35:50 · dòng 297** In the inference stage, whenever they saw this kind of prefix, they are going to generate a tool call at a certain position.

**35:58 · dòng 298** So this is literally a learning problem. So as I mentioned, there are many steps.

**36:05 · dòng 299** So let's now go a little bit deeper here.

**36:09 · dòng 300** First is a sentence has so many words, like this sentence, "Pittsburgh is known as the Steel City."

**36:16 · dòng 301** So if you need to insert an API call or if you know where to insert the API call, where is actually a design choice.

**36:26 · dòng 302** So we are going to call this magic position i here.

**36:31 · dòng 303** So for any kind of input, we first need to select that position i where, if we insert an API call there, that makes a lot of sense.

**36:41 · dòng 304** So assume we know this. This is actually how we pick where to insert that API call.

**36:48 · dòng 305** And where is actually determined by this probability here, that is pi equals everything so far.

**36:55 · dòng 306** And then the probability of i inserted at API here.

**36:59 · dòng 307** So we basically want to find those positions that can give us the highest probability of inserting an API call. So this is the first step.

**37:08 · dòng 308** Once I decided that, OK, this is the position I want to insert an API call, what should I do next?

**37:15 · dòng 309** I'm going to just sample different API calls I can use here, because once I know the position 3, I could use a QA system.

**37:24 · dòng 310** I could use math, I could use a search engine. I can use many, many choices here. So which call is going to be great?

**37:32 · dòng 311** So here, we will have several candidates of API calls. And then we literally are going to execute those APIs calls.

**37:41 · dòng 312** On the figure here, you can see that one node that I need a QA call here, I got the answer that it's called a Steel City.

**37:49 · dòng 313** And then I execute that and get the answer. So all the execution actually happen externally.

**37:57 · dòng 314** So that's the execution part.

**38:00 · dòng 315** But now imagine, I tried five different APIs, and they all give me some kind of execution outcome.

**38:07 · dòng 316** Which one should I use as my ground truths here? So this is what we call a filtering process.

**38:14 · dòng 317** The process is also very kind of straightforward.

**38:17 · dòng 318** So we are going to make this as a learning problem, as I mentioned. First I'm going to show you the loss function here.

**38:24 · dòng 319** This is a very classic cross entropy loss on the tokens from position i and onwards.

**38:32 · dòng 320** So basically j starts from i, so everything that I'm going to generate from the current token till the end.

**38:40 · dòng 321** One minor thing different from the classic cross entropy is that we also add this weight here.

**38:49 · dòng 322** This basically decays with distance. So tokens right after the call actually count more.

**38:56 · dòng 323** But tokens really further away actually does not count a lot.

**39:02 · dòng 324** So then what this model does to filter this is literally a comparison. So we have Li plus.

**39:10 · dòng 325** This is that we are going to give not only the current prefix but also tool call and the execution output.

**39:18 · dòng 326** So this is a complete package. This is our Li plus. All that manners is like two baselines.

**39:25 · dòng 327** What if I just do not do API call? What's the loss function? What if I did the API call, but I do not have output?

**39:33 · dòng 328** What's the loss function?

**39:35 · dòng 329** And I take whichever is the better and then compare it with my finished tool call loss.

**39:43 · dòng 330** If this is bigger than a threshold, then I'm going to keep this specific API call.

**39:49 · dòng 331** So this is actually what's happening here. Let's look at one example.

**39:56 · dòng 332** So the loss function that I mentioned to you, that weighted decay cross entropy, so let's say we use it to calculate my example

**40:04 · dòng 333** of "Pittsburgh is known by what?" And then the prefix is, "Pittsburgh is known by."

**40:11 · dòng 334** And then let's see, we got "Steel City" from this kind of QA API call.

**40:17 · dòng 335** So the condition A is that I'm not going to do any API call. I will just have this prefix. And then you get your loss, 2.5 here.

**40:26 · dòng 336** If I get the QA call but I didn't give them the answer, this is one of the stronger baseline there.

**40:35 · dòng 337** You can see that my loss is only 2.1.

**40:39 · dòng 338** If I execute this QA API call and also give them the answer, then this gives me a loss of 0.8.

**40:47 · dòng 339** Loss, in general, is lower the better.

**40:49 · dòng 340** So here, if I look at the usefulness of this API call for the current situation, it's actually 1.3.

**40:57 · dòng 341** It seems pretty good. So I'm going to keep QA call as a choice here.

**41:03 · dòng 342** Of course, you can do this for many other API calls and select whichever give you the smallest loss.

**41:12 · dòng 343** You're being very clear, but why, so it's not just a textual comparison?

**41:19 · dòng 344** You're actually executing the call, getting the response.

**41:22 · dòng 345** So if it was caching the answer to these questions, because you don't have any control over what

**41:28 · dòng 346** the server is doing, I guess my question is, how robust will this be?

**41:35 · dòng 347** Because you could easily just get cached answers. Yes. So a few things.

**41:41 · dòng 348** First, you are right that, here, everything would need to be executed by an external system.

**41:47 · dòng 349** And then when they execute that, you fetch back the results. And then you see how good is this fetched-back result. This is what's happening here.

**41:55 · dòng 350** And it's totally plausible that I called this QA server, but the QA server was down, do I get nothing back.

**42:03 · dòng 351** So you just use whatever has been produced here.

**42:06 · dòng 352** Or you give it, but then because your format is wrong or whatever, you didn't get anything.

**42:13 · dòng 353** You get an error or the number is wrong. And then that's also the cost that you would pay here.

**42:18 · dòng 354** So this is why this learning-based approach may not be the best. And we will see the evolution of how things go.

**42:26 · dòng 355** OK, I hope that part is clear, in terms of how they determine where to insert the API call and then how to determine which API call to use.

**42:37 · dòng 356** And overall, if you just look at a more examples, so I gave you the usefulness score that is the loss comparison.

**42:45 · dòng 357** So you can see that the first one, "The WL will be open on Friday, March 10." So actually, they can figure out this with the right API call.

**42:57 · dòng 358** And then the usefulness score of this one versus the last one is not very useful. So you can see the score is pretty low.

**43:03 · dòng 359** So this is actually how you are going to determine whether a particular API call is useful in a position or not.

**43:12 · dòng 360** So Toolformers actually work pretty well when it was first introduced.

**43:16 · dòng 361** So on my screen, you see five different types of tasks-- fact-checking, question answering, math, temporal, multilingual.

**43:25 · dòng 362** You can see that models are doing extremely well, especially like Toolformer is probably like many times smaller than GPT-3.

**43:35 · dòng 363** You can see Toolformer is actually trained on GPT-J here, so it's much smaller than GPT-3.

**43:42 · dòng 364** You can see that at least the Toolformer results on math is just so much better on temporal information, even on fact completion, on multilinguality.

**43:54 · dòng 365** So it's just much better if the model actually knows how to use tools and they can actually outperform a very big model Is this actually how modern agents actually work?

**44:07 · dòng 366** That basically inside of an output token stream, the model decides to switch to a tool?

**44:13 · dòng 367** Or is it more like after one agent turn, the agent decides, OK, I want to use these tools, and another agent turn, it does the output?

**44:20 · dòng 368** Do you understand my question?

**44:22 · dòng 369** Yes, so here the fashion, again, I'm going to show you an evolution of how the agent tool use evolves.

**44:29 · dòng 370** What I'm covering right now is actually like when you generate each token, one of the tokens may trigger the tool use, and then you put that as part of your generation.

**44:39 · dòng 371** So this is the current fashion.

**44:41 · dòng 372** Later when we go to the very agentic systems today, it's more like agents actually decided that OK, I need to use a tool for this particular question.

**44:49 · dòng 373** And then they retrieve one tool.

**44:51 · dòng 374** And maybe it didn't work, and then they go to another tool, et cetera. So you get trees of how agents use tools.

**44:59 · dòng 375** OK, let's continue, since this is a very classical work and people are already eager to ask more questions.

**45:07 · dòng 376** So even for a model like GPT-2 size, with and without Toolformers, the change is actually a lot.

**45:16 · dòng 377** So the blue curve is actually when we have tool former, and then the red is without the tool former. And the dashed line here refers to GPT-3.

**45:24 · dòng 378** So you can see that this is actually a very important design.

**45:30 · dòng 379** Going back to some of the earlier question that is, oh, this is a fashion where the model is generating the next token, and then suddenly we let them to do this kind of tool use.

**45:41 · dòng 380** And apparently, since this has a lot of connection to words, tokens, there was a lot of work talking about, what if we just view tools as words?

**45:52 · dòng 381** And then there's this study called Toolken GPT. So you basically view each tool as a token.

**45:59 · dòng 382** And then you can actually learn an embedding for it.

**46:02 · dòng 383** So whenever, in the generation process, a toolken-- not a token-- a toolken is triggered, large language model will complement the arguments, and then for the tool to execute.

**46:14 · dòng 384** So now we actually really use it in a token-based fashion. So I'll give you a quick example.

**46:21 · dòng 385** It will be very fast here. So imagine you are solving kind of like a math problem here.

**46:27 · dòng 386** And then at this point, the model needs to generate the answer for this math question. And then they decided that I need to use GCD function here.

**46:37 · dòng 387** And then they trigger that. They use the embedding. That embedding get triggered. And then they do this kind of calculation.

**46:44 · dòng 388** So as a result, you can see that there is this reasoning mode. There is this tool mode. There is this kind of plugging-back mode.

**46:52 · dòng 389** We have talked about word embeddings briefly.

**46:58 · dòng 390** So word embedding, the key idea is that, OK, how can I get a dense representation for each word?

**47:05 · dòng 391** So here, we also want to just view toolken as a regular token.

**47:12 · dòng 392** This is a process of how it got triggered. First, you predict a toolken here.

**47:17 · dòng 393** And then once the model see that I need to use the tool, they stop the generation and they're going to switch to something else.

**47:26 · dòng 394** They look at the available tools and to decide which tool I want to use, what is the arguments, the parameter I need to give to my tool.

**47:35 · dòng 395** And then they will give this tool to an external model like in-context learning or others.

**47:41 · dòng 396** And then they get the results, execute that, and then bring the results back. And then it goes back to the original generation.

**47:49 · dòng 397** So you can view this as whenever they realize they need to do a tool called, they pause, they do the tool calculation.

**47:56 · dòng 398** Once they get the results, then they continue. So this is the process of ToolkenGPT.

**48:03 · dòng 399** Very briefly, they do a lot of synthetic data to construct this training corpus.

**48:11 · dòng 400** And then they can actually train the specific toolken embeddings.

**48:18 · dòng 401** This kind of ToolkenGPT also works well.

**48:23 · dòng 402** One thing I do want you to notice is that you see here, I have one hop versus multi-hop here.

**48:30 · dòng 403** Multi-hop means that the agent actually used a sequence of tools. It's not like enough if they only use one.

**48:38 · dòng 404** And then if you look at the numbers, like one hop is 0.7, 0.5, it's pretty high.

**48:43 · dòng 405** But then if it's multi-hops, this is literally like 0.03, 0.09, it's pretty bad.

**48:50 · dòng 406** So this is actually a big challenge earlier for tool use.

**48:53 · dòng 407** That is, if the agent needs to use a sequence of tools, this is actually much harder. OK, I'll stop here.

**49:02 · dòng 409** You all just finish the most math-heavy part of this class. Any questions?

**49:10 · dòng 410** OK. Yes?

**49:11 · dòng 411** Why are multi-hops really bad?

**49:19 · dòng 412** Is it on the inside side problem? Or is it the positional embedding problem?

**49:24 · dòng 413** Yeah, I think there are many reasons of why multi-hop is more challenging.

**49:28 · dòng 414** First is that, if you just view this as each step is a degree of freedom, many steps, you just have so many choices there.

**49:38 · dòng 415** The combination of possible sequences is just huge. This is one.

**49:43 · dòng 416** Second is that I think in a lot of, like when I was talking about how they train the model, they do have some kind of ground truth data.

**49:50 · dòng 417** If you look at ground truth data, a lot of them is actually just like a single tool call.

**49:54 · dòng 418** The reality is that as AI gets better and better, we expect them to do a lot.

**49:59 · dòng 419** And that kind of sequence of tool use is just not a very well represented in the natural world. So that's another thing.

**50:07 · dòng 420** But I think the major reason is just like the search space is huge.

**50:11 · dòng 421** Yes? I wonder, everyday, there are new tools being created.

**50:18 · dòng 422** How does anyone know what are the new tools out there that's not worth training and which ones are better? OK, great question.

**50:27 · dòng 423** We will talk about that in 10 minutes. So I will continue.

**50:31 · dòng 424** So what I shared here is really just how tool call gets introduced to us like two years ago. And then a lot of things have changed.

**50:40 · dòng 425** First is that you probably noticed that in the Toolformer, they only use five tools. But we actually have a lot of tools.

**50:48 · dòng 426** How can we actually scale these to many, many tools here?

**50:53 · dòng 427** The first work that I want to share with you is actually called a ToolLLM. They actually enable AI to use over 16,000 APIs.

**51:04 · dòng 428** The way how they do it is actually very straightforward.

**51:08 · dòng 429** You can also view this as a modern fashion of self-supervised or synthetic data construction.

**51:17 · dòng 430** So what it does is that it first just crawls a lot of APIs, because those are available online. And then they come to ChatGPT.

**51:26 · dòng 431** They ask ChatGPT like, OK, here's is the tool used.

**51:30 · dòng 432** Pretend that you are a user asking for something that would trigger this tool call. Give me the input and output.

**51:36 · dòng 433** So they actually work with AI with LLMs to generate this kind of synthetic data.

**51:42 · dòng 434** Once they generate this kind of input request and which kind of tools to potentially use,

**51:49 · dòng 435** they can then ask ChatGPT again, OK, now pretend you have this question, and you may want to use these kind of tools, just try to solve it.

**52:00 · dòng 436** Then the ChatGPT is going to use this tool to solve it. And if it didn't succeed, try a different tool, et cetera.

**52:07 · dòng 437** So there is actually traces of how AI solve this kind of complicated user query.

**52:14 · dòng 438** OK, so that's actually the dataset called the ToolBench.

**52:20 · dòng 439** This is literally a self or machine-constructed datasets where we use AI to simulate user queries.

**52:28 · dòng 440** We use AI to solve how to do it.

**52:31 · dòng 441** Now you have a ChatGPT-ish solution trees of how to do tool use.

**52:38 · dòng 442** Well, then we can do distillation.

**52:40 · dòng 443** We take Llama, which is an earlier model from Meta, and then we will just do SFT on these ChatGPT reasoning traces.

**52:49 · dòng 444** We can then have a pretty capable ToolLlama that knows how to do tool call.

**52:56 · dòng 445** OK, so this is a key idea of ToolLLMs.

**53:00 · dòng 446** And then at inference stage, what the model does is that they get an instruction from the user, they look for different APIs, then

**53:10 · dòng 447** they give it to the ToolLlama, and the ToolLlama will produce the final answer. So this is actually how it works.

**53:17 · dòng 448** This is a constructed dataset to give them over 16,000 APIs.

**53:24 · dòng 449** Yeah?

**53:26 · dòng 450** If you want to train a smaller model in my domain, where I give this to the frontier models like,

**53:34 · dòng 451** OK, do this task, and then they give me an output, and I want to generate a training set. Yeah.

**53:40 · dòng 452** Now they've currently disabled a thinking trace because of distillation.

**53:44 · dòng 453** Can I make it such that the model generates all the tools that it's used so I can solve the problem and I can be able to use that to train my much more smaller model

**53:53 · dòng 454** that will be not the same size, but on par with the ability of the much bigger model?

**54:01 · dòng 455** What are your ideas on how to do this? OK, so this kind of distillation.

**54:09 · dòng 456** So first I want to make a claim that this is not the classic, like Jeff Hinton-ish knowledge distillation.

**54:15 · dòng 457** This is a new wave of distillation, where we have a very capable model.

**54:20 · dòng 458** And if we know their reasoning traces or if we know how they solve the problems, we can actually do SFT to enable a much smaller model to have similar capabilities here.

**54:34 · dòng 459** If you pay attention to news, you actually see a lot of discussions about distillation these days between different frontier model providers.

**54:43 · dòng 460** Going back here, so I know this may seem like, oh, wow, is this even possible?

**54:51 · dòng 461** The data seems not a very high quality or reliable or whatever.

**54:57 · dòng 462** The reality is that you can actually do this kind of synthetic data generation, where you pretend a user is going to ask some question that may involve this set of tools.

**55:07 · dòng 463** So then ChatGPT can help you write such a question, because this is a very clear task.

**55:13 · dòng 464** Now the tool ask them for their reasoning traces, but ask them to do a specific task.

**55:18 · dòng 465** Once they did that, and then you frame it as, OK, now this is a question, you may could use this set of tools, how would you solve it?

**55:26 · dòng 466** Again, the "how" is actually a process. They are going to describe I'm going to do this and do that.

**55:32 · dòng 467** Still, we are not touching the internal reasoning traces, so slightly different here.

**55:38 · dòng 468** And then once you have this kind of synthetic data your training set, you can train a much smaller model on top of that.

**55:47 · dòng 469** You don't just ask for the output, which they saw in a folder somewhere, but then also ask them for how they actually generate? Exactly.

**55:55 · dòng 470** So you can use that in your query. OK.

**55:57 · dòng 471** Yeah, so you basically use them to do very specific user instruct task.

**56:02 · dòng 472** And then maybe you need a multiple steps to construct a training set. OK, I'm going to continue. So this is about the ToolLLMs.

**56:11 · dòng 474** And then one thing actually occur in this process.

**56:14 · dòng 475** So this is again even at the GPT-4, more recent Claude stage, if you want the model to help you with speech-to-text, they need to call certain type of models to do this.

**56:26 · dòng 476** And then on the left side, you can see that here a particular model, they call from Torch Hub is actually ASR and the source equals local.

**56:36 · dòng 477** Those two are actually wrong. It does not exist.

**56:39 · dòng 478** So the model actually hallucinates certain type of parameters in the process. In the middle, Claude was also trying to do the same task.

**56:49 · dòng 479** And then they said that, OK, you are going to use translation here.

**56:52 · dòng 480** The user want to speech-to-text, so it actually calls a translation module here, which is the wrong library. So the model actually used the wrong API here.

**57:02 · dòng 481** Especially when they are so similar to each other, this is where issues may occur.

**57:06 · dòng 482** And then what you really want is actually speech-to-text going to Torch Hub and load this particular transcribe model here.

**57:16 · dòng 483** So now, how could we really teach models to use a lot of those tools and especially have a way to quantify hallucination in the process?

**57:25 · dòng 484** So far, we haven't talked anything about how to quantify hallucination in tool use. It's only correct or incorrect.

**57:33 · dòng 485** But is there a way for us to even do this?

**57:36 · dòng 486** So Gorilla is actually a system from Berkeley where they are trying to connect LLMs with a lot of APIs.

**57:44 · dòng 487** By a lot, I mean 1,600 here, which is actually 10 times smaller than ToolLLM.

**57:51 · dòng 488** So what they do is very similar to the construction I just mentioned. You are going to scan a lot of the APIs.

**58:01 · dòng 489** So here, they actually focus on a lot of the modern AI tool use-- HuggingFace, The Model Hub, PyTorch Hub, or the TensorFlow Hub.

**58:11 · dòng 490** And then they get a lot of API calls in JSON format.

**58:15 · dòng 491** And then they use GPT-4 to generate a synthetic instruction data.

**58:20 · dòng 492** So here's a query, here's what kind of tool you should use, et cetera.

**58:25 · dòng 493** On top of this synthetic data, just like how I mentioned with ToolLLMs, they are going to train a model.

**58:32 · dòng 494** But the training here may not always be trivial, because if you only train the model with correct docs in the prompt, then

**58:41 · dòng 495** the model only learns to copy whatever it's given, and wrong doc actually will lead to the wrong call.

**58:49 · dòng 496** So the way how they deal with it is to do this kind of retrieval aware training, where they introduce both correct and incorrect retrieval

**58:58 · dòng 497** during the instruction fine-tuning process, with the goal that this kind of setup will teach the model to first recognize what is correct,

**59:07 · dòng 498** what is incorrect retrieval, and then do a lot of the generation on top of that.

**59:12 · dòng 499** So at the inference stage, like here, let's say you can do a zero-shot inference.

**59:17 · dòng 500** If the user says that, "I want to see some cats dancing," the model is going to look at all the available API database,

**59:26 · dòng 501** and decide that, OK, I can actually call Stable Diffusion pipeline here.

**59:31 · dòng 502** And then you call Stable Diffusion by giving them this query. And then you get a specific result. And then Gorilla actually return it.

**59:40 · dòng 503** And then from a user side, what you see is only these execution results. Everything that I just described are just in the middle.

**59:48 · dòng 504** Today, that "in the middle" just means a lot of tokens, a lot of costs are produced.

**59:57 · dòng 505** So how would you evaluate an API call?

**01:00:00 · dòng 506** If you are going to do string matching, it's going to be very strict, very hard because those two calls, like here, it's actually very detailed.

**01:00:08 · dòng 507** Like 1.1 version is very different than 10.1, et cetera.

**01:00:14 · dòng 508** So what this work produced is that we can actually pass the generated call into a syntax tree.

**01:00:23 · dòng 509** For many of us, when we learn programming earlier days, or compute a graph, you can actually turn many of them into a graph representation here.

**01:00:32 · dòng 510** So on the left, this is actually a syntax tree of what we have here for this particular API call.

**01:00:40 · dòng 511** And then we are going to check whether this is a subtree of the tree that we are going to build from a real API database.

**01:00:49 · dòng 512** So if it match, then at least it means that this is a valid API call.

**01:00:57 · dòng 513** So you also get some other numbers.

**01:01:00 · dòng 514** First if, the subtree does not match, then you know that the model probably hallucinated the API that does not exist in my database.

**01:01:09 · dòng 515** So it gives you a very intuitive idea.

**01:01:11 · dòng 516** Or maybe it match, but it gives you a wrong node or something like that. Then that's an error.

**01:01:19 · dòng 517** You know that this is an error, not a hallucination.

**01:01:24 · dòng 518** To show you the results, first, definitely they are better than a lot of the baselines they compare. What I want you to see is actually this figure.

**01:01:33 · dòng 519** So the zero-shot here, you can see that if we quantify hallucination of API call versus accuracy on a parental analysis figure here,

**01:01:44 · dòng 520** Gorilla, because of this AST-based setup, they're actually having a much lower hallucination

**01:01:53 · dòng 521** and a much higher accuracy compared to many of the other models.

**01:01:57 · dòng 522** So this is actually one way to teach models to use certain types of tools. So now I actually shared a lot.

**01:02:05 · dòng 523** Those are actually four classic learning frameworks to think about how to let models use tools.

**01:02:12 · dòng 524** And then again, take many steps back.

**01:02:16 · dòng 525** This is again like a learning approach, which means that we want models to know what kind of API to use,

**01:02:23 · dòng 526** where to use, what type of things to use, and they need to know how to fetch back the results.

**01:02:30 · dòng 527** So this is actually a very different thinking.

**01:02:35 · dòng 528** But the issue here is that if, let's say, as some of the questions asked earlier, like today, different APIs and the tools come out every day.

**01:02:45 · dòng 529** Whenever someone introduces a new API, if you train the model before, now you need to retrain your model. This is actually very costly.

**01:02:52 · dòng 530** Or you need to retrain your word embedding, which is not going to be very flexible as well.

**01:02:58 · dòng 531** So what if instead of training the model, we are going to change how those tools are described so that any model can actually use them at runtime.

**01:03:12 · dòng 532** That is, I'm not going to get my model to know what kind of things to use as an intrinsic capability.

**01:03:19 · dòng 533** I'm going to make sure those tools are specified in some kind of universal format,

**01:03:26 · dòng 534** so that as long as I can have a conversation with the tool, I know what kind of tool to use, what functions they have, et cetera.

**01:03:33 · dòng 535** So this is what I'm going to share next.

**01:03:36 · dòng 536** That is it's actually not from a learning perspective, but more from an industry or an easy-to-use perspective.

**01:03:43 · dòng 537** This is what we call standard interface.

**01:03:48 · dòng 538** So just to recap what I have said, why we need a standard interface.

**01:03:54 · dòng 539** What I have covered so far is, we are changing the model to fit the tools.

**01:04:01 · dòng 540** And then basically, every new API means that we need to do another training.

**01:04:05 · dòng 541** But now what I want to share is that, in practice, what works better is that we are going

**01:04:11 · dòng 542** to change how the tools are described so that any model know how to use them. So this is going to be a mindset shift.

**01:04:20 · dòng 543** It also means that no more math for the next 15 minutes. So I'm going to share you three generations that we have.

**01:04:28 · dòng 545** So this is also where a lot of debates about tool use happen.

**01:04:33 · dòng 546** There was also even a lot of debate on whether we should redesign the internet so that the internet is going to be agent friendly, because a lot of the APIs we have were human-facing.

**01:04:44 · dòng 547** OK, so the very left side, this is actually a human-facing tool called the REST API.

**01:04:51 · dòng 548** A lot of details that you can learn about that, I will have examples next page.

**01:04:57 · dòng 549** But this is literally, you give the model some string, and then they are going to read it or execute that.

**01:05:08 · dòng 550** And then this is what's happening.

**01:05:12 · dòng 551** And then you can see that the process is also very human readable. So it's like GET, and then weather, city equals SF here.

**01:05:21 · dòng 552** So a function call is slightly different. It's designed for developers or designed for the model.

**01:05:28 · dòng 553** So each tool is going to get a JSON format.

**01:05:31 · dòng 554** And then the model every time just emits the name and arguments, and you can also have a harness around it to validate whether the call is specified correctly.

**01:05:43 · dòng 555** And here again, if the tool change, the function call needs to change as well.

**01:05:50 · dòng 556** So that's probably also not a very easy to use.

**01:05:55 · dòng 557** So what if we just have a lot of agents now, and they all want to use different type of tools.

**01:06:01 · dòng 558** So this is actually from an ecosystem-facing perspective of MCP. Model context protocol is designed for the ecosystem.

**01:06:11 · dòng 559** We will have a server that exposes its tools. I'll show you the tool list discovery.

**01:06:17 · dòng 560** Then, others, or any client can actually discover that at runtime with tool lists or invoke them with tool use, tool call.

**01:06:27 · dòng 561** And then the server only needs to be written once and then reused across many different hosts.

**01:06:33 · dòng 562** So I guess a plain language summary here is that REST, those are more like English docs written for humans.

**01:06:41 · dòng 563** Function calls are written in a JSON schema so that the models can read.

**01:06:47 · dòng 564** In MCP, they are written in a protocol format that every model, every application can reuse.

**01:06:55 · dòng 565** So let's just look at some examples to make it very clear. So this is a very classic REST API.

**01:07:02 · dòng 566** A lot of them is actually over like HTTP requests.

**01:07:05 · dòng 567** So here, if I want to know the weather at Stanford today, you'll just use GET and then give them this kind of URL query.

**01:07:13 · dòng 568** And then you get a code 200, it means success. And then it gives you the specific temperature.

**01:07:22 · dòng 569** This is actually what it looks like. There are four different actions or even more.

**01:07:31 · dòng 570** I think this is the whole vocabulary-- GET, POST, PUT, DELETE. So those are very limited actions you can do.

**01:07:38 · dòng 571** So the limitation for a lot of the REST APIs is that the model must know the URL parameter names and response shape.

**01:07:45 · dòng 572** So you need to get all of those information there.

**01:07:50 · dòng 573** Second generation, as I was talking about, is a function call.

**01:07:54 · dòng 574** That is what if we actually could get those tools in this kind of very structured JSON schema?

**01:08:00 · dòng 575** This is actually a concept I think OpenAI introduced in around 2023, in the summer.

**01:08:07 · dòng 576** And then after that, many companies follow this tradition.

**01:08:11 · dòng 577** So the key idea here is that we give tools to the model as some kind of JSON schema, since JSON is just much easier to work with.

**01:08:20 · dòng 578** And then the model is going to answer with the tool name and type the arguments instead of some kind of free text here.

**01:08:28 · dòng 579** And then the code is going to run the code and then return the results.

**01:08:32 · dòng 580** So here for the same query, instead of a URL, we actually give them a schema.

**01:08:37 · dòng 581** And then the model is going to give us some kind of output, also in JSON format. This is just a much easier.

**01:08:44 · dòng 582** Very earlier days, actually, this kind of JSON schema is a great way to do prompt engineering because if you just ask the question, it's really hard to get it correct.

**01:08:53 · dòng 583** But if you let them to return the output in a JSON format, you get a little bit more luck with it.

**01:09:01 · dòng 584** So again, the limitation here is that since this is a tool call, there is a tool schema, et cetera, if I have a new tool,

**01:09:09 · dòng 585** then the API or this kind of JSON schema needs to be rewritten, which is not very scalable.

**01:09:18 · dòng 586** This is why the third generation, we are talking about, MCP, so it's one protocol between any AI applications and any tools or data source.

**01:09:29 · dòng 587** So on the left, you can see that we can have Chat, Claude Desktop, IDE, Cloud Code, or other AI applications here.

**01:09:37 · dòng 588** And then MCP sits in the middle. And then on the right, those are different data sources.

**01:09:43 · dòng 589** This could be data and file systems, or even your Slack, or developer tools such as Git here.

**01:09:51 · dòng 590** And then this is just like a very interesting setup because with function calling, we need to do this kind of JSON schemas.

**01:10:01 · dòng 591** Here, it seems that we just need to figure out how to do this standardized protocol.

**01:10:07 · dòng 592** So if we go a little bit deeper here, there are a few terms that you will encounter.

**01:10:14 · dòng 593** So MCP host is the app that you tap into, such as Clause Desktop.

**01:10:21 · dòng 594** And then a server is like a tool provider.

**01:10:25 · dòng 595** So your local files, your database, remote service, and then a client is actually the connection object the host actually creates for each server.

**01:10:35 · dòng 596** So you will have one per server.

**01:10:37 · dòng 597** It does the handshaking, deal with the tool lists, forward the calls, return results, et cetera.

**01:10:44 · dòng 598** So you can see that here we actually have four clients here.

**01:10:48 · dòng 599** It means that there are four open connections we have, not four users, it's like four connections.

**01:10:55 · dòng 600** You also see that server A serves file system, server B deal with database, and both client 3 and the client 4 actually link to this specific server C here.

**01:11:09 · dòng 601** So the host never learns anything about a specific file or database format.

**01:11:16 · dòng 602** It only needs to know how to speak MCP language. And then they talk to it with this MCP protocol.

**01:11:25 · dòng 603** So you can view it as a one-layer abstraction.

**01:11:28 · dòng 604** So let's say you just established a connection between the server and the client. And then how do I know which tools to use?

**01:11:37 · dòng 605** In the past, we need to get you to train a model to figure out which one gave the lowest loss.

**01:11:43 · dòng 606** Here, you are just going to ask, what tools do you have? And this is like tools/list.

**01:11:50 · dòng 607** The server is going to return you a list.

**01:11:53 · dòng 608** And then each tool will have the name, description, a JSON input schema.

**01:11:58 · dòng 609** And then your job is to decide, based on the description, is this the tool I want to use or not?

**01:12:06 · dòng 610** There is another tool execution that we keep talking about. And this is like the tool/call in MCP.

**01:12:14 · dòng 611** Basically, it tells a model that now I know which tool to use, run this tool with those arguments.

**01:12:22 · dòng 612** You need to first pick a tool, using the name.

**01:12:25 · dòng 613** And the arguments, basically, just fulfill all the input schema. And then you get a certain kind of results. So this is actually the process.

**01:12:34 · dòng 614** One minor thing, if you are just reading this or hearing this for the first time, you probably notice that, wow, this format is like insane.

**01:12:42 · dòng 615** Like, am I going to write this kind of code in my code? The answer is no.

**01:12:49 · dòng 616** We are not going to write it.

**01:12:52 · dòng 617** As I was talking about, MCP being a protocol, we want the models to actually generate those kind of detailed schema, stuff like that.

**01:13:02 · dòng 618** We are only in charge of a high-level specification. So let's look at a real example.

**01:13:10 · dòng 619** So let's say our course actually has learning management system, and there's an API.

**01:13:17 · dòng 620** You can have assignments, submissions, or deal with grades.

**01:13:23 · dòng 621** So in the MCP fashion, there is this a package called FastMCP.

**01:13:28 · dòng 622** So you can basically just tell them like, this is the specific API I want to visit, and then what is the specific specification I want to give.

**01:13:39 · dòng 623** And then you establish this.

**01:13:41 · dòng 624** Then the model is going to, let's say if some of your agent wants to access our course LMS, then they are going to see what are the tools do you support.

**01:13:54 · dòng 625** And then our course will tell you like, we support give you the list of assignments, get submissions, or even post the grade.

**01:14:02 · dòng 626** OK, this seems fine, right?

**01:14:04 · dòng 627** But then think about, any of you can build agents to access our course website.

**01:14:10 · dòng 628** And then posted grade is probably not something that everyone will have access to.

**01:14:14 · dòng 629** So in addition to also enable the connection, we could also control who has access to what kind of tools.

**01:14:23 · dòng 630** So very simple, again, let's use this as an example.

**01:14:28 · dòng 631** You can see that the course MCP server actually sits between your agent and then our REST API here.

**01:14:36 · dòng 632** And then there is going to be an inbound check whether you have access for a specific thing. And again, there is also an outbound here.

**01:14:45 · dòng 633** One interesting thing is that agent never sees my MS token here. And likewise, API, you never see the agent token.

**01:14:55 · dòng 634** So everything is kind of separated.

**01:14:57 · dòng 635** So you are only allowed to use whatever tools you are allowed to do.

**01:15:02 · dòng 636** Anything beyond that, we will gate it with access or off here.

**01:15:08 · dòng 637** So this is actually what we have in terms of standard interface.

**01:15:12 · dòng 638** It may look like a lot of content, but it's really just a protocol change. And people have been using them very often these days.

**01:15:21 · dòng 639** And so it's a very practical thing that you can play around.

**01:15:24 · dòng 641** So in the next three minutes I'm going to quickly mention a few tool use datasets just as an information for you to know where to look at.

**01:15:35 · dòng 642** This is actually the live leaderboard from Berkeley called the Berkeley Function-Calling Leaderboard.

**01:15:40 · dòng 643** So if you care about the function call, this is actually a great resource to check out. They benchmark the different models in terms of the dataset.

**01:15:50 · dòng 644** So the evaluation here, we already briefly talk about that.

**01:15:54 · dòng 645** So you can do this abstract syntax tree matching to quantify hallucination.

**01:15:59 · dòng 646** You can also look at the execution to see whether you get it right or wrong.

**01:16:04 · dòng 647** You can also do a lot of state-based evaluation for multi-step or multi-term function call here.

**01:16:10 · dòng 648** Their dataset is created by looking at a lot of real-world use cases established from different taxonomies.

**01:16:18 · dòng 649** They also try to insert some situations where you can also check for a specific query.

**01:16:25 · dòng 650** If the answer is no, there is not available tool, or no, I cannot deal with this, model knows how to set it back,

**01:16:33 · dòng 651** not only just to give you a fixed query or API.

**01:16:39 · dòng 652** If you are interested in checking out the dataset, I think this is literally what a function call look like-- multiplication, parallel function, or even

**01:16:48 · dòng 653** like a relevance detection here, so a wide range of function call situations.

**01:16:55 · dòng 654** I already talked about the ToolBench, where they use this kind of synthetic data construction to come up with how ChatGPT solve a particular user query,

**01:17:05 · dòng 655** and then you can use it to quantify whether your systems can use tools correctly or not.

**01:17:13 · dòng 656** Tau-bench is actually another widely used dataset. It basically introduces the role of customer.

**01:17:21 · dòng 657** So now you have an agent, and then the customer is interacting with the agent.

**01:17:26 · dòng 658** The customer may want to cancel their flight or may want to change their flight.

**01:17:30 · dòng 659** And then the agent needs to know which correct tool call to use to make the action happen.

**01:17:36 · dòng 660** So it's actually this tool-agent user interaction dataset.

**01:17:42 · dòng 661** Last thing that I want to mention here is if you think about evaluation, for a lot of retrieval, we talk about the last class.

**01:17:50 · dòng 662** We use pass at k.

**01:17:51 · dòng 663** That is, if you try it k times, if you succeed once, then that's good.

**01:17:57 · dòng 664** However, when it comes to this kind of multi-turn interactions, we actually want reliability and consistency.

**01:18:05 · dòng 665** The user is not going to try your systems eight times and then as long as one time work, they are happy.

**01:18:10 · dòng 666** As long as the user tried it, it didn't work, user is going to be very angry. So this is why we need a new metric called pass hat k here.

**01:18:20 · dòng 667** It literally means that if I tried k times out of n, I want all my k times to succeed.

**01:18:26 · dòng 668** So this is actually a much stronger metric. Tau-bench, the first version included retail, airline.

**01:18:34 · dòng 669** You can see the numbers here.

**01:18:37 · dòng 670** What I can share with you, especially in the bottom, is that pass hat k and pass@k has a very different trend.

**01:18:44 · dòng 671** So this is why we need to be very careful in terms of what metrics we are going to use. Tau-bench also has evolved a lot.

**01:18:53 · dòng 672** The one that I mentioned is from 2024.

**01:18:56 · dòng 673** You can see that over the last two years, now we just have Tau-squared-bench, Tau-knowledge, tau-voice, a lot of those.

**01:19:04 · dòng 674** So with that, that's all what I want to cover today. And thank you. See you next class.
