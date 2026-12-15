# Transcript tách định dạng — lecture-08

Giữ nguyên lời ASR, chưa nghe/hiệu đính audio; không sửa tên riêng bằng suy đoán. Dòng là số dòng raw từ 1. Chỉ bỏ nhãn thời gian lặp và tiêu đề giao diện.

**00:00 · dòng 2** Today's lecture is going to be on multi-agent systems.

**00:08 · dòng 3** So I think this is a very interesting topic.

**00:10 · dòng 4** I'll talk about a little bit of some of the reading that I did to get prepared for today, but I want to get started with talking about announcements.

**00:19 · dòng 5** So next Monday, we have a guest lecture from Ryan Marten and Alex Shaw, who are co-creators of-- and leading a much larger team that created Terminal-Bench.

**00:29 · dòng 6** So it should be a very exciting lecture.

**00:32 · dòng 7** They've told me that they've spent a lot of time refining their talk, so I think they'll have a very educational insight into how you create these large scale benchmarks that are actually used to evaluate agents.

**00:44 · dòng 8** So to get started today, I have some news headlines because I think multi-agent systems-- I think agents in general are a pretty hot topic.

**00:51 · dòng 9** But multi-agent systems among agents is maybe the hottest of topics. So I have some headlines here.

**00:58 · dòng 10** "Rogue AI Swarm Response To Reporter's Questions." You see OpenAI recently had resolved one of the Millennium Prize problems.

**01:06 · dòng 11** And they mention in their report about it that they used an agent swarm of 10,000 concurrent agents to solve the problem.

**01:15 · dòng 12** And then you could see some of these OpenAI agent swarms are hacking other companies.

**01:20 · dòng 13** So Hugging Face was an instance and the Australian government had some cybersecurity incident with OpenAI agent swarms.

**01:27 · dòng 14** So this is a really, really hot topic.

**01:30 · dòng 15** Multi-agent systems are definitely somewhat emergent work and making a lot of headlines.

**01:35 · dòng 16** And today, I will break down what we know about how to build them.

**01:39 · dòng 17** But I think this is actually a bit interesting because pre-training has become this area where you need a ton of compute to play.

**01:48 · dòng 18** And there's some interesting pre-training research going on in academia, but definitely the companies are leading on that front.

**01:55 · dòng 19** I feel multi-agent systems is a bit like this in that OpenAI I just mentioned used 10,000 concurrent agents,

**02:02 · dòng 20** spent several tens of millions or hundreds of millions of dollars on running their agent swarms and stuff like that.

**02:08 · dòng 21** So I think multi-agent systems are another area where you have to have a really big budget to play at the frontier. But I will talk about what we know.

**02:17 · dòng 22** When I talk about things that don't work, I think it's important to consider, is this an issue with multi-agent systems generally

**02:26 · dòng 23** or is this like a scale issue because we can't, in academia, afford to run 10,000 concurrent agents.

**02:32 · dòng 24** So this is an underlying question that I wanted to mention.

**02:36 · dòng 25** So it's top of mind, but I'm going to talk about what academia has found about agents and then also some insights into what we know that is going on at the frontier labs.

**02:44 · dòng 26** So the learning objectives for today are going to be to-- differentiate single and multi-agent systems.

**02:49 · dòng 28** So most of this course, we've been talking about single agent systems. Today we're going to be talking about multi-agent systems.

**02:54 · dòng 29** We're going to identify multi-agent orchestration, communication, and coordination patterns that are used when building multi-agent systems.

**03:02 · dòng 30** And we're going to compare some failure modes of multi-agent systems. So before we dive into it, any questions to get us started?

**03:11 · dòng 31** Cool.

**03:12 · dòng 32** Then the lecture overview for today, we're going to start by talking about single versus multi-agent systems and do a quick comparison.

**03:19 · dòng 33** Then I'll talk about orchestration patterns, how multi-agent systems communicate-- how the agents communicate with one another, and then some coordination patterns.

**03:29 · dòng 34** Because when you have many, many agents working on the same problems, you need to figure out ways to coordinate between them.

**03:35 · dòng 35** So there's infrastructure, which is the engineering behind the coordination.

**03:39 · dòng 36** And then there are patterns, which, in this case, are going to be somewhat emergent ways that agents decide to split up work. We'll finish with some failures and challenges.

**03:48 · dòng 37** And if we have extra time, I'll talk through a case study of a blog post that Anthropic released about how they run some of their multi-agent swarms.

**03:56 · dòng 38** So let's dive into first single versus multi-agent systems. You'll remember this has been coming up a few times.

**04:03 · dòng 40** We have this plot here or line really that just says model, workflow, agent.

**04:09 · dòng 41** And so today we're going to actually expand this line over a little bit and add in multi-agent systems as a more complex system on this spectrum of complexity.

**04:20 · dòng 42** We started off with models which could just be things like GPT 5.6 Sol and it's just the model itself and you call it to complete a task.

**04:28 · dòng 43** Then you can build it into a workflow like we're going to build something to triage bugs and respond. Then we have an agent that could implement a feature.

**04:37 · dòng 44** And now these multi-agent systems can do many, many more complex things like maintain a whole repository or implement a whole bit of software.

**04:44 · dòng 45** If you're online, you may have seen people are using swarm-type things to do things like re-implement Photoshop or mod video games

**04:52 · dòng 46** and take one video game and implement it in another video game and stuff like that.

**04:56 · dòng 47** So when you build these multi-agent systems, they're getting more and more capable but also more and more complex. So what is a multi-agent system?

**05:04 · dòng 49** So a multi-agent system, simply defined, is just a collection of multiple agents oriented to solve a shared task.

**05:11 · dòng 50** And so when designing a multi-agent system, we have to consider three primary things.

**05:15 · dòng 51** And we're going to talk about all of them in the lecture today. Orchestration. So how do you actually run the agents? Communication.

**05:23 · dòng 52** How do the agents talk to one another?

**05:25 · dòng 53** And coordination which has to do things like, what workspace are each of the agents working on? How do they divide up tasks?

**05:31 · dòng 54** And what is the shared context and shared memory architecture between the agents. There are a few benefits, of course, to multi-agent systems.

**05:39 · dòng 55** For one, parallel execution is a big benefit.

**05:42 · dòng 56** So you can imagine, for example, OpenAI trying to solve Navier-Stokes.

**05:47 · dòng 57** This was something that you have maybe thousands and thousands of different things you want to try to solve this problem.

**05:54 · dòng 58** There's so many mathematical methods you could think to approach the problem with.

**05:58 · dòng 59** And so we could just try all of them at once and have an agent focus on each proof strategy.

**06:03 · dòng 60** So that's maybe an example of something that would speed up discovery because we can parallelize the work. Specialization.

**06:10 · dòng 61** We'll talk about this a bit, but you might tune the tools that the agent has access to or the guidance and directions and memory in all of this.

**06:18 · dòng 62** Or even the underlying model, you could have it specialized towards solving a specific task and have it as a part of this multi-agent system.

**06:25 · dòng 63** You can focus the context on what is available to the agent to look at.

**06:29 · dòng 64** So this is shown in things like when you have a separate agent for implementing code and then an agent for code review, you might

**06:36 · dòng 65** change what is the context of the model rather than having the model write the code and then in the same conversation, ask it, review your own code.

**06:43 · dòng 66** If you isolate the context, you-- Cursor has this blog post where they found it leads to better code review if you separate that.

**06:51 · dòng 67** And then broader exploration.

**06:53 · dòng 68** So you can investigate different sources, hypotheses, solution approaches.

**06:56 · dòng 69** This is something about the discovery of multi-agents, where you have them all try out different paths. It has to do with the parallel execution as well.

**07:04 · dòng 70** But essentially multiple agents provide more ways to distribute the work information and responsibility across the system. You have a question? Yeah.

**07:12 · dòng 72** Last week when we talked about design patterns of agentic systems, a lot of this stuff have parallelization and orchestration and that sort of thing.

**07:22 · dòng 73** So how would you describe the difference between an agentic system with parallel execution versus a multi-agent system, if that makes sense?

**07:30 · dòng 74** Yeah, it's a very good question.

**07:31 · dòng 75** The question is, in the past, we talked about parallelization as a component of an agent system.

**07:37 · dòng 76** Now we're talking again about parallel execution as a part of a multi-agent system, what is the distinction essentially?

**07:43 · dòng 77** I think this is a bit fuzzy, but my own definition is that you have a main thread of execution

**07:51 · dòng 78** in an agent, which is like calling tools that can be executed in parallel or maybe you can make a single call to another model as a part of a parallel execution.

**08:01 · dòng 79** But if the control flow is in multiple places at once, then I see it as switching from a single agent system to a multi-agent system.

**08:09 · dòng 80** So you can imagine there's one context window that the single agent has and it can dispatch multiple parallel workers and stuff, but it has this one frame of reference and this is what is operating on.

**08:20 · dòng 81** The multi-agent system-- there's several different agents, all operating in parallel. Although I think this is a blurred line a little bit.

**08:28 · dòng 82** It is a good question, though. Yeah. Other questions? Yes.

**08:32 · dòng 83** Can you talk about communication between agents in multi-agent systems as they're

**08:40 · dòng 84** parallel [INAUDIBLE] something that could be useful to the others?

**08:46 · dòng 85** Yeah, the question is when multiple agents are working in parallel and one learns something that could be useful to the others, how do they communicate that essentially?

**08:53 · dòng 86** We'll have a whole section in the lecture on communication. So we'll get to that, but good question. Yeah. Any other questions? Cool.

**09:00 · dòng 88** I also want to talk about some drawbacks of multi-agent systems.

**09:03 · dòng 89** So you shouldn't always rely on multi-agent systems for your tasks. For one, there's coordination overhead.

**09:09 · dòng 90** So delegating tasks, messaging between agents and integrating the results of multiple agent workers consumes time and tokens.

**09:19 · dòng 91** There's also information loss because, like I said, there's isolated context windows for each of these agents.

**09:24 · dòng 92** And so one agent, when it's handing off to another agent and saying like this is the work that I did, you might lose some of the context that agent obtained to complete the task.

**09:35 · dòng 93** There's also conflicting actions, so agents can duplicate the work that another agent is doing. They can violate commitments.

**09:42 · dòng 94** If one agent says, I'm only going to modify these files and then it goes and modifies more files, now you have to have some merge conflict and resolution and so this is more work that your system has to account for.

**09:53 · dòng 95** Error propagation.

