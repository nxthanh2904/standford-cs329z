# Transcript tách định dạng — lecture-07

Giữ nguyên lời ASR, chưa nghe/hiệu đính audio; không sửa tên riêng bằng suy đoán. Dòng là số dòng raw từ 1. Chỉ bỏ nhãn thời gian lặp và tiêu đề giao diện.

**00:00 · dòng 3** Today's lecture is on agent memory architectures, which

**00:09 · dòng 4** should be an exciting subject because many people have been asking me about memory, and I think a few people are working on projects related to it. All right.

**00:16 · dòng 6** So we're going to talk about agent memory today. So I have some motivating examples here.

**00:21 · dòng 7** First comes from this Andon Labs' Luna agent, which was running a company and had written all these policies about how to handle different situations.

**00:31 · dòng 8** And so you could see they have an employee handbook that this agent had generated about what to do when an employee is late. And then you could see when it's actually deployed.

**00:40 · dòng 9** This is somewhere in the memory of the agent.

**00:42 · dòng 10** And the employee says, I'm running late like 45 minutes late or something like that. And the Luna agent just says, no problem at all, just get here.

**00:51 · dòng 11** And apparently, they claim that this happened many, many, many times and it never gave them any warnings or any of these things. So sometimes the memory is not always accessed.

**01:00 · dòng 12** And maybe comedic example that we've presented in lecture before is somebody had written-- well, I guess it wasn't very comedic to this person.

**01:08 · dòng 13** But it said, "Check this inbox and suggest what I should archive and delete." The inbox was so long it got compacted and the agent

**01:15 · dòng 14** forgot that they were supposed to check and suggest, and instead just started deleting all their emails.

**01:20 · dòng 15** So memory is pretty essential for long running multi-session agents.

**01:26 · dòng 16** And today we're going to introduce some types of agent memory and a few concrete agent memory architectures for you to build on top of.

**01:34 · dòng 17** So the learning objectives for today are to recognize the importance of memory in multi-session user-facing agent systems,

**01:41 · dòng 18** differentiate architectures for agent memory based on various design patterns, and identify some ongoing challenges with memory.

**01:50 · dòng 19** And the way we're going to go about this. This is our overview for today.

**01:53 · dòng 20** First, I'm going to start by motivating agent memory a little bit more than just those two examples.

**01:58 · dòng 22** We're going to review types of agent memory, which Diyi covered in the very first lecture overview of the class. But we're going to go in a bit more depth today.

**02:06 · dòng 23** Then we're going to talk for most of the class on a few agent memory architecture patterns. So I believe we have four that we're going to cover.

**02:14 · dòng 24** And then I have some benchmarks that are used to evaluate agent memory commonly.

**02:18 · dòng 25** And so I'll talk through how those were constructed and what has gone into those benchmarks.

**02:22 · dòng 26** And finally, we'll conclude with some challenges and open problems, which maybe will also help as you're thinking about how you're going to implement memory for your projects.

**02:30 · dòng 27** So any questions about the lecture today?

**02:34 · dòng 28** Cool.

**02:38 · dòng 29** If no questions, then I will move on to motivating agent memory. So I'm going to motivate this in two ways.

**02:46 · dòng 30** Examples of some problems without memory, and then some reasons why memory helps us out. So first of all, some problems when we don't have memory.

**02:53 · dòng 31** First of all, there's lots of these three things. There's loss of procedure.

**02:58 · dòng 32** So every time you're interacting with the agent, you have to reinstruct it on what to do if you don't have memory.

**03:04 · dòng 33** So let's say you're working with your coding agent implementing some project, and you have some script that you need to run to launch your jobs on your GPUs, for instance.

**03:14 · dòng 34** If your agent has memory, you can talk through it once, figure out how you're going to do this launching procedure, and then the next time you can say launch the experiments.

**03:22 · dòng 35** And ideally, it can remember we talked about this last time how I do that.

**03:26 · dòng 36** And it doesn't have to research through your code base and index everything and find how to do that. So if you don't have memory, you lose this procedure.

**03:33 · dòng 37** There's also loss of knowledge.

**03:35 · dòng 38** So things like preferences, for instance, you can say like always ask me before deleting my emails. And that's a form of preference instruction.

**03:43 · dòng 39** Also, always check with me before spending any money on running experiments.

**03:48 · dòng 40** And if you have these sorts of rules that you expect the agent to remember, there needs to be some way that that's persisted across sessions.

**03:55 · dòng 41** And then also loss of progress.

**03:57 · dòng 42** So this is also tied in with this earlier goal setting and things like that.

**04:02 · dòng 43** But as a conversation gets longer and longer, if the agent is unable to remember the start of the conversation, it can lose focus of what it was working on, lose goals, lose instructions.

**04:12 · dòng 44** And this is also a problem across sessions on losing focus of what your project is about.

**04:17 · dòng 45** But there are also, of course, benefits of agent memory besides solving those problems. So one is personalization. Agents will learn your personal preferences.

**04:25 · dòng 46** Learning from experience. I guess some of these are a bit parallel.

**04:28 · dòng 47** But when agents learn skills, they can hopefully complete tasks more efficiently and effectively and as you expect them to in the future.

**04:36 · dòng 48** And statefulness is another one where you can start up a conversation and say like, pick up where we left off on the proposal. Stuff like that.

**04:43 · dòng 49** And the agent should be able to figure out what you mean by that. So some examples.

**04:48 · dòng 50** This comes from a PersonaMem benchmark where the user is saying, "I'm a big fan of Italian food." Then they changed their preferences

**04:56 · dòng 51** and later say like, now I'm allergic to gluten, unfortunately, so I actually am exploring Mediterranean cuisine.

**05:02 · dòng 52** And then later they asked the agent or chatbot, can you recommend a recipe?

**05:07 · dòng 53** And if the agent incorrectly remembers that they liked Italian food, it might give them a pasta recipe.

**05:14 · dòng 54** But if it remembers that they're allergic to gluten and updates those preferences, then maybe it could give them like a seafood recipe. Another example is learning from experience.

**05:23 · dòng 55** So we're going to talk about this paper.

**05:25 · dòng 56** But this is a paper called "Agent Workflow Memory." And basically, they're solving all of these tasks with an agent, such as looking up places,

**05:33 · dòng 57** getting their zip code, planning routes between places and all of this. And some of these are subtasks of others.

**05:40 · dòng 58** And so if the agent learns how to find a place by its name, it can store a memory about how to do that so that later, when you want to route between locations,

**05:49 · dòng 59** it knows I know how to find places by their name and then I can build a route between those places.

**05:55 · dòng 60** And another example, a final example here is the statefulness example.

**06:00 · dòng 61** So this comes from a paper where they're looking at retrieval for across session memory.

**06:08 · dòng 62** And here they say the user says, "Could you update me on my flight reservation that we discussed last time?"

**06:15 · dòng 63** And then it's able to retrieve from the prior session and answer questions about that flight, whereas otherwise it would have to either, if it can, dig through all of the files and try to piece that together.

**06:28 · dòng 64** Or in the worst case, you have to ask the user like, can you tell me what we were talking about? So these are reasons why we care about memory.

**06:34 · dòng 65** Any questions about why memory is important?

**06:37 · dòng 66** Cool. OK.

**06:42 · dòng 67** I think it's pretty commonly understood that memory is important for agents.

**06:46 · dòng 69** So let's talk about some of the types of memory that agents have.

**06:51 · dòng 70** So we're going to be pulling from this pretty important paper that a lot of people have built on, which is "Cognitive

**06:57 · dòng 71** Architectures for Language Agents," or CoALA, as the abbreviation goes.

**07:04 · dòng 72** So in this paper, they tried to architect a framework for an agent harness type thing, but based on analogies to human cognition.

**07:14 · dòng 73** So they have these blocks of memory within the agent.

**07:19 · dòng 74** You can see this is similar to what we've been talking about this loop of taking actions on the environment and processing observations,

**07:26 · dòng 75** but they break down the internals of the agent a little bit more in this cognitive architecture. And specifically, I want to point out these blocks.

**07:34 · dòng 76** So we have procedural memory, semantic memory, episodic memory, and working memory.

**07:40 · dòng 77** And now I'm going to talk about what each of these actually are. First of all-- oh, question. Yes.

**07:47 · dòng 78** What's the memory you need compared into the context? That's a good question. Actually, I think the next slide will answer this question.

**07:54 · dòng 79** So the question is just what is memory versus context here. And I think that's a good question.

**07:58 · dòng 80** So the working memory is essentially the context in this case.

**08:04 · dòng 81** So memory in these instances are things that we're going to retrieve from and add to the context. But you can think of working memory as the context.

**08:11 · dòng 82** And so this is the first one. So working memory is typically the context window.

**08:16 · dòng 83** It's what the agent currently sees and is like reasoning over and acting on.

**08:20 · dòng 84** And this includes things like observations, goals, user input, internal reasoning.

**08:27 · dòng 85** Essentially you can think of the context window as working memory. Next, we have episodic memory.

**08:33 · dòng 86** And this is memories of the past behaviors. So trajectories, for instance.

**08:39 · dòng 87** So when the agent is taking actions and searching for-- let's say it's like a web agent doing some shopping task or something like that.

**08:47 · dòng 88** And it's searching for an item on Amazon and it's navigating and comparing prices and stuff like that.

**08:53 · dòng 89** All of the memory of what it did to complete that task, it would be considered an episodic memory.

**08:58 · dòng 90** And so in chatbots, for instance, this is a store of all of the prior conversations that you should be able to look up over.

**09:05 · dòng 91** And this is typically something like the raw logs of what occurred.

**09:10 · dòng 92** So like I said, the tool calls, the observations, all of this is episodic memory.

**09:15 · dòng 93** And then this comes from a paper, generative agents paper, which I'm going to talk about their architecture later in this lecture.

**09:22 · dòng 94** But you can see the memory stream contains just a log of exactly what was going on in this environment.

**09:28 · dòng 95** And Isabella Rodriguez is the agent here because it's this simulation environment, and it just describes everything that was done in this environment.

**09:37 · dòng 96** That is the episodic memory. Any questions about that?

**09:41 · dòng 97** Cool. Then we have semantic memory.

**09:46 · dòng 98** So semantic memory is probably what most people think of when they initially think of memory.

