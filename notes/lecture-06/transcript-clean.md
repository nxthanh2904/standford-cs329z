# Transcript tách định dạng — lecture-06

Giữ nguyên lời ASR, chưa nghe/hiệu đính audio; không sửa tên riêng bằng suy đoán. Dòng là số dòng raw từ 1. Chỉ bỏ nhãn thời gian lặp và tiêu đề giao diện.

**00:00 · dòng 3** Today's lecture is on agent design patterns and scaffolds.

**00:08 · dòng 4** So today we're talking about design patterns, and this is not something new to agents. Design patterns are pervasive in software engineering.

**00:16 · dòng 5** I have this textbook on the left.

**00:18 · dòng 6** I'm not sure how many of you had to read this textbook in undergrad, but I had to take a course from this textbook, and there's 23 design patterns that they list in software-- 22, something like that.

**00:30 · dòng 7** And software engineering, it's very common to have these design patterns that describe ways of writing good software for making

**00:38 · dòng 8** extensible code, code that people can understand and read and use and build upon.

**00:43 · dòng 9** I put an example of a singleton, which is a software design pattern, on the right, and we can have design patterns for building agent systems as well.

**00:51 · dòng 10** But I had this quote to motivate us today.

**00:53 · dòng 11** "Patterns are half-baked, meaning you always have to finish them yourself and adapt them to your own environment." So while patterns are going to be useful ways of thinking

**01:01 · dòng 12** about how we build agents and can guide your thought, make sure that you're not reliant on these patterns.

**01:07 · dòng 13** So be creative, build on top of it.

**01:10 · dòng 14** So today we're going to talk about how, when building an agent system, you have to make a lot of design decisions.

**01:17 · dòng 15** Today we'll introduce design patterns that will help you make these design decisions.

**01:21 · dòng 16** And in practice, you're going to have to customize your own solutions.

**01:25 · dòng 17** So the learning objectives for today are to define common design patterns for both workflows and agents.

**01:32 · dòng 18** So we'll do a quick review from last lecture where we talked about the distinctions there.

**01:36 · dòng 19** We're going to compare and contrast different design patterns for context management for agents.

**01:42 · dòng 20** And then we're going to finish by analyzing the design decisions present in a production agent harness, which is Pi.

**01:49 · dòng 21** And Pi is nice because it's very extensible. So a lot of open source agents build on top of it.

**01:55 · dòng 22** So the topics we're going to cover today, we're going to start with a review on what the difference between workflows and agents are, which we covered last time.

**02:02 · dòng 23** So we're only going to do a quick five minute review there.

**02:05 · dòng 24** We're going to spend 15 minutes on workflow design patterns, talking about the ways that you can engineer workflows and some practices that people have developed for that.

**02:15 · dòng 25** Then we're going to go into two sections on agent design patterns, so reasoning and acting and how you can build designs around that, and then also context management, which

**02:24 · dòng 26** is a critical part of building modern AI systems, agent systems. And then we're going to do a case study.

**02:30 · dòng 27** Any questions about the lecture overview today? Yes.

**02:37 · dòng 28** Will there be-- are there [INAUDIBLE] specific [? customers every time? ?] Are there areas that you don't just because it will irritate everyone and make it less understandable?

**02:47 · dòng 29** Yeah, this is a good question.

**02:49 · dòng 30** The question is, like I mentioned, we need to customize every time, but is there anywhere that you don't customize?

**02:55 · dòng 31** I think that agents are pretty novel, and so things are still ironing out.

**03:00 · dòng 32** But a few things that I think will hold for a while are going to be the reasoning design pattern that I'll talk about.

**03:07 · dòng 33** Like ReAct has been pretty persistent, so I'll point that out.

**03:10 · dòng 34** And then MCPs are sort of growing as a very common way to structure your tools.

**03:18 · dòng 35** So there is some consistency there.

**03:21 · dòng 36** But I think because it's such a nascent area, things are evolving quite a bit. Good question. Any other questions before we get in?

**03:29 · dòng 38** Cool. All right. We're going to start with our review on workflows and agents.

**03:33 · dòng 39** So you'll recognize this from last lecture, this sort of spectrum. Where does the control flow lie?

**03:39 · dòng 40** And on the left, we have models, in the middle, we have workflows, and on the right, we have agents.

**03:45 · dòng 41** And the distinction is the model is a piece that you call in the system.

**03:49 · dòng 42** A workflow, all of the logic and orchestration lies in the program code itself.

**03:53 · dòng 43** So we wrote some examples of that with our email last time, parsing the email and adding it to the calendar.

**04:00 · dòng 44** And then all the way on the right here, agents, the control flow is a responsibility of the AI model. So some examples.

**04:07 · dòng 45** I'm sure you're familiar with the latest and greatest LLMs for models.

**04:12 · dòng 46** We showed some email categorization and stuff like that as a type of thing you'd build as a workflow.

**04:17 · dòng 47** And then here on the right, if you're building a customer service agent or a coding agent, these are agents. And so where does the control flow lie?

**04:25 · dòng 48** I like this little sketch plot from a blog I was reading. You can see on the y-axis, we have predictability.

**04:31 · dòng 49** On the x-axis, we have agency, which I think you can define as this idea of where the control flow lies or the flexibility of the system to take actions.

**04:41 · dòng 50** And you can see workflows are these more predictable systems than agents because the control flow is in the program logic, so you specifically define what's going to happen.

**04:50 · dòng 51** But agents are more adaptable, flexible, because the control flow lies in the LLM.

**04:56 · dòng 52** But then that also makes it less predictable and harder to evaluate, harder to optimize. So I have this example from last lecture.

**05:04 · dòng 53** If you remember, we had an email. We extracted out the events. We picked an emoji and we added it to our calendar. And that's an example of a workflow.

**05:12 · dòng 54** And then an agent, we have the model constantly calling tools and getting the observations back from those tools and calling more tools until it decides that it's done.

**05:22 · dòng 55** So here is this last little table to summarize what the difference between workflows and agents are.

**05:29 · dòng 56** The control flow for a workflow lies in the code, whereas for the agent, it lies within the LLM to decide what tools to call, what to do next.

**05:38 · dòng 57** Adaptation, workflows are these fixed programs that may have branching and routing and looping like any other software that you would write.

**05:47 · dòng 58** But instead, an agent can adapt and choose the next actions based on its observations.

**05:53 · dòng 59** So you can imagine the control flow graph looks different every time you run it.

**05:58 · dòng 60** The best fit for a workflow are these tasks with a clear, repeatable structure where you know exactly what you're getting, whereas an agent is useful to explore and make flexible decisions.

**06:08 · dòng 61** And then I put this example here, like classifying a support ticket, retrieving a policy, and drafting an automatic reply would be something a workflow could do if you just want something to automatically respond when you get an issue request.

**06:21 · dòng 62** But if you need something to resolve the support ticket, then you might need an agent to investigate what the problem is, use tools to solve it. So this is an example.

**06:29 · dòng 63** Both of these are this IT customer support setting.

**06:32 · dòng 64** But in one case, it's just looking up the policy and replying. In the other, it's actually going and solving the issue. So any questions about workflows versus agents?

**06:41 · dòng 65** Otherwise, we'll dive into the design patterns behind them. Great.

**06:47 · dòng 67** So workflow design patterns, we're going to start with the Anthropic workflow taxonomy, which comes from this post from Anthropic on how to build effective agents.

**06:57 · dòng 68** And so these are the five design patterns we're going to cover today. The first one is prompt chaining. And don't worry, I'm going to go into detail on all of these.

**07:05 · dòng 69** This is just an overview.

**07:07 · dòng 70** But prompt chaining has you decompose the problem into a series of calls. Routing will route the task.

**07:14 · dòng 71** So you'll have some step that decides where the task will go, which LLM it goes to, or which workflow, or you can swap out the prompt for the LLMs.

**07:24 · dòng 72** Parallelization divides the work amongst multiple threads.

**07:28 · dòng 73** So you can split up the work and have multiple threads going at the same time.

**07:32 · dòng 74** And then orchestrator workers will identify subtasks and have different workers complete each of these subtasks.

**07:39 · dòng 75** And finally, the evaluator-optimizer pattern, you have the LLM generate an output, you have an LLM review the output, and give feedback.

**07:47 · dòng 76** And then it goes back to the generator, and you have this sort of loop to optimize. So let's dive into the details of these.

**07:55 · dòng 77** The first one is going to be prompt chaining.

**07:57 · dòng 78** And so with prompt chaining, what we'll do is we'll have an LLM output something, and then we can have some gate.

**08:05 · dòng 79** In this case, this is like an if-else sort of thing, branching, and it decides if it passes some condition, it goes to another LLM, and then the output of that goes to another LLM.

**08:14 · dòng 80** And the idea here is you could have something where you write a prompt, right?

**08:18 · dòng 81** In our case of the email, for instance, we could have said, given this email, extract all of the events, pick an emoji, and call the command to add it to the calendar.

**08:30 · dòng 82** But we chose to split those into separate calls. First, extract the events, then pick the emoji.

**08:35 · dòng 83** The idea for this is you want to decompose and you're trading off latency for accuracy because two language model calls is going to likely be slower than one.

**08:44 · dòng 84** The exception to that is maybe you did two calls with reasoning or something like that instead of one call, no reasoning.

**08:49 · dòng 85** But for the most part, two calls to the LLM is going to take longer than one call.

**08:53 · dòng 86** But you're choosing that because it's easier if you decompose these into individual calls.

**08:58 · dòng 87** And it's especially useful when the task is complicated and can benefit from this decomposition.

**09:02 · dòng 88** So maybe the calendar example isn't the best example of a complicated task, but you can imagine as tasks get more complicated, you might need to decompose.

**09:10 · dòng 89** Any questions about that?