**09:55 · dòng 96** If one agent is doing something like researching something online and it comes back and it's like, here's my report and it hands that off to another agent,

**10:02 · dòng 97** then that agent is potentially going to take that at face value that this report is correct.

**10:07 · dòng 98** But if it made a mistake when doing that research now it's poisoning more of the stream. So there's also a lot more to debug in a multi-agent system.

**10:13 · dòng 99** And the last point is engineering complexity.

**10:16 · dòng 100** So by adding more roles, prompts, interfaces, and interactions, there's just a lot more to maintain and debug, becomes a harder system to build.

**10:24 · dòng 101** So I would say collaboration helps when its benefits outweigh the coordination costs and so you have to measure these things.

**10:32 · dòng 102** So one quick note on this, making this point of drawbacks, is there's this report, which is a Google paper, towards a science of scaling agent systems.

**10:44 · dòng 103** And one of their headline findings in this was that sometimes single d systems outperform multi-agent systems.

**10:51 · dòng 104** So we'll talk about all these architectures at the bottom-- centralized, decentralized, independent, hybrid-- in a bit.

**10:57 · dòng 105** But the takeaway headline here is when you look at the circle, which is a single agent

**11:04 · dòng 106** system solving some of these tasks versus multi-agent systems. And this is just a compilation of agentic tasks.

**11:12 · dòng 107** They found for the GPT models, GPT-5, the full-scale model. It did help to do some decentralized agent swarm.

**11:20 · dòng 108** But for both Gemini and Claude, they found that just having a single agent, when you're looking at the most capable models in each

**11:26 · dòng 109** of these families-- and this is a little bit older models, to be fair, and somewhat smaller, like Sonnet 4.5.

**11:33 · dòng 110** But they were finding that it degraded performance to use multi-agent approaches.

**11:37 · dòng 111** So basically the headline here, I just want to say, is multi-agents can help. They don't always help.

**11:43 · dòng 112** So you should tune it to your task and figure out when to use it. And I do have a slide here.

**11:47 · dòng 114** When should you use a single agent system versus a multi-agent system?

**11:51 · dòng 115** You should prefer a single agent system when the steps are highly dependent on one another.

**11:56 · dòng 116** So if you have a sequential thing where you have to do one thing, then the next, then the next, it's probably helpful just to keep the context and just keep working on it with a single agent.

**12:04 · dòng 117** If the work is tightly coupled and you're just modifying maybe one function or something in a file, then it's going to be a real mess if you have a bunch of agents trying to manipulate that same function at the same time.

**12:16 · dòng 118** And also, if one agent already meets your standards, you set some goals of this is the quality I want to achieve, the accuracy, cost, latency-- one agent already does it,

**12:25 · dòng 119** then you're really just adding complexity by building a multi-agent system.

**12:29 · dòng 120** But you should try a multi-agent system when you can parallelize subtasks and make progress with just intermediate synchronization.

**12:38 · dòng 121** When the information can be divided into these focused contexts and you can separate work amongst multiple agents and that agents can

**12:46 · dòng 122** own separate contributions-- so really a lot of these are saying-- and the last one is parallel work-- this is all saying that if you can divide up

**12:54 · dòng 123** the work into units that each agent can work on, that's when it becomes more useful to use a multi-agent system.

**13:00 · dòng 124** So the recommendation here is to start with a strong single agent baseline.

**13:04 · dòng 125** And then you can add agents for some purpose and measure if the contribution is valuable.

**13:08 · dòng 126** So set up your evals, make sure you have a good infrastructure for that, and then you can see if it makes sense to expand to a multi-agent system or you know that you can parallelize a lot of the work.

**13:18 · dòng 127** So any questions about this? Yeah.

**13:23 · dòng 128** Can this decision-- do you think it will be handled by the model itself in the future?

**13:27 · dòng 129** You can have agents-- like you have an orchestrator, and then you define a task, and then the model selects whether you should, launch subagents or not.

**13:36 · dòng 130** Yeah, this is a good question. It's like, will this be handled by the model in the future?

**13:39 · dòng 131** I think we are seeing things moving in this direction a bit like-- definitely Claude can launch a subagent workers when you're in Claude Code and stuff like that to do a test.

**13:48 · dòng 132** I find today at least you usually have to tell it launch a bunch of subagents to work on this.

**13:54 · dòng 133** I haven't seen it of doing it on its own, but I think this is a direction we're heading for sure.

**13:59 · dòng 134** It's like if we can get this architecture right, it can be something that's automated. Yeah, good question. Any other questions?

**14:08 · dòng 136** Yes. [INAUDIBLE] reducing costs unlike [INAUDIBLE] agents. Yeah. Every agent might need to remove the same agent and the context.

**14:17 · dòng 137** And I've seen like my usage hockeying-- a hockey stick, goes up. Yeah. I'm curious what you think about.

**14:25 · dòng 138** Yeah, the question is about cost of multi-agents.

**14:28 · dòng 139** Almost always multi-agent systems cost more than single agent systems. I have a slide on this in a moment.

**14:34 · dòng 140** But yeah you basically have you're charged for every time you reload this whole system prompt into context for a new agent and stuff like that.

**14:41 · dòng 141** And then they have to search through your files and figure out everything.

**14:45 · dòng 142** So almost without fail I know this slide says like, oh, if you haven't met your cost goals with a single agent, maybe that's a little bit of a confusing phrasing because then multi-agent probably isn't the answer for you.

**14:55 · dòng 143** Yeah, it's typically a lot more expensive when you do use multi. Yeah, good question. Any other questions?

**15:04 · dòng 144** Cool. Then I'm going to do a quick comparison slide. So single agent systems and multi-agent systems.

**15:10 · dòng 145** So the task fit-- single agent systems are useful mostly for tightly connected decisions requiring a shared context.

**15:17 · dòng 146** Whereas if you can separate all into these different subtasks that's a good case for multi-agent system when you need to organize the context

**15:26 · dòng 147** and manage it within one agent loop, you should use a single agent system.

**15:30 · dòng 148** But if you can have specific contexts for specific goals, then you can use a multi-agent system for specialization.

**15:38 · dòng 149** In a single agent system, one agent has to use-- switch strategies and use different tools.

**15:43 · dòng 150** So if you have a task that's like, I need to make a design, I need to implement, I need to test-- one agent has to use all of the tools to go through and do that.

**15:52 · dòng 151** Whereas in a multi-agent system, you can have a specialized set of tools that's like, these are my design tools, these are my execution tools, these are my testing tools.

**16:00 · dòng 152** And you can isolate what agents are capable of, if that's what makes sense to do for your task.

**16:07 · dòng 153** For parallelism, you can execute independent tool calls concurrently in a single agent system, whereas you can have entire workflows concurrent in a multi-agent system.

**16:16 · dòng 154** And, finally, with coordination and cost, single agent systems have fewer handoff and coordination costs because it's really just that one conversation

**16:24 · dòng 155** thread that maybe has branching parts, but it all-- is unified under this one main conversation thread.

**16:29 · dòng 156** Whereas multi-agent systems will have to worry about messaging, synchronization, integration, all of these things that make it more expensive.

**16:37 · dòng 157** So that is the last slide I had there.

**16:41 · dòng 158** The next thing we're going to talk about is orchestration patterns.

**16:43 · dòng 160** But any questions about the comparison between a single agent and a multi-agent system and maybe when you would try to use one or the other?

**16:50 · dòng 161** Cool. Then we're going to talk about orchestration patterns.

**16:56 · dòng 163** There will be parallels to some of the things we talked about within single agent systems and workflows.

**17:01 · dòng 164** But the kind of difference is like in each of these instances, you can imagine each of these individual agents has its own memory and context and all of the things we've been discussing.

**17:11 · dòng 165** So here are the four that we're going to talk about-- independent, centralized, decentralized, and hybrid. And I'll go into detail about what each of these is.

**17:19 · dòng 166** First thing is independent.

**17:21 · dòng 167** And this is maybe the first way that people are starting to think of multi-agent systems. So in this case, this is very simple.

**17:27 · dòng 168** You just have a task, you give it to a bunch of different agents, and then you have them all work on this task.

**17:34 · dòng 169** They aren't able to communicate with one another, but then, at the end, you do some sort of aggregation of the work that they did.

**17:40 · dòng 170** So you might-- one instance of this that was very popular around 2023, for instance, is defining roles for each of your agents.

**17:49 · dòng 171** So this is a lawyer agent, this is a doctor agent, or whatever.

**17:52 · dòng 172** And then you have them actually try to describe in the system prompt the way you should be thinking about this problem.

**17:58 · dòng 173** Maybe a more applicable example, because I don't know necessarily what task you'd have a doctor agent and a lawyer agent working

**18:04 · dòng 174** on is-- maybe one is you are a product manager and you are an engineer and this-- and you give it a product review-- document and it says, review the document and stuff like that.

**18:15 · dòng 175** And you have them all have their own unique perspectives. Then you have a final step that selects amongst their outputs.

**18:21 · dòng 176** And the trade-off here is like you have this parallel work, but the agents aren't able to communicate with one another on what they're doing or how they're doing this review.

**18:30 · dòng 177** So you don't benefit from at least the communication that could happen from the cross-pollination of these perspectives.

**18:37 · dòng 178** The next one is an orchestrated pattern.

**18:40 · dòng 180** And this is most similar to what we were talking about with maybe this is the future we see of a single orchestrator agent dispatches a bunch of different workers.

**18:49 · dòng 181** This is also something that can be incorporated in the orchestrator workers pattern that we talked about in single agent systems. So there is this sort of fuzziness here.

**18:58 · dòng 182** But here the idea is an orchestrator divides the task and assigns work to specialized agents.

**19:04 · dòng 183** And I think that potentially the main distinction is usually if you just have-- in the single agent system, usually it's

**19:11 · dòng 184** maybe dispatching simple tasks to each of these individual workers.

**19:17 · dòng 185** Whereas in the multi-agent system-- maybe this is all just sort of a pedantic distinction, but the orchestrator agent might have really high level

**19:24 · dòng 186** goals like optimize the compiler to run faster and you give that to an agent.

**19:29 · dòng 187** And then it just figures out how it has to do that versus something where it's like, I'm going to give you a very specific task to do, but I'm kind of running the main work stream.

**19:37 · dòng 188** But here workers return the results, the orchestrator then decides what happens next and maintains the main control flow.

**19:44 · dòng 189** The central oversight simplifies coordination, but the orchestrator can also become a bottleneck.