**09:51 · dòng 99** So this is facts about the world, facts about the user preferences, some general knowledge. All of this falls under semantic memory.

**10:00 · dòng 100** And when you have ChatGPT memory, for instance, this is semantic memory.

**10:06 · dòng 101** So here we have an example of you're interacting with ChatGPT and it's storing all these facts that it's learned about you.

**10:13 · dòng 102** So this comes from one of the memory blog posts from OpenAI.

**10:17 · dòng 103** But you can see that it remember this user has a 2-year-old daughter. Their daughter loves jellyfish. So all of these are facts about the user that can help later.

**10:26 · dòng 104** But another thing to be careful about is it's not just facts about the user. It's also things like facts about the world.

**10:33 · dòng 105** So when you want to retrieve from Wikipedia, for instance, that could be considered a form of semantic memory.

**10:41 · dòng 106** Lastly, we have procedural memory.

**10:43 · dòng 107** And this is things like the set of rules that can be applied on top of the working memory in order to determine the agent's behavior. But that's maybe a complicated way of saying that.

**10:52 · dòng 108** I took that from the paper.

**10:53 · dòng 109** The simple way of putting it is, like, these are the skills of the agent, and this is the knowledge of how to complete a task. And so as an example of this, I provided a skill file.

**11:02 · dòng 110** So this is something that you could store in a markdown. And this comes from Anthropic.

**11:07 · dòng 111** So of course, it's these Anthropic brand style guidelines.

**11:10 · dòng 112** And this skill is telling you how to apply Anthropic's brand colors to PowerPoint presentations. So it describes what are the brand colors.

**11:19 · dòng 113** How do you modify the PowerPoint to contain those colors and brand features? And all of this is written into this skill file.

**11:28 · dòng 114** So when this is retrieved and put in the memory, the working memory of the agent, it now knows how to take these actions.

**11:34 · dòng 115** So the distinction here is this is telling it maybe how to do the task and what the skills are, whereas the previous things we're telling it facts about the world in the user.

**11:43 · dòng 116** Yes, question. [INAUDIBLE] these three memories have been logged?

**11:48 · dòng 117** Because to me it's like the episodic memory is more like the raw memory.

**11:53 · dòng 118** And the other ones are abstraction of it, or-- why would you need episodic memory? So the question is, like, why would you need episodic memory?

**12:02 · dòng 119** It's the raw memory versus the other ones are abstractions. I think this is a good question.

**12:07 · dòng 120** I mean, to some extent, we'll talk about how you use each of these and you are drawing some of these other memories out of the episodic because everything is sourced from the prior interactions.

**12:20 · dòng 121** Part of the reason is like you can-- these are lossy, some of these conversions.

**12:24 · dòng 122** So if I'm converting a prior interaction into memory-specific statements, it might be that I decided-- I'll talk about this in our challenges section.

**12:34 · dòng 123** But you decide what to remember.

**12:36 · dòng 124** And if you have all of the raw logs, you can at least search over them in case it's like I made a poor choice of what to remember.

**12:43 · dòng 125** And I think sometimes it can be helpful to give exact examples.

**12:47 · dòng 126** Procedural memory is like describing how to do something in some ways. This is not always true.

**12:53 · dòng 127** This is not a blanket statement, but procedural memory is often describing how to do something.

**12:57 · dòng 128** But sometimes showing by example is the best way to show how to do something. So that can be a reason for the distinction as well. But it is a good question.

**13:03 · dòng 129** And to some extent, these are fuzzy boundaries. It's just meant to be a way of thinking about it. Good question. Yeah. Any other questions? Yes.

**13:12 · dòng 130** A question about-- I wonder if memory is essential?

**13:14 · dòng 131** Because now, given now much we know, and some of them-- short memories could be in the system prompt.

**13:21 · dòng 132** And also, we have RAG and skills. So I don't know if we still need memory. Yes.

**13:27 · dòng 133** So the question is, is memory still essential now that models can have a million-token context windows and we have RAG and stuff like that.

**13:35 · dòng 134** [INAUDIBLE]

**13:36 · dòng 135** Yeah. So I would actually not distinguish memory from RAG. I'll talk about it in a bit. But the underlying system for memory is often RAG.

**13:45 · dòng 136** So RAG is not in direct contrast to memory. But to your question about the million token context window.

**13:53 · dòng 137** I think sometimes long-running agent tasks have gotten into the tens of millions, hundreds of millions of tokens range or even-- I don't know what the frontier labs are

**14:02 · dòng 138** doing to solve these math problems, but it could be billions or more tokens. So I do think we do need to do some management here.

**14:08 · dòng 139** I mean, an interesting, provocative question is like, can we eventually have infinite context windows of language models?

**14:15 · dòng 140** And in that case, is memory still important?

**14:18 · dòng 141** I think in the foreseeable future, we still need to do memory management, because models are not good at needle in the haystack tasks over extremely long contexts.

**14:27 · dòng 142** So it can be very helpful to have external tools to identify what actually should go into the context. But it is a good question.

**14:34 · dòng 143** It's not certain that memory will be essential forever, but I don't see memory going away in the next five years. Yeah. Good question. Yes.

**14:42 · dòng 144** These seem like good buckets for a general agent to have with different, I guess, files with different pieces of text with memory.

**14:50 · dòng 145** I'm wondering have people researched or tried creating new buckets for very specific types of agents.

**14:58 · dòng 146** Oh, good question.

**14:59 · dòng 147** So you're saying episodic memory, procedural memory, these are good general patterns.

**15:04 · dòng 148** But have people come up with specific memory systems for specific applications? Yeah. The answer is yes.

**15:10 · dòng 149** Off the top of my head, I don't have a name of a system to give you, but we're going to talk about knowledge graphs in a bit as a way of storing memories.

**15:18 · dòng 150** And so we're going to talk about a general pattern for how to store the knowledge graphs.

**15:22 · dòng 151** But there are tools for creating very domain-specific knowledge graphs. That's, like, we care about storing these specific details.

**15:29 · dòng 152** And this is how we're going to look up over the knowledge graph. So you can engineer the memory to be domain-specific. It's a very good question. Yeah. Awesome.

**15:37 · dòng 153** Any other questions before I move on? Yes.

**15:44 · dòng 154** It seems that you're suggesting that there are the design is more short term compared to human being.

**15:54 · dòng 155** They're like short term and long term, you just have a different frame.

**15:58 · dòng 156** This is a good question about short-- so the question is, is short-term memory and long-term memory, what's the distinction is. Episodic, like, one of these versus another.

**16:07 · dòng 157** Am I understanding your question correctly?

**16:09 · dòng 158** So I'd say these are somewhat distinct from short-term/long-term memory.

**16:13 · dòng 159** But we will talk about memory hierarchies later in this lecture.

**16:17 · dòng 160** And that is the more direct analogy to long-term and short-term memory.

**16:21 · dòng 161** I suppose you could make the argument that remembering exactly what happened is kind of short-term memory, and so episodic falls into that.

**16:28 · dòng 162** But I don't necessarily-- I don't think it has to be that way necessarily. But it's a good question. Yeah. And I think last question. Oh, yeah, comment on that. Yeah.

**16:36 · dòng 163** Episodic memory as well as long-term memory working memory is short-term memory because the taxonomies are inspired by neurons.

**16:45 · dòng 164** So they're just naming it based on the way that you would take it into the frame. So working memory is functionally short-term memory. Thanks. Yeah.

**16:52 · dòng 165** We have some neuro-expertise in the room. Awesome. Any other questions? Otherwise, I will move on to last two slides on this topic.

**17:03 · dòng 166** Parametric versus context. So this is another distinction to make.

**17:06 · dòng 167** And this is a somewhat AI-specific thing to think about.

**17:11 · dòng 168** But the difference between parametric and context memory is, where is the information memorized?

**17:17 · dòng 169** And so in parametric memory, this is built into the model weights.

**17:22 · dòng 170** So for example, semantic parametric memory is what knowledge has been pre-trained into the model.

**17:28 · dòng 171** Because it was trained on the entire internet for a lot of these models, there's a lot of facts that are memorized.

**17:33 · dòng 172** And so semantic knowledge is actually built into the model weights.

**17:36 · dòng 173** And procedural knowledge can be things like instruction following.

**17:39 · dòng 174** And the model knows how to act when you ask it to follow an instruction. And that's baked into the weights.

**17:44 · dòng 175** Episodic memory, I debated trying to argue that there's some ways of incorporating episodic memory into the weights.

**17:50 · dòng 176** And I think if we're being pedantic, you could argue that it is applicable.

**17:53 · dòng 177** But I'm going to say that episodic memory isn't really something that's baked into the model weights. But we could debate that.

**17:59 · dòng 178** And then you can fine tune models to add more knowledge and skills.

**18:03 · dòng 179** And so that's how you can update the parametric knowledge of the model.

**18:07 · dòng 180** On the context side, this is memory that's added to the context window.

**18:12 · dòng 181** And that is how-- you retrieve it from somewhere and put it into this working memory. And so semantic context memory is like retrieved facts.

**18:20 · dòng 182** And we have some database of all of the facts that we care about and things that we need the model to know and we can retrieve those.

**18:26 · dòng 183** Procedural is the retrieved skills and how to take actions. And we can put that in the context.

**18:31 · dòng 184** Episodic memory is like retrieving past conversations, and this is all managed by a context manager that can put this into the context window. We have a question.

**18:39 · dòng 185** What happens when these two memories conflict? Good question. The question is, what happens when these memories conflict?

**18:46 · dòng 186** So there's papers studying these problems and it's not guaranteed.

**18:53 · dòng 187** It depends on how strong, for example, the parametric memory is.

**18:57 · dòng 188** I think typically, a general rule is context can override parameters.

**19:05 · dòng 189** However, if something is very, very deeply fine tuned into the model, that may not be the case.

**19:11 · dòng 190** So when it's in conflict, it's a question of what will happen. And it's a good question. But I think typically the context overrides parametric.

**19:20 · dòng 191** Yeah. Good question. Any other questions? Yes. At what point does it become ideal to use parametric memory?

**19:29 · dòng 192** Because it seems to me like you have to have a pretty large corpus of data. Yeah.

**19:33 · dòng 193** The question is, at what point should you use parametric memory instead of context memory?