**09:12 · dòng 90** Cool. Then the next design pattern is routing.

**09:19 · dòng 91** So in this case, you have an input.

**09:21 · dòng 92** You'll have an LLM process that input and then dispatch it to some downstream things. So you can think of the LLM here as a switch statement, almost.

**09:30 · dòng 93** And what you're doing is you can have different sizes of models of different capabilities.

**09:36 · dòng 94** You could have different specialized models, or you could even just have different prompts to these models.

**09:41 · dòng 95** And you can say, we're going to classify this input and route it appropriately to the next LLM.

**09:47 · dòng 96** And so this helps when you might have several categories that you want to process differently. So maybe the first step would be routing.

**09:55 · dòng 97** Is this an email about events?

**09:57 · dòng 98** Is this an email about an action item that I need to process or something like that?

**10:02 · dòng 99** And then you can route it to the appropriate downstream workflow from there. And then this is also useful if you want to save money and time.

**10:10 · dòng 100** Because imagine you could actually design a workflow where it's a math problem solving thing, and the first model call is to determine the difficulty of the math problem.

**10:20 · dòng 101** And if it's a simple problem, we're going to give it to a really small 3B model.

**10:24 · dòng 102** But if it's a frontier math problem, maybe this needs to go to GPT 5.4 or something like that.

**10:31 · dòng 103** So this is the idea of the routing design pattern. The next one is parallelization.

**10:37 · dòng 104** So there's two types of parallelization. One is sectioning.

**10:44 · dòng 105** You can notice the difference between parallelization and routing is what is deciding to do the routing here.

**10:50 · dòng 106** In this case, the LLM is routing two different workers.

**10:54 · dòng 107** But in this case, we have decided that our workflow is always going to branch out. And so this is probably based on the control flow.

**11:01 · dòng 108** And so we can section by splitting up parallel independent work. An example of this is in the chatbot setting.

**11:09 · dòng 109** People might ask harmful things to a chatbot.

**11:12 · dòng 110** And so you might want to parallelize across a classifier that decides is this safe to respond to while also starting to generate the response.

**11:21 · dòng 111** And then if the classifier determines it's unsafe, you just wouldn't show that response. So this is an example of why you'd parallelize.

**11:28 · dòng 112** And then voting is another reason you can parallelize where you actually process the same input several times

**11:35 · dòng 113** and the aggregator decides, OK, the responses were-- you solve this math problem five times.

**11:42 · dòng 114** You got the same solution three of the five times. That's the solution that we're going to move on with.

**11:47 · dòng 115** And so the sectioning enables focusing each call on an individual aspect.

**11:52 · dòng 116** So if there's multiple things you wanted to process, another example would be, let's say you're building an LLM as a judge evaluation system, and you have a rubric with 10 items, you might process all 10 of those items in parallel.

**12:03 · dòng 117** And then it's also more focused, but it's not adding to your latency.

**12:07 · dòng 118** So that's an example of why you'd want to use parallelization. We also have the orchestrator workers pattern.

**12:14 · dòng 119** And so this one is somewhat related to, you see the router. I mean, they're all kind of this branching.

**12:21 · dòng 120** But in this case, the main difference between parallelization, for instance, is that the orchestrator is dynamically deciding how many workers to dispatch to.

**12:31 · dòng 121** So essentially, you could actually think of this as-- let's say I gave a really, really hard coding task, like build Photoshop from scratch or something like that.

**12:42 · dòng 122** That's something that's going to require a lot of independent pieces. It's like, OK, I need to build the UI. I need to build the color picker.

**12:50 · dòng 123** So you can dispatch these all as tasks and say, OK, each of these sub-agents needs to work on this. The same thing applies to workflows too.

**12:58 · dòng 124** And I'll show an example of an orchestrator worker pattern in a slide in a moment.

**13:02 · dòng 125** But basically the LLM dynamically breaks down the tasks and then delegates to worker LLMs.

**13:07 · dòng 126** And so this is useful when it's more challenging to anticipate the nature and the number of subtasks that are needed to solve a problem.

**13:16 · dòng 127** And it's similar to parallelization but the main difference is the dynamic nature that the LLM is deciding how many to dispatch to.

**13:23 · dòng 128** And our last pattern is the evaluator-optimizer sort of loop here.

**13:28 · dòng 129** And so what happens here is the LLM first generates a solution or an output, and then another LLM evaluates it and provides feedback.

**13:36 · dòng 130** And this goes back.

**13:37 · dòng 131** If it can decide to accept that or reject it, it can go back to the generator, and you loop until you optimize it.

**13:43 · dòng 132** So there's some conditions for why you'd actually want to use this.

**13:46 · dòng 133** First of all, you would actually care that there's clear articulable feedback that you can give, because if there's not a way to articulate what

**13:55 · dòng 134** is good or bad about a solution, then iterating on it with LLM-based feedback doesn't make sense as the way to optimize it.

**14:02 · dòng 135** It also matters that the LLM is capable of providing that feedback.

**14:05 · dòng 136** So what I mean by this is there's some situations where maybe the type of feedback you want to optimize for is like human preferences or something like that the LLM doesn't have a good sense of.

**14:15 · dòng 137** Then you might need to think of more user-in-the-loop ways of optimizing your system or something like that rather than using an LLM for this.

**14:21 · dòng 138** But if you have these two conditions that there's a way to articulate the feedback and that LLMs are capable of providing that feedback,

**14:28 · dòng 139** or you could even imagine some sort of external verifier providing this feedback, then this is a pattern that's really nice for optimizing the output there.

**14:37 · dòng 140** So that is overall the taxonomy.

**14:41 · dòng 141** I'm going to do an example of how we can compose these and put them together.

**14:45 · dòng 142** Any questions about this taxonomy or design pattern space?

**14:51 · dòng 143** Cool. Then I'm going to talk about how we can compose them.

**14:57 · dòng 145** So real systems are actually compositions of these basic patterns.

**15:02 · dòng 146** So I have these toy examples like the email thing that I showed you where you just route to the emoji picker and stuff like that.

**15:11 · dòng 147** But a real system is going to largely be more complicated than that. So I'm going to provide an example of a real system now.

**15:18 · dòng 148** The system I'm going to show is called STORM and this was a paper in 2023, 2024.

**15:25 · dòng 149** And the idea was, let's take a query from a user wanting to learn more about something and generate a full Wikipedia article for them with citations and references and everything.

**15:36 · dòng 150** So the idea here, let's see, I'd say I'd like to know more about the 2024 Hualien City earthquake.

**15:43 · dòng 151** And then STORM can go generate a table of contents, do all of the research to build the article, write a full Wikipedia-style length article about this topic.

**15:54 · dòng 152** So you can imagine this is something that a workflow can be good for because it actually is definable, all the steps that you'd want to go into this,

**16:01 · dòng 153** but it's going to be more complicated than just an LLM call. Here is how STORM works. This is the outline generation process.

**16:10 · dòng 154** And I'm going to walk us through it.

**16:12 · dòng 155** So first of all, we start with the topic T. That was the discussion of the earthquake that we wanted to learn more about.

**16:21 · dòng 156** And so first of all, it runs a survey where it searches for related articles. And then it identifies perspectives in these articles.

**16:29 · dòng 157** So it's generating a bunch of things like this could be, we want the perspective of seismologists and geologists and politicians and residents of the city.

**16:39 · dòng 158** And what are all the perspectives that we could care about? So it generates a whole bunch of these perspectives.

**16:43 · dòng 159** And then it goes into this sort of loop over here, where it first asks questions from each of these perspectives, searches for the answers,

**16:52 · dòng 160** and has this expert that does the search and responds to these questions. So the perspective gets its questions answered.

**17:02 · dòng 161** And this loops for a while until you get a full conversation.

**17:07 · dòng 162** And then the conversation has, for each of these perspectives, it will say, OK, the seismologist wanted to know, what was the magnitude? And what was this?

**17:15 · dòng 163** And all of this conversation context is there. And they use that to generate an outline.

**17:19 · dòng 164** And then in parallel to this, it goes straight from the topic to an initial draft outline, which is maybe the initial system you would think to generate an article here.

**17:27 · dòng 165** It's like, let's go from topic to outline to article.

**17:30 · dòng 166** And so it gets an outline out of this, and then it has a process of writing the article based on the references that it collected and the outline, which I'm not picturing here.

**17:39 · dòng 167** But let's label what this workflow actually is based on the design patterns you just learned.

**17:44 · dòng 168** So first of all, this is an example of orchestrator workers.

**17:49 · dòng 169** So it's a little bit similar to parallelization in this instance, but I think it's still an example of orchestrator workers, where we generate a bunch of perspectives.

**17:58 · dòng 170** At the initial creation of this program, we didn't define that.

**18:03 · dòng 171** You need to create three perspectives and these are the perspectives.

**18:06 · dòng 172** Instead, we went from the topic and generated however many perspectives we thought were relevant to this topic.

**18:12 · dòng 173** I think in the code itself, there's a hyperparameter where you can set a maximum.

**18:16 · dòng 174** But the LLM is actually deciding how many perspectives should we generate for this article.

**18:22 · dòng 175** So that's an example of orchestrator workers, because each perspective then goes through the next part of its workflow independently.

**18:29 · dòng 176** This is similar to evaluator-optimizer here.

**18:33 · dòng 177** I think the reason you might think of it slightly differently is because here we're generating questions and getting answers.

**18:38 · dòng 178** But I think it's still related in that you are generating an output and getting feedback and then generating the next output.

**18:45 · dòng 179** So you're creating this conversation loop here where an agent is giving feedback on another agent's work. So you loop on that to create this conversation.

**18:53 · dòng 180** Over here, we have prompt chaining, where we first do a topic, generate the survey, and then generate an outline based on the research.

**19:01 · dòng 181** So we have a series of calls here.