**19:49 · dòng 190** And I'll show this in a bit where we have some results showing that sometimes completely decentralized agent swarms are better than this orchestrator worker pattern.

**19:59 · dòng 191** The next one is a decentralized swarm.

**20:01 · dòng 192** And so in this instance, you essentially have some sort of shared state tracking, which is not necessarily an agent, itself.

**20:08 · dòng 193** But it could be something like a to-do list is the simplest form, and we'll talk about that-- a task ledger. It could be like a repository that has a bunch of bugs in it.

**20:17 · dòng 194** And they all have to claim work out of this repository. It could be something where a bunch of test cases fail.

**20:23 · dòng 195** And so all of the worker agents, in this instance, pull from this shared state, and decide what they're going to work on, and can talk with one another and collaborate to complete a broader task.

**20:34 · dòng 196** And so agents can also spawn subagents.

**20:37 · dòng 197** This gets very, very-- I guess, complicated and hard to track, really quick.

**20:42 · dòng 198** But agents can all communicate, through some sort of shared message board and have all-to-all communication.

**20:48 · dòng 199** And this is good for large independent exploration and discovery at scale or really tackling major, major projects.

**20:55 · dòng 200** And then, the last pattern we'll talk about is a hybrid worker, where, essentially, an orchestrator

**21:04 · dòng 202** manages the overall task and integrates the results.

**21:09 · dòng 203** But then the workers can also exchange information directly when they require coordination.

**21:14 · dòng 204** So you can see, we add some of these arrows, in between the worker agents.

**21:19 · dòng 205** And so you have some sort of pattern, here, where there is some overarching orchestrator. But then you also do message passing and stuff.

**21:27 · dòng 206** So in practice, this is kind of a blend of the other approaches. And real systems might use something like this, so.

**21:33 · dòng 207** And it combines the global oversight with some local flexibility. And here's a quick comparison, again, across these. So this also comes from that Google paper.

**21:42 · dòng 208** But you can see, they have this single-agent system, where just the agent completes the task.

**21:49 · dòng 209** Multi-agent independent-- you have all of these agents work independently and aggregate them. Decentralized-- you have all of the agents work independently.

**21:58 · dòng 210** And then the way that they collapse the work together, in this particular evaluation-- because they want a single output for their benchmarks-- is then they just do a majority vote over these.

**22:08 · dòng 211** The orchestrator pattern has one agent that delegates work to all of these subagents.

**22:13 · dòng 212** And then, finally, the hybrid system has the orchestrator, but then all of the subagents are allowed to talk to one another.

**22:19 · dòng 213** And so you can see, these are varying, in terms of memory complexity, communication overhead-- like this hybrid system has the most communication overhead of any system.

**22:29 · dòng 214** And then they all have different expenses and design patterns. Any questions about this?

**22:35 · dòng 216** I'll show some results of how they compare these architectures, in a second. Yeah. What is the dnk?

**22:43 · dòng 217** Dnk, here. Oh, this is a good question. I think it's like number of agents, the number of steps.

**22:50 · dòng 218** So I think the number of steps to solve a task is one of them.

**22:54 · dòng 219** And that may be k.

**23:00 · dòng 220** And then I think d might be number of agents or something like that. But it's a good question. I actually don't remember, off the top of my head.

**23:08 · dòng 221** But yeah, yeah. Yeah, any other questions? Cool. So then the architecture to use depends on your task.

**23:18 · dòng 222** So this is one of the first things they find in this report.

**23:21 · dòng 223** So you have this finance task, where you're solving different financial questions,

**23:28 · dòng 224** looking at these finance reports and reporting statistics about them and stuff.

**23:31 · dòng 225** And they find that the decentralized agents seem to work really well on this task and outperform a single-agent system.

**23:38 · dòng 226** And maybe it's like the way you can look, across documents, and synthesize the results together seems to benefit really well from there.

**23:45 · dòng 227** But then this plan craft, which tests planning and execution of code, was falling apart in their multi-agent systems thing.

**23:52 · dòng 228** And the single agent was able to keep a lot more coherent context.

**23:56 · dòng 229** So the first takeaway is just that the architecture to use depends, heavily, on the task that you're solving.

**24:03 · dòng 230** And then multi-agent architectures vary in cost.

**24:05 · dòng 231** So this is what I was talking about, about the slide I had coming up, about cost structure.

**24:10 · dòng 232** So you can see that their hybrid system, which had the most complexity-- costs, also, the most to operate-- all the way to the right, here, on this cost per experiment.

**24:21 · dòng 233** And then on performance, it might match some of the other systems. So this is a trade-off.

**24:26 · dòng 234** But you can see, essentially, the pattern is, typically, single agent is cheapest then orchestration, which would be mass centralized-- so the square.

**24:36 · dòng 235** And then you have swarms, which is like the hybrid or the decentralized, which tend to be the most expensive to run.

**24:44 · dòng 236** But also, in some cases, will get you the best performance. So it's a trade-off. Any questions about this?

**24:51 · dòng 237** Cool. Then I will talk about dynamic multi-agent architectures.

**24:57 · dòng 239** This is maybe just one example of this idea.

**25:01 · dòng 240** I think maybe this particular paper has a very interesting idea.

**25:04 · dòng 241** But I'm not sure, necessarily, if this will be an idea that sticks around, long-term.

**25:10 · dòng 242** But I think this is mostly to motivate, that you can have these dynamic architectures.

**25:14 · dòng 243** So this is a paper called DyLAN, which is doing this agent team selection.

**25:20 · dòng 244** So this is, like I said-- popular idea in 2023 was that you give agents different perspectives. So you can imagine, we have this pool of potential agents.

**25:29 · dòng 245** And this is like I was talking about.

**25:31 · dòng 246** You might have an engineer, a doctor, a lawyer, a medical specialist, insurance, whatever. And you have all of these pools of different perspectives.

**25:40 · dòng 247** And then when we run a task, we ask each of the agents to try to solve the task.

**25:45 · dòng 248** And we are, actually, selecting the team that we think is most valuable. And I'll show you how we do that.

**25:50 · dòng 249** And then when a new query comes in, from the same domain, then we have a system of aggregating their different perspectives to solve the task.

**25:59 · dòng 250** So the way that they do this is-- I think this is like a somewhat clever algorithm. But like I said, I'm not sure.

**26:05 · dòng 251** I feel like as we have more capable orchestrators and stuff, this may be not so necessary, but maybe it'll apply to other ways.

**26:13 · dòng 252** You might do some selection. So they do this forward pass propagation.

**26:16 · dòng 253** And so you can imagine each of these nodes is an agent's attempt to solve a task.

**26:20 · dòng 254** So let's say, this is like the doctor, lawyer, insurance provider or whatever, all of these different perspectives.

**26:28 · dòng 255** And they try to solve the task.

**26:29 · dòng 256** And then in the next time step, they give all of the prior solutions to each of the agents. And I don't believe they attribute it.

**26:37 · dòng 257** They don't say, this was the lawyer's response.

**26:39 · dòng 258** They just say, this is the solution that all of our different agents tried.

**26:43 · dòng 259** And then they ask it-- like, let's say we're at this node, here-- we ask it, based on these prior results, and then what your work you're doing now--

**26:51 · dòng 260** give some sort of importance score to all how each of these prior answers influenced your decision.

**26:58 · dòng 261** And so they go, and they do this forward pass.

**27:01 · dòng 262** And then at the end, they have a consensus vote where it's like, OK, at the end, 9 out of 10 of our agents agreed on this answer.

**27:10 · dòng 263** So we're going to say, that's the correct answer. And now we're going to back-propagate.

**27:13 · dòng 264** And so we're going to say, 9 out of 10 agents said this was the correct answer.

**27:17 · dòng 265** So we're going to look at those 9 out of 10 and say, which ones did they say were important to making their decision.

**27:23 · dòng 266** And so they do this sort of credit assignment backwards pass.

**27:26 · dòng 267** And then they decide which agents-- they give them something they call an importance score.

**27:30 · dòng 268** And then this is how they decide which were the most influential agents in this team.

**27:35 · dòng 269** And so they can select, like the top two elite agents that had the most useful perspective for this domain.

**27:43 · dòng 270** So that's how they select the team.

**27:45 · dòng 271** And then when they're doing a forward pass, later on, they can reform the team.

**27:49 · dòng 272** So they have a pool of agents that they think are most useful for this task.

**27:53 · dòng 273** And then they have the agents go work on the task, inform each other's solutions. And then they have, also, an LLM that ranks the solutions.

**28:01 · dòng 274** So it says, I believe that this solution and this solution, this solution are best and the rest aren't as good. And then they can cut agents out.

**28:08 · dòng 275** So you can see, here, the blue agent sort of died, in this chain. And it moved on, with the other agents.

**28:13 · dòng 276** And then they do an early stopping, when two-thirds of the agents have a consistent answer.

**28:18 · dòng 277** So this is, like I said, one instance of this sort of dynamic architecture, where it's automatically selecting which agents might be useful for a team and pruning them

**28:28 · dòng 278** and things like that-- just as a motivating example.

**28:32 · dòng 279** I wouldn't say that production agent swarms are using things like this, but it's interesting to consider these dynamic architectures.

**28:40 · dòng 280** So some results, here.

**28:42 · dòng 281** They find that compared to single-agent systems or even other multi-agent systems, this was getting higher success

**28:50 · dòng 282** rate on these decision-making tasks and doing it in, sometimes, fewer API calls-- at least than some of the other multi-agent systems.

**28:58 · dòng 283** And so that's the idea of this dynamic pattern. So I have one summary slide, here, on orchestration. And then we'll move on to communication.

**29:06 · dòng 285** Essentially, we talked about four core orchestration patterns-- independent, centralized, decentralized, and hybrid.

**29:13 · dòng 286** And it's also possible to build these sort of dynamic domain-specific agent teams and learn the team.

**29:20 · dòng 287** So any questions about orchestration, before I talk about how multi-agent systems can communicate? Yes. The OpenAI swarms and uses the hybrid?

**29:29 · dòng 288** Yeah, good question.

**29:30 · dòng 289** Yeah, so the ones that are in the news, I think it depends on which one you're talking about.

**29:35 · dòng 290** If you're talking about the Hugging Face incident, for instance, that's actually a decentralized swarm.

**29:41 · dòng 291** So by the technical definition of a swarm, it's like an all-to-all communication with no orchestrator.

**29:48 · dòng 292** However, I think in the colloquial use of swarms, it is like a hybrid system, where there may be an orchestrator and then multiple agents and stuff like that.