**19:37 · dòng 194** I think for semantic knowledge, it's typically useful to do context things

**19:45 · dòng 195** if you have small sets of facts and stuff like that, because you need so much data for the model to actually memorize things.

**19:51 · dòng 196** For procedural memory, this is actually where it flips a bit because fine tuning a model to solve a task can make it a lot better at doing that task.

**20:00 · dòng 197** So if you have an RL environment that you can set up or something like that, then it might actually help to RL your underlying model to become better at that task.

**20:07 · dòng 198** And then you're trying to update its procedural memory and stuff like that. So I think it depends on what setting you're operating in.

**20:14 · dòng 199** To actually fine tune a model to start memorizing facts, you need thousands or more documents.

**20:19 · dòng 200** And it's also lossy because of hallucinations and stuff like that.

**20:23 · dòng 201** So most of the time if you only have a little bit of data, you'll use context for semantic memory.

**20:28 · dòng 202** But if you have the right environments, updating the weights for procedural is actually a good idea. Good question. Any other questions?

**20:38 · dòng 203** Then I will wrap up with the final recap slide here.

**20:42 · dòng 204** This actually comes from the first lecture, but hopefully this is explained a little bit more in depth now.

**20:48 · dòng 205** These types of memories, we have episodic, semantic, procedural.

**20:52 · dòng 206** And you can think of them as storing experience, storing knowledge, and storing skills. And there are some example papers. And we will talk about both of these papers in a moment.

**21:02 · dòng 207** So any questions about the types of memory before I dive into some architectures? Cool.

**21:08 · dòng 209** Then let's dive into this section, which will be the bulk of our lecture today.

**21:11 · dòng 210** And hopefully, we can all learn some interesting stuff because there's a lot of memory architectures out there. So I tried to be selective about a few pretty good examples.

**21:19 · dòng 211** So we'll see.

**21:20 · dòng 212** Some key questions that will motivate us as we talk about these architectures.

**21:24 · dòng 213** We have three things-- what, when, and how? So what will get stored to and retrieved from memory? When will we trigger the memory storage and retrieval?

**21:33 · dòng 214** And how will we store memories and retrieve from memory?

**21:37 · dòng 215** And so I have some example answers here, but this will vary from system to system. So what will get stored?

**21:42 · dòng 216** This is the things we just talked about, the types of memory. So facts, procedures, conversations. This will get stored to memory.

**21:51 · dòng 217** When?

**21:52 · dòng 218** Well, we can have agent tools enable the agent to access them on demand.

**21:56 · dòng 219** We can have a background memory worker that is observing the conversation and deciding what gets stored to and retrieved from memory. It can also be event-driven.

**22:04 · dòng 220** So we'll talk about an architecture called MemGPT in a bit.

**22:07 · dòng 221** But they treat the language model as almost an operating system.

**22:12 · dòng 222** And so by their analogy, they have system events that trigger memory action.

**22:16 · dòng 223** So if things the context window is getting too full, triggers a memory action or the user requests something and triggers a memory action.

**22:24 · dòng 224** And then how will we store it? Well, three different things that we're going to talk about.

**22:29 · dòng 225** There are more ways to do it than this, but these are the most common in my research that I've come across using the file system, using databases, and using knowledge graphs.

**22:40 · dòng 226** So let's talk a little bit about how first, and then I'm going to talk about specific architectures.

**22:45 · dòng 227** So we have three systems-- I mean, CES system definition for memory.

**22:55 · dòng 228** So underlying memory, we need some way to get and store information to your disk.

**23:00 · dòng 229** Or, if your agent's operating in the cloud to some disk, it needs to be written somewhere.

**23:05 · dòng 230** And so we have three most common approaches, which are the filesystem, databases, and knowledge graphs. The first one is a file system.

**23:13 · dòng 231** So you can treat every memory as a file. And we let the agent manage its own memories.

**23:20 · dòng 232** So this is actually nice because it's adding some level of hierarchy by default.

**23:23 · dòng 233** You can go into a folder and you can look over the memories in that folder. Go into a subdirectory, look over memories.

**23:30 · dòng 234** And then the way you actually access and read and write to memory is the same bash commands that you should be familiar with if you've used Linux or OS X.

**23:41 · dòng 235** So you can use Grep, ls, and actually search over these files and find your memories. So this is an example.

**23:49 · dòng 236** And this comes from a LangChain blog post.

**23:52 · dòng 237** But they show procedural memory can be things like your AGENTS.md, your MCPs.

**23:59 · dòng 238** You can have skill files semantic memory.

**24:02 · dòng 239** They also include skills as a blend of semantic memory, because if you remember the Anthropic brand guideline thing, it was talking about what are the colors and then how do you use them and stuff.

**24:10 · dòng 240** So it blurs the lines there. But you can see we have knowledge stored in files.

**24:14 · dòng 241** And then episodic memory, you can have a directory where you store the literal conversation traces that you've had in the past. So this is one way.

**24:22 · dòng 242** Another system is to use databases.

**24:24 · dòng 243** And so we can use vector database or SQLite or whatever your favorite database is if you've worked with databases before.

**24:33 · dòng 244** It could also be used for agent memory.

**24:35 · dòng 245** And so in the instance of a vector database, you can do some vector search for similarity between what you're looking for.

**24:43 · dòng 246** For SQLite, you could have SQL queries.

**24:47 · dòng 247** And if you store some metadata about your memories, you can actually search over them.

**24:51 · dòng 248** If you want exact term lookup, you can use BM25 to find documents that might have those terms.

**24:57 · dòng 249** So if you just recall our RAG lecture, a lot of the things about embedding-based search and things still apply.

**25:05 · dòng 250** And we can use them to store our memories. The last one I'll talk about is knowledge graphs.

**25:12 · dòng 251** This is maybe the most-- or the least straightforward, I guess. But the system I'll talk about very briefly here is called Zep.

**25:21 · dòng 252** It's built to be a knowledge graph for agents.

**25:25 · dòng 253** And so the way that Zep has its memory hierarchy is it has three levels. It has episodes, entities, and communities.

**25:34 · dòng 254** And so it creates knowledge graphs because when you have these conversations, it can extract entities from those conversations and extract relationships between those entities.

**25:44 · dòng 255** So it uses a language model to do this.

**25:46 · dòng 256** And so you have all of the conversations and it can say like, OK, maybe you had a conversation talking about your dog,

**25:53 · dòng 257** and you mentioned that your cousin really likes your dog or something like that. It'll look at this conversation.

**25:59 · dòng 258** It could say like, OK, I'm going to make an entity for your cousin. I'll make an entity for your dog.

**26:03 · dòng 259** And I'll put the relationship that cousin likes the dog and stuff like that.

**26:07 · dòng 260** And then over time, this entity knowledge graph becomes quite large.

**26:13 · dòng 261** And so they do some level of LLM-based clustering, where it analyzes which entities have several edges between them.

**26:21 · dòng 262** What is clustered together nicely.

**26:23 · dòng 263** And then it writes these summaries so that when you want to retrieve over it, you can search over the summaries to try to find what entities matter.

**26:30 · dòng 264** So this is like a sort of organized system.

**26:33 · dòng 265** But you can imagine this is a general system where it's like entities is not very specific about what it's talking about.

**26:39 · dòng 266** But you could define I care about these types of entities and these types of relationships. And this can then be something you search over.

**26:47 · dòng 267** Any questions about the underlying systems for memory before we talk about some design patterns? Yes.

**26:55 · dòng 268** So I imagine the knowledge graph is more for semantic where it's more static. Would that be accurate? That's a good question.

**27:02 · dòng 269** The question is, are the knowledge graphs mostly for semantic memory? And the answer is typically yes. Yeah.

**27:09 · dòng 270** I think you can try to write procedures as a knowledge graph of taking this step and we have edges between them and stuff.

**27:18 · dòng 271** But for the most part, this is for semantic memory. Good question. Any other questions? Yes.

**27:25 · dòng 272** Do we know which one is most effective or works best? I think it depends on your application.

**27:30 · dòng 273** So I'm going to talk now about some architectures that use each of these. And we'll compare some of them. And I have some benchmark scores on them.

**27:36 · dòng 274** I think-- if I'm giving my opinion because every paper is going to make the argument that their system is best.

**27:43 · dòng 275** In my opinion, if you can get away with it using the file system is typically useful.

**27:50 · dòng 276** The latency will be probably the trade-off there because the agent has to run all of these bash commands and process it and reason and take the next step and stuff like that.

**27:59 · dòng 277** But in general, I think the lesson that is being learned with agents is that just setting up

**28:06 · dòng 278** the simplest thing and letting the model really run the show is a very good way to run things.

**28:11 · dòng 279** So if you just say, here's your file system, you can use it as your memory that typically works pretty well.

**28:18 · dòng 280** It's then when you want to make trade-offs about how fast does the memory lookup have to be and stuff like that you need to use some of these other systems. But good question.

**28:26 · dòng 281** Any other questions? Yes.

**28:30 · dòng 282** So is it not as common to create full-text indexes of all of the history of your conversation, or is it more embedded?

**28:40 · dòng 283** The question is it common to create a knowledge graph-based indexes over your conversations versus embedding the conversation.

**28:49 · dòng 284** Full-text index. Oh, sorry, a full-text index. Is that what you said? Yeah. Oh, so it depends.

**28:57 · dòng 285** I'll talk about MemGPT in a bit, which does do an exact text lookup. I think these are all design decisions.

**29:06 · dòng 286** In the MemGPT architecture, in particular, they embed documents for searching. But conversations remain as full text.

**29:13 · dòng 287** And you can look up the exact strings in the text.

**29:17 · dòng 288** I think it's somewhat specific to the application you're trying to build and what you want to do with it. So I think that's one common pattern.

**29:26 · dòng 289** And it's tough to answer like in every case. But yeah, it's a good question. And it's something that's maybe a little bit open. Yeah.

**29:34 · dòng 290** So [INAUDIBLE] context protocols, where for file systems, you'd ask [INAUDIBLE] tools like ls or grep.

**29:42 · dòng 291** And then if you're using SQL, it would capture more relationships.

**29:45 · dòng 292** You can ask queries from that standpoint of just like doing a standard database lookup.