**19:04 · dòng 182** And then this whole system is parallelization, because we pre-programmed that we were going to have this branch where we directly generate,

**19:11 · dòng 183** and this branch where we generate all these conversations.

**19:14 · dòng 184** And so this runs in parallel and comes together to form the outline. So any questions about the STORM system? I'll show some results from it, but this is how it applies.

**19:23 · dòng 185** Yes. Did it have internet access, or is it a complete offline system? Good question. The question is, did it have internet access? Yes.

**19:30 · dòng 186** It can search online to find sources. Any other questions? Yes.

**19:37 · dòng 187** I'm not entirely sure why it doesn't directly generate a draft outline.

**19:44 · dòng 188** It doesn't make a lot of sense to go through the steps on the right compared to what you just did on the left, which is just direct generation?

**19:54 · dòng 189** Sure, yeah.

**19:55 · dòng 190** So the question is, why do you need to do all the steps on the right when the steps on the left would have gotten you to an outline?

**20:01 · dòng 191** I'll show some results in a second, but this was a research paper, and they show that you get a lot more diversity and a lot better

**20:08 · dòng 192** articles by doing this workflow on the right where you get diverse perspectives and survey them.

**20:14 · dòng 193** So that was the reason, is inducing this diversity and getting a broader perspective.

**20:18 · dòng 194** Yes. I have a question.

**20:23 · dòng 195** I think many of these are multi-agents, so it's very hard to compare like 5 or 10 or 20, so they often do the work, right?

**20:34 · dòng 196** I guess the statement is that a lot of them are multi-agents.

**20:37 · dòng 197** It seems like because they are multi-agent systems, so it's hard to compare them or benchmark them.

**20:44 · dòng 198** Yeah, so I guess the question is, how do you benchmark multi-agent systems and compare against multi-agent systems? Yeah. Yeah.

**20:52 · dòng 199** So we're going to talk on next Monday about multi-agent systems, so I will include some there.

**20:57 · dòng 200** I think you have to be careful about-- I guess you have to define what you care about to compare.

**21:03 · dòng 201** For instance, if I care about cost, then the multi-agent system, maybe there's some Pareto curve of cost and accuracy,

**21:10 · dòng 202** and a multi-agent system costs quite a bit more, but it's also more accurate. So you'll define what the parameters you care about are. And you can compare in that way.

**21:18 · dòng 203** So we'll hold the discussion on multi-agent until next Monday, but good question. Yeah, another question?

**21:22 · dòng 204** So I see a loop in the export, so does the export generate multiple answers?

**21:27 · dòng 205** How many times do you loop around? Good question.

**21:33 · dòng 206** The question is how many times do you loop around, and is each question sort of a different question, I think was the question.

**21:39 · dòng 207** And so the answer is, this is something that I believe is set as a hyperparameter in the script. So you define the max conversation length.

**21:48 · dòng 208** I think, if I remember correctly in the paper, they have part of the prompt that says, say, thank you for answering my questions when you're done asking questions.

**21:55 · dòng 209** And so the LLM itself can actually break out of the loop.

**21:58 · dòng 210** And then if the conversation is going too long, it automatically cuts the conversation loose.

**22:04 · dòng 211** So it's a design decision in the system, a good question. And last question, yeah. OK, 3.0 walkers got changed.

**22:13 · dòng 212** So the bigger LNF, the more copy of the one, is the one dispatching these walkers.

**22:19 · dòng 213** I mean, system prompts make them take on the role of a geologist,

**22:26 · dòng 214** I guess, following up with this question, but how does the model determine that, OK, that's good enough answer?

**22:36 · dòng 215** Oh, good question.

**22:38 · dòng 216** Yeah, I think the question, correct me if I'm wrong, is like, OK, so a big model does the dispatching into all of the different perspectives and then how does it decide when an answer is good or not?

**22:50 · dòng 217** So you could have the smaller models just keep going to the world and the amount of companies to prove that and you could have the LLM and George, but OK, you're good enough.

**23:00 · dòng 218** To think about the possible-- Yeah, so this is a good question, like why, so you could have the big LLM overseeing the work of the smaller LLM and having--

**23:08 · dòng 219** So in this case, I don't think that the system does have a supervisor LLM decide that the work of a smaller LLM was good or bad.

**23:17 · dòng 220** I think, I don't recall, but I think they might even use the same size LLM throughout the whole process.

**23:24 · dòng 221** But what I will say is that's another thing you can do.

**23:27 · dòng 222** You can design the system to do this sort of-- that's somewhere where that ties into the evaluator-optimizer pattern,

**23:34 · dòng 223** where your evaluator could be a bigger model and decide that the work was sufficient or insufficient from the smaller model and give it feedback to go work again and stuff like that.

**23:43 · dòng 224** So I think you could imagine, I don't think they decided to do that here because it's already becoming a kind of expensive system.

**23:50 · dòng 225** You can imagine another loop here where it's like a supervisor model decides this conversation was high enough quality and covered enough diversity or no, go ask more questions or something like that.

**24:00 · dòng 226** But that's not what they did here. Some perspectives might not be as much as possible. Yeah, that's a very good point.

**24:08 · dòng 227** Some of the conversations might go more in-depth than others, and I don't think they necessarily controlled for that. But I'm going to move on to some results.

**24:16 · dòng 228** So these are some results of the STORM system.

**24:20 · dòng 229** So you can see they had some baselines here, and the baselines here are directly generating an article

**24:28 · dòng 230** without doing this whole outline process, which I think was maybe one of the questions earlier, is like, could you just do that?

**24:34 · dòng 231** Or I think you can actually ablate away the outline writing stage from STORM and try to just generate the article.

**24:41 · dòng 232** And then they have retrieval-augmented generation and ORAG, which is like Oracle RAG, I believe,

**24:49 · dòng 233** which is just like you have the references that a human actually use for generating this article.

**24:55 · dòng 234** And then you can see that the similarity with human-written articles is much higher for STORM.

**25:00 · dòng 235** And when they had an LLM graded on a rubric, the STORM system scored higher on these categories of interest, organization, relevance, coverage.

**25:11 · dòng 236** So that's all for STORM.

**25:13 · dòng 237** Now we're also going to talk about Archon, which is an architecture search framework for inference time techniques.

**25:19 · dòng 238** And I think this paper is kind of interesting because it does a nice job of tying together those concepts that I just showed you into how you can automatically build workflows out of them.

**25:29 · dòng 239** So the idea here is we have a set of inputs, which would be target benchmarks that we want to optimize for,

**25:36 · dòng 240** our budget for how much we're willing to spend on inference, and a whole bunch of available LLMs.

**25:42 · dòng 242** So in this case, we are going to be swapping out bigger and smaller LLMs at each step.

**25:47 · dòng 243** And then we have all these inference time techniques, which you can think of as the workflow taxonomy sort of things that I just showed you.

**25:54 · dòng 244** You can route to different things. You can have verifiers, all of these. And I'll go into more depth what these are in a second. And then you actually optimize the architecture.

**26:04 · dòng 245** So you generate a potential candidate architecture. And then you sample how well does this do on the benchmark. You use that to optimize.

**26:11 · dòng 246** They do a Bayesian search, which I won't go into details on the search algorithm itself.

**26:16 · dòng 247** But they keep iterating and trying different inference techniques out. And then the output is an architecture for a workflow.

**26:24 · dòng 248** So let's talk about what these inference time techniques are. First of all, we have a generator. And the generator just is the simplest thing.

**26:33 · dòng 249** It takes a query, and it generates a response.

**26:36 · dòng 250** So that's just a building block that you need to solve problems in this setting.

**26:41 · dòng 251** Fuser will take multiple candidate responses and fuse them together into a single response. So this is like aggregating, essentially. And it's an LLM that does this, so it looks at multiple inputs.

**26:51 · dòng 252** And it does some reasoning over it and decides to fuse it together into one output. Then we have a critic.

**26:59 · dòng 253** And so this will generate strengths and weaknesses for each candidate response.

**27:02 · dòng 254** So you can think of this as along that evaluator optimizer paradigm, where it's giving feedback on a response. We have ranker.

**27:11 · dòng 255** And what the ranker does is take a bunch of responses and it ranks them in order of how likely it believes this to be the correct answer.

**27:19 · dòng 256** We have a verifier, which reasons over the answer and corrects it if it believes that it's incorrect.

**27:27 · dòng 257** So this one's two calls.

**27:29 · dòng 258** So it first looks at the answer, gives reasoning for why it thinks it's correct or incorrect, and then they decide to regenerate an answer.

**27:36 · dòng 259** Unit test generator is especially useful for math and stuff like that.

**27:40 · dòng 260** Although I guess in this paper, the unit tests are almost evaluation conditions, if I remember correctly.

**27:45 · dòng 261** So they're actually saying things like it needs to pass this criteria, and the criteria is like it should be concise, or it should be well explained, or something like that.

**27:55 · dòng 262** And so that later you can have the unit test evaluator run and decide if it passed the unit test or not.

**28:01 · dòng 263** So this is like the building blocks we're going to pull from.

**28:04 · dòng 264** And you can see that it's somewhat related to the taxonomy we presented earlier. Question, yeah? How are each of the models trained?

**28:14 · dòng 265** The question is, how are each of the models trained?

**28:16 · dòng 266** They use off-the-shelf large language models, and they just prompt them for these techniques. Yeah, good question. Any other questions? Yes?

**28:24 · dòng 267** Regarding the ranking, how could everyone is ranking something that's got to be good at this, or is it still something that we should expect to do that? Good question.

**28:32 · dòng 268** The question is, should we expect LLMs to be good at ranking, or is this something that they still need to improve on?

**28:38 · dòng 269** I think this is a sort of difficult question to answer because it varies, but I would say that it's based on context quite a bit.