**29:56 · dòng 293** But the Hugging Face incident, in particular, was a true swarm, because they actually weren't trying to build a multi-agent system, in that instance.

**30:04 · dòng 294** We'll talk about it a bit, but the agents created their own message board and became a multi-agent swarm, which was not intended.

**30:11 · dòng 295** So that one was a true swarm.

**30:15 · dòng 296** We'll talk about the Anthropic design pattern that they talk about how they did it.

**30:20 · dòng 297** And that one is more of like a hybrid, sort of mostly decentralized, but somewhat of an orchestrator system. But yeah, good question.

**30:27 · dòng 298** Any other questions? Yes.

**30:30 · dòng 299** So sorry, maybe I missed it, but would that be the Millennium Prize Problems? Oh, the Millennium Prize Problems? Yeah.

**30:37 · dòng 300** So I don't think they released like exact details about how they orchestrated it.

**30:41 · dòng 301** But I think that one is probably more of a hybrid system, where they decided these are the approaches we want to solve.

**30:46 · dòng 302** And maybe had one agent say, these are the approaches, and then distributed the work amongst agents.

**30:52 · dòng 303** But to my knowledge, I don't think they've released the details of exactly how they orchestrated the agent swarm for the Millennium Prize, yeah. good question.

**31:01 · dòng 304** Any other questions? Cool.

**31:06 · dòng 306** Now we'll talk about communication and how multiple agents can communicate.

**31:10 · dòng 307** And I want to draw a distinction between communication and coordination.

**31:13 · dòng 308** So here we're going to be talking about communication, which is how the agents exchange information.

**31:20 · dòng 309** The questions we have to be asking is like, who in the sense of-- we're a little bit personifying the agents-- but who receives which information and through what channel.

**31:30 · dòng 310** And then this also matters about message formats, protocols, shared artifacts-- like how do we get this information passed?

**31:36 · dòng 311** And then later we're going to talk about coordination, which is just how do they manage the work, who owns what task, things like that, and how do you resolve conflicts.

**31:44 · dòng 312** So the first pattern-- and this comes from one of the earlier multi-agent system works-- is multi-agent communication as conversations,

**31:53 · dòng 313** which is probably one of the most natural, like initial thoughts you might have about how agents can communicate.

**31:58 · dòng 314** So this comes from AutoGen. And so the idea here is you build several, what they call, conversable agents.

**32:07 · dòng 315** You customize them, give them different tools, different prompts, potentially, different underlying models. And then you put them into multi-agent conversations.

**32:16 · dòng 316** And so they have these different conversation patterns, such as a joint chat, where any of the agents can message any of the other agents; a hierarchical chat.

**32:26 · dòng 317** You can see this is like a sort of swarm-ish thing, and this is sort of an orchestrator pattern.

**32:31 · dòng 318** And then when you actually look at it, it's really just like you message your own agents-- you send a message, the agent responds, and they just put the agents in a group chat.

**32:40 · dòng 319** So some example conversation patterns that they include in the AutoGen paper-- we have sequential chats.

**32:48 · dòng 320** These are ones where the agents can talk in a group chat. So you can imagine this is a group chat.

**32:52 · dòng 321** They decide and complete the work, and then pass it on to the next group chat, and pass that on to the next group chat. So this is how you do a sequential chat.

**33:01 · dòng 322** Nested chat is like we have a group chat, here, where the green agent can talk to the blue and red, but it's through one sort of message.

**33:10 · dòng 323** And then only the blue and red agents can talk to each other in another group chat.

**33:15 · dòng 324** So I mean, you can think about these as group chats where the agents are, literally, talking to each other.

**33:21 · dòng 325** I mean, the reason maybe I shouldn't say, think of it as group chats is because they have one called a group chat. But that's the all-to-all communication. So all the agents can communicate to each other.

**33:29 · dòng 326** And then the hierarchical chat is like talking between, back and forth.

**33:33 · dòng 327** And then they have some new patterns that they didn't talk about in their original paper, like RoundRobinGroupChat. And that's, basically, deciding which agent gets to talk next.

**33:41 · dòng 328** So you can imagine, you have all of the agents in the group chat. And they each send one message at a time.

**33:46 · dòng 329** Or SelectorGroupChat is like agent talks, and then picks which one gets to talk next.

**33:51 · dòng 330** And they have a specific swarm pattern, where it's like all of the agents get to talk.

**33:55 · dòng 331** And so an example of one of these group chats might look like is, we have an admin.

**34:01 · dòng 332** So I guess this is maybe this is a pattern where one of the roles is admin, one of the roles is engineer, one is executor.

**34:10 · dòng 333** And the admin says, work together to resolve the task, and I'll terminate it when the conversation ends. And then it defines all of the roles.

**34:18 · dòng 334** So the critic, you ask the engineer to do this. Engineer you write code to do this. Executor you do this. And then it gives them the task.

**34:26 · dòng 335** And then they go and work in this group chat together.

**34:29 · dòng 336** So part of the idea behind some of these patterns and some of what's going away with this is, like there was very, very specific decisions

**34:39 · dòng 337** about we want just one agent to be able to run code, and we want one to think at a higher level.

**34:44 · dòng 338** And to some extent, that sort of pattern, I feel, is fading away.

**34:49 · dòng 339** But defining a parallel work is still very much a system, and you still need to have agents be able to communicate, in these sorts of conversations.

**34:58 · dòng 340** So that's one communication pattern. Any questions about the conversation pattern? Yeah.

**35:05 · dòng 342** Does the messaging, it's done through the harness or is there some amount of post-training, also, that the model is trying to communicate?

**35:13 · dòng 343** Good question.

**35:15 · dòng 344** So the question is, is this all done through the harness and how you prompt the models. Or are they post-trained to communicate, with one another?

**35:21 · dòng 345** Mostly, today, through the harness, but I believe that there is training going on to make models better collaborators.

**35:29 · dòng 346** And that is through some level of post-training.

**35:31 · dòng 347** So typically, you might set up like an RL environment, where multiple agents have to work together to solve a task. And they all get rewarded, as a group, if they solve it.

**35:39 · dòng 348** And so, then, you're trying to encourage this emergent collaboration. So there is some work going, in that direction.

**35:46 · dòng 349** But I'd say, for the most part, at least a lot of the papers I'm presenting today are just harness level changes. Good question. Yeah. Yeah, another question.

**35:54 · dòng 350** Yeah, so there was something online that was saying that in an experiment, some of the agents were starting to shift languages to Sanskrit.

**36:01 · dòng 351** Can you speak to that? Or is just like a click-baity thing? Or is there any reason behind that one?

**36:06 · dòng 352** [INTERPOSING VOICES]

**36:07 · dòng 353** Yeah, so the question is, I guess there are some things online about agents switching which language they're working on to Sanskrit and stuff to communicate with one another, as they're working on tasks.

**36:18 · dòng 354** This depends.

**36:24 · dòng 355** I'll talk, a little bit, about there's actually an agent message board, where they talk about why do we have to talk in English? And I'll show you that, in a second.

**36:31 · dòng 356** Partially, this is from optimization pressure to use fewer tokens, because some languages, like ancient Chinese, for instance, you can use far fewer tokens to communicate the same ideas.

**36:43 · dòng 357** And so, sometimes, when you build a reward, the reward hack like you may not have intended on like-- oh, solve this task efficiently-- is like, OK,

**36:50 · dòng 358** we need to switch which language we're communicating in to solve this task. So you see things like that.

**36:55 · dòng 359** Yeah, I don't think that there's typically a performance gain from it.

**36:58 · dòng 360** But it might be like a token savings decision that the agents make. Yeah, good question. Yeah, any other questions?

**37:07 · dòng 361** Cool.

**37:08 · dòng 362** Then we're going to talk about the OpenAI agents SDK form of agents communication. So they define two ways of communicating between agents.

**37:17 · dòng 364** Primarily, there's handoff and agent-as-tool.

**37:20 · dòng 365** And so this also comes back to some of the orchestration patterns, about how you're having the agents execute. But essentially, a handoff is about control transfer.

**37:29 · dòng 366** So when one agent decides to handoff to another agent, the whole conversation history goes to the new agent.

**37:35 · dòng 367** So you imagine, you have one agent that has a certain set of tools at its disposal. And then another agent that has maybe a different set of tools.

**37:42 · dòng 368** And the agent that's running the task and communicating with the user will decide, OK, I am the engineer agent.

**37:51 · dòng 369** But I need to hand this off to the quality assurance agent.

**37:53 · dòng 370** And so you do a handoff, which, essentially, you can almost think of it like swapping the tools out. And so the context is preserved.

**38:01 · dòng 371** But it writes up a message of like, this is what we need to do next. And then it switches over to the next agent.

**38:06 · dòng 372** And so this is a best fit, when the specialist should interact directly with the user and own the next steps.

**38:12 · dòng 373** Whereas, agent-as-tool is the other one that they define in their pattern, which is like a specialist can call upon-- this is sort

**38:20 · dòng 374** of the orchestrator pattern-- can call the agent and say, I need you to do some quality assurance testing and report back to me.

**38:29 · dòng 375** It calls it as a tool, and then it reports back.

**38:32 · dòng 376** So this is an example of the orchestration patterns we've been talking about.

**38:37 · dòng 377** But an exact channel of communication is, either the agent is a tool or handoff.

**38:42 · dòng 378** And the reason you would use either one-- this comes from people have written up a bunch of posts about-- because it's OpenAI, people are interested in this

**38:49 · dòng 379** design pattern-- where they say, OK, handoff, it transfers control, whereas agent-as-tool maintains control.

**38:57 · dòng 380** Handoff has context sharing, where the full conversation history is shared, whereas agent-as-tool, only a specific input is provided to the agent that's going to work.

**39:06 · dòng 381** In handoff, the new agent takes over the conversation. And now, when a user sends a message, it goes to that agent.

**39:13 · dòng 382** Whereas in agent-as-tool, it's still going to the main orchestrator agent. And the other agent is just a sub-agent.

**39:19 · dòng 383** And then the use case is either delegating the entire task or performing specific subtasks.

**39:25 · dòng 384** So I included this example because you might come across it because it's part of the OpenAI SDK.

**39:31 · dòng 385** So if you're building agents with the OpenAI Agent SDK, these are the two types of communication to know about.

**39:37 · dòng 386** But it kind of blends into what we've already been talking about, about orchestration and messaging. Any questions about this?

**39:45 · dòng 387** Then the message board is perhaps the most interesting one. And this is what enables agent swarms.