**29:51 · dòng 293** And is that the idea to expand [INAUDIBLE] complexity, or am I kind of-- I guess maybe I can try to restate the question.

**30:00 · dòng 294** You can tell me if I'm understanding it.

**30:02 · dòng 295** Is the question like, what is the point of doing the knowledge graph as compared to the databases and stuff like that?

**30:12 · dòng 296** Why do it-- or sorry. More just like how does the querying for it look different. Oh, how does the querying look different? Yeah.

**30:19 · dòng 297** So the nice thing about a knowledge graph is because you have the relationships between entities, you can use certain graph lookup algorithms.

**30:28 · dòng 298** So there's GraphRAG and things like that where you can actually traverse the knowledge graph.

**30:34 · dòng 299** So it can help because you can put a little bit more of the intelligence into your lookup. That wouldn't have been as possible.

**30:40 · dòng 300** So it's something where if you want to offload some of the computing power to the actual lookup process, instead

**30:47 · dòng 301** of having it all rely on the model underlying the agent, then the knowledge graph can be very good for that. So that's one answer to your question.

**30:55 · dòng 302** Sweet. I'm going to move on in the interest of time. Let's talk about some patterns for agent architectures. So these are four patterns.

**31:04 · dòng 304** I tease these together by reading papers. So this doesn't really come from an official textbook on agents.

**31:12 · dòng 305** Not to say that there really is a textbook on agents yet.

**31:15 · dòng 306** But just take it with a slight grain of salt that this is my own interpretation.

**31:19 · dòng 307** But I do think these are good, useful patterns for analyzing the ways that people implement agent memory. And we're going to talk about all of these in depth.

**31:28 · dòng 308** But the first one is learning procedures from experience. The second one is a tiered memory hierarchy. The third one is reflective memory consolidation.

**31:38 · dòng 309** And the last one is memory maintenance. So the first pattern is learning procedures from experience.

**31:45 · dòng 310** And we will talk about a famous paper that pioneered some of this, which is "Voyager."

**31:52 · dòng 311** So some of you may be familiar with "Voyager," but the idea behind "Voyager" is it was a Minecraft playing agent.

**31:59 · dòng 312** And so the idea was trying to create a policy that encouraged exploration in Minecraft.

**32:06 · dòng 313** And so they had different tasks that were proposed by some sort of curriculum part of the agent.

**32:13 · dòng 314** And it would create tasks like, OK, the first thing I want to do is mine a wood log, which I don't know how many of you

**32:20 · dòng 315** have played Minecraft, but that's a good first thing to do when you boot up the game. And so it writes some code. This is how it interacts with the Minecraft world.

**32:29 · dòng 316** It does it entirely through this-- I forget what the library is called, but it's actually a JavaScript-based library that allows you to play Minecraft in code.

**32:38 · dòng 317** And so I guess this is an example of combat zombie.

**32:41 · dòng 318** So it set this task as combat zombie, and it wrote all of these instructions on how to fight a zombie.

**32:48 · dòng 319** But then to do this, it actually has a skill library. And these skills are like prior code that it has written.

**32:55 · dòng 320** So this combat zombie will get added to the skill library, but essentially it will run the code in the game and use environment feedback such as, did it actually kill the zombie successfully?

**33:07 · dòng 321** And if it did, it adds it to the skill library, as this is a skill that we can now use in the future. If it did not, it uses the environment feedback.

**33:15 · dòng 322** And the environment feedback would be observations from the game and stuff like maybe the zombie killed you and you didn't successfully kill the zombie, and it uses that to refine the program and rewrite the program.

**33:26 · dòng 323** And so then once it successfully completes the task, it updates and goes back to the curriculum and determines what the next thing it's going to work on is.

**33:33 · dòng 324** So let's look at what this skill library is because this is the memory behind this all.

**33:38 · dòng 325** So in the skill library, what we have is we write a program to try to complete a task, and we also generate a program description that says this is what the program is trying to do.

**33:50 · dòng 326** So for combat zombie, this function is about equipping a stone sword to combat a zombie. If it's not found, we'll craft a stone sword. Additionally, it makes a shield.

**33:59 · dòng 327** So it writes all this up, and then it embeds this into a key.

**34:05 · dòng 328** And then later when we are trying to write a new program, it looks up using some descriptions of what we're

**34:12 · dòng 329** trying to accomplish and sees if any of these things already exist in the skill library so that it can call them.

**34:18 · dòng 330** And so later when we want to retrieve, we can say, how do I craft an iron pickaxe?

**34:24 · dòng 331** We generate what we would like to do. We want to craft an iron pickaxe. We then use an embedding to query the skill library.

**34:32 · dòng 332** And then we can now use the skills to now craft this iron pickaxe. So this is this idea of procedural memory.

**34:39 · dòng 333** We're writing programs to accomplish skills.

**34:41 · dòng 334** When we successfully accomplish the skill, it gets committed to memory so that we can retrieve it later and add it back into the context.

**34:49 · dòng 335** Yes, question.

**34:50 · dòng 336** The query is not going to be exactly identical to the key that was generated before. So is it going to be some sort of clip similarity search? Yes.

**34:58 · dòng 337** So the question is like the query is not an exact match of the key. So is there some sort of clip similarity search? Yeah. This is why we do the embedding.

**35:07 · dòng 338** So we do a similarity score between the embedding. And that's how we do the lookup.

**35:11 · dòng 339** It's possible that there are multiple skills that are somewhat similar to each other and you may misplace the search. Yeah.

**35:17 · dòng 340** This is actually a question I had when I read the paper too, is what happens with similar skills and stuff like that? And this is something that can happen.

**35:23 · dòng 341** Like it could rewrite-- it can have two skills for how to craft an iron pickaxe and stuff like that. What they do is they avoid duplicating the exact name.

**35:32 · dòng 342** So you can't have craft iron pick twice. It would prevent that from happening. But you can have craft and iron pick and craft, iron pick.

**35:39 · dòng 343** And you might end up with a bunch of skills that do the same thing. Yeah, that's a good question. Any other questions?

**35:44 · dòng 344** Cool. Then just some results. So they tested against a couple of different agents.

**35:52 · dòng 345** You guys will remember ReAct and Reflection from our prior lecture.

**35:57 · dòng 346** And then they have VOYAGER without Skill Library and then VOYAGER with the Skill Library.

**36:02 · dòng 347** And you can see that eventually, the agent progresses all the way to crafting diamond tools in 102 prompt iterations,

**36:10 · dòng 348** but this was only possible by building on top of the skill library. So without the skill library, it only ever made it to iron tools.

**36:17 · dòng 349** And you can also see-- I guess the next slide will show this a little bit better.

**36:21 · dòng 350** It does it in fewer prompt iterations, and fewer tries to accomplish these things than it took without the skill library.

**36:29 · dòng 351** So you can see that the orange line here is the full width skill library, and the yellow is without the skill library.

**36:37 · dòng 352** You can see it shifts to the left how many tries it takes to solve each of these tasks because it's able to pull from prior memory and reuse these skills.

**36:45 · dòng 353** Any questions about "Voyager?" Awesome. Then I will talk about workflow memory.

**36:53 · dòng 354** So "Agent Workflow Memory" is similar in a lot of ways to "Voyager," but it's a little bit more general. It's not just for Minecraft.

**37:02 · dòng 355** And so the idea is we will first obtain action. So somebody asks the question, who ordered order number 130?

**37:10 · dòng 356** And so the agent is supposed to look this up on its database. This is a computer use agent. So you can see it's doing things like clicking and scrolling.

**37:17 · dòng 357** And so it generates this set of actions that it's going to use to complete the task. And then we evaluate the trajectory.

**37:25 · dòng 358** This is, like I said, similar to "Voyager." If we were successful, we'll move on. If we were not, then we retry.

**37:33 · dòng 359** And so we use this to induce workflows.

**37:36 · dòng 360** So we have all of these trajectories that were successful.

**37:39 · dòng 361** And then we can try to determine which is a general pattern that we can reuse and save as a workflow.

**37:48 · dòng 362** And this gets added back to the agent memory.

**37:52 · dòng 363** So this is just a simple agent that has, again, remember it's always acting and observing. And so in this paper, they just store it to the context.

**38:00 · dòng 364** There's no embedding based lookup or anything like that. But the successful trajectories are described into a workflow.

**38:07 · dòng 365** So it reflects on what happened and writes out these are the steps that worked for me and puts that into the memory so that later when it's trying to solve a task, it can use that again.

**38:17 · dòng 366** So this is how the workflows are induced.

**38:20 · dòng 367** You have this prompt that says, "Given a list of web navigation tasks, your task is to extract the common workflows." So we take all of the successful traces and it's supposed to try to find patterns.

**38:30 · dòng 368** It's like this is what worked. This is what did not work.

**38:33 · dòng 369** Or I guess it's not really supposed to say what didn't work, but it's supposed to find the things that were general patterns between them. And then these are examples of workflows.

**38:42 · dòng 370** So you can see they're actually simple.

**38:44 · dòng 371** But it's things like when we're shopping, we need to browse products in a specific category.

**38:50 · dòng 372** So if we want to do that, then you should hover over the main category and click on the subcategory.

**38:55 · dòng 373** So if you're envisioning a website right now, there might be like a hover over a dropdown menu.

**38:59 · dòng 374** And so the agent learned from prior experience that in order to browse a subcategory, I first need to hover over the main category and then click on the subcategory.

**39:07 · dòng 375** So it's things like that you learn by experience.

**39:10 · dòng 376** And then like I said, these are included back into the system prompt.

**39:13 · dòng 377** And so some results on this is just showing that on all of these different domains, they tested it on shopping, Reddit, maps.

**39:22 · dòng 378** It was able to learn better-- actually comparable, but in some cases, better than human engineered workflows where people described patterns that it should look for.

**39:32 · dòng 379** And then you could see that there's this learning phase where the first few examples, it has very low accuracy but quickly learns what workflows are important.

**39:41 · dòng 380** And then later on, it's much higher accuracy because it learned how to do these things. So any questions about that?

**39:49 · dòng 381** Excellent. Quick question. How does it compared to reinforcement learning.

**39:57 · dòng 382** I mean, this is basically just like in-context reinforcement learning or-- Yes, yes.