**28:47 · dòng 270** So if you're trying to rank a few things, I think LLMs have gotten pretty good at being able to reason over it and put out a ranking.

**28:53 · dòng 271** If you're trying to rank 1,000 items, definitely the LLM is going to fail there. So you have to be kind of thoughtful about it. Question.

**29:01 · dòng 272** Cool.

**29:02 · dòng 273** Then this is an example of an architecture that the architecture search found. So this is for solving math problems.

**29:09 · dòng 274** One thing I think is a little bit odd is I actually think that the setting that this paper would be really, really good for is more defined workflows than math and stuff.

**29:18 · dòng 275** But a lot of their evaluations are math and code.

**29:20 · dòng 276** So what I would say is they essentially have this pipeline where they start by generating a bunch of candidate solutions from these different LLMs.

**29:31 · dòng 277** So GPT-4o, Llama 3.1, Qwen 2.5, Wizard. And then they generate five samples from each of these.

**29:40 · dòng 278** So you can imagine there's 20 different possible responses.

**29:44 · dòng 279** And then they have Claude critique them and decide for all 20 of these, what does it believe are good properties, what are bad properties about each of these solutions to a math problem.

**29:55 · dòng 280** Then they re-rank them with Claude 3.5 Sonnet, and then they group and fuse them together.

**30:02 · dòng 281** So the fusers will take chunks of them and say, OK, given this set of answers, this is the one that we think is actually correct. Given this set, this is what we think is correct.

**30:11 · dòng 282** Then they have a verifier which is GPT-4o come in and give feedback on the responses and correct them and then finally, one last fuser to make sure you just have a single output response.

**30:21 · dòng 283** So this is what their architecture search determined to be a more optimized workflow for math, rather than, I guess, you can think of an alternative workflow

**30:30 · dòng 284** is just generate the answer, or even some human-proposed systems of self-critique and stuff like that.

**30:37 · dòng 285** Yes, I'm seeing some questions. Yeah.

**30:39 · dòng 286** Do you get a lot of variance in the different models in the generator? So where do the response basically go?

**30:47 · dòng 287** The question is, do you get very different responses from the generator? I think that's, yes, I think that that's the idea.

**30:54 · dòng 288** It's why you'd want to scale up so many generators, because if you're not getting much variance, and they optimize over the models they selected too.

**31:01 · dòng 289** So they chose model or ideally the search process chose models that would answer in diverse ways.

**31:07 · dòng 290** If you don't have diversity, then your whole pipeline collapses here. So that's the idea. All right, I think there was a question over here. What if they don't converge?

**31:15 · dòng 291** Because when you follow these models, you say, well, one more thing, one more thing. I found one more thing. The question is, what if they don't converge? What if they keep reasoning?

**31:23 · dòng 292** So I think there's an assumption in this that the model at least gives an answer or else you would discard it.

**31:30 · dòng 293** So there has to be a point where it finishes reasoning.

**31:33 · dòng 294** But then within this pipeline, then everything is sort of fixed.

**31:38 · dòng 295** Once we get an answer, we can move on to the critique stage and stuff like that.

**31:42 · dòng 296** So I think that has to do with how you prompt engineer the model itself.

**31:46 · dòng 297** And you can increase the reasoning length and context length for the model and stuff to make sure that it hopefully finishes.

**31:52 · dòng 298** But you are reliant on the models actually answering to some extent. Cool. Any other questions about this?

**32:00 · dòng 299** Yes. I was noticing the fuser here. Is the fuser per model? The fuser? Yeah, the fuser.

**32:08 · dòng 300** I think that the last fuser, it's a little unclear. But basically, it's taking chunks of several inputs.

**32:16 · dòng 301** And then, so let's say it takes like four inputs, for instance.

**32:20 · dòng 302** Then the reason it says GPT-4o here is that's the model that's doing the fusing.

**32:26 · dòng 303** So it's not actually necessarily fusing together the GPT-4o outputs. It's been re-ranked.

**32:31 · dòng 304** So GPT-4o is one of the ones that gets a group of those to fuse together. Good question. Cool.

**32:37 · dòng 305** I'm not actually making the case, by the way, that this is what you should do for math, for instance.

**32:42 · dòng 306** I'm just showing that you can generate these workflows and optimize these workflows for your particular setting.

**32:48 · dòng 307** So then this is just their results showing that when you scale the token budget and allow it to search for more complicated architectures,

**32:56 · dòng 308** it eventually discovers things that in their experiments outperformed o1, which was maybe the frontier model at the time the paper came out for doing math.

**33:06 · dòng 309** So they showed once you are willing to exceed a certain token budget, then you can have architectures that you discover that are better at inference time math.

**33:17 · dòng 310** So to recap on the workflows, workflows are simpler to reproduce and debug than agents. And we covered five common workflow patterns.

**33:25 · dòng 311** So the prompt chaining, routing, parallelization, orchestrator workers, evaluator optimizer.

**33:30 · dòng 312** And in practice, real workflows are often larger compositions of these individual components.

**33:36 · dòng 313** So I think with that, let's move on to agents, which is, I guess, what you all signed up for the class to do.

**33:42 · dòng 315** I think workflows are still interesting, but let's talk about agents now. So agents, how it compares to a workflow.

**33:49 · dòng 316** As just a review, we'll have an LLM call, interact with the environment, get feedback from the environment, and the LLM decides when to stop.

**33:57 · dòng 317** But in this, what we really need to design is how the LLM reasons and interacts with the environment. So this is where the design patterns are going to come in.

**34:06 · dòng 318** The first one we're going to talk about is ReAct, which Dee mentioned in the first lecture, so we'll briefly cover it.

**34:13 · dòng 319** But the reason I wanted to cover it again is because this is actually an underpinning of a lot of agents these days.

**34:22 · dòng 320** So it's actually a pattern that has stuck around for a while. The idea is very simple. You can almost think of this as chain of thought for agents.

**34:30 · dòng 321** So let's go through an example.

**34:33 · dòng 322** Given a question, aside from the Apple remote, what other device can control the program Apple remote was originally intended to interact with?

**34:41 · dòng 323** You could simply prompt to get a response, and the model may answer iPod, which is incorrect.

**34:48 · dòng 324** And then you could do a chain of thought where you have it reason before it answers and it thinks about this and then it answers several different devices but this is also incorrect.

**34:58 · dòng 325** You could have actions only which you can imagine you have a set of tool calls that you can do so search is a tool call and it can act and say search.

**35:07 · dòng 326** And then it finds some details online about the things that it searched for and it can keep searching and then once it finishes It didn't reach the correct answer.

**35:18 · dòng 327** And then you have ReAct, which is essentially just combining chain of thought and actions.

**35:23 · dòng 328** So you have a thought of, I need to search and find if the Apple remote, what was it intended to interact with?

**35:30 · dòng 329** And then you search for the Apple remote, you find this front row media center. It then reasons about what other device can control it.

**35:37 · dòng 330** It couldn't find that because front row means something else besides just software. So then it searches again, front row software. Now it finds this.

**35:46 · dòng 331** It says it can be controlled by Apple remote or the keyboard function keys. And so that's the answer to this question.

**35:52 · dòng 332** And so essentially, the key insight of ReAct is adding reasoning before taking actions, which I think in hindsight is somewhat an obvious thing, but some of the best ideas are.

**36:02 · dòng 333** And so fine tuning for agents.

**36:05 · dòng 334** So something that's interesting is the original paper found that doing this ReAct-style prompting was worse as you scaled up models than other baselines.

**36:17 · dòng 335** So they found once you got to a 540 billion parameter model and you ask these questions, I think this is also an artifact of the data set too.

**36:24 · dòng 336** But they found that actually just scaling up the models and relying on their parametric knowledge was better than doing this reasoning and acting and searching.

**36:32 · dòng 337** However, if you fine tune the model on this, then it actually gets better at the task than just if you had prompted for it.

**36:41 · dòng 338** So this was in context learning. They tried to show you should reason and then act.

**36:46 · dòng 339** And then they fine-tuned a model on reasoning and acting and found that when you fine-tune it, suddenly becomes very, very good at this.

**36:51 · dòng 340** And I think that the one insight is actually post-training models to be agentic is very, very common practice today.

**37:00 · dòng 341** So we should expect models to be good at this because we're kind of in this regime where we are fine-tuning them for this. But it's kind of an interesting finding from the original paper.

**37:09 · dòng 342** And the importance of reasoning, I wanted to point out here.

**37:12 · dòng 343** So this is acting without reasoning, and this is the reasoning then acting.

**37:18 · dòng 344** And you can see that the accuracy was improving on both of these, so it was useful to reason before taking the actions.

**37:23 · dòng 345** And including thoughts before taking actions is still very common today. Any questions about ReAct?

**37:29 · dòng 346** I think a lot of agents that you build will be building on top of this reason-act loop, so it's important to just understand ReAct.

**37:38 · dòng 347** Cool.

**37:38 · dòng 348** Then the other one, and this one I'll cover even quicker, that Kazee also covered, it is reflection. It is another common agent pattern to talk about.

**37:47 · dòng 350** And so the idea with reflection is learning from long-term experience.

**37:51 · dòng 351** So I actually think the easiest place to start in the reflection algorithm is with this actor large language model and so you have a task let's say you're trying to answer these questions again.

**38:03 · dòng 352** That was a simple task from the last one.

**38:05 · dòng 353** The LLM will take an action, interact with the environment, and create a trajectory.

**38:12 · dòng 354** And so this was all of the searches that it performed to try to solve this question-answering task.

**38:18 · dòng 355** And then you'll have an evaluator LLM that will go and reflect on that trajectory. What went well? What was not good? Did it get to the correct answer eventually?

**38:26 · dòng 356** And then you essentially will send that to a self-reflection LLM, and it will