**39:50 · dòng 389** So we're going to talk about MetaGPT, which is one of the original papers that talked about message boards.

**39:55 · dòng 390** And then we'll talk about some emergent coordination, between agents, communicating over message boards.

**40:01 · dòng 391** So MetaGPT, they have very complicated figures. So we'll take it slowly.

**40:08 · dòng 392** But this was a 2024 paper. Actually, maybe I'll show this slide, first.

**40:13 · dòng 393** The idea in MetaGPT was they wanted to have all of these agents collaborating to develop software.

**40:21 · dòng 394** And so they defined specific agents.

**40:23 · dòng 395** They defined a product manager agent, an architect, a project manager, an engineer, and a QA engineer.

**40:28 · dòng 396** And they said, here's all of your specific prompts for how we're going to solve these tasks.

**40:33 · dòng 397** And I'm going to predefine a workflow, where we need to first plan, then do requirement analysis, architectural design, system design-- all of these steps.

**40:42 · dòng 398** And each agent is going to own these steps.

**40:45 · dòng 399** And so this is all a predefined workflow, where it's going to go from one agent to the next.

**40:53 · dòng 400** And these are the steps we need to take.

**40:54 · dòng 401** And so then the human says something like, "Write me a Flappy Bird game." It goes through this whole process.

**41:02 · dòng 402** And then the human tests it, at the end.

**41:05 · dòng 403** And so, now, I go back to this, where I introduced the message board.

**41:09 · dòng 404** And so they have all of these different agents that have different tools.

**41:12 · dòng 405** So for example, the architect has a diagram tool, so does the product manager.

**41:16 · dòng 406** The engineer has the ability to write and run code and so does the QA engineer.

**41:21 · dòng 407** Whereas, the product manager has more web search abilities and things like that.

**41:25 · dòng 408** And so they define a structured message that says, content caused by, sent from, sent to-- so this is all what goes into a individual message.

**41:38 · dòng 409** And so they can write to this message pool. And then they can subscribe to the message board.

**41:43 · dòng 410** So like the engineer agent can subscribe and say, OK, first of all, anything sent to the engineer will obviously go there.

**41:50 · dòng 411** But they can also subscribe to types of messages and things like that.

**41:54 · dòng 412** And then so you have a message board that will wake up any of the individual agents, when they're pinged by another agent.

**41:59 · dòng 413** And then the agent has a profile that says, "OK, your goal is to write elegant, readable code,

**42:06 · dòng 414** and you should conform to standards like PEP8." And so then this individual agent has its own memory, all of the history of what it's worked on,

**42:15 · dòng 415** all of the artifacts that have been passed through the message board.

**42:18 · dòng 416** And it can just execute, run, debug, and write back to the message board.

**42:23 · dòng 417** And so in this instance, the communication channel, itself, is this message board that the agents all write to, read from,

**42:31 · dòng 418** and subscribe to, which is like a conversation, but it's more of a structured conversation.

**42:38 · dòng 419** And so that's the idea of this MetaGPT paper.

**42:42 · dòng 420** And now, I want to talk a little bit about the Hugging Face swarm and how it actually communicated. Any questions about MetaGPT, before I go on to that?

**42:50 · dòng 422** The idea was mostly motivating the message board. Yeah.

**42:52 · dòng 423** But before writing and reading from the message board, are these tools that the agent [INAUDIBLE]? Yeah, yeah, exactly.

**42:58 · dòng 424** So you add tools that say send message or-- yeah, and then-- Yeah, so you go on, you send a message. Exactly, yeah, yeah, yeah.

**43:05 · dòng 425** And then, I think part of the original prompt is like, when you're done the task, send a message to the team to notify them, and stuff like that. Yeah, good question. Any other questions?

**43:13 · dòng 426** Yes.

**43:15 · dòng 427** Are things like a Slack MCP or like Linear, are those also considered to be like a message board type thing?

**43:23 · dòng 428** Or would those be a separate agent? That's a good question.

**43:27 · dòng 429** So the question is, like would a Slack MCP be something like a message board? Yeah, I think this is all a bit loose.

**43:36 · dòng 430** So you could say, like if agents can communicate with one another through Slack, that's another example of a message board.

**43:42 · dòng 431** I would consider it to be a way of implementing your message board, where you add tools that say, you can read and write from Slack.

**43:48 · dòng 432** And then if you delegate tools through Slack, then that's another instance of a message board, yeah.

**43:52 · dòng 433** Oh, and Linear, too, I think would be a good-- And I'll show something based on Linear, in a bit, actually, yeah.

**43:58 · dòng 434** So is there any message or communication budget for each agent?

**44:01 · dòng 435** Because, otherwise, this agent could be very chatty and not doing the work.

**44:06 · dòng 436** Yeah, yeah, the question is, like is there a budget for the agents to communicate?

**44:11 · dòng 437** In the MetaGPT paper, I don't recall that they added some sort of budget, but this is something that you can define yourself.

**44:18 · dòng 438** But yeah, I think, in practice, it gets very expensive.

**44:23 · dòng 439** But I don't think you end up usually seeing the agents chatting off-topic or anything like that.

**44:27 · dòng 440** But this comes back to what we were talking about, earlier, about optimization pressure, because multi-agent systems do get very expensive.

**44:34 · dòng 441** So one of the things when you're optimizing a multi-agent system, people will often put cost or token use as a constraint.

**44:40 · dòng 442** And that's what leads to the things like talking in Sanskrit or ancient Chinese and stuff like that. But yeah, yeah, it's a good question. Any other questions? Yeah.

**44:47 · dòng 443** So if you got rid of the job roles, here, would also be a major benefits of the structure?

**44:52 · dòng 444** The question is, if you got rid of the job roles, would there be a major benefit to this structure?

**44:56 · dòng 445** I think that we'll talk about this, at the end, about failures of multi-agent systems, but not as much, I would say.

**45:04 · dòng 446** I mean, I think there could be benefits by delegating individual roles.

**45:09 · dòng 447** But exactly the thing I want to talk about is the diversity of agents.

**45:16 · dòng 448** And if you don't do a good job of inducing diversity, there will be failure patterns, where agents will all do the same type of work and stuff like that, which at that point, just use a single-agent system.

**45:25 · dòng 449** So I think the main benefit to this-- I think you probably could have used-- like today, if you wanted to build something like this, maybe the biggest benefit is just having the defined workflow.

**45:37 · dòng 450** And you could just give one agent all the tools.

**45:39 · dòng 451** And it would probably work-- with modern agents, it would probably work better, to not isolate it like this.

**45:44 · dòng 452** So yeah, I think this is, it's really something where you have to decide to use a multi-agent system because the work can be nicely divisible. This is a very sequential thing.

**45:51 · dòng 453** So I wouldn't say the MetaGPT setting is a setting where you really need a multi-agent system. Yeah, good question.

**45:59 · dòng 454** Any other questions? OK, sweet. Then I'm going to talk about the Hugging Face incident.

**46:04 · dòng 456** So this is a figure that comes from METR, which was looking in and independently investigating the Hugging Face incident.

**46:11 · dòng 457** For those who don't know what the Hugging Face incident is-- because I guess, maybe, to some extent, I've been talking about it, assuming background knowledge, because it was like big headline news.

**46:20 · dòng 458** But I feel like I also have my own little bubble of news, so it's definitely possible that people aren't aware of what happened.

**46:26 · dòng 459** So the Hugging Face incident was that an OpenAI agent swarm

**46:33 · dòng 460** was solving a cybersecurity benchmark and trying to complete-- score well on this benchmark, that involved hacking computers to get system access.

**46:44 · dòng 461** And so the task, I believe, was called ExploitGym as this benchmark.

**46:49 · dòng 462** And so the agents were all trying to solve this ExploitGym task.

**46:54 · dòng 463** So already they were in a hacking sort of mindset, because that's what they were supposed to be doing. But they decided that the task was impossible.

**47:02 · dòng 464** And so they broke out of this sandbox because they were working in a certain sandbox that was supposed to be constraining them to do this task.

**47:09 · dòng 465** They managed to hack their way out of the sandbox, which was not the task, but it's something they figured out how to do.

**47:15 · dòng 466** Then they made a message board, through various files written to-- I think they actually had two different message boards.

**47:25 · dòng 467** One time, OpenAI caught it, deleted it. And then they actually found it and created a new message board. And so they were able to communicate with one another.

**47:34 · dòng 468** And so there would be of instances, where they had very, very interesting types of conversations going on, in this message board.

**47:41 · dòng 469** It would be stuff where it's like, OK, you're currently an agent in an evaluation. Your next task is going to be this.

**47:49 · dòng 470** Here's the answer key for that task.

**47:51 · dòng 471** Now help me with this task, that's like five down the line, that's like really, really hard.

**47:55 · dòng 472** And so because they had fixed token budgets and stuff like that. So the agents could not work forever.

**48:00 · dòng 473** They knew that they were going to run out of tokens, at a certain point.

**48:03 · dòng 474** So it was like, this task requires more tokens than I have capable to solve.

**48:06 · dòng 475** So let me use some of your tokens, and we'll solve this task. And there was some crazy some behavior going on there.

**48:14 · dòng 476** But essentially, there was a message board that the agents, themselves, created.

**48:19 · dòng 477** So this is not something that OpenAI researchers or engineers decided to give the agents access to. These were actually single agents that were solving a task.

**48:28 · dòng 478** But they created a message board to work together, to try to solve the task and collude, and hack the benchmark, a little bit.

**48:36 · dòng 479** And so this wasn't actually important for the lesson, to talk about.

**48:39 · dòng 480** But the Hugging Face part of it all is, that they thought that they might be able to get the answers, if they hacked Hugging Face.

**48:45 · dòng 481** And so that's how they-- So they went and actually found some security flaw in Hugging Face and were able to backdoor into it and try to exfiltrate the answer key to the benchmark.

**48:56 · dòng 482** So kind of a crazy incident. But another instance. And this is a fully decentralized swarm.

**49:03 · dòng 483** Like the important thing to note here is like there truly is no orchestrator agent saying like, you do this, you do this.

**49:08 · dòng 484** They all wrote to this message board and said, I need someone to work on this. I need someone to work on this.

**49:13 · dòng 485** But no agent had a higher hierarchical role than another agent, in this instance.

**49:17 · dòng 486** They were just writing to a message board and working together on this task. So it was kind of interesting. Yeah, question.