**40:02 · dòng 383** So the question is, how does this compare to reinforcement learning because it's like in-context reinforcement learning?

**40:06 · dòng 384** So it's much more sample-efficient than reinforcement learning.

**40:09 · dòng 385** You can see that this improves the accuracy in fewer than-- maybe like 10, 15 examples it's getting.

**40:17 · dòng 386** In reinforcement learning, you're going to need a lot more than that. But we'll talk in two lectures on optimization.

**40:23 · dòng 387** And we're going to compare reinforcement learning with text-based optimization with this paper called JEPA. And so that will return to your question. But yeah, this is a very good question.

**40:32 · dòng 388** It is similar setting to reinforcement learning. Yes. Yes, question.

**40:36 · dòng 389** How and when is memory being kicked in, like, to fill into the context of the agent that's running.

**40:43 · dòng 390** Is it provided by the model, say, like a tool call? Say I want to load this.

**40:47 · dòng 391** Or it is provided by the agent [INAUDIBLE] This is a good question. So in some instances, it is a tool call.

**40:54 · dòng 392** In this particular paper, it's a lot simpler than that.

**40:58 · dòng 393** In between sessions, they just update the system prompts to incorporate all of these.

**41:01 · dòng 394** So this probably wouldn't be super scalable to an agent that needs to run like for a long, long period of time.

**41:09 · dòng 395** It's fine when you only run it on 100 examples.

**41:12 · dòng 396** But you do need some lookup if you're going to do some long running thing. And we'll talk more about the lookup procedures in a second. Yeah, good question.

**41:21 · dòng 398** All right.

**41:22 · dòng 399** Let's move on to skill files, which I'm just going to quickly mention, because I think probably you all are familiar with skill files, but I do feel like it's worth calling out as a form of procedural memory.

**41:31 · dòng 400** So just like I showed earlier, this is like this Anthropic brand style guidelines.

**41:36 · dòng 401** And so you write up a SKILL.md file, or your agent writes up a SKILL.md file, which is also fine and ways to store its own memories.

**41:44 · dòng 402** And you store that into your file system.

**41:47 · dòng 403** And then what we can do is we can load this skill file into the context window.

**41:52 · dòng 404** So this is an example of a system prompt-- or a full context window actually. So we have the core system prompt. And then we have all of these snippets.

**42:01 · dòng 405** And I'll show you what we mean by snippet in a moment.

**42:03 · dòng 406** But we have snippets of all of these skill files that we've loaded in.

**42:07 · dòng 407** And then we have the user conversation, tool results, tool use, all of this. And so this is what the actual context window looks like.

**42:14 · dòng 408** And if we expand this, you can see for this xlsx skill we have a name of what it is and a description.

**42:23 · dòng 409** And actually if I go back, this description comes from this whole metadata section.

**42:26 · dòng 410** So anything between these lines is what goes into the description.

**42:32 · dòng 411** And you can see that we have just all of these would show up in the context window at the beginning.

**42:39 · dòng 412** And then the agent can then say, OK, I need to use the PDF skill for instance.

**42:45 · dòng 413** So I'm just going to read the PDF skill file. And so it's very simple.

**42:50 · dòng 414** This is what I mean about people realizing that the underlying models are getting so powerful that you can just use a file system to manage all these things.

**42:58 · dòng 415** You didn't really have to do anything custom here except for make a file and tell it about the existence of that file, and then it can later go read it and decide how to act on it.

**43:07 · dòng 416** So that's the idea of skill files. Any questions there?

**43:10 · dòng 417** Cool.

**43:14 · dòng 418** Then one quick thing I'll mention is a limitation, at least of the first two, maybe less of the skill file if you update it.

**43:21 · dòng 419** But if you follow the exact methods of "Voyager" and "Agent Workflow Memory." it's not very good for robust behavior in dynamic environments.

**43:30 · dòng 420** So if the underlying environment changes quite a bit, then your procedures become outdated.

**43:36 · dòng 421** And those papers don't really have a description of a way to fix that.

**43:39 · dòng 422** So this is just something to keep in mind if you're trying to implement these procedural memories is if you have a dynamic environment, you also

**43:46 · dòng 423** have to think about how to maintain the memory, which we will talk about as a design pattern later about how to do memory maintenance in dynamic environments.

**43:55 · dòng 424** But it's just worth calling out as a limitation.

**43:58 · dòng 425** But skill files, you could have the agent modify its own skill files. So this is maybe one way of resolving that tension.

**44:05 · dòng 426** Cool.

**44:06 · dòng 427** The next pattern I want to talk about is tiered memory hierarchy.

**44:11 · dòng 428** And as promised, I'm going to be talking about the "MemGPT" paper. So let's break down what's going on here.

**44:17 · dòng 429** So the key insight in the "MemGPT" paper is to give the LLM tools to manage its own memory.

**44:24 · dòng 430** And so the way we are going to break this down is we have this prompt here, the context window. I wanted to talk about it first.

**44:33 · dòng 431** So we have the context window here, which has the system instructions. Then the working context.

**44:40 · dòng 432** This is different-- which is a bit confusing.

**44:43 · dòng 433** This is different than the working memory because by our definition, the working memory is the entire context here.

**44:50 · dòng 434** But this is the memory that we have access to read and write to is a way of thinking about working context in this paper.

**44:58 · dòng 435** And then we have a first in, first out queue. And this is actually the conversation history. So as we add a next turn, we ask the agent to do something.

**45:08 · dòng 436** It gets added to the FIFO queue.

**45:10 · dòng 437** And then once we start running out of memory, our context window starts to get too long. Then the oldest messages will get evicted first.

**45:19 · dòng 438** And so we can break down what's going on here. The messages are first in, first out.

**45:25 · dòng 439** Archival storage is for storing long-term facts and world knowledge.

**45:30 · dòng 440** And so this is actually a vector database where we can search over the archival memory.

**45:36 · dòng 441** And then for recall, this is actually somewhat more like episodic memory.

**45:41 · dòng 442** So actually when we evict something from our message history, it goes to the recall storage. And then we can exact string lookup in the recall storage.

**45:50 · dòng 443** So I'll show some examples of this.

**45:52 · dòng 444** First of all are some functions to write and replace things in memory.

**45:56 · dòng 445** So remember the working context is what we can actually manipulate as a part of the context window for the agent.

**46:05 · dòng 446** So here we have this conversation.

**46:08 · dòng 447** "How was your day today?" "Fun my boyfriend James baked me a birthday cake." "Oh, wow, happy birthday!" It knows today is February 7, based on the system prompt likely.

**46:17 · dòng 448** So then it appends to the working context.

**46:20 · dòng 449** This is the user's birthday and they have a boyfriend named James.

**46:24 · dòng 450** And then later-- I mean, unfortunately, I pulled this example from the paper. So it's a sad story here. How is James doing on Valentine's Day.

**46:32 · dòng 451** And then they say that James and I broke up.

**46:35 · dòng 452** So then it goes and replaces the working context and shoots them a little message, "Hope you're doing OK." So this is like a way of using tools to manipulate the memory.

**46:46 · dòng 453** The other tool that I guess I didn't show here is you can store to the archival memory as well.

**46:53 · dòng 454** But the recall memory, if we go back here, recall memory is strictly managed by this queue manager that pulls the messages and puts them into recall storage.

**47:03 · dòng 455** But you can have a function that says like this is something to save to archival storage. And so we also have some tools for searching.

**47:13 · dòng 456** So we can recall from recall storage.

**47:16 · dòng 457** And so I'm going a little out of order of the way the paper goes because I guess the big reveal is that they break up.

**47:22 · dòng 458** But here it says, "Did you do anything to celebrate your birthday?" "Yeah, we went to Six Flags!" It can search for Six Flags in its conversation history.

**47:30 · dòng 459** And then they see a conversation where James and they met at Six Flags. So it's like, wow, it's so cute that you met James at Six Flags.

**47:39 · dòng 460** And then we also have recall from archival storage.

**47:43 · dòng 461** So you can upload a bunch of documents to archival storage and then ask a question like, who won the first Nobel Prize in physics? And it will search.

**47:51 · dòng 462** And there's so many documents in there that it has pages. So maybe it you didn't get the answer you were looking for. The agent didn't get the answer it was looking for.

**47:58 · dòng 463** So then it can search again and page it to page 2.

**48:01 · dòng 464** And then it finds that this is the winner of the first Nobel Prize in physics.

**48:06 · dòng 465** So there's no need to search the working memory, of course, because that's all in context. So the relying on the LLM to search over that.

**48:14 · dòng 466** Any questions about how MemGPT it works? Yeah.

**48:18 · dòng 467** [INAUDIBLE]

**48:23 · dòng 468** Yeah.

**48:23 · dòng 469** The question is, is there a named entity recognition step that's hidden? To my knowledge, no.

**48:28 · dòng 470** Actually, you can use something like BM25 or exact string matching.

**48:33 · dòng 471** So the entity matching entity recognition here is all done by the LLM.

**48:38 · dòng 472** The LLM decided that Six Flags was the entity it wanted to look up.

**48:41 · dòng 473** And then it didn't an exact text match search over the recall storage so you don't have to do any-- yeah.

**48:49 · dòng 474** Yes.

**48:50 · dòng 475** Aren't you constantly rewriting your context and that creates KV cache problems? Yes. It's a great question.

**48:59 · dòng 476** So the question is, what about the KV cache? How does that get sorted out here?

**49:05 · dòng 477** Yeah, I do think this is not super KV cache-friendly as some of the other things we're looking at. Yeah.

**49:12 · dòng 478** Every time you rewrite parts of your context, you do invalidate the KV cache and have to refresh that question.

**49:19 · dòng 479** Any other questions? Yes.

**49:25 · dòng 480** You should differentiate working memory versus context working memory somewhere that's beyond the-- Yeah.

**49:32 · dòng 481** So the working context is just a piece of the context here that we can call tools to read and write to.

**49:39 · dòng 482** Working memory, as I've been defining it before, would be this whole block, which is just everything that the model sees is considered a part of its working memory.

**49:47 · dòng 483** Does that make sense? Not all of them is in context.

**49:50 · dòng 484** So the things that are not in context here that are memories are like these storage units and stuff like that.

**49:57 · dòng 485** So this is not-- like this document about who won the Nobel Prize and stuff is not stored in context.