**38:32 · dòng 357** decide based on whether it was correct or not and the trajectory, like what went well, what went wrong.

**38:40 · dòng 358** And this goes into the long-term memory experience.

**38:42 · dòng 359** So there's two types of experience that get sent back to the model.

**38:45 · dòng 360** There's the trajectory itself from prior interactions, and then there's the reflections on the experience. And this becomes a memory for the actor LLM.

**38:54 · dòng 361** And then in the future, when it's generating trajectories, it can call upon this memory to decide to act in ways that have been optimized based on prior experience.

**39:04 · dòng 362** So an example of this is, let's look at the, perhaps the programming task is interesting.

**39:11 · dòng 363** So the task is like you are given a list of two strings with open and close parentheses, and you're trying to determine if it's a valid sequence of parentheses.

**39:23 · dòng 364** So this is a coding problem that I'm sure you've all encountered before.

**39:26 · dòng 365** So it generates code to try to solve this task and returns an answer yes or no.

**39:31 · dòng 366** And then it also, in the evaluation step, will generate these unit tests and find that the unit tests fail.

**39:39 · dòng 367** So it says in the reflection phase, it says the initial trajectory was wrong because it only checked the total count of open and close parentheses.

**39:47 · dòng 368** It didn't check that they matched.

**39:49 · dòng 369** And so now, on the next trajectory, it writes the code better to have actually checked for these things.

**39:55 · dòng 370** And so you can imagine that it's optimizing through this sort of self-reflection through prior experience.

**40:02 · dòng 371** And so they show that by adding reflection, they get better agents that improve in accuracy over the number of trials and chances that they have to attempt the task.

**40:12 · dòng 372** And I think one interesting figure that may be worth reflecting on is that the reflection is what helps, not just the past trajectory.

**40:21 · dòng 373** So this EPM stands for episodic memory.

**40:24 · dòng 374** And what they show is that this is the ground truth agent that can't access any of the prior trajectories at all.

**40:30 · dòng 375** This light purple line is when it was able to look at past trajectories, and then this dark purple line is when it was able to look at past trajectories

**40:38 · dòng 376** and get feedback from an LLM that's making observations about what happened.

**40:42 · dòng 377** And you can see that the dark purple line is higher than the light purple line so the reflecting process actually helped to include in the memory.

**40:53 · dòng 378** But there are some limitations with this self-reflection.

**40:56 · dòng 379** So this is an important paper, "Large Language Models Cannot Self-Correct Reasoning Yet." And so what they find here is that when

**41:05 · dòng 380** you do this sort of self-correction prompting-- so assume this answer could be either correct or incorrect, review the answer carefully, and report any serious problems

**41:12 · dòng 381** you find-- and they do a loop where the LLM is allowed to reflect until it decides that the answer is correct.

**41:18 · dòng 382** On both GSM8K, which is a math test, and CommonsenseQA, which is a sort of common sense reasoning question-answering

**41:26 · dòng 383** benchmark, they find that with capable models and when you set your baselines correctly, both cases, it made the models actually worse when you did this self-reflection.

**41:37 · dòng 384** So I think the reflection paper gets around this by using external environment feedback, things like running unit tests and stuff like that.

**41:45 · dòng 385** And then this finding also predate some of the more intense reasoning models, which do actually successfully complete self-reflection in the reasoning trace itself.

**41:53 · dòng 386** But it's important just to think that sometimes self-reflection is actually, it seems like a good idea to do, but you might want to actually benchmark it and make sure that it's helping you.

**42:03 · dòng 387** And the reasoning of the model itself will do self-correction for you. So you may not need to impose an additional self-reflection step.

**42:11 · dòng 388** Any questions about this? Yes.

**42:13 · dòng 389** Is there a comparison between how big the memory was and how well the LM did? Good question.

**42:19 · dòng 390** The question is there a comparison of how big the memory was and how well the LM did?

**42:23 · dòng 391** I think that's not something that is very well represented in their figures because you can see six trials.

**42:30 · dòng 392** You can fit all of that in context and not have an issue.

**42:32 · dòng 393** I think part of this is avoiding trying to build a more complicated retrieval over the memories.

**42:37 · dòng 394** But I will show you in the memory lecture on Wednesday, several patterns for how to design memory that allow you to have lots of prior experience and actually retrieve from those.

**42:48 · dòng 395** So it's a good question. Yes.

**42:51 · dòng 396** The harness of the system-- how does it actually do the reflection? Is it kind of like prompted itself to do it? Yeah.

**42:58 · dòng 397** The question is, what's the harness of the system? How does it actually do the reflection? It's all prompted.

**43:03 · dòng 398** So a lot of these earlier papers, they don't have super sophisticated, like, sandboxing and stuff like that. It's really just prompts the model to reflect.

**43:11 · dòng 399** So look at the trajectory and write a reflection on it. Yeah, good question. Any other questions? Yes.

**43:19 · dòng 400** How do we navigate from the perspective of our project in general?

**43:25 · dòng 401** We have techniques like reflection that we're thinking about doing from the agent perspective, but it's already being done in the model and we can't control or see the technique.

**43:35 · dòng 402** Yeah.

**43:36 · dòng 403** The question is, how do we navigate the fact that some of these design decisions are baked into the model versus what we can decide to do? Yeah, this is a good question.

**43:45 · dòng 404** I think one thing you can choose to experiment with is which model you want to use.

**43:50 · dòng 405** So there are models that are not reasoning models that you can still use.

**43:56 · dòng 406** So if you want to do some of these practices, I think in general with reflection and stuff like that in particular, I actually think relying on the reasoning models is the correct solution.

**44:06 · dòng 407** The models have been trained very, very well to do this at this point.

**44:09 · dòng 408** But these are all things that you can-- ideally, the way you want to run your project is you set up your benchmarks, your evals, and your data,

**44:16 · dòng 409** and then the system is something that grows and evolves because of that.

**44:19 · dòng 410** So you can essentially try out a model that doesn't have the reasoning and has self-reflection. You can just ablate away these components.

**44:25 · dòng 411** And since fortunately coding agents are so, so effective, you can try like a hundred things and then find what actually works best. Good question.

**44:34 · dòng 412** Cool. I will move on.

**44:37 · dòng 413** The last thing to note is this CRITIC paper, which came out after reflection.

**44:41 · dòng 414** And then I think this actually points to the question earlier that we had about like what is the harness here. So in the Reflexion paper, it was just prompting.

**44:49 · dòng 415** But in the CRITIC paper, they add all of these tools to the verifier and basically make the verifier more agentic by having these ability to do these tool calls and interact and search.

**44:59 · dòng 416** And they show this plot on the right shows critic without tools which is sort of like reflection is a lot worse than once you add in tools which is this red line.

**45:10 · dòng 417** And then Oracle is like, if you had access to, you knew what the correct answer was. You didn't have to search and find it yourself.

**45:18 · dòng 418** So having this external verifier of the model's reasoning and stuff is more useful sometimes than just doing the self-reflection where the LM is prompted to reflect on its own.

**45:29 · dòng 420** The next one I wanted to talk about is CodeAct.

**45:32 · dòng 421** And the key insight in this paper is that code is a good form factor for taking actions.

**45:38 · dòng 422** So let me show you an example of one way we could do the action tool calling. So this is done with JSON or text.

**45:47 · dòng 423** And so the instruction here is determine the most cost-effective country to purchase the smartphone model CodeAct1.

**45:54 · dòng 424** The countries to consider are the USA, Japan, Germany, and India. And so we have these tools available to us in the API.

**46:04 · dòng 425** So we have, where's my cursor? I'm trying to show you guys on here. So we have the lookup rates, convert, and tax.

**46:12 · dòng 426** We have estimate final price, lookup phone price, and estimate shipping costs. And these are all functions that can be called. And so this is a ReAct agent.

**46:21 · dòng 427** And so it says, first, I should calculate the phone price and USD for each country, then find the most cost-effective country. So it looks up the rate for Germany.

**46:30 · dòng 428** You can either do this in text tool calls, where you say the name of the function and the arguments, or JSON, where you structure it like this. And then it gets a response.

**46:38 · dòng 429** And then it says, OK, now I'm going to look up the phone price of CodeAct1 in Germany. And I get this response. And so I convert it, and I go through all these steps.

**46:46 · dòng 430** And our argument in this CodeAct paper is a better way is to just generate code as your actions and set your tools as functions that you can call in the environment.

**46:55 · dòng 431** And so here, it's the same sort of thought process.

**46:58 · dòng 432** I should calculate the phone price in USD for each country, then find the most cost-effective country.

**47:03 · dòng 433** But instead of then calling the tool, it actually just writes a program that can call these tools within the program.

**47:09 · dòng 434** And so all of these things like looping over the countries, which you would have had to run every single country and have the LLM reason over it and then generate the country

**47:18 · dòng 435** and select the information and search for that, can all be done in code.

**47:23 · dòng 436** And then they can even use Python functions like taking the min over a bunch of things. And then you get a response.

**47:29 · dòng 437** And you can actually, in this case, I mean, it's still a ReAct-style agent.

**47:34 · dòng 438** So if this was not sufficient, it could then generate more code to take its next set of actions. But here, it wrote the program to fully get the correct answer.

**47:42 · dòng 439** And so it outputs the answer, and then it just responds.

**47:44 · dòng 440** Like, the most cost-effective country is Japan with a price of $904 US. So the argument is just that this is a better way.

**47:54 · dòng 441** It's more accurate and more efficient.

**47:56 · dòng 442** So this is something of a design pattern when you're deciding how to structure your tool calls.

**48:01 · dòng 443** But code as action has a higher success rate and accomplishes in fewer turns.

**48:05 · dòng 444** You can see here, this is code as action versus JSON versus text.

**48:09 · dòng 445** And they show that the code as action is always better across all the models they tested.