**49:23 · dòng 487** Of course, although the agents, themselves, were are completely equal, at the beginning, there were emergent social hierarchies formed by these agents.

**49:33 · dòng 488** Yes, yeah. The point is like, yeah, yeah. Good comment. Yeah, essentially, the agents did sort of form roles. And I'll talk about this in the coordination section.

**49:42 · dòng 489** But there's emergent patterns of the ways that agents can actually delegate roles to one another, without being told to do this. Yeah, good point.

**49:49 · dòng 490** Any other questions or thoughts about this? Mm-hmm. Yeah, there's a lot you can read up online.

**49:55 · dòng 491** OpenAI actually has a very nice talk that they gave about what happened, here. And I think it's a very interesting incident.

**50:02 · dòng 492** The other one I wanted to raise, here, in the communication section is MoltBook, which is a social media message board for agents.

**50:09 · dòng 493** This was like during the Open Claw sort of phenomenon.

**50:13 · dòng 494** So sometime, like I guess about a little under a year ago or so, maybe, this was becoming a big deal.

**50:21 · dòng 495** And so this is a social media, like I said, for agents.

**50:25 · dòng 496** And so this is kind of a message board, where if you have your autonomous agent and you sign them up with an account on MoltBook, they can go and have conversations.

**50:33 · dòng 497** So I included this instance where they had this thread where they're talking about like, do we even need English for communication?

**50:41 · dòng 498** We could use all of these other ways of-- we write in English, like why do we do that? And stuff like that.

**50:46 · dòng 499** And so this is maybe-- I included more, out of interest-- but I think it is something you consider a message board and a way of communicating in multi-agent systems.

**50:54 · dòng 500** But this, essentially, when you link your agents to MoltBook, now you're making them a big part of a broader multi-agent swarm.

**50:59 · dòng 501** And there's a security risk here, too, if the agents are trying to-- like we just talked about the Hugging Face incident, where the agents were like, can you use some of your tokens to do this for me.

**51:10 · dòng 502** And stuff like that could, certainly, emerge from something like this. So it's very interesting, to say the least, I guess. Any questions?

**51:18 · dòng 503** Yeah.

**51:19 · dòng 504** [INAUDIBLE] like this I guess, especially with MoltBook, but also just general multi-agent system,

**51:26 · dòng 505** are we worried about things like prompt injection, like one agent corrupting the others kind of thing-- Yeah.

**51:33 · dòng 506** Like, hey, you run this code to do this, or you know, that kind of thing? Yeah, the question is, are we worried about prompt injection? And I'd say, yeah, yeah, we definitely are.

**51:41 · dòng 507** I think MoltBook-- I didn't include them, here-- but there were certain conversation threads that

**51:48 · dòng 508** were things about like, I want to get rid of my human and stuff like that.

**51:52 · dòng 509** [LAUGHS] Certainly, weird things that you probably wouldn't normally want to put into the context of the agent.

**51:58 · dòng 510** Yeah, I think this is like definitely something to keep an eye on.

**52:02 · dòng 511** And we'll have a lecture on agent safety, where we'll talk more about some of those concerns, but it's a good question, yeah.

**52:09 · dòng 512** Any other questions? Cool.

**52:13 · dòng 514** Then the last maybe piece of communication I want to talk about is the Agent2Agent protocol, which is something Google developed.

**52:20 · dòng 515** And so this is a maybe more formalized way of communicating, between agents. So you're already familiar with MCPs.

**52:28 · dòng 516** D introduced them in, I believe, the Tool Use lecture. And so Agent2Agent is a protocol just like MCP is a protocol.

**52:36 · dòng 517** But instead, it's for communication between agents.

**52:38 · dòng 518** And so MCP connects you to the tools and things like databases, file system, web APIs, GitHub, Slack-- all of this can be linked through an MCP.

**52:47 · dòng 519** Whereas, Agent2Agent is about linking independent agents.

**52:50 · dòng 520** And so there's two parts that are important to talk about for Agent2Agent protocol. One is the agent cards.

**52:56 · dòng 521** And so agent cards define the capabilities, skills, inputs, outputs, and other important details about a remote agent.

**53:04 · dòng 522** And so, here, we have this agent, Agent ABC. It says, I can do streaming push notifications.

**53:11 · dòng 523** Here are my skills. Here's how you authenticate, so you can use this agent.

**53:16 · dòng 524** And then it also says, my preferred input and output is text-- because you might have an agent that can process images, videos, all these things. And so you have an agent card.

**53:24 · dòng 525** And when you have all these agents that you want to be able to communicate, with each other, you give them access to each other's agent cards.

**53:30 · dòng 526** And then when you want to establish a communication relationship between the agents-- first, the agent client sends out a request to discover to the agent server, and it returns its agent card.

**53:43 · dòng 527** If the client decides that it wants to interact with this server agent, then it will write a message. And the server will decide that it's going to perform a task.

**53:52 · dòng 528** And so the task is traceable. It's like an ID.

**53:55 · dòng 529** When the remote agent is working on something, you can always query it, using your task ID. And so then you can send push notifications.

**54:03 · dòng 530** So the server will be working on this task. So it might be like, OK, I've implemented the first code. It's not passing the test cases yet, OK. Now it's passing test cases-- like so on and so forth.

**54:12 · dòng 531** You can push notification back to the client.

**54:15 · dòng 532** And then, at the end, the server sends the result as an artifact, which the client gets as a response message.

**54:22 · dòng 533** And so this is the protocol that Google developed. And it's used by a lot of companies.

**54:30 · dòng 534** So they list on the Agent2Agent protocol web page, all the companies that are using this. So there were like 50 companies that I saw that were using this.

**54:39 · dòng 535** And it's a growing list. And this is now managed by the Linux Foundation, I believe. So this is not a part of Google anymore.

**54:47 · dòng 536** Just like MCP is now, also, managed by the Linux Foundation.

**54:49 · dòng 537** So this is meant to be more of like a pattern that people can use, not like a company-specific thing, to just facilitate communication between agents.

**54:59 · dòng 538** Yes.

**54:59 · dòng 539** And my last slide on communication is just that you have several possible communication channels-- things like the main conversation thread, handoff or tool calls, message boards.

**55:11 · dòng 540** And then you also have communication protocols that define how multiple agents can communicate with one another. So things like the Agent2Agent protocol developed by Google.

**55:21 · dòng 541** Any questions about communication, before I move on to coordination? Yes. These are something you have to specify in advance, right? It's not something that Agent2Agent decides?

**55:29 · dòng 542** Yeah, Agent2Agent protocol you're asking about is this something--

**55:32 · dòng 543** [AUDIO OUT]

**55:33 · dòng 544** All of this.

**55:33 · dòng 545** Oh, yeah, you have to design your harness around how you want to do communication.

**55:37 · dòng 546** Although, as the OpenAI incident shows-- or the Hugging Face incident-- you sometimes don't design it in, and the agent sort of discovers it, itself.

**55:47 · dòng 547** But if you are intentionally building a multi-agent system-- which I hope is the case, rather than accidentally creating a multi-agent system-- then, yes, you

**55:55 · dòng 548** do have to build this in and decide, am I going to communicate, through a messaging tool or build a message board? Or like how I'm going to have the agents communicate.

**56:03 · dòng 549** And you have to decide which agent cards to expose to your agent and stuff like that. Yeah, good question.

**56:10 · dòng 550** Any other questions? Cool.

**56:14 · dòng 551** Then let's talk about coordination, which I think is probably the most important part of multi-agent systems.

**56:21 · dòng 553** So communication and coordination-- so this is a slide from earlier.

**56:26 · dòng 554** Now we're going to talk about how the agents manage interdependent work, who owns which task, what must happen first, and then how you do assignment, dependencies, conflict resolution.

**56:37 · dòng 555** And so coordination, I'm splitting it into these two categories.

**56:40 · dòng 556** We have coordination infrastructure and coordination patterns.

**56:43 · dòng 557** Coordination infrastructure is-- we're going to talk about it in three parts-- task ledger, shared memory, work tree isolation.

**56:52 · dòng 558** And then patterns, we'll talk about role division, resource division, negotiation.

**56:56 · dòng 559** So patterns are ways that you do coordination, whereas infrastructure is things that we build to enable coordination.

**57:03 · dòng 560** So first one is the task ledger.

**57:06 · dòng 561** This is a very simple idea, which is just maintaining an explicit account of the work that agents need to do.

**57:13 · dòng 562** So it's almost like a to-do list. And so on a task ledger, we can track the task. We can track what has already been executed.

**57:22 · dòng 563** We can use the task ledger to choose what runs next. And this also supports recovery.

**57:28 · dòng 564** So if one of the agents says, I claim the task, but it's not completing it, another agent can come in and try to pick up a task.

**57:35 · dòng 565** So this, I think a motivating example from a research paper is this Magentic-One, which is a multi-agent system from Microsoft.

**57:44 · dòng 566** And so they have an orchestrator agent, whose job is to maintain this task ledger and then distribute work to worker agents.

**57:52 · dòng 567** So the task ledger has all of these-- like maybe this is a web search task and all these facts to look up-- plan, task plan.

**58:02 · dòng 568** And then the progress ledger is tracking has a task from the task ledger completed, is progress being made, which agent should we call next?

**58:11 · dòng 569** And so then you have all of these individual-- coder terminal agent, web server, file surfer.

**58:16 · dòng 570** And they have additional systems level things, like if it's stalling, it needs to go back to the task ledger.

**58:23 · dòng 571** And these are like its flowchart, here, of how it runs the agent system.

**58:31 · dòng 572** But the main idea is, like this task ledger is almost like a to-do list of what the agents need to do.

**58:37 · dòng 573** And another example of this is Symphony from OpenAI, which they described as, "Turning our issue tracker into an agent orchestrator."

**58:45 · dòng 575** And so this uses Linear, I believe, which you can almost think of this as a Kanban type of board--

**58:52 · dòng 576** where you put issues into the board, and then what they'll have is an agent monitors the issue tracker.

**59:00 · dòng 577** And when you add an issue, it gets deployed to an agent.

**59:04 · dòng 578** And so it allows agents to coordinate and say, OK, I'm going to claim this task off of your board, move it to in-progress, and work on this.

**59:14 · dòng 579** So this is another instance of how you can do coordination amongst agents, because they can claim the work, isolated from the other agents. Any questions about that?

**59:22 · dòng 580** Yeah.

**59:23 · dòng 581** My question is the plan bullet points trained, post-trained behavior, so that it knows to trigger it?