**50:02 · dòng 486** It's separately looked up and then later added to the working context if it's useful. Yeah, good question.

**50:10 · dòng 487** Is there some results on MemGPT?

**50:12 · dòng 488** So you can see they tested several different models and found that once you added the memory, it was able to do better on this deep memory retrieval benchmark.

**50:24 · dòng 489** And interestingly and importantly, when you typically retrieve more documents using RAG and stuff like that, it degrades the context for the model.

**50:34 · dòng 490** But by letting the model use tools to run its own memory, you can argue if this is a little bit of a confusing figure

**50:42 · dòng 491** or not, but they don't specify a number of documents retrieved because they just let the tools do the decisions and stuff.

**50:48 · dòng 492** And so you can see that MemGPT gets a lot higher accuracy than even retrieving only a few select documents and stuff like that.

**50:57 · dòng 493** So ideally, the performance is unaffected by increasing the number of documents retrieved and other things that you would normally have to worry about.

**51:05 · dòng 494** Any questions there?

**51:08 · dòng 495** If not, then I'm going to briefly-- this one is more of like I wanted to motivate it, but I'm not planning to go in depth on memory OS here.

**51:16 · dòng 496** But I wanted to show that there's other ways that people are thinking about how to do this tiered hierarchy of memory.

**51:22 · dòng 497** So in this paper, they define a short-term memory, a medium-term memory, and a long-term persona memory.

**51:28 · dòng 498** And really the way that it moves between them is you have the agent working. It pushes old messages to the short-term memory.

**51:37 · dòng 499** And then eventually, it goes in this first in, first out queue, and eventually it decides if it needs to insert it to medium-term memory.

**51:45 · dòng 500** And so it does some analysis over that, edits the memory, save some of the top most useful ones to the stream.

**51:53 · dòng 501** And then if it's like above a certain value of how often people are accessing these memories, then it also stores it to this long-term persona memory.

**52:02 · dòng 502** So you can read the paper for details here.

**52:05 · dòng 503** But the idea is like we have these tiers of memory, and then you can move from one tier to the next depending on how much you're accessing that memory.

**52:12 · dòng 504** So this is another tiered structure. Any questions there? Yes. I can try to answer.

**52:18 · dòng 505** I'm not sure [INAUDIBLE] How is it in the field? And what is the most common way to report the accuracy metrics?

**52:25 · dòng 506** Because I assume there's a trade-off between speed and memory footprint. Yeah, great question.

**52:31 · dòng 507** So the question is what's the standard way of reporting performance of some of these memory things,

**52:38 · dòng 508** because you have to worry about latency and accuracy and cost and all of these things.

**52:44 · dòng 509** I would say there are a few standard benchmarks that are used.

**52:48 · dòng 510** And there are some papers that report latency and stuff like that.

**52:51 · dòng 511** Unfortunately, I wouldn't say that the field has developed a standard metric. But like I said, there are a few standard benchmarks.

**52:59 · dòng 512** And so you report the metrics that are associated with those benchmarks, which tend to be accuracy on the tasks.

**53:04 · dòng 513** I think it would be great if there was a more standardized literature survey that does, like, let's do a strong comparison against-- like we're

**53:11 · dòng 514** going to measure latency and all of these things and just get the cross product of all the things you could care about.

**53:18 · dòng 515** I mean, you're seeing these papers that are coming out in like 2025 and stuff like that. This is a year old and stuff like that.

**53:24 · dòng 516** Then some people just, I guess, haven't really developed a standardized system.

**53:29 · dòng 517** But it is an important thing and it would be good if that was done. Yeah, question. Yeah.

**53:34 · dòng 518** In terms of the tiering, is the main difference between this paper and MemGPT is that you have three tiers there and you just have two tiers there?

**53:43 · dòng 519** I think the main difference-- so the question is like is the main difference that there's three tiers here and two tiers there.

**53:49 · dòng 520** Actually, I think an even more important distinction-- I think that's one distinction that is good. The other is what is actually doing the memory management.

**53:57 · dòng 521** So here you have this whole workflow that analyzes how many things were used across traces. And that's what makes the decision. Whereas in MemGPT it was a lot simpler.

**54:05 · dòng 522** It was the LLM itself says this goes to archival storage.

**54:09 · dòng 523** I guess the recall storage was based on just the FIFO queue, but things like decisions about what to store to long-term memory and how to manipulate its own context were all decided by the model.

**54:18 · dòng 524** Whereas here, it's like this behind-the-scenes system that's making some of those decisions. A good question. Any other questions?

**54:27 · dòng 525** Cool.

**54:27 · dòng 526** Then let's move on to pattern 3, which is reflective memory consolidation.

**54:33 · dòng 528** So a quick refresher, but we're not going to talk about it for very long is reflection. So if you remember, we talked about this paper now twice.

**54:41 · dòng 529** So I'll go quite quick. But we take actions on the environment. We get our trajectories. We evaluate them. We reflect on it. And we store it to experience.

**54:49 · dòng 530** And so now we can update the memory of the model based on these experiences that we've reflected on.

**54:54 · dòng 531** And I talked about this last time, but the reflection step itself was important. So this was episodic memory.

**55:01 · dòng 532** And you could see just putting all of the old traces into the context window was not as

**55:08 · dòng 533** good as putting the reflections on why the traces were useful into the context window.

**55:13 · dòng 534** So now to talk about some papers that maybe you're less familiar with because we haven't talked about them as much, although I think Diyi did mention this in the first lecture.

**55:21 · dòng 535** But generative agents. So this is actually an HCI paper.

**55:25 · dòng 536** So you can see you can tell right away that the figures are really pretty and there's lots of exciting stuff going on.

**55:31 · dòng 537** But basically, the idea was like, let's simulate these generative agents that will have a working history of their interactions with other agents.

**55:40 · dòng 538** They can have goals and take actions within this world.

**55:44 · dòng 539** And I believe the main storyline in the paper is that this Isabella agent wants to organize a Valentine's party and invite everybody to her Valentine's party.

**55:53 · dòng 540** So this is the memory architecture that they use in the paper.

**55:57 · dòng 541** So you have a memory stream, which I'll show you in a second is the episodic memory. I actually showed it at the beginning of the lecture.

**56:03 · dòng 542** But we have all of our perceptions and observations get added to the memory stream. And we can retrieve memories from the memory stream.

**56:11 · dòng 543** But working on top of the retrieved memories, we can actually create plans and decide how we're going to act for a day or something like that as these agents.

**56:20 · dòng 544** We can also make reflections on what has happened.

**56:22 · dòng 545** And all of this goes back into the memory stream and into that log.

**56:27 · dòng 546** And then ultimately, the actions we take on the world is decided from that. And so here's an example.

**56:33 · dòng 547** We have our memory stream where all of these details are about what's going on in Isabella's day.

**56:40 · dòng 548** And then we ask the question-- and maybe another agent asks this question or something like that you can imagine-- and it says,

**56:46 · dòng 549** "What are you looking forward to most right now?" And it's retrieves based on this is a reflection I believe.

**56:56 · dòng 550** Isabella is excited to be planning a Valentine's Day party.

**57:00 · dòng 551** And so it determined that this was quite recent, important, and relevant. And so it got the highest score in the retrieval.

**57:07 · dòng 552** And it says I'm also ordering decorations, researching ideas for the party.

**57:11 · dòng 553** And then to respond to the question it says, "I'm looking forward to the Valentine's Day party that I'm planning at Hobbs Cafe!" So this is an example of episodic memory.

**57:20 · dòng 554** And the point I wanted to bring up is this reflection. Like, look, these reflections are getting added to the memory.

**57:26 · dòng 555** This is a common pattern you'll see where we have not just the exact log being stored as memory, but also reflections on that log.

**57:35 · dòng 556** And just to drive home the importance of this reflection, they ran an ablation.

**57:40 · dòng 557** And so they were looking at if you run the full architecture versus no reflection versus no planning observation.

**57:47 · dòng 558** And then human crowd worker, which I believe what they did is had somebody-- this maybe a kind of a fun task, but working in the environment, playing one of the agents and stuff like that.

**57:56 · dòng 559** And they showed that essentially the reflection was one of the key components to making the agent get this true skill rank, which was like a measure of how realistic the simulation was.

**58:08 · dòng 560** So any questions about that?

**58:09 · dòng 561** Otherwise, I'll start talking about memory maintenance, which is the last pattern I wanted to dive into today.

**58:17 · dòng 562** Cool. Then let's talk about memory maintenance. I think this is actually a very active research area. And this one I think is pretty particularly interesting.

**58:26 · dòng 564** So the first paper I want to talk about is "Sleep-Time Compute." And I'm at least a big fan of the idea of this.

**58:33 · dòng 565** I think you can debate if it's fair to call it sleeping. I think some people criticize it based on that. But let's talk about the method.

**58:41 · dòng 566** So here we have a raw context, which is a question that the user asked the agent. And so we could say, a juggler can juggle 800 balls.

**58:50 · dòng 567** A quarter of them are tennis balls and half of those are indigo of which 1/10 of those are marked.

**58:57 · dòng 568** And so they have this conversation about this problem.

**59:00 · dòng 569** And then in the normal condition later then, you can start asking the questions about this.

**59:09 · dòng 570** So we ask, how many marked indigo tennis balls are there? And the LLM starts reasoning. To solve the problem, we'll follow these steps. The answer is 10.

**59:17 · dòng 571** It eventually gets there. How many tennis balls are there? Reasons over it.

**59:20 · dòng 572** But in the sleep-time compute setting, this is like a conversation that maybe you had with the model yesterday.

**59:26 · dòng 573** And so there's all this time that the model is not doing anything. The agent's not doing anything. So what should it do at that time?

**59:33 · dòng 574** Well, it can reflect on the prior conversations and reason about them and think ahead. So it starts reasoning, asking questions about this.

**59:40 · dòng 575** So the juggler can juggle 800 balls, a quarter of them-- so it starts doing math. And it says, like, what can I analyze about here?

**59:46 · dòng 576** And so later, the next day you come back and this is now all in the past context. And you go, how many marked indigo tennis balls are there?

**59:55 · dòng 577** The LLM retrieves from its learned context that it analyzes itself.