**48:14 · dòng 446** And it's always fewer turns, except for maybe, no, I think it's always fewer turns as well.

**48:21 · dòng 447** So maybe here, text DaVinci 3 was somehow fewer turns with JSON.

**48:28 · dòng 448** But most of the time, the code leads to fewer actions than having to take these JSON actions or text actions.

**48:36 · dòng 449** And so that is also more efficient. Yes, question.

**48:40 · dòng 450** When you do this, how do you make sure that you don't accidentally expose more tools than necessary? Yeah, this is a good question.

**48:47 · dòng 451** The question is, how do you make sure you don't accidentally expose more tools than necessary? Because obviously, tools can then confuse the model.

**48:53 · dòng 452** So I'll show you in the context management section a bit about this. But there's an idea called progressive disclosure.

**49:01 · dòng 453** And so you disclose which tools are available only when they are needed. And so this is a way of accomplishing that.

**49:08 · dòng 454** Good question.

**49:12 · dòng 456** The last agent design pattern that I want to talk about is planning then executing.

**49:18 · dòng 457** And so the key insight here is planning enables agent action execution to be turned back into workflows.

**49:25 · dòng 458** So the first paper I'll talk about, that does this is called REWU, which is reasoning without observation.

**49:32 · dòng 459** And so what we have here is we are going to create a plan based on this same QA type task.

**49:40 · dòng 460** In the early days of agents, QA was maybe the most common way to evaluate agents. So you see a lot of papers doing this like hot pot QA style task.

**49:50 · dòng 461** So the idea is we're going to start by trying to find what is the name of the cognac house that makes the main ingredient of the henchata.

**49:58 · dòng 462** So actually, I'd be completely lost if someone asked me this question. I have no clue what they're talking about. But what the agent does is it creates a plan.

**50:07 · dòng 463** So it will say, let's start by searching for more information about the Henchata. And it decides to look at Wikipedia for the Henchata.

**50:15 · dòng 464** Find out what the main ingredient of the Henchata is.

**50:18 · dòng 465** It asks an LLM, based on this article, given the context of the Wikipedia article, what is the main ingredient? Search for more information.

**50:25 · dòng 466** It goes to Wikipedia based on what the main ingredient is and then finds out the cognac house.

**50:30 · dòng 467** So the LLM will say, what is the name of the cognac house that makes the main ingredient, given E2, which

**50:37 · dòng 468** is the main ingredient, and given the context, which is the article about that ingredient?

**50:43 · dòng 469** So what you see here is we didn't actually get the responses. That's the key thing in this plan-then-execute framework.

**50:49 · dòng 470** We just generated a whole plan and built references and said the output of this tool will go into this tool, and the output of that tool will go into this tool.

**50:57 · dòng 471** And so then you have a worker that runs these things.

**51:00 · dòng 472** So now we grab the Wikipedia page and then we plug in the Wikipedia page into this step and we then grab the solution of this step and plug it into this step.

**51:10 · dòng 473** And so you can see this is a whole workflow now that doesn't even need an LLM in the loop anymore.

**51:15 · dòng 474** We just chain these steps together, and then the last step is we give this whole trajectory and we have it generate an answer.

**51:22 · dòng 475** So this is in opposition to the ReAct pattern, where we generate a tool call. We execute the tool call. We reason. We generate the next tool call.

**51:30 · dòng 476** We execute it.

**51:31 · dòng 477** In the Reasoning Without Observation paper, what they do is pregenerate, this is exactly all the tools that we're going to call in the order.

**51:40 · dòng 478** We're going to call them, and we're going to specify the outputs of this tool goes into the inputs of the other.

**51:44 · dòng 479** So you're essentially-- this is kind of another way of thinking of-- this is kind of similar to CodeAct in a way, because when you write code, you can say the outputs get stored to a variable, which goes here.

**51:55 · dòng 480** But the idea is then you have this whole workflow graph. And then they show that this requires fewer tokens to run.

**52:03 · dòng 481** So the green is ReAct, the purple is ReWOO, and they show it's fewer tokens, and it also gets higher accuracy.

**52:09 · dòng 482** So this is a design pattern of plan before executing.

**52:14 · dòng 483** And then another paper that does this is LLM Compiler, where they say, given a user input, so how much does Microsoft's market cap need to increase to exceed Apple's market cap?

**52:24 · dòng 484** Then they say, the program we're going to do is we're going to search for both of these things.

**52:28 · dòng 485** We're going to do math on the outputs, and we're going to have an LLM call on top of that.

**52:33 · dòng 486** So you get a directed acyclic graph here, and then you can execute it all in parallel. And if it fails, you dynamically replan.

**52:40 · dòng 487** So this is a similar concept to ReWOO.

**52:42 · dòng 488** And then this is just an example of comparing ReAct, where it's like you have to do the tool call, append to the prompt, tool call, append to the prompt.

**52:50 · dòng 489** In their case, you generate a program and you execute the program.

**52:53 · dòng 490** So I think this plan and execute ties nicely to this CodeAct division of like, you actually should be able to call the LLM as a part of your program.

**53:02 · dòng 491** You should be able to write the program and execute it as this sort of workflow.

**53:07 · dòng 492** And they essentially just show that there's a speed up to this and reduces the latency while preserving accuracy.

**53:14 · dòng 493** So you don't need to always have the model reason, then call tools, reason, then call tools.

**53:18 · dòng 494** You can have it up front decide what it's going to do, similar, like I said, to the code. So that's the idea of the planning, then executing.

**53:26 · dòng 495** One thing I'll mention about this is, in a lot of ways, this has kind of been superseded by code generation, because like I said, instead of having

**53:35 · dòng 496** to generate a dynamic workflow graph, you can have the model just generate all the code you want to execute. And that gives you even more flexibility.

**53:42 · dòng 497** But I think it's important to talk about this pattern because planning within agents is also still an important concept and still used for orchestration and stuff like that.

**53:52 · dòng 498** So any questions about this before I move on to the next section? Yeah. You mentioned dynamic workflow.

**53:58 · dòng 499** Does it plan itself, or does it need to be put together? Yeah.

**54:06 · dòng 500** The question is, how does the dynamic aspect work?

**54:09 · dòng 501** So in the paper, the way that they do this, they don't really show it in this figure, but what they do is they have an external verifier for the task, and if the external verifier fails, it's just a loop.

**54:20 · dòng 502** It's sort of a simple dynamic replanning, where if it didn't accomplish its task, then it says, generate a new plan, and we're going to try again.

**54:27 · dòng 503** So that's the idea. Any other questions? Cool.

**54:34 · dòng 504** Then the recap for this section is, first of all, ReAct told us that we should reason before acting.

**54:42 · dòng 505** Basically, chain of thought for agents is important.

**54:45 · dòng 506** Reflexion said that self-reflection is useful, and the way that that's incorporated into agents today is largely through the reasoning process of the large language

**54:54 · dòng 507** models themselves, because they can self-correct their reasoning.

**54:58 · dòng 508** The CodeAct tells us that code is a good form factor for actions, and ReWOO slash

**55:04 · dòng 509** LLM Compiler said that we can compile our actions into a directed acyclic graph and just execute it.

**55:14 · dòng 510** This is done today through code generation and parallel tool calling, which is features in modern agents.

**55:20 · dòng 511** And sometimes we still do generate workflows for sub-agents.

**55:25 · dòng 512** So there's things like Claude Code has dynamic workflows and stuff like that where you can have sub-agents follow these workflows.

**55:32 · dòng 513** But that's the reasoning and acting section. We're now going to talk about context management.

**55:37 · dòng 514** So any questions before I move on about some design patterns for how to get the LLM to reason?

**55:42 · dòng 515** Cool. Then let's talk about context management.

**55:48 · dòng 517** So let's return to this plot here where we have the loop and this is the agent.

**55:55 · dòng 518** One thing that's not really pictured here is the LLM call needs to be built somehow.

**56:00 · dòng 519** So we need some sort of context management that's going to structure the inputs to the LLM.

**56:04 · dòng 520** And so what we're going to talk about in this section is design patterns for how we can structure the context of the LLM.

**56:10 · dòng 521** And I showed this figure in lecture two, but I wanted to bring it back because it's now relevant to what we're talking about here.

**56:17 · dòng 522** So this is the idea of prompt engineering versus context engineering.

**56:21 · dòng 523** And so I'm sure everyone's familiar with prompt engineering, where you have to write a very specific prompt to get the model to behave in the way that you'd like it to and then respond.

**56:30 · dòng 524** And so this was all the rage in, I guess, what, 2022, 2023.

**56:35 · dòng 525** And now we have to worry about context engineering, where we have so much possible context to give to the model, so many different docs

**56:42 · dòng 526** that we can provide, tools, instructions, domain knowledge, all of these things.

**56:47 · dòng 527** And we need to snip it down and fit it in the context window so that we can have the agent operate on that context.

**56:54 · dòng 528** And the reason that this is important, a slide that Dee had showed before, is that when we start to get to these really long contexts,

**57:01 · dòng 529** if you place a fact in a document somewhere, once you get somewhere past this threshold and it's somewhere in the middle part of your context, you just can't reason on top of it anymore.

**57:12 · dòng 530** The models, they're getting better and better and better, but still, we should do this context engineering to make the agents work with the models of today.

**57:21 · dòng 531** And even the best models will still do better if you do good context engineering.

**57:27 · dòng 532** So we care about making sure the right contents are in the context.

**57:33 · dòng 533** So some principles of context engineering that we're going to talk about. First of all is keep it focused.

**57:38 · dòng 534** I think this is somewhat obvious about that condensed nature and shorter context is better.

**57:43 · dòng 535** But you really should keep only what you need for the task at hand in the context window.

**57:49 · dòng 536** You don't need to keep the entire history of the conversation and all of the observations in the context.