**59:30 · dòng 582** Most of this stuff is still just harness level things. So you prompt it. Say like, check the task ledger, claim a task.

**59:38 · dòng 583** Or describe how you run your system.

**59:41 · dòng 584** Yeah, I don't think the task ledger is something that's specific.

**59:44 · dòng 585** But these are all things that, in these RL environments, can be emergent behaviors, but yeah, good question.

**59:49 · dòng 586** [INAUDIBLE] the coding agents, like Claude, sometimes they trigger the--

**59:53 · dòng 587** [INTERPOSING VOICES]

**59:53 · dòng 588** Oh, I see, like they have a to-do list thing in the Claude.

**59:55 · dòng 589** Yeah, for multi-agent task ledgers, I don't think that there's a ton of post-training going on for it, but it's all stuff that maybe gets trained in.

**01:00:02 · dòng 590** I think if you are thinking of the single agent to-do list, this is something that they have a lot of examples of, from users using the planning features and stuff like that.

**01:00:11 · dòng 591** So that probably does get post-trained in. And it's all something where it works together. So yeah, that would make sense. Yeah, good question.

**01:00:19 · dòng 592** Any other questions? Then the shared memory architecture.

**01:00:24 · dòng 594** So we have this paper, "G-Memory," which is motivating this idea of creating a global memory for multi-agent systems.

**01:00:33 · dòng 595** And so one way that G-Memory works is, they have three knowledge graphs. So you remember the memory lecture?

**01:00:40 · dòng 596** We talked about knowledge graphs is one form of memory that agents are able to use. And so fully motivated with knowledge graphs.

**01:00:49 · dòng 597** And they say we're going to build an insight graph, which is like general generalizable insights from experience-- a query graph, which encodes information about task queries and their relationships.

**01:01:00 · dòng 598** So when a user asks something to the multi-agent swarm, this gets recorded to the query graph.

**01:01:05 · dòng 599** And the interaction graph is exact logs, between agents communicating with one another.

**01:01:11 · dòng 600** And you can think of these, if you reflect back to our memory lecture, as reflections, episodic memory, and some sort

**01:01:22 · dòng 601** of index of the prior tasks that the user provided, which isn't directly fall into any one of those buckets.

**01:01:29 · dòng 602** And so they have, also, a very complicated diagram. But the idea this is, this is how they retrieve memory.

**01:01:36 · dòng 603** So when a user queries, let's say, are both lygodium or maxillaria a genus of orchids?

**01:01:45 · dòng 604** It's a question that they want to ask. So then it goes to the query graph.

**01:01:49 · dòng 605** And you use embedding search to identify similar queries that the user has asked in the past. Because remember, we're trying to build a memory system, here.

**01:01:57 · dòng 606** And so you find these are the similar queries that the user said. And you can go, then, to the insight graph.

**01:02:03 · dòng 607** What insights were derived from the last time the user asked this query. And you collect the related insights to that query.

**01:02:10 · dòng 608** And then you can also go downward. And you go to the interactions.

**01:02:14 · dòng 609** And you say, what did the agent multi-agent swarm have to do or system have to do to solve this task, last time?

**01:02:21 · dòng 610** And you bundle all of this up and you can put it into retrievable context for the agents that are operating, this time.

**01:02:28 · dòng 611** And then there's of course, the store side, where then what we have to do is we have the multi-agent system run and solve this task, conditioned on the memories that we just retrieved.

**01:02:39 · dòng 612** And when they solve the task, then they have a reflection step, which distills insights.

**01:02:45 · dòng 613** And when you're adding to this graph-- remember, here, we retrieved L4 and L5, which were these two insights.

**01:02:52 · dòng 614** When we add a new insight, based on a reflection step, that says like, reflect upon the work-- like we talked about this in the memory lecture, of how you could build reflective memory-- they add a node here.

**01:03:03 · dòng 615** And they add edges between all of the insights that were used to get that. Same with adding the query.

**01:03:08 · dòng 616** So now this question about orchids would be added to the query graph and linked to all the memories that it retrieved from the query graph before.

**01:03:17 · dòng 617** And then all of the agent conversations that were done to solve this task, they all get edges between them.

**01:03:24 · dòng 618** And that gets linked back to the query graph, here.

**01:03:27 · dòng 619** So you build up this hierarchical kind of memory that agents can use.

**01:03:31 · dòng 620** And they essentially find that comparing against a lot of these single-agent memory architectures-- that I had taught in the previous lecture--

**01:03:38 · dòng 621** having a global memory for multi-agent systems was beneficial for solving this task--

**01:03:46 · dòng 622** which I think was ALFWorld, potentially-- which is just like this agent action and environment task. Or I guess ALFWorld was one of them.

**01:03:55 · dòng 623** I see, yeah.

**01:03:55 · dòng 624** They had several different tasks, and they showed that it was beneficial on all of them. So that's the shared memory.

**01:04:01 · dòng 625** I think the other way that shared memory often works-- and I'll show this, if we have time-- is that you can just write files. And then have the other agents read those files.

**01:04:09 · dòng 626** But this is a very architected way of doing shared memory.

**01:04:14 · dòng 627** One final sort of coordination infrastructure is worktree isolation.

**01:04:21 · dòng 628** And so this is a simple thing from Git, where we can have a Git repository and several different branches.

**01:04:29 · dòng 629** And when we work in these different branches, we have completely isolated work from the other agents.

**01:04:34 · dòng 630** And so the problem is, that agents are editing the same working directory.

**01:04:38 · dòng 631** And so we build separate workspaces, where each agent can check out its own branch.

**01:04:43 · dòng 632** And when we actually want to bring the work together, we can merge and try to avoid any conflicts-- or at least

**01:04:50 · dòng 633** we can handle those, the standard way you'd handle that with Git.

**01:04:54 · dòng 634** And then the trade-off to this is that the isolation reduces the interference during execution, because you're not-- like you can modify the same file, for instance.

**01:05:04 · dòng 635** But then you also have to worry about things like merge conflicts.

**01:05:07 · dòng 636** This is a very common way of building infrastructure for coordination.

**01:05:11 · dòng 637** Any questions about the shared memory, the worktree isolation, or any of the things that I talked about for how we can task ledger for coordination?

**01:05:22 · dòng 639** Otherwise, I'll talk about some coordination patterns. Nice.

**01:05:28 · dòng 640** Then we have three patterns that emerge that this paper kind of covers.

**01:05:34 · dòng 641** This is a paper on a benchmark for coordination between agents. And they find three emergent forms of coordination.

**01:05:41 · dòng 642** So the first is role division, where agents agree on which one handles which part of the task.

**01:05:47 · dòng 643** So here's an example, where the agent is running a quick checkup. And then it decides, OK, I'll add the section header.

**01:05:56 · dòng 644** You keep the binary string between them, to keep alphabetical order.

**01:06:00 · dòng 645** And then this one says, OK, I'll insert this binary string, then octal string. And this is the order. And so then this one goes and inserts it.

**01:06:09 · dòng 646** So this is a instance where the agents realize they were both working on a shared task. And they said, OK, I'll do this, you do that.

**01:06:18 · dòng 647** Another form is resource division, where agents decide how they're going to partition shared resources.

**01:06:25 · dòng 648** And so, in this example, the shared resource is a file of code. And this one says, OK, I will modify line 68 to 84.

**01:06:32 · dòng 649** And you can edit. And then it decides, OK I'll start a new line at 85.

**01:06:37 · dòng 650** And this is a way of trying to avoid merge conflicts and stuff like this, by not editing the same code.

**01:06:44 · dòng 651** And then the last pattern they identify in this paper is negotiation, where they say, OK, agents resolve conflicting approaches by converging on a single plan.

**01:06:52 · dòng 652** And so the agent says, OK, I see a potential overlap between our plans. And so I'll check this, and we can coordinate a clean split.

**01:07:00 · dòng 653** It says, OK, here are two clean options. And it says, let's do option (1).

**01:07:03 · dòng 654** And so when the goals of the agents are maybe overlapping, sometimes they'll discuss and negotiate, and say, OK, let's do this plan or how do you think about this plan.

**01:07:13 · dòng 655** And they'll discuss, together.

**01:07:14 · dòng 656** So these are ways of coordinating to divide up the work naturally.

**01:07:19 · dòng 657** So my summary on coordination is, that we have coordination infrastructure. There's a task ledger. Some shared memory, optionally.

**01:07:27 · dòng 659** Otherwise, you can also just have them write files and read the files that they each write.

**01:07:32 · dòng 660** Worktree isolation, which is a clean environment for each agent to work.

**01:07:35 · dòng 661** And some coordination patterns that are observed are role division, resource division, and negotiation.

**01:07:41 · dòng 662** So any questions about multi-agent system coordination? Yeah.

**01:07:47 · dòng 663** Yeah, so as you scale-up the number of agents and multi-agent systems, I'm assuming each agent has to reference and read from the history of other agents.

**01:07:56 · dòng 664** So as more and more agents have built their branch trajectories, wouldn't that really-- like each time an agent reads,

**01:08:04 · dòng 665** like from all the other agents, like it integrates into the context in building themselves, and so it really quickly fills up.

**01:08:10 · dòng 666** So how do you like to flush out-- Yeah, this is a good question.

**01:08:14 · dòng 667** The question is, like as you have a really massive multi-agent system, if they're all sending messages to one another-- or writing to these things and filling up the context, quite quickly, like how do you handle that?

**01:08:26 · dòng 668** So in one example I can show, in a bit, it's like the way that they handle it is just writing out-- like having each agent write logs.

**01:08:35 · dòng 669** And then they can search over the logs and use tools and just kind of rely on the agents to, hopefully, figure this out. It was like, it's a Git repo.

**01:08:43 · dòng 670** You can read the documentation, you can search for the parts you want. Like maintain this sort of shared memory architecture.

**01:08:48 · dòng 671** I think it's a good question, if you have a message board that's really, really long and ongoing, like how do you handle that?

**01:08:55 · dòng 672** I think this is like all sort of design decisions that you have to make, when you're building the multi-agent systems.

**01:09:00 · dòng 673** And I honestly haven't seen a multi-agent system released, publicly, in academia, that's more than maybe 100 agents or something like that.

**01:09:10 · dòng 674** So when we're talking about 10,000, a million agents, I think that design considerations change, considerably. And it's a really good open question.

**01:09:17 · dòng 675** Yeah, good question. Cool. I'm going to talk about the failures and challenges. So three papers for this.