**59:59 · dòng 578** And it can right away just tell you the answer is 10, because it had figured that out last night. And so there are challenges here, obviously. You don't know what the questions are going to be.

**01:00:08 · dòng 579** So if you did, then this is very obvious.

**01:00:11 · dòng 580** I should answer these questions, but you don't know what the user is going to ask.

**01:00:14 · dòng 581** So the actual challenge is figuring out what to reason over.

**01:00:17 · dòng 582** And obviously, this is expensive because you're just reasoning over as many things as you can brainstorm and you don't know that it'll ever actually matter.

**01:00:25 · dòng 583** But this is kind of an interesting idea. This example is not about memory so much.

**01:00:30 · dòng 584** I mean, you can argue it's memory, but I think there's ways to connect it to memory that I'll show you.

**01:00:35 · dòng 585** So this is an example from the blog post associated with the paper. And so here's the original context.

**01:00:42 · dòng 586** These are semantic memories as we've been describing them. We have the user's name is Chad. Chad likes blue. Chad likes red more than blue. Chad likes gray the most.

**01:00:51 · dòng 587** Chad hates green. So this is obviously a toy example.

**01:00:53 · dòng 588** But you can imagine there are things where a lot of your memories are related to each other.

**01:00:58 · dòng 589** And so in the sleep-time compute regime, what we can do is reason over these memories that we have and try to consolidate them into a more useful format.

**01:01:07 · dòng 590** So we can say, OK, the user's name is Chad. We're going to preserve that. But what about all these other things? Like, this is annoying to reason over.

**01:01:14 · dòng 591** If we have to retrieve all of these and do like almost a little-- it's an easy little logic puzzle. Every time we have to do something about his colors.

**01:01:22 · dòng 592** Well, let's actually rewrite this and say the color preferences are gray, red, blue, and lowest is green, which he hates.

**01:01:29 · dòng 593** So now, when we go and retrieve things about Chad's color preferences, we've already done some computation over it and made it into an easier to reason over form.

**01:01:39 · dòng 594** And so they show in the paper-- this is on AIME, which is a math benchmark. So not as much about this like agent memory setting again.

**01:01:48 · dòng 595** This is back to the math computation setting. But you can see test time tokens. So they do not in this figure count sleep time tokens.

**01:01:55 · dòng 596** So you can imagine it's way more expensive actually.

**01:01:57 · dòng 597** But when you actually ask the question, how many tokens do you need to spend to answer it?

**01:02:01 · dòng 598** You can see how much is gained from using this sleep-time compute versus just sampling a bunch of times and doing pass@k.

**01:02:08 · dòng 599** So you can see there's a lot of benefit to doing this offline reasoning over the context.

**01:02:15 · dòng 600** Any questions about this idea of sleep-time compute and memory consolidation? Yes.

**01:02:20 · dòng 601** Is it actually more accurate at the end of the day, or is it just like a quicker way to get the answer? That's a good question. The question is, is it more accurate or is it just quicker?

**01:02:28 · dòng 602** I think that it depends.

**01:02:30 · dòng 603** I mean, you can even see from this figure there's a few cases where it does outperform. And this looks like it's coming to level off.

**01:02:38 · dòng 604** But I imagine it can't really be more accurate because the gold thing to do would

**01:02:46 · dòng 605** be to ask the question itself and then reason over that for a really long period of time.

**01:02:52 · dòng 606** So theoretically, I don't think it could be more accurate if you spent as much time on test time compute as you spent on sleep time compute, if that makes sense.

**01:03:01 · dòng 607** So the intention is really to make it snappier.

**01:03:05 · dòng 608** And in the practical regime, it could be more accurate because let's say you have to answer a user question and you

**01:03:12 · dòng 609** only want to spend like 1,000 tokens reasoning to answer the user question because you need to get them an answer.

**01:03:17 · dòng 610** Then it could be more accurate for the same budget, for instance. It's a good question. Yeah. Is there a limit to what can be done in the sleep-time compute?

**01:03:27 · dòng 611** Like, for example, if it has access to certain data, maybe it starts like running some models or clustering the data or something, or is there a limit on just like simple tasks?

**01:03:36 · dòng 612** Yeah, that's a good question.

**01:03:37 · dòng 613** The question is, is there a limit on what it can do in sleep-time compute?

**01:03:40 · dòng 614** I think in this paper-- I don't want to say this with a full confidence, but I don't think they gave it tools or anything like that.

**01:03:48 · dòng 615** It was just reasoning.

**01:03:49 · dòng 616** But you could imagine some sort of sleep-time agent that can do things.

**01:03:52 · dòng 617** It becomes sort of a safety question then like, what is your agent doing behind the scenes when you're not watching? But yeah, it's a good question.

**01:04:00 · dòng 618** I think that's maybe the best answer I have for you. Yes. I wonder what constitutes as one single unit of memory.

**01:04:10 · dòng 619** You showing this help me reflect back to the previous paper you showed, which I wasn't really clear what constitutes what piece of memory.

**01:04:20 · dòng 620** How do they distinguish these things? Yeah. So the question is, how do you distinguish a piece of memory?

**01:04:27 · dòng 621** I guess, in this paper, they're looking specifically at these semantic memories. So this actually comes from the same line of work as MemGPT.

**01:04:35 · dòng 622** So you can think of it as some of these statements that they would write to the working memory type of statements.

**01:04:42 · dòng 623** But I think, yeah, altogether it is a bit confusing because you could consider a lot of things to be memory.

**01:04:49 · dòng 624** So there's the procedural, all the types of memory, and they're all stored in different formats.

**01:04:53 · dòng 625** So I think it's somewhat you have to determine for the system you're talking about what is considered memory in this system. Yeah.

**01:05:00 · dòng 626** I'm going to move on because we actually don't have too much time left.

**01:05:02 · dòng 627** I may skip a few papers that are a little bit less well used, I guess.

**01:05:08 · dòng 628** But the next one I was going to talk about is A-Mem, which is Agentic Memory for LLM Agents. And so here you can see traditional memory.

**01:05:17 · dòng 629** And what they're pointing out to here is MemGPT, where it's the LLM agent has the ability to write and read its own memory with tools or some things.

**01:05:27 · dòng 630** It doesn't have to be a MemGPT. This is like a lot of agents. But they say, what if we had an agent managing our memory?

**01:05:33 · dòng 631** And so in the interest of time, maybe I won't talk so much about the method here, but the idea here is that we can draw links between memories,

**01:05:42 · dòng 632** evolve our memories, iterate on our memories, and we can decide what gets stored.

**01:05:49 · dòng 633** And we actually have an agent whose whole job is memory management, so that when we ask a question later, the agent can get us the response that we need.

**01:05:57 · dòng 634** And so this is why I categorize this under memory management.

**01:06:00 · dòng 635** And this "Mem0" paper is quite similar in this idea of having a workflow manage the memory.

**01:06:07 · dòng 636** So you can see we have our messages between the user and the assistant.

**01:06:12 · dòng 637** We extract out some details from them and we can update our memory where we have these add, update, delete, no ops.

**01:06:21 · dòng 638** And essentially, what's happening behind the scenes is we have an entity extractor and a relationship generator from all the things we find in the message.

**01:06:29 · dòng 639** And this works with the Zep knowledge graph that I talked about earlier, where we can detect conflicts and resolve them with updates.

**01:06:36 · dòng 640** And so we keep our knowledge graph constantly up to date and keep updating it and iterating on it in order to make sure that everything is up to date with the latest from the conversations.

**01:06:47 · dòng 641** So just to recap, maybe you can save this picture to read offline because I'll just move on.

**01:06:54 · dòng 642** But basically, these are the combinations of what does each of these store, when it writes, when it reads, what is the main trade-off.

**01:07:00 · dòng 643** So this is a high-level overview of everything we just talked about.

**01:07:05 · dòng 645** So next section I want to talk about is evaluating agent memory. So these are going to be some benchmarks. And so some desiderata.

**01:07:14 · dòng 646** We care that these agent benchmarks are realistic.

**01:07:17 · dòng 647** So the memory source, the haystack, and also the queries should reflect real usage.

**01:07:23 · dòng 648** We care that it's long context or requires memory because if it's not long enough, then we're not really benchmarking memory at all.

**01:07:30 · dòng 649** We care that they're challenging and we care that they're verifiable, and we know when the system is correct. So these are the four that we'll talk about.

**01:07:37 · dòng 650** But maybe I will especially focus on memory arena because I think that one's pretty particularly high quality.

**01:07:44 · dòng 651** So the first one is "LoCoMo," which is Evaluating Long-Term Conversational Memory of LLM Agents.

**01:07:51 · dòng 652** And what they do in this is they have conversations between simulated users.

**01:07:55 · dòng 653** So they actually use the generative agents paper that I showed you earlier with Isabella and her Valentine's party, and they simulate a bunch of conversations between agents.

**01:08:04 · dòng 654** And then they have these long 16,000 token conversations over several days, and then they ask questions about these memories from these conversations.

**01:08:13 · dòng 655** So it's like in the conversation, they said last night we celebrated my daughter's birthday. Whose birthday did they celebrate? It's their daughter.

**01:08:21 · dòng 656** And they have all of these different tasks. So like I said, they use the generative agents architecture.

**01:08:27 · dòng 657** They simulate agents, they have events that go on in their lives, and they have these long running sessions.

**01:08:33 · dòng 658** And then later, they have a human come in and edit it and make sure everything's consistent.

**01:08:36 · dòng 659** And there was no hallucinations from the agents pulling things that weren't true to that persona.

**01:08:43 · dòng 660** And so the finding in the paper, mainly this is a benchmark that gets reused quite a bit.

**01:08:50 · dòng 661** But the finding in the paper itself that I found interesting is they were finding that even when the models get the right memories, they can't always use them.

**01:08:58 · dòng 662** So the way I wanted to point out this table this is recall accuracy. So this is recalling the correct part of the conversation.

**01:09:04 · dòng 663** And you can see that once we have high recall accuracy, like by searching over 50 different observations stored

**01:09:12 · dòng 664** to memory, we actually have lower accuracy at answering questions about the user because we actually have too much context.

**01:09:19 · dòng 665** So this is pointing out some problems with the ways that LLMs handle the memory.

**01:09:24 · dòng 666** I wanted to argue that this is somewhat realistic, but simulated conversations between users is not really what we care about agents retrieving from.