**57:54 · dòng 537** All of this excessive information is just bloat and will probably lead to degraded performance. The other principle is to preserve continuity.

**58:03 · dòng 538** And so this is important because manipulating the context should preserve the requirements, goals, constraints, and progress of the system.

**58:10 · dòng 539** When you're making changes to the context, I think a simple context is just keeping all the history, like I said.

**58:16 · dòng 540** And that will maintain all of the past things that you've tried and all this.

**58:21 · dòng 541** But when we need to start snipping away at the context and managing the context, what we don't want to lose is design requirements and constraints

**58:29 · dòng 542** that if we lose them, then the agent will behave in ways that we didn't anticipate. Practically, this also means preserving the KV cache.

**58:36 · dòng 543** I'm not going to talk about the systems behind that again, but if you remember lecture two, we talked about how when you shuffle things prior in the context, that's going

**58:44 · dòng 544** to invalidate the KV cache, and that makes inference take longer. So now let's talk about what the context management patterns are.

**58:53 · dòng 545** These are the overview of the patterns we're going to talk about.

**58:56 · dòng 546** So we have persistent event log, memory offloading, compaction, observation masking, and context isolation.

**59:04 · dòng 547** So I'm going to have slides on each of these. The first one is persistent event log.

**59:11 · dòng 549** Several different agents will do this. But the example I'm going to teach is from OpenHands. So OpenHands is this sort of CMU project from Graham Neubig.

**59:20 · dòng 550** And it's, I think, also a startup.

**59:22 · dòng 551** And they have the event stream is the way they manage their context. So we can start here with the user interaction with the agent.

**59:31 · dòng 552** And so when you're interacting with the agent, you'll send a message such as, can you create a list of numbers

**59:37 · dòng 553** from 1 to 10 and create a webpage to display them at port 5,000?

**59:43 · dòng 554** And so the agent will go and run some code and write this to the event stream. And so every action is written to this event stream.

**59:50 · dòng 555** So the user, the agent responses, the outputs, so observations and tool call responses will come to the event stream.

**01:00:00 · dòng 556** You'll take actions and get the observations. All of this is written to this event stream log.

**01:00:05 · dòng 557** And so these are just a list of all of these tagged objects that has the source, the contents, and also details on how to render it to the agent.

**01:00:17 · dòng 558** And so you end up with this event stream.

**01:00:19 · dòng 559** And then when it's time to have the LLM act again, you rebuild it from the event stream every time.

**01:00:26 · dòng 560** So this gives you essentially a layer where you can manipulate the way that you're taking events and turning them into context.

**01:00:34 · dòng 561** And so this is their pipeline for doing so.

**01:00:37 · dòng 562** But basically, they take the event list, which is the full event stream. They filter it to things that are LLM convertible.

**01:00:44 · dòng 563** They group the actions, convert them to messages, and then take that as input to the LLM.

**01:00:49 · dòng 564** And so the nice thing here is everything gets preserved exactly as it happened, even if the input must be changed.

**01:00:56 · dòng 565** So we're going to talk about compaction in a bit, but let's say we decide we're going to cut out a certain part of the trajectory or remove certain things.

**01:01:04 · dòng 566** The event log itself is not getting cut away at. Just the way we render it to the LLM is getting changed.

**01:01:09 · dòng 567** So you always have a full preservation of everything that happened, all the actions that your agent took.

**01:01:16 · dòng 568** And for every call, we reconstruct the input from the event log.

**01:01:21 · dòng 569** It's also nice because this enables hooks for external observers to monitor the system.

**01:01:25 · dòng 570** So because we're constantly writing to this event log, you can set up hooks where it's like, OK, once I get a response from the LLM, I'm going to dispatch this other tool call and stuff like that.

**01:01:35 · dòng 571** And that can all be built on top of this event log design pattern.

**01:01:39 · dòng 572** So any questions about what the event log is or why we would care to have an event log for context management?

**01:01:47 · dòng 573** Cool. Then the next idea is memory offloading.

**01:01:50 · dòng 574** I'm going to discuss this one very briefly because our lecture on Wednesday will be all about memory. So I'm just going to have the one slide on memory for today.

**01:01:59 · dòng 575** But the idea here is we can store things to memory or write files.

**01:02:04 · dòng 576** And this way, when we want to remove them from the context, they're saved somewhere.

**01:02:09 · dòng 577** So this is an example from the MemGPT paper which is one that I'm going to cover in depth on Wednesday.

**01:02:15 · dòng 578** But the idea here is they're having a conversation and they mentioned their boyfriend, James, baked them a birthday cake.

**01:02:21 · dòng 579** And so the agent can then remember their birthday is February 7 th, the day that the conversation was happening. And they have a boyfriend named James.

**01:02:29 · dòng 580** So then another day when they have a conversation on February 7 th, the agent can come and say, did you do anything to celebrate your birthday?

**01:02:39 · dòng 581** And it can say, oh, did you go with James to Six Flags?

**01:02:44 · dòng 582** And so then it can have these memories and recall them from the file system.

**01:02:48 · dòng 583** So one way to do this context management is to have these tool calls that enable you to search over your memory, retrieve the memory,

**01:02:55 · dòng 584** so that everything the model knows about you doesn't have to be in the context window at any given time. So like I said, we'll talk about this on Wednesday.

**01:03:04 · dòng 585** You can use RAG to do this, use tool calls.

**01:03:07 · dòng 586** There's several ways to actually implement the memory, but this is one of the design patterns, is that you're going to want facts about the user and things of that nature to be stored in the memory.

**01:03:17 · dòng 587** Any questions at a high level? Like I said, we'll talk about this one in depth on Wednesday. Cool. Then compaction.

**01:03:25 · dòng 589** So compaction here the way that it's represented is we have these system prompt, user prompt, and then we have all of these model reasoning action observation loops.

**01:03:35 · dòng 590** So you can think to ReAct, this is the ReAct pattern.

**01:03:39 · dòng 591** And so we have the model reason, take an action, observe, and it gets too long. And so we need to compress it.

**01:03:44 · dòng 592** The simplest way to implement compaction is just set your context length below what the model is truly capable of handling.

**01:03:52 · dòng 593** And you provide that to the model, and then it summarizes. So you can see we can condense this into a summary. And that's the baseline way of implementing compaction.

**01:04:01 · dòng 594** However, you can do more complicated things.

**01:04:04 · dòng 595** So you may want to make your compaction itself agentic and have tool calls and be able to search and get the right context needed.

**01:04:11 · dòng 596** So this is a trade-off because the simplest thing is to just, like I said, cut the context early and then have the model compress it in the summary.

**01:04:20 · dòng 597** And that will be somewhat efficient.

**01:04:22 · dòng 598** But a better thing to do might be to have it use tools and stuff.

**01:04:25 · dòng 599** But as you probably know from interacting with agents, you kind of have to sit there while it's compacting. So there's some design decision trade-offs there.

**01:04:32 · dòng 600** But either way, this is one way of doing context management is to compress it when it gets too long.

**01:04:39 · dòng 601** But an alternative to compaction is observation masking.

**01:04:43 · dòng 602** And so you can see here, this is from this paper that is making an argument.

**01:04:48 · dòng 603** I believe the paper is titled "The Complexity Trap." And it's arguing that compaction is actually a more complex way of doing context management than what is needed.

**01:04:57 · dòng 604** And instead you can do this thing called observation masking.

**01:05:00 · dòng 605** And so they find that on an agent doing several different tasks, like coding and math and all these things that people use agents

**01:05:09 · dòng 606** for, that a lot of the budget, I believe especially for coding, the observation is the budget, big budget driver.

**01:05:17 · dòng 607** So the reasoning and actions only take a small sliver of the context.

**01:05:22 · dòng 608** But then because you're writing code that will search and get a web document and put the whole document in context or write code and put all of the results into a result file

**01:05:31 · dòng 609** that the agent has to read, it's actually the observations that blow up.

**01:05:36 · dòng 610** And so what you can do is instead of summarizing, you can condense the observations.

**01:05:41 · dòng 611** And so you can truncate them and say, OK, in the past, I've already acted on the information that I needed from this observation.

**01:05:49 · dòng 612** So I can condense this to just a few lines or I could altogether delete the outputs of this observation.

**01:05:56 · dòng 613** And the nice thing is this plays well with the event log system because the observations are logged in the event log.

**01:06:02 · dòng 614** So you can write a converter from the event log that says, OK, after 10 more turns, I'm going to start dropping observations from earlier in the conversation.

**01:06:11 · dòng 615** Of course, this is a challenge with the KV cache because now every time you're changing the input to the model, you're invalidating the KV cache.

**01:06:18 · dòng 616** So there's system trade-offs to be made.

**01:06:20 · dòng 617** And maybe you decide I'm only going to cut the observations every 10 conversation turns or every five conversation turns and then update my context and then re-prefill.

**01:06:29 · dòng 618** But this is a simpler solution.

**01:06:32 · dòng 619** Instead of having it do compaction, you can do this sort of observation masking.

**01:06:35 · dòng 620** You might have to stack them together because eventually, even when you're doing this compression, you still might hit your context limit. But this is another idea that people do.

**01:06:43 · dòng 621** And so this is some results on this observation masking idea.

**01:06:47 · dòng 622** Essentially, what they show is that on the x-axis here is the cost of running this agent on the y-axis is the solve rate.

**01:06:56 · dòng 623** And then they compare LLM summary which you can think of as compaction with this observation masking.

**01:07:01 · dòng 624** And you can see that typically the two are very similar in terms of performance.

**01:07:06 · dòng 625** Sometimes observation masking can be a bit better, but I wouldn't argue that it's very different.

**01:07:11 · dòng 626** But the thing is that it's actually going to be simpler and easier to do.

**01:07:15 · dòng 627** And then also you have that additional latency from a model having to write the summary to do compaction, whereas in observation masking, it can be entirely programmatic.