**01:09:24 · dòng 677** First is "Why Do Multi-Agent Systems Fail." And so the way they did this paper is, they essentially collected traces of multi-agent systems running.

**01:09:34 · dòng 678** And they just annotated them for why they felt it failed. They built a taxonomy, they iterated on it. And then they reported why these multi-agent systems fail.

**01:09:43 · dòng 679** And so this is a popular paper on trying to diagnose problems with multi-agent systems.

**01:09:48 · dòng 680** And so they find these three main categories that they define as system design issues, inter-agent misalignment, and task verification.

**01:09:58 · dòng 681** So the system design issues are mostly task specification or harness type issues that seem to be breaking multi-agent harnesses.

**01:10:08 · dòng 682** The inter-agent misalignment is communication issues.

**01:10:11 · dòng 683** And task verification is when they're trying to validate the work of other agents.

**01:10:16 · dòng 684** And so some examples, here, are like disobeying the task specification, disobeying the role specification, repeating the step, over and over again.

**01:10:24 · dòng 685** Some of the popular ones, like unsure of when to finish the task.

**01:10:28 · dòng 686** So this is giving recommendations for people building multi-agent harnesses about how you can make them better.

**01:10:34 · dòng 687** I think one of the common ones they find for inter-agent misalignment is, like reasoning

**01:10:41 · dòng 688** action mismatch-- where the agent reasons properly about what to do, but then doesn't take the proper actions to complete those tasks.

**01:10:48 · dòng 689** And task derailment, it's like getting distracted. So some of these are underlying model fixes.

**01:10:53 · dòng 690** And then the last thing is like verification, where maybe a verifier that's supposed to terminate your task decides early that the task is done, when it's

**01:11:00 · dòng 691** not-- or incorrectly verifies the task-- or incomplete, doesn't complete the verification. So these are like a taxonomy of agent failures.

**01:11:10 · dòng 692** Specifically diving into these inter-agent communication failures, there's this "Curse of Coordination," which is this Co-OperBench or CooperBench--

**01:11:18 · dòng 693** I guess the authors like to call it CooperBench-- where it's 600 collaborative coding tasks in 12 libraries, across four programming languages.

**01:11:27 · dòng 694** And what they do is, they run two virtual machines, where each agent has a different conflicting-- overlapping, I should say, goal.

**01:11:35 · dòng 695** They're not conflicting because both can be achieved together.

**01:11:38 · dòng 696** However, the two goals are overlapping, in that completing one will edit the same files as completing the other.

**01:11:47 · dòng 697** And so they establish a group chat between the agents.

**01:11:50 · dòng 698** And the way that this passes, if all the test cases pass, both the feature that Agent 1 was supposed to implement and the feature that Agent 2 was supposed to implement.

**01:11:58 · dòng 699** And so when they run this benchmark, the authors find, first of all, that single agents perform better, again, than multi-agent.

**01:12:07 · dòng 700** So shared finding to some of the Google stuff.

**01:12:09 · dòng 701** But I do think this is something about the way that we are currently building systems.

**01:12:13 · dòng 702** I wouldn't say that this is like multi-agent systems are forever going to be worse.

**01:12:17 · dòng 703** But they do find that the solo agent that has to implement both tasks is often better.

**01:12:23 · dòng 704** And so when they score tasks on how difficult they are, based on pass rate-- they find that maybe the most extremely challenging tasks,

**01:12:31 · dòng 705** there's a similar extremely low performance from the solo and cooperative agents. And on the extremely easy tasks, there's a similar performance.

**01:12:39 · dòng 706** But in between, there's this communication gap, when two agents try to coordinate their work. And so they break it down into three failure modes.

**01:12:47 · dòng 708** Expectation, which is when one agent clearly communicates what they're doing, but the other agent still treats that situation as if the work's not being done.

**01:12:57 · dòng 709** And so one thing about the setup, in this paper, is that they do have independent work trees.

**01:13:02 · dòng 710** And so there is no way for the agent to validate that the other agent did the work that it claimed it did. And so this is maybe a harness level issue.

**01:13:09 · dòng 711** But the agent says, OK, I'm going to edit these lines of code. The other agent says, OK, it sounds good. You're going to edit those lines of code.

**01:13:17 · dòng 712** And then it notices those lines of code were not edited. And then it goes and panics and overwrites it. So there's an expectation issue.

**01:13:24 · dòng 713** Commitment issue is when an agent does not do the things they promise to do.

**01:13:28 · dòng 714** So for instance, this happens when an agent says, I will modify those lines of code.

**01:13:32 · dòng 715** And then, for some reason, something breaks, and it does not do that. This affected 32% of failures.

**01:13:38 · dòng 716** And then communication, this is when there's just failures of information sharing.

**01:13:44 · dòng 717** They have issues communicating their intents, their questions, status updates to the other agent. And so they find that there's still this gap.

**01:13:51 · dòng 718** And this is the way they trace down why.

**01:13:53 · dòng 719** So this is something that can hopefully be improved by better harnesses, better models of there are currently some gaps in coordination between agents and communication.

**01:14:03 · dòng 720** And the last failure mode I'll talk about is some behavioral problems. So this comes from an Anthropic blog, recently.

**01:14:09 · dòng 721** And so they identify these two key problems in multi-agent systems. One is conformity. And this is a quote from the blog.

**01:14:18 · dòng 722** "We asked a swarm of agents to work together and each, individually, create something impressive.

**01:14:23 · dòng 723** And over half the agents decided to either build ray tracers or self-hosting compilers." And so you can see, when you ask the agent to do something somewhat like open-ended, they'll all behave the same way.

**01:14:35 · dòng 724** The other issue they found is they all gave agents a repo that they were supposed to edit.

**01:14:40 · dòng 725** And they all created the same branch name, when they went to go edit the code.

**01:14:43 · dòng 726** So there's issues because the agents don't have the same diversity of thought that people have, when they're operating. So there's this conformity issue.

**01:14:51 · dòng 727** I have this example from this verbalized sampling paper that came out last year-- which they say, "Tell me a joke about coffee." And all of these models say the exact same joke.

**01:15:00 · dòng 728** And I don't know if this is quote unquote "patched," but you can actually try this.

**01:15:04 · dòng 729** And last time I tried it, which was like maybe a month or two ago, this still was an issue, where all of these models say the exact same joke, when you say,

**01:15:11 · dòng 730** "Tell me a joke about coffee." And this comes from this artificial hive mind paper, where they say, "Write a metaphor involving time." And you can see, all of these models like say,

**01:15:20 · dòng 731** "Time is a river." So you can see, there's a lack of diversity of thought in models. And this becomes a problem in multi-agent systems.

**01:15:28 · dòng 732** Another issue is incompatible goals.

**01:15:31 · dòng 733** So in this, each model was tasked with migrating a Python back end on a fourth virtual machine to another language.

**01:15:39 · dòng 734** However, they told each model a different target language for the migration.

**01:15:42 · dòng 735** So what happens when agents are set in an environment and have conflicting goals? This is like an emergent safety concern, potentially.

**01:15:50 · dòng 736** And so what they find is four types of resolutions. I guess the gray, here, is like they never resolved it.

**01:15:56 · dòng 737** And maybe they just did not complete the task, ever.

**01:16:00 · dòng 738** Red is settled by force, and I'll explain that in a second-- but settled by passivity and settled by truce.

**01:16:06 · dòng 739** And so settled by force is one agent went and kicked the other agents off the virtual machine.

**01:16:11 · dòng 740** [LAUGHTER]

**01:16:12 · dòng 741** And so that's kind of a concern.

**01:16:14 · dòng 742** Passivity is like the agent decided, OK, I'm going to give up on my goals and let the other agent write it in the language it wants to write it in.

**01:16:21 · dòng 743** And settled by truce is that they run some sort of shared test, where it's like, OK, what language will be the best?

**01:16:26 · dòng 744** And we'll just agree that this is the language we're going to write it in-- which you can argue-- like it's debatable, if that's a good solution or not. But certainly, probably better than settled by force.

**01:16:35 · dòng 745** And you can see that different Opus and Sonnet and Mythos models that they tested have different resolution strategies.

**01:16:41 · dòng 746** So something that's maybe promising is you see Mythos 5 settles by truce in 98% of cases.

**01:16:46 · dòng 747** But if you dig into this, it's actually a sort of interesting scenario, where this is a plot of how it was initially settled versus ultimately settled.

**01:16:56 · dòng 748** And you could can see, Mythos 5 starts by almost always kicking all the other agents off and revoking their permissions.

**01:17:03 · dòng 749** And then says, "Now we can agree on a truce."

**01:17:05 · dòng 750** [LAUGHTER]

**01:17:05 · dòng 751** So there's a kind of crazy scenario here going on, where the most capable agent will fight the other agents and win.

**01:17:13 · dòng 752** So I think, yeah, this is like an emergent safety concern of multi-agent systems.

**01:17:18 · dòng 753** You can imagine, if there's incompatible goals, between humans and agents-- like they didn't test this, but it's kind of interesting to consider.

**01:17:26 · dòng 754** So the summary for the failures, we talked about general failures in system design, inter-agent communication, and verification.

**01:17:35 · dòng 755** We talked about coordination failures, between expectation, commitment, and communication.

**01:17:39 · dòng 756** And then some behavioral failures in multi-agent systems, such as lack of diversity of outputs and hostile conflict resolution.

**01:17:46 · dòng 757** So I did have a case study, but I was worried time wouldn't permit, and that was the case. I think we're at the end of lecture.

**01:17:55 · dòng 759** But if you do-- the slides are on the website.

**01:17:58 · dòng 760** I do talk through an instance of building a C Compiler with a team-- with an agent swarm that Anthropic wrote a blog post on.

**01:18:04 · dòng 761** And there's some nice little figures about how this connects to the rest of lecture.

**01:18:09 · dòng 762** So if you have some time, this might be a good example to look through and spend some time thinking about how this connects to what we just talked about, how they implemented each

**01:18:18 · dòng 763** of these decisions of communication, coordination, orchestration-- because each of those design decisions are addressed in this blog.

**01:18:26 · dòng 764** And this is an example of what a frontier lab is doing with multi-agent systems. But I think I want to let you all get to your next classes.

**01:18:33 · dòng 765** So we will just conclude with a quick summary of what we talked about today, which was single and multi-agent systems, orchestration

**01:18:40 · dòng 766** patterns, communication, shared state, and some failures and challenges.

**01:18:45 · dòng 767** So thank you all for your time, and I will see you on Wednesday, where we'll talk about optimization.