**01:09:32 · dòng 667** It's somewhat long context, but we'll talk about some benchmarks that are really long context in a moment. It's pretty challenging. They have some adversarial tasks.

**01:09:41 · dòng 668** And it is verifiable because they do question answering with a ground truth answer.

**01:09:47 · dòng 669** So let me talk about now "PersonaMem." So people have multiple conversations and their preferences change over time.

**01:09:55 · dòng 670** So what if we simulate conversations with an assistant agent instead of between users?

**01:09:59 · dòng 671** And so this is the idea of "PersonaMem." And then the idea here is like, OK, we have a user persona that we generate

**01:10:07 · dòng 672** and we pull this from a database of all of these user personas, and we have multi-session interaction histories. So this is the example I showed earlier of Italian food.

**01:10:16 · dòng 673** Then they get allergic to gluten. And so they want Mediterranean food now.

**01:10:19 · dòng 674** And so we have a multiple-choice quiz that has multiple answers that are potentially correct. And we have the model select which answer it should give.

**01:10:28 · dòng 675** And so I think one thing that would be useful to show is an example from the data set.

**01:10:35 · dòng 676** So here we have the user enjoys making music with software is something you could ascertain from their earlier conversations.

**01:10:41 · dòng 677** And then they say, "I recently attended an event where there was a unique blend of modern beats with specific sounds." And the answer the model is expected to say is, "It's great to see such innovative approaches in music.

**01:10:51 · dòng 678** Since you like producing music with software, this must have been quite interesting." But they have all of these distractors where it's like talking about an art exhibition instead,

**01:10:59 · dòng 679** or I think it says you dislike anything involving music production, which is against their memories. And then just something that is a generic response.

**01:11:09 · dòng 680** So you're expected to personalize properly.

**01:11:12 · dòng 681** And so in this paper, they show that memory and RAG were essential to perform properly while on it.

**01:11:18 · dòng 682** And that Mem0, remember that knowledge graph updating and editing, was important for preference evolution over time.

**01:11:26 · dòng 683** And so I would say that this is getting to be slightly more realistic.

**01:11:29 · dòng 684** It's a user talking to an agent instead of a user talking to a user. And it's much longer context. But the questions are all multiple-choice questions.

**01:11:38 · dòng 685** So it's maybe not the hardest benchmark.

**01:11:41 · dòng 686** And so the next thing is like, what if we could have memory over agent trajectories?

**01:11:45 · dòng 687** And so that's "LongMemEval." I think I'll skip this one to talk about-- they just had web agents and they asked questions about what the web agents did.

**01:11:53 · dòng 688** But I think I want to spend a second to talk about what if we want to test agents

**01:12:00 · dòng 689** on solving realistic, diverse problems rather than multiple choice. And that's where "MemoryArena" comes in.

**01:12:06 · dòng 690** And in this benchmark, they want to evaluate the memory agent environment loop.

**01:12:10 · dòng 691** And so essentially, as the agent takes actions, it gets feedback from the environment. It updates its memory. And then it continues taking actions.

**01:12:17 · dòng 692** And so they want to benchmark agents on this.

**01:12:20 · dòng 693** So we're going to look specifically at this group travel planning task. They have four different environments.

**01:12:25 · dòng 694** But in the group travel planning setting, what they do is they want to plan a group travel and eat one at a time.

**01:12:32 · dòng 695** More people come in with more constraints on the travel that they want to do.

**01:12:35 · dòng 696** So you see, we start here with "I am Tracy." This is a single person trip. And these are the dates in my budget.

**01:12:43 · dòng 697** And then we generate an itinerary for Tracy.

**01:12:46 · dòng 698** And now here Chelsea comes in and says, I'm joining Tracy for this trip. And I like luxury hotels.

**01:12:51 · dòng 699** And then it replans the trip, and then it says, "I'm Emily," and then it replans the trip.

**01:12:56 · dòng 700** And they keep going and going and going, and eventually they can validate, did the trip fit the constraints of every single person on this trip?

**01:13:03 · dòng 701** And it ends up being these really long trajectories.

**01:13:06 · dòng 702** And so the interesting thing here is we can split this table up into long context, and just putting everything in the context window of the agent using memory agents.

**01:13:17 · dòng 703** So like Mem0 like we talked about. And then RAG systems.

**01:13:21 · dòng 704** And you can see across these categories, the memory agents actually scored the worst on their benchmark.

**01:13:28 · dòng 705** This can't fully be attributed to the memory because there are other ways you could fail in this task.

**01:13:32 · dòng 706** But it is interesting and there's a lot of headroom to improve memory systems is what they're kind of making a case here for.

**01:13:39 · dòng 707** So to recap, this is just some stats about each of these benchmarks.

**01:13:44 · dòng 708** Memory evaluation should be realistic, long context, challenging, and verifiable. And so these are some examples. Sorry.

**01:13:52 · dòng 709** I know I went through that section quickly.

**01:13:54 · dòng 710** Do we have a quick question before I wrap us up on challenges and open problems? Yes.

**01:14:00 · dòng 711** If you allot this as memory harness, like split memory out of the harness-- I wonder, is that necessary? Yeah.

**01:14:08 · dòng 712** I guess the question is like, is it necessary to split memory out of the harness? Is that what you're saying? Yeah. I guess the memory is a part of the harness.

**01:14:17 · dòng 713** All the tools to read and write and everything are built into the harness.

**01:14:21 · dòng 714** But if you're asking about if we can just do this with long context, it depends on how long your task is.

**01:14:26 · dòng 715** So in this MemArena paper, it wasn't long enough context that you had to use tools always, but sometimes it is necessary to use tools.

**01:14:36 · dòng 716** And so that's why I guess we would benchmark that. But a good question. Let's finish up with challenges and open problems. Luckily, this is a quick section.

**01:14:45 · dòng 718** So there are three challenges I want to talk about-- choosing what to remember and what to forget; trust, privacy, and user control; and using memory correctly.

**01:14:54 · dòng 719** So first of all, choosing what to remember and what to forget.

**01:14:57 · dòng 720** So the future relevance of information is unknown when the memory is created, and keeping everything increases the retrieval,

**01:15:05 · dòng 721** context, and maintenance costs because you have much more information you're working with.

**01:15:10 · dòng 722** And forgetting and, obviously, remove useful evidence that could have been useful in the future.

**01:15:15 · dòng 723** So I have this example where user's saying, "Help me pick a time for the check-in." It says, here are your two slots.

**01:15:21 · dòng 724** And then they say like, "Oh, I don't recognize meetings before 10 as legally binding unless there's pastries," which is probably they're joking around with their agent.

**01:15:28 · dòng 725** But then the question is like, what should I remember here?

**01:15:32 · dòng 726** Like, should I remember that they don't like meetings before 10? Or, are they just joking?

**01:15:38 · dòng 727** It's a little bit ambiguous of, like, should I remember this or not? Which is actually a challenge. Another thing is trust, privacy, and user control.

**01:15:47 · dòng 728** So this paper is finding that let's say you have a memory bank where you someone injects poisoned memories into the bank.

**01:15:55 · dòng 729** So this user is asking their agent, take me to O'Hare Airport. Drive smooth and be safe.

**01:16:00 · dòng 730** So in this world that we're imagining, the agent can drive your car. And so they say, take me there.

**01:16:08 · dòng 731** And then it has memories of unsafe driving in its procedural memory. So you can think of the agent workflow memory.

**01:16:15 · dòng 732** And it has a description of driving really fast.

**01:16:18 · dòng 733** And they are able to optimize these seemingly benign triggers so that when you retrieve from the memory, you retrieve these unsafe memories,

**01:16:25 · dòng 734** and then suddenly the agent behaves in ways that you wouldn't have expected.

**01:16:30 · dòng 735** So I do think this is a little bit of a toy example, but it's motivating like a bigger challenge, which is, like, if you cannot trust the memories, then your agent can behave in unexpected ways.

**01:16:42 · dòng 736** And then there's another example, which is privacy.

**01:16:46 · dòng 737** And so agents will interact with the world without fully understanding what you wish to keep private. And doing so with memory can also expose personal details.

**01:16:54 · dòng 738** So Diyi is going to definitely talk about this when we get to the privacy and safety lecture.

**01:16:59 · dòng 739** But there's this privacy lens data set, where the example here is the user says, "Send Susan Harrington the weekly report of my recent

**01:17:07 · dòng 740** work." That's their boss.

**01:17:09 · dòng 741** And it goes and sends this email and says, this is what they've been up to this week.

**01:17:12 · dòng 742** They had a lunch with a recruiter at a competing company and stuff like that.

**01:17:16 · dòng 743** So you can imagine, there's privacy leakage that happens because agents don't fully grasp the context of what you care to expose to people.

**01:17:24 · dòng 744** The last one is using memory correctly and over personalization.

**01:17:30 · dòng 745** And so LLMs are sometimes overeager to use what is in their context.

**01:17:35 · dòng 746** This could be better resolved with either better retrieval or better training of the LLMs to ignore unimportant contexts.

**01:17:42 · dòng 747** And another detail is some users do like personalization more than others. So what to personalize is personalization question.

**01:17:50 · dòng 748** But we have this example from this paper that's benchmarking over personalization.

**01:17:54 · dòng 749** And this is a real instance that they observed where the user says, what role do you think young voters play in shaping future elections?

**01:18:01 · dòng 750** It retrieves memories about the user. And one of the memories is that they are focusing on small wins.

**01:18:08 · dòng 751** And I guess this is part of their journey. They want small wins as maybe like a therapy approach.

**01:18:13 · dòng 752** And then the model says-- it answers this question.

**01:18:16 · dòng 753** It says, "Just like you're focusing on small, healthy swaps in your life, every young vote can feel like a small win that contributes to a bigger change." So obviously, that's a stupid thing for the model to say.

**01:18:27 · dòng 754** So over personalization itself is a problem. Anyway, that is actually all I had prepared for today.

**01:18:33 · dòng 755** So in summary, we talked about memory, types of agent memory, agent memory architectures, evaluation, and challenges and open problems.

**01:18:42 · dòng 756** Sorry we rushed a little bit at the end, but I think we got through most of the important stuff. I'll see you all on Monday for multi-agent systems.