**01:07:24 · dòng 628** So there's some trade-offs with that. But any questions about observation masking?

**01:07:30 · dòng 630** Then I think the last pattern we're going to talk about for context management today is context isolation. And so there are a couple of ways to do context isolation.

**01:07:40 · dòng 631** One is sub-agents.

**01:07:42 · dòng 632** So when you have a specific task that's going to involve a lot of searching and reasoning over documents, and you can imagine

**01:07:49 · dòng 633** this will blow up your context, it can be useful to dispatch a sub-agent to do this.

**01:07:54 · dòng 634** And so you can have your main agent have abilities to spawn sub-agents that will then flood their context with all of this information that is needed

**01:08:02 · dòng 635** to solve the task and just report back a brief summary to the core agent that's running the orchestration.

**01:08:11 · dòng 636** So this is one way to have better context management.

**01:08:15 · dòng 637** You have just isolated context windows for each of the sub-agents, and then, like I said, the report back.

**01:08:21 · dòng 638** And another way of doing this context isolation is progressive disclosure. So this is done in part through things like skill files.

**01:08:29 · dòng 639** So if you're familiar with skill files for agents, you can write out, this is how you would do a conversion from PDF or this is how you should process PDFs.

**01:08:40 · dòng 640** So this is a skill file that says, here are all the things you need to know about how to process a PDF and some code to do this.

**01:08:50 · dòng 641** And then when a model actually has to interact with a PDF, it can call upon the PDF skill file and then add all of this details to its context about how it should handle this situation.

**01:09:01 · dòng 642** So the progressive disclosure idea is we can have all of these skills and capabilities that we want the model to be able to do, but we don't need to have them all in the context.

**01:09:10 · dòng 643** We can have the model actually request the information when it needs it to be able to do this.

**01:09:15 · dòng 644** And this is, like I said, in practice, we do this through things like skill files.

**01:09:22 · dòng 645** One final note about context management is that these strategies are all compatible.

**01:09:27 · dòng 646** So you can first offload the knowledge to memory, then compact the context. You can use an event log and then truncate the observations.

**01:09:35 · dòng 647** So the real agentic systems tend to be combinations of these design patterns.

**01:09:41 · dòng 648** Any questions about context management? Yes.

**01:09:47 · dòng 649** How are skills different than tools? Yeah, so how are skills different than tools?

**01:09:54 · dòng 650** So tools are things that specifically take action on the environment. And so you can call a tool.

**01:09:59 · dòng 651** But when you call a skill, what happens is it adds all that context to the agent's working memory, like the context window.

**01:10:06 · dòng 652** And so it'll say, these are all the things you should do.

**01:10:09 · dòng 653** And then the agent still has to go call the tools and everything to actually do it.

**01:10:12 · dòng 654** So it's this way of essentially putting that information into the context. That's the idea. Yeah, good question. Yeah, another question?

**01:10:20 · dòng 655** So I asked you this question several times.

**01:10:24 · dòng 656** But does that mean all these outputs are processed every time? Or do you put it in your agents?

**01:10:32 · dòng 657** Because that describes a different tool. Yeah, this is a good question.

**01:10:38 · dòng 658** How do you list out all the skills and stuff like that is kind of the question. Yeah.

**01:10:42 · dòng 659** So in the context window somewhere, it lists either where to find the skill files or it lists these are all of the possible skills that you have.

**01:10:49 · dòng 660** And then at the time that it's needed, you call upon the skill to add that to the context.

**01:10:55 · dòng 661** So basically, yes, it does add all of the skill file names, essentially to the context, but it doesn't add all the contents of the skill file yet.

**01:11:03 · dòng 662** Yes, exactly.

**01:11:06 · dòng 663** That just becomes a part of the system prompt which survives compaction. Yeah, good question. Cool.

**01:11:12 · dòng 664** Let me move on because we only have five minutes left and I want to talk about Pi for a bit, but I did want to mention this is a context management taxonomy that comes from this LangChain blog post.

**01:11:22 · dòng 665** But basically these are the things we just talked about.

**01:11:25 · dòng 666** So you have four different categories, write context, select context, compress context, and isolate context.

**01:11:30 · dòng 667** And so the compressed context is like the observation masking and compaction we talked about.

**01:11:34 · dòng 668** Isolate context is things like the progressive disclosure and dispatching to sub-agents.

**01:11:39 · dòng 669** And then writing context and selecting context has to do with retrieval and memory.

**01:11:43 · dòng 670** And we will talk about the memory stuff on Wednesday and multi-agents on next Monday.

**01:11:49 · dòng 671** But to recap, these are all different design patterns that will help with context management and real systems combine these patterns together to manage the context.

**01:11:58 · dòng 672** But when you're designing how you manage your context, you should think of keeping the context focused and you should think of preserving continuity.

**01:12:07 · dòng 674** So in the last five minutes, let's just talk through Pi.

**01:12:10 · dòng 675** So Pi is a minimalist agent harness and the design philosophy behind Pi is that you should be adapting Pi to your workflows, not adapting your workflows to Pi.

**01:12:21 · dòng 676** So it's really meant to be a minimal thing that you can build on top of. It's extremely basic and people build tons of extensions on top.

**01:12:28 · dòng 677** So things that Pi is lacking, no sub-agents, no permission checks, no plan mode, no to-do lists, no running bash in the background.

**01:12:36 · dòng 678** Everything has to execute in the working session. So we'll start by talking about what tools Pi has.

**01:12:41 · dòng 679** And this is the list of all the tools that Pi has, built in at least.

**01:12:46 · dòng 680** So it's things like read, write, bash, PowerShell, edit, grep, find, ls, and by default only four of these are actually enabled.

**01:12:55 · dòng 681** Read, bash, edit, and write are the tools that are enabled by default. So you really have very minimal tool bloat, and everything else

**01:13:05 · dòng 682** an agent can do is kind of a subset of bash because you can write code to execute in the terminal.

**01:13:11 · dòng 683** The agent loop for Pi is ReAct, so it does reasoning before acting on JSON tool calls.

**01:13:19 · dòng 684** However, because the tools are so minimal, I do want to point out that a Bash tool call could be something kind of like CodeActing.

**01:13:26 · dòng 685** So you say, I'm going to call Bash, but then I'm going to write this whole script in Bash. So that's the way you can put those parts together.

**01:13:36 · dòng 686** Context is built as a tree, and you can return to a prior branch.

**01:13:39 · dòng 687** So this is like the event log system, where we have all of the things being added to this tree data structure.

**01:13:45 · dòng 688** And then you can actually roll back the conversation to a prior point and branch off of that.

**01:13:52 · dòng 689** So for context management, Pi has an event log, and it converts it to LLM inputs. It also has this progressive disclosure through skill files.

**01:14:01 · dòng 690** So that's built into Pi.

**01:14:04 · dòng 691** And it does do compaction in the standard way, where it defines a cutoff point.

**01:14:10 · dòng 692** So it says, first kept entry ID is going to be, everything after that is going to be kept verbatim, but everything before that needs to be compressed.

**01:14:18 · dòng 693** And so it'll provide everything before that to an LLM, ask it to summarize it, and then later when it's calling it, now it has the system prompt, the summary, and then

**01:14:26 · dòng 694** all the verbatim turns of the conversation that it did not compress. And then the last thing to note about Pi is the safety.

**01:14:35 · dòng 695** So some agent harnesses will have things like asking for permission to run a dangerous command or auto mode versus manual and stuff like that.

**01:14:44 · dòng 696** Pi does not do any of this.

**01:14:46 · dòng 697** It runs at the same permissions as the process that you executed in and has no pop-ups to ask for permission, so you can basically consider it always on auto mode when it's running.

**01:14:57 · dòng 698** To recap, Pi is designed as a minimalist harness. The community has built several extensions on top of it.

**01:15:03 · dòng 699** The default tools are Bash, Read, Write, and Edit. It's a ReAct-style agent.

**01:15:08 · dòng 700** Context is managed through event logs, progressive disclosure, and compaction, and has no safeguards built in. So any questions about Pi?

**01:15:17 · dòng 701** I think this is close to the end, so we have time for a question. Yes. Why is it so good, though? But if it's so minimal, there's no safeguards built for this.

**01:15:27 · dòng 702** Yeah. Question is, why is it so good? It sounds dangerous.

**01:15:31 · dòng 703** So the reason that Pi is surprisingly as good as it is, I think, is the underlying models have gotten so good that building

**01:15:38 · dòng 704** all of these fancy things around them has started to become unnecessary.

**01:15:43 · dòng 705** So in a way, building the simple thing and building the extensions for just what you need is actually a good design pattern. It's interesting.

**01:15:50 · dòng 706** I do think the safety thing is risky, though, depending on your application.

**01:15:54 · dòng 707** So I think that's maybe one area that Pi is actively bad at is how safeguarded it is. Follow-up, sorry.

**01:16:02 · dòng 708** If I want to save some money and I don't want to pay ChatGPT or Anthropic, can I get a crappier model like an open source model and then use a better harness and not use Pi?

**01:16:11 · dòng 709** Good question. Can you get a crappier model and use a better harness? Yeah, that's true.

**01:16:15 · dòng 710** I think the harness-- the best models need a very simple harness, but bad models need better harnesses. So this is a trade-off you could test for.

**01:16:23 · dòng 711** That's a good question. Cool.

**01:16:26 · dòng 712** In summary, I'll finish off, and then you're free to ask me questions after class.

**01:16:31 · dòng 713** We talked about workflows versus agents, workflow design patterns, and then two types of agent design patterns, and we finished with a case study on Pi.

**01:16:40 · dòng 714** So that's everything for today.

**01:16:42 · dòng 715** Please remember to come to class on Wednesday to talk about memory.
