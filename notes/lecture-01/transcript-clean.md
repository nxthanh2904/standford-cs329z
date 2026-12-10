# Lecture 1 — Transcript đã tách nhiễu

Nguồn: [transcript.txt](../../docs/lecture-01/transcript.txt). Chỉ giữ lời giảng theo timestamp và nhãn chương; bỏ giao diện, metadata, bình luận, video gợi ý. Giữ nguyên lời tiếng Anh và cả lỗi ASR, `[INAUDIBLE]`; đây chưa phải bản hiệu đính. Đã loại tiền tố hiển thị thời gian tiếng Việt bị lặp.


## Phân cảnh 1: Welcome & instructor introductions

**0:00** Welcome, everyone.

**0:06** This is CS329Z-- Engineering AI Agents. And today is the introduction to agentic systems.

**0:15** I'm Diyi Yang, an assistant professor in computer science here, and I'm co-teaching this course with Michael Ryan and John Yang.

**0:23** Today, we will cover logistics and also give you a short history of agents, what agent is made of and also the open problems we will work on this quarter.

**0:34** I'll first let Michael and John introduce themselves. Hi, everyone. I'm Michael.

**0:39** I'm a second year PhD student here at Stanford, and I'm advised by Diyi and Percy. So my research is on open-source human-centered AI.

**0:49** And in the past agent-related work, I've worked on the DSPy framework for programming, not prompting language models.

**0:57** So that's my little claim to agents. Hi, my name is John. I'm a third year PhD at Stanford. I'm advised by Diyi.

**1:05** And in the past I've worked on coding agents and coding evaluations.

**1:10** So I created a SWE-bench SWE-agent, program bench SWE-smith if you've heard of those works. Yeah.


## Phân cảnh 2: Course overview & logistics

**1:18** Great.

**1:19** OK, so with the instructor team, I want to formally welcome you to this course.

**1:26** The primary contact to reach out to us is to use Ed Discussion. If you want to be added to it, just send us an email.

**1:33** We prefer you send everything to this email list so that we can take care of your requests very quickly.

**1:41** The website will maintain all the lectures, slides, and homeworks. So that's your primary website to check out.

**1:49** If you haven't enrolled in Ed Discussion, please do since we post a lot of announcements there as well.

**1:55** So in today's lecture, in addition to the logistics I'll mention in a few seconds, we are going to provide a history of agents.

**2:05** There is actually a really long history behind agents. We will talk about agent architecture. This is the core content today.

**2:12** And then compound the AI systems-- RAG, tool use, and MCP.

**2:17** We will end with a brief highlight of key challenges, including the recent multi-agent risk and collusion we have been seeing.

**2:26** So let's get started. Why we create CS329Z?

**2:32** So when we think about large language models, agents these days, there seems to be very different perspectives involved.

**2:39** You can take a modeling perspective. You can also take a system perspective. A lot of what we do is actually around engineering.

**2:48** And if you think about that, LLM people I think they know how models are trained, pretraining, post-training, prompting, alignment, and evaluation.

**2:58** On the other side, system people know how to build a reliable tools systems.

**3:04** More related to agents, we have tools, APIs, environment, and infrastructure.

**3:10** So the expectation for this course is that we are going to cover a lot of the foundations.

**3:16** But more importantly, we want it to be more hands-on building plus evaluation of agents.

**3:23** A quick glance of the content.

**3:25** So week 1 to week 5, we will talk about large language models for builders with a highlight of retrieval augmented generation and its variants in many, many follow-up agent architectures.

**3:39** Tool use and function call will be another highlight here.

**3:43** We will slowly move to agent design, training, and scaffolding, and also the design of agent memory as well as orchestration and multi-agent systems.

**3:55** The second half of this course, we are going to have optimization, harness, and data for agentic systems, data quality, data selection, et cetera.

**4:05** The evaluation, the benchmark design will also be highlighted in different ways.

**4:11** Agent safety and guardrail will also have two special highlights of coding agent and also a more emerging topic called the proactive agents.

**4:24** We have actually two special teams who are going to show up in our class this quarter.

**4:31** First, we will welcome the terminal bench team to talk about how they design Terminal-Bench and a lot of questions you can share with them.

**4:41** We will also welcome the SWE-bench team to come to chat with us.

**4:45** So for both lectures, it will be a team reunion from those two teams that created a very fundamental evaluations in our field.

**4:56** Course policy.

**4:57** First, I think the biggest message that I want to highlight is that you should use AI to learn.

**5:06** You may want to get yourself familiar with the Stanford honor code.

**5:10** And laptop use is only allowed for taking notes, et cetera, and we strongly discourage the use during the lecture so that you can be more focused.

**5:22** Prerequisite and compute.

**5:24** So first, we strongly recommend that you have taken any NLP or large language model-related training.

**5:32** You are expected to know basic LLMs since we are not going to cover fine-tuning or pretraining or alignment, et cetera.

**5:40** In terms of compute, we are very grateful that Laude Institute gives each student $200 in terms of credits.

**5:48** And the Thinking Machine will provide a $250 for Tinker credits.

**5:55** I want to switch a little bit to conclude the logistics section by showing you a figure.

**6:01** This is just a specific instance of what's happening today.

**6:08** With a lot of data, if you show on the top, this is actually homework score from two populations, people who use AI and the people who do not use AI.

**6:19** Very interestingly, I think with AI, everyone's homework score are just so great.

**6:25** But then if you look at the bottom, this is actually the exam score for the same population.

**6:30** Before using AI, this is definitely more shifted towards 100 here.

**6:36** With AI, we have way more people did worse in their exams.

**6:41** And I think we see this kind of pattern very frequent these days.

**6:46** The second example that I want to share with you is actually from Anthropic.

**6:51** They did a study with their own engineers to figure out how the use of coding agents actually impact coding.

**7:00** As you can see from the left side, if you use AI, the task completion time actually decreased.

**7:06** But then on the right, the quiz score in terms of your mastery actually significantly decreased.

**7:13** That is, despite the coding agent that can give us 1,000 lines of code, it's a little bit unclear whether we fully understand such AI output.

**7:22** So with that, I want to conclude the logistics by saying that we really hope that you can use AI to learn how to learn.

**7:30** And this is really just about you and your CS329Z. With that, any quick questions for logistics?

**7:38** OK.


## Phân cảnh 3: A short history of AI agents

**7:41** If there is no question, we will continue to the history of agents.

**7:46** One thing that I do want to mention is that the learning objective today is for you all to get familiar with agent loop

**7:54** on top of large language models and the different key components. So let's get started.

**8:01** This is a word that's probably very, very popular today.

**8:05** And what I'm going to do next is to trace where this idea actually came from, how it developed over the decades,

**8:12** and why it suddenly took off with large language models.

**8:19** If you look at the more linguistic side of agents, the word agent actually comes from Latin, meaning that one who acts.

**8:28** And this term also entered English in the late 14th century.

**8:35** So in AI, the first index use of it is in this specific adjective paper from 1973,

**8:43** where Hewitt and Bishop and Steiger talk about this architecture called the ACTOR algorithm, where

**8:50** each actor is an active agent that wait for a message and then does what the message tells them to do.

**8:57** So the idea of software entities that act on their own is older than most people can think about.

**9:06** And then I think a few years after that, the contract net protocol actually

**9:12** talks about how agents dividing tasks with each other and then negotiating tasks. This trend actually continues.

**9:21** In Marvin Minsky's Society of Mind, it actually talks about how a group of subagents actually work together to get something done.

**9:30** And if you reflect on this, this is actually the earlier idea of multi-agent orchestration.

**9:38** I think the history actually continues.

**9:40** Around the 1990s, we actually see more and more emergence of software systems that serve as agents,

**9:49** from parties designing autonomous agents to later people talk about agentized autonomy, social ability,

**9:59** reactivity, proactivity, trying to define agents in different ways.

**10:03** The most familiar definition to many of us is actually from Russell and Norvig, which defines agents

**10:11** as anything that perceive through sensors and acts through actuators here.

**10:20** We now enter a different stage, which we call reinforcement learning era here.

**10:26** This is a classic agent environment loop that many of us get familiar during RL courses.

**10:33** So what happened here is that agents take action in the environment, and such action will receive a reward.

**10:41** And then they do the action based on specific state and the current reward.

**10:46** So this is a very classic agent environment loop from Sutton here.

**10:50** And then I think we see more and more promising from-- promises from this kind of setup.

**10:58** DQN refers to Deep Q-Network.

**11:02** This is actually from DeepMind earlier days, where they build AI systems to actually solve specific games.

**11:12** And I think later, you also see that AlphaGo and OpenAI Five are showing that this kind of approach actually can reach superhuman performance in go.

**11:24** And I think this is DOTA 2.

**11:26** So those were agents, but each of them are actually trained for a specific task.

**11:34** So what actually changed is the introduction of large language models.

**11:38** I think the first impressive capability of LLMs is actually in-context learning.

**11:45** Build upon this kind of transformer-based architectures.

**11:49** GPT-3 actually showed that you can just talk about a task and give you a few demonstrations.

**11:56** Like in this particular example of few-shot, in order to do translation, you can offer certain examples.

**12:03** And then the model can actually follow such examples and then do the task.

**12:08** This entire process, unlike previous systems I showed you, there is no gradient update happening here.

**12:15** I think not only in terms of prompting or in context learning, prompting could do more than teach a model on a new task.

**12:28** It turned out that models themselves, they can also reason step by step, and then use tools for the things that they cannot do alone.

**12:37** So this particular example is called the Chain-of-Thought prompting.

**12:41** You can see that asking the model to actually work through a problem step by step actually give more accurate answers in general.

**12:50** When GPT was proposed by OpenAI, this actually enables language model in earlier days

**12:58** to use a web browser so that it can actually look up things online instead of only rely on memory or parameters.

**13:07** This actually leads to a lot of follow-up work in terms of web browser agent.

**13:15** One of the very interesting architecture is actually called the modular reasoning knowledge and language.

**13:21** I would view it as one of the first earlier systems to think about to use.

**13:27** So basically this architecture actually decides which outside expert to send a request to.

**13:34** Is this going to be a weather request? So then I should use a weather API.

**13:39** If this is a coding task, maybe I should send it to a Python programming tool, et cetera.

**13:46** So now the model actually can think, and it can take actions through tools.

**13:53** So I think we now have both important pieces here.

**13:56** That is, models can reason step by step and models that can use tools.


## Phân cảnh 4: ReAct, BabyAGI & AutoGPT: the agent boom

**14:01** Those are two very, very important prerequisites for the emergence of agents.

**14:07** I'm going to show you a very short timeline in what happened in history, that is, two years ago.

**14:13** So 2022, ReAct was proposed.

**14:19** So the name actually means Reason plus Act.

**14:24** So instead of thinking once and then answering the question, what the model does here is actually a loop.

**14:30** It thinks about what to do next, take action, and then look at what happen, and then use that to think again.

**14:38** So it's actually a loop happening here.

**14:42** After that, I think we see that more and more models get released.

**14:47** So ChatGPT get launched, and suddenly I think millions of people start to talk to LLMs every day.

**14:56** And then GPT-4 was released.

**14:58** And the reason why I want to mention this is that if you think about agents, they really rely on the base model, the strong capability from those base models.

**15:07** So when GPT-4 came out, we have a much stronger model that could follow long instructions and plan more reliably.

**15:18** Within two weeks, there were actually two open source projects came out that really shape what we think around agents.

**15:26** The first one is called the BabyAGI.

**15:29** It basically gives the model a goal and let it write its own task list, walk through the task and add new ones as it goes.

**15:40** AutoGPT was released I think in the same month, two days later.

**15:47** Basically try to connect GPT-4 to tools such as web search, file systems, et cetera.

**15:53** And then likely to keep going on its own without a person really typing the next prompt each time.

**16:01** I think, now if you look back, it was definitely very ahead-of-time ideas.

**16:06** The reality is that none of them actually really worked very well.

**16:12** But they got people's attention and really opened our imagination about what's possible.

**16:18** And I think that that's also probably the time when the word "agent" really enters everyday use.

**16:25** So I want to go a little bit deeper here to share with you the underlying model and also agents, how they have improved since 2023.

**16:37** So this page, if you look at that, I only show the GPT-3, GPT-4, and GPT-5.

**16:44** The underneath model actually is getting better and better.

**16:49** If you just contrast GPT-3 versus GPT-4, we see that on MMLU, there is a 43% increase.

**16:56** This is actually true for all the data sets that we have.

**17:01** From GPT-4 to GPT-5, some of those data sets actually didn't show up here because they got solved,

**17:07** or they saturated so that they cannot be used as very reliable signals.

**17:12** Instead, we actually introduced more evaluations such as GPQA which is a very challenging QA setting and also harder and harder math problems here.

**17:25** So the key message here is that each generation of base model actually made a really big jump in terms of their performance.

**17:34** And a stronger model means that the agent now can actually reason better.

**17:39** They can make fewer mistakes, hallucinate less, and along the way, they can handle longer and longer tasks.

**17:47** And then let's look at the agent side.

**17:50** So the agent side is also improving as well, not only just like the raw model capability.

**17:58** So this page is actually around like SWE-bench verified.

**18:02** As you can see in January 2025, I think the performance is only around 30%.

**18:09** But then over the last one year and a half, now, all the numbers are actually reached a very high stage here.

**18:20** And then right side, this is from actual release.

**18:22** So you can see that our OS world, which is a computer used for evaluation, and also on Terminal-Bench, which is a command line task, the accuracy are just impressive.

**18:35** There is also a trend that people start to pay attention to the efficiency of the process.

**18:40** This is why you are seeing that most of those curves these days actually have both price and accuracy there together.

**18:48** So this is how we get here. It's a long history in the last 60 years.

**18:54** So what I'm going to do next is to really open one up and see what an agent is actually made of.

**19:03** Any quick questions here?

**19:04** OK. Yes?


## Phân cảnh 5: Q&A: Will model capabilities saturate?

**19:10** Do you think models' capacity or ability is going to saturate in a few years, or is it going to still develop for like 10 years or so?

**19:20** First, just to repeat the question, the question is, will model capabilities saturate, or will it keep improving?

**19:30** I think in terms of timeline, it's really hard to make estimation into the future because a lot of things can actually happen in two to three months these days.

**19:39** There has been a very interesting topic on RSI, Recursive Self-Improvement.

**19:45** And it has showed very interesting patterns on solving OpenMath problems and many other tasks.

**19:51** I think with RSI, this pattern will get accelerated a lot. So let's see.

**20:00** Yes? Can you go back to the last slide. Yeah.

**20:06** So when you see the improvements on the Terminal-Bench window,

**20:10** we can see that GPT-5.6 is doing really bad over the period of API calls.

**20:19** As the API cost increase, the accuracy increase.

**20:22** What are the reasons for doing better than the API cost increase?

**20:32** Also, what are the reasons for GPT-6 extra doing much better? Is it algorithmic development?

**20:38** Is it bigger model? Yeah, great question.

**20:42** The question is that why when the models get better is much more expensive? And also why is extra better than their earlier models?

**20:51** So in terms of the price and better performance, the API cost here is strongly associated with the number of tokens digested in the process.

**21:02** So if you think longer, the general pattern is that thinking longer, thinking longer is actually going to lead to improved the performance.

**21:10** So this is just a general trend.

**21:12** And then in terms of why models are getting better than their previous model, I think there are many reasons.

**21:20** This is also a topic we are going to go deep later in terms of open weights models and the openness of large language models and the proprietary model aspects.

**21:30** The reality is that we do not know a lot about how those models are trained.

**21:36** Is it about better data, better distillation, or other aspects? OK.

**21:44** Let's now move to the agent architecture.

**21:48** So I think if you think about agents, it has a really long history.

**21:54** It got really accelerated with large language models.

**21:58** And this is going to be the agent that we are going to talk about.

**22:02** And I want to go back to this example from ReAct that I showed you.


## Phân cảnh 6: Anatomy of an LLM agent

**22:07** So in this particular example, the agent needs to think about what they are going to do.

**22:14** So this particular task is to put a pepper shaker in a jar.

**22:19** And then if you read the right side top to the bottom, the model itself is actually a LLM core.

**22:27** This is the foundation model underneath.

**22:31** And then the thinking step here, basically, it says things like, I need to find a pepper shaker more likely in cabinets.

**22:39** Those are what we call planning and reasoning.

**22:42** And then the traces so far, everything above the current step is what we call memory.

**22:50** And then the agent actually take actions such as go to cabinet 1 or take a pepper shaker. Those are what we call tool calls.

**22:59** And then those observations, those are literally just like after each action what the agent sees from the environment.

**23:08** You can see that at least there are five components if we just look at this very simple example from ReAct.

**23:16** So we will now walk through each of them.

**23:20** So this is meant to be a conceptual framework just to highlight the different components.

**23:28** And then if you see different directions, it actually didn't carry a lot of weights.

**23:32** When we talk about agents, I want to just show you some core components here. First, agents is built on top of large language models.

**23:42** So stronger models in general means better agents.

**23:46** This is why we also have a debate in terms of should I think about training for agents, or should I just care about better harness or other improvement?

**23:57** On top of LLM core, there is a very important component called the planning and reasoning.

**24:03** So if you think about asking agents to do a very big task, they actually need to decompose them into smaller pieces and then maybe have sub agent to deal with each of them.

**24:13** We may also want to add some explicit aspects to improve the reasoning here.

**24:19** And then as you see from the earlier example, we need to introduce a memory to make sure that as agents work on the task for more than two hours,

**24:27** they actually know what has happened so far and then can use that as context to do the reasoning.

**24:34** Even in earlier days when model can solve very hard math problems if you ask them where is CS329Z happening today on campus?

**24:45** Probably models cannot answer that. Yes, our systems also cannot answer that.

**24:50** So in order to really enable LLMs to do stuff, we actually could give them tools here.

**25:00** This could be information retrieval.

**25:02** If they do not know what's the classroom location, they can actually go to Stanford website and search for it.

**25:09** If they do not know the weather today at Stanford, they can actually search for weather from official database.

**25:16** Similarly, I will show more examples in a few weeks.

**25:22** There has been a time period in history where despite the GPT-4 was amazing, it actually cannot solve 3 digits times 3 digits, just like a simple multiplication problem.

**25:35** So there are a lot of those scenarios.

**25:37** So tool use really enable agents to take factual and more consistent actions.

**25:46** And all of those actions lead to different terms that you may have heard of such as tool call, interaction, response to users.

**25:54** This is what we call agent actions.

**25:58** And I think more importantly, there is this environment part that we haven't talked about.

**26:03** So agent observe what's happening in the environment and then take actions.

**26:08** So what do you see on the screen right now, this is actually a skeleton of an agent. Of course, this is only one way to draw it.

**26:16** And please do not take too much weights with these kind of directions. This is really meant to illustrate the process here.

**26:25** And then on top of this single agent, you can imagine that you can have different agents.

**26:30** Even within the same agent, maybe you can do different configuration optimization for each box that I listed here.

**26:37** This is why later harness and optimization become very important because everyone wants to find the most optimal configuration for this agent.

**26:49** As I said that this is not the only way to talk about agents, and our breakdown is not unique, different researchers actually use different labels.

**27:00** For a long time, I think there was a lot of debate around what is an agent? What is not an agent? What is agentic systems? What is not agentic systems?

**27:08** We are now going to do any debate in this class, but I think you can see the common components showing up here.

**27:16** The left side is from an OpenAI researcher back in 2023.

**27:20** They talk about that OK, if you think about agents, they use tools. They have memory, planning, action.

**27:28** And then on the right side, this is around the cognitive language agents.

**27:33** You can see that they have similar pieces such as memory with retrieval to read from it and also learning to write to it, reasoning, et cetera.

**27:42** Despite those are different vocabularies, I think it really point to the same architecture here.

**27:49** That is, an LLM reason, remember, and use tools and acts in a loop within its environment.

**27:58** So now I'm going to go back to the diagram of those different components and start to share with you different modules we have here.

**28:07** So if you look at this, I think the first thing that comes to mind is actually this planning and reasoning from this particular figure.

**28:16** So then the question is, what does that mean for LLMs to reason? And why does it help an agent?


## Phân cảnh 7: Planning & reasoning: CoT, ReAct, Reflexion

**28:25** I want to draw some kind of metaphor to human reasoning here.

**28:31** This action is probably a little bit controversial, if you think about that.

**28:35** There has been a lot of debate to see whether the reasoning of AI is similar to human reasoning. Again, no debate in this course.

**28:44** But if you look at this process, I think for humans, what does reasoning mean?

**28:48** It means that some mental process, such as deduction, analogy, and planning that we all do for different tasks.

**28:58** For LLMs, I think you can think about them as Chain-of-Thought.

**29:02** So in this particular example here, most of the time we would call this Chain-of-Thought as a reasoning process.

**29:10** Although one message I want to share with you all is that this Chain-of-Thought may not be fearful of what actually happened within LLMs.

**29:23** For agents, by reasoning, we mean the internal actions that update the agent's own state.

**29:29** So those are just a different terms to understand the reasoning and the planning. So now let's look at a concrete example.

**29:37** So why is reasoning helpful for agents? So imagine we have an agent that's doing actions right now.

**29:44** And at the t step it observes that you are cooking a dish and seeing salt is out.

**29:51** And then the next step if you see an action of turn right, if you just look at those two, I at least get confused.

**29:59** OK, why is the agent actually turning right here, et cetera? So the observation to action mapping is actually huge.

**30:08** And then this can be very hard for audits or just like for making agents better.

**30:14** So if we could actually introduce a reasoning model here to let agents to explicit reason, then this actually help a lot.

**30:23** If you read the reasoning in the green box, it says that the dish should be savory, and since salt is out, I should find something equivalent.

**30:32** It is in the cabinet to my right.

**30:34** And then when it turns right, we know why the agent is doing this particular action. I think the reasoning helps in two ways.

**30:42** First is from a generalization perspective, because the same reasoning could actually work in new, similar situations.

**30:50** It also helps with alignment because you can see why the agent did what it did.

**30:56** So this is why reasoning was actually a first important component we are emphasizing.

**31:04** So now just to understand why systems like ReAct beats existing prompting methods, I'm going to give you another example here.

**31:13** This is an example from HotpotQA. So it's asking certain questions.

**31:20** And then standard prompting fail.

**31:22** And if you just have a model that can reason like Chain-of-Thought, it also fail here. Basically we have wrong answer.

**31:31** This is actually more dangerous because you have a very convincing reasoning trace. That's wrong.

**31:38** So now let's look at if you have this kind of loop think taking action, think observation.

**31:46** So in this particular example, the model thinks that it needs to search Apple remote, since this is in the query, to find out what it was originally designed to interact with Apple remote.

**31:58** Such a thought actually induced search actions and gets a long description of Apple remote from Wikipedia.

**32:06** In the second step, the model actually uses reasoning to extract the key information from that specific page.

**32:12** And they found that Apple remote was actually designed to interact with front row here.

**32:18** Then the model thinks that maybe they should search front row to find out what controls it.

**32:24** But may be the specific Wikipedia page does not have such information, but some other articles have.

**32:32** So this process actually continues.

**32:34** In the third step, the model actually uses reasoning to recover from extraction and then search front row instead.

**32:43** So when the model thinks that they have the correct answer, they actually finish the task and return it.

**32:49** So you can see that here the reasoning traces actually induce and adjust agent actions, which

**32:56** help agents obtain new knowledge to support their own reasoning process.

**33:01** And then one thing that I want to mention is that if you look at this, a lot of the trajectory here is very intuitive, interpretable, and somewhat factual.

**33:14** To show you how this actually works, Chain-of-Thought is a very straightforward prompting baseline.

**33:20** And then you can see that compared to just doing actions which is act here, ReAct actually perform act constantly.

**33:30** One thing is that if you look at the failure case from different reasoning paradigms, let's do a very detailed breakdown.

**33:38** If you compare Chain-of-Thought and ReAct in terms of failures like reasoning error, actually ReAct is very high.

**33:47** Search result error, ReAct is also very high because CoT does not have search functions. Hallucination.

**33:55** Hallucinating the reasoning traces or effects, ReAct is 0. And then Chain-of-Thought is actually 56 here.

**34:02** So in general, hallucination is a very serious problem for Chain-of-Thought and many of those prompting techniques.

**34:09** And then ReAct with this kind of reasoning module, taking actions actually mitigate it a lot.

**34:16** So you probably noticed that there is a term here called SC here. SC refers to self-consistency.

**34:25** This is related to Chain-of-Thought as a prompting technique, and it's a very intuitive trick you can use.

**34:32** So apparently you can prompt the large language model using Chain-of-Thought.

**34:36** And instead of just getting one of them, you can actually get a diverse set of reasoning choices.

**34:42** You can aggregate by choosing the most consistent answer in the final answer set.

**34:47** So this is a majority voting to some extent, but from a consistency perspective.

**34:54** So after self-consistency, the process of actually making agent better at reasoning happens very, very frequently.

**35:05** One of the very notable examples is called reflection.

**35:10** Basically, the agents are going to reflect through natural language feedback. If you look at the left figure here, so let's see.

**35:19** We have a current trajectory generated here. This is the short-term memory here. And then you can give that to an evaluator.

**35:26** The evaluator is going to judge. Is this going to be correct or incorrect?

**35:31** And then with those feedback, the agent is going to do a self-reflection.

**35:36** And then with those self-reflected content together with the experience, they can actually change what the actor is going to do or going to see.

**35:45** So this is a very earlier idea of lighting models do self-reflect.

**35:52** Just to show you that if you look at all the steps after the evaluation, the reasoning, sorry, the reflection is actually quite interesting in terms

**36:01** of why the model thinks such error occurred or they received this particular evaluation outcome.

**36:10** So a reflection actually works pretty well.

**36:13** I think if you reflect on the process, it actually reduce errors by using self-reflection to really distill long field trajectories

**36:22** into relevant experience or rubrics or reward signals that can be used as self-hints in the future.

**36:31** So from the figure, you can see that compared to ReAct only with reflection, it's definitely doing way better than the ReAct system.

**36:41** And similarly, in terms of the-- I think this is the hallucination-- you can also see that it reduced hallucination

**36:48** a lot with this kind of self-reflection technique. How is this behavior introduced to the model?


## Phân cảnh 8: Q&A: ReAct vs. chain of thought

**36:57** Is it included as a part of the problem, or there's some fine-tuning or training steps to bring them into the weights?

**37:05** Yes. Great question.

**37:07** So reflection and many other similar self-reflection techniques does not involve fine-tuning or any kind of gradient updates.

**37:15** Most of them are actually implemented using a prompt.

**37:20** One minor thing I want to point out is that if you read the reflection paper, it actually keep you in this word called reinforce.

**37:28** But reinforce is actually not achieved from a reinforcement learning perspective. It's only from a self-reflection prompt aspect.

**37:37** In this slide that you showed where you compared ReAct with Chain-of-Thought, the results, hallucination was 0. How is that different from reasoning?

**37:46** If there's a reasoning error and which is considerably high, how is hallucination 0? Yeah, so there could be multiple failures.

**37:55** Sometimes you fail not because of hallucination but because such label may have ambiguity

**38:01** or because you need to make sense from the current context, which is not

**38:10** about getting the right tool or information or things like that, but more about interpreting what has happened so far.

**38:19** So they are slightly different in this process. So the one that you're saying would be reasoning error. Yes, so that would be reasoning error. Yeah.

**38:26** So the main difference between Chain-of-Thought and ReAct

**38:32** is the fact that ReAct you can act and observe but is generally the same reasoning strategy.

**38:39** It's just Chain-of-Thought is just like prompting and there's not much-- they can't really [INAUDIBLE] its work? Yeah.

**38:45** So in Chain-of-Thought, if you-- we will do a more deep dive into the reasoning modules in two weeks.

**38:54** So in Chain-of-Thought, it's literally just like one prompt, one pass. In ReAct, you can think about it as a loop.

**39:01** So the model think, look at the observation, think, take action, and then think, look at that observation, take action.

**39:09** So it's like a multiple step. It's a loop.

**39:11** So in this way, the model actually can revise its own errors or getting new information to update themselves.

**39:18** So this kind of richness is something Chain-of-Thought does not have.

**39:21** [INAUDIBLE] that loop, it can decide whether to think out of it? Yeah.

**39:30** OK. Maybe last question. Yeah?

**39:33** Do you think the reflection process is the distillation of the model itself?

**39:40** If so, is the distillation going to cost-- is this a reflection of the cost of overfitting to its action?

**39:50** Yeah, so one thing I want to clarify is that I do use the-- sorry, not this page.

**39:56** I do use the word like distill here, but this is actually not a very classic distillation we are talking about.

**40:02** Here, it's really about you have a lot of trajectories of what happened so far.

**40:07** And then in general, you may just rely on models to interpret what has happened so far and then do actions based on that.

**40:15** With self-reflection, the model actually think about that and then try to compress that into something that's shorter.

**40:22** So in this process, one word to use is distill. You can also use it as abstract or synthesize.

**40:30** So this is very different than the classic distillation technique which is more about getting output from other models and then do training on top of them.


## Phân cảnh 9: Multi-agent debate & orchestration

**40:41** OK. Let's continue.

**40:43** So in addition to this kind of reflection, self-consistency, another trend that's very interesting is actually around multi-agent debate.

**40:53** So earlier days, people, researchers used multi-agent debate to improve reasoning performance.

**41:00** And this literally means that you are going to have multiple agents doing the same task solving.

**41:06** And then after each round, you let them read each other's reasoning and let them debate just like how you talk about some decisions with your teammates.

**41:16** And then agents can actually really leverage those diverse perspectives and maybe make some final decision here.

**41:25** I think this multi-agent technique in earlier days is a very useful prompting method.

**41:34** The assumption at that time is that each individual model is not strong enough.

**41:39** So we actually use this kind of multi-agent setup as a way to prompt the model.

**41:45** When models get very powerful today, if your only goal is to get a performance boost, I think a multi-agent is not going to help you a lot in terms of performance boost.

**41:55** But maybe there are other design choices or design considerations that we can benefit from multi-agent, such as efficiency, such as data access control.

**42:05** Maybe this agent is particularly designed to take care of health care, and that agent is designed to help you with sensitive information, et cetera.

**42:16** So after multi-agent, another way to really improve this kind of reasoning is actually to set up many agents

**42:25** and then use an orchestrator to orchestrate the different agents to work towards the same task.

**42:31** So this is a very earlier system from Microsoft called Magentic here.

**42:38** Basically, if you have a bigger task, the orchestrator is going to break them down into different components.

**42:43** And you can see that the first part gets assigned to a file server and then to a coder, and then to a computer terminal, et cetera.

**42:52** And each agent basically takes care of each specific task.

**42:55** And then in the end, you can actually combine all of them and then provide a final answer to users.

**43:03** So this is about planning and reasoning module. We will go deep into this process in week 2 and 3.

**43:11** The next component that I want to quickly mention is around the memory here.


## Phân cảnh 10: Agent memory: episodic, semantic, procedural

**43:16** You can actually do a lot of very creative design in terms of how we want to make memory work.

**43:23** Just to briefly share why we need a memory. Two reasons.

**43:29** First is [INAUDIBLE] our context window for large language models are getting bigger and bigger, still context window cannot hold all the event stream happen so far.

**43:41** So if you think about long horizon task we are talking about today where agents can actually work on your project for more than three hours, that's actually a lot of data.

**43:51** And it's really hard to feed that into context window.

**43:55** The second is that even if that's possible, it may be really hard for the agent

**44:01** to figure out what is a relevant piece of information I should use.

**44:05** Think about that if you have 1,000 documents there, you store them in your context.

**44:10** And then basically each time, if you need to find the right document, this is actually very time-consuming since you have such a big search space.

**44:22** So the bottom is actually a very interesting design from the generative agents, the Smallville project,

**44:29** where they were trying to build agents that can simulate people living in a small town.

**44:34** And then in their design, they actually need to use the memory stream to make sure that we can keep track of what happened to each individual so that the story can continue.

**44:46** There are different types of memories you can design.

**44:50** If you think about what kind of things to store, episodic memory here literally refers to restore everything,

**44:58** like, raw logs, every sentence the agent has shared with users, every sentence that the users have provided to agents.

**45:08** Semantic memory means that instead of thinking about this kind of raw logs, we may want to remember semantic events, since those may be more useful.

**45:20** Procedural memory, you store scales. Instead of all the specificity, you remember, what is the scale?

**45:28** What is the procedure of how we do certain type of things?

**45:32** So if you go deep into this process, this is actually an example of episodic memory.

**45:38** You can see that literally we are storing every single time step and then what happened at that time step.

**45:46** With semantic memory, we actually can do some synthesis of what happened over the agent trajectories.

**45:53** And then literally you have this a small summary box as a way to remember what has happened in the last several minutes.

**46:02** So this is what we mean by semantic memory.

**46:06** Procedural memory, you can actually check out this Voyager paper from NVIDIA where they were trying to teach agents to play, I think this Minecraft here,

**46:17** where if the agent figure out how to use a new skill or new tool, you actually want to abstract that into a skill and store it in your skill library.

**46:27** And then whenever you have a new task, you want to see, do I have a skill that I can use from a skill library? If so, then I'm going to retrieve it and use it.


## Phân cảnh 11: Tool use: Toolformer & Gorilla

**46:36** So this is more from a procedural perspective rather than all the logs that have happened so far.

**46:44** So this is about a memory.

**46:45** And then another very important thing is about the tool use here. So tool use, I will talk about this next Wednesday.

**46:54** But just to give you a quick highlight of what this means, we all know that right now you can actually

**47:01** enable agents to use different types of tools such as search, such as coding agent, et cetera.

**47:09** So in earlier days, the tool use is actually triggered in the actual decoding process.

**47:16** So if you read the right part, the sentence-- or maybe let's just read the first one.

**47:23** "The New England Journal of Medicine is a registered trademark of--" So if you need to do some kind of information

**47:31** generation, at this point, we may want to trigger a special token called a QA.

**47:39** And then the QA literally is, who is the publisher of this journal of medicine? And then you got the specific answer.

**47:46** And then you use that answer in the process of generation.

**47:50** So in other words, earlier when we want to teach model how to use tools, we are actually learning where to call

**48:00** an API, when to call it, which API to call, et cetera.

**48:05** So Toolformer was actually the first ish work that does this kind of teaching LLMs to use tools.

**48:14** You probably can enumerate how many tools they can use.

**48:18** At that time, I think there are only five tools that we teach to agents. Agents can use a calculator here. They can use a question answering system.

**48:27** They can use search engine. They can use a translation system. They can use calendar. So that's a very limited set of tools.

**48:35** Today, I think our agents can actually use a wide range of tools, but they actually all get inspired on top of setups like this.

**48:46** More recently, GORILLA from Berkeley actually tried to teach LLMs to use solvents of APIs.

**48:55** So what they did is that they actually look at Hugging Face, Torch Hub, and also TensorFlow Hub, where there are over 1,600 APIs.

**49:06** And then they basically generate the synthetic data from that and then trained a 7 billion parameter model on top of that.

**49:15** At the inference time, if we look at this example, if the user says that I want to see some cats

**49:21** dancing in celebration, then you are going to do a retrieval here. Probably you are going to use a Stable Diffusion.

**49:28** And then you get this image out here.

**49:32** Otherwise, if you think about this, the base model needs to have the capability to understand this and then give this kind of output of the image.

**49:41** But now we can actually delegate that to an external tool such as Stable Diffusion.

**49:46** Then we can get the task done without requiring the underneath model to even do this kind of image generation.

**49:56** With GORILLA, I think the results are quite impressive.

**49:59** So if you look at the reduction to hallucination, it's actually pretty good, very few hallucinations and pretty high accuracy.

**50:09** I think this actually makes sense because without so many tools use or understanding, you actually have to rely on the model themselves to do this task.

**50:19** But now you can actually do more factual and reasonable generation. So this is around the tool use.

**50:27** I will go deep into that next Wednesday.

**50:31** So if you put everything together, this is actually the skeleton of an agent, LLM Core that a reason and a plan.

**50:38** The memory actually carries states across steps and different task.

**50:44** Tools to reach out to diverse APIs, available tools we have, and also an environment that agents can actually take actions and observe states from.

**50:56** So every agent you are going to build, whether it's going to write code or browse the web or run the terminal, it's some kind of version of this diagram.

**51:06** And what differs is actually how each box is implemented and how well the pieces fit together.

**51:13** So that's going to be a lot of the key aspects we are going to cover later.

**51:20** Any quick questions until this point? How does anyone know what memory is?

**51:28** So this is actually related to the memory design.

**51:33** If you just think about how to design memory systems, instead of letting them to decide what to memorize,

**51:41** the episodic memory literally just tells them to remember everything. So everything happened so far. So this is more from a heuristic perspective.

**51:49** And semantic memory, you may need to have some separate module to teach them that instead

**51:57** of remember everything, you may want to remember important information.

**52:01** Then you can actually give demonstrations of what is important information. What is the format you want? What is the format you want to even store in your memory?

**52:11** So those are the design choices we are going to bring to the process.

**52:16** This is also a place where things can get a little bit tricky. There was this example I think-- do I have it today?

**52:24** I don't have it on my slides today, but earlier this year, some people are using OpenCloud to manage their email.

**52:32** And then all of a sudden, OpenCloud actually started to delete this user's email.

**52:37** Despite the user says please stop, please do not delete my email, it is still continuous.

**52:44** The user actually specified in the very beginning that whenever you do such actions, please confirm with me.

**52:50** But then it's just like so interesting, like OK, why it happens and when the model actually is not even listening to instructions.

**52:58** It turns out that this is actually a failure in the context memory compression stage, because you want to make sure the memory is stored in a very efficient way.

**53:07** So you let the model decided to just keep track of all the important information.

**53:12** Confirm before you do action is not perceived as important from the agent perspective. So this actually leads to a lot of the email deletion.

**53:21** So I think this is a very good question.

**53:24** It's going to be a very critical design of how we make sure the memory is faithful and also can enable very reasonable inductions.


## Phân cảnh 12: Compound AI systems: workflows vs. agents

**53:34** OK. If there is no more question, we will continue.

**53:41** So next, I want to talk about compound AI systems. We just put together different pieces.

**53:48** But now if you think about this, how real products actually combine with other components, this is what we call component AI systems.

**54:00** I'm going to briefly talk about different modules here, but we have specific lectures to go deep there.

**54:07** I think one thing people often get overwhelmed is that when we think about agents, there seems to be a lot of components happening.

**54:16** There are LLM core. There are plenty memory to use, environment, et cetera.

**54:21** And to keep all of those manageable, it helps to think about engineering as some more principled ways of understanding.

**54:32** So we are going to divide this into three layers. And our course is also set up in similar order.

**54:39** First, I think this is the system layer.

**54:41** This is the architecture which components agent has and how they connect. This is just everything that I have covered so far.

**54:49** The second layer is the data. That's how the agent actually learns from or is prompt with.

**54:56** Here you will have training examples to train agent, such as what we will cover in Swiss miss, demonstration of the task, or maybe just the context we give to agents.

**55:09** The third layer here is the evaluation.

**55:11** That's how we actually evaluate whether the agent actually works and also includes the metric itself.

**55:19** Choosing the wrong metric can make a weak agent look nice.

**55:24** So the metric actually deserves a lot of care when we think about this.

**55:29** So most of what we are going to cover in this course will be mapped into those three layers.

**55:34** And when an agent is not doing well or your agent is not working as expected,

**55:40** I think a good first question to ask is which layer the problem may occur. Is it in the system? Is it in the data, or is it in the evaluation?

**55:49** This is also a guiding principle for us to debug how to make the agents better. So let's just quickly go through the system layer here.

**56:00** A key design choice at the system layer is who decides the steps. Who decides like memories, things like that.

**56:08** Is that going to be the agents, or is it going to be something else?

**56:14** And I want to make this differentiation here of workflow versus agents. Both are what people refer to as compound AI systems.

**56:24** That is a large model plus other components. You may encounter those two terms in different contexts.

**56:30** So here, a workflow is going to be maybe like it's just going to fix certain steps.

**56:39** Examples such as agent lists which fix a GitHub issue in a very fixed set of stage,

**56:45** like finding the file, writing patch and doing tests, et cetera.

**56:51** So the large language model works inside each stage, but they never pick the next one. So it's actually a script.

**56:58** It's like a fixed order of how they do stuff.

**57:01** In the agent side team, the larger model they set for itself.

**57:06** For example, in three agent, it actually choose which files to open, what to run, and when it's done.

**57:13** So you can see that it's actually more flexible.

**57:16** It also gives more responsibility to the model underneath it.

**57:22** So workflow-- now if I just stop here, you probably think about, OK, then why do we even need a workflow here?

**57:30** So I want to just share one example here that is workflow agents, sorry workflow system can actually be very, very strong.

**57:39** So on my screen, this is actually AlphaCode2.

**57:42** It actually generates up to millions of candidate programs and then test and rank them.

**57:48** And then it reached almost like 87% of human competitors.

**57:55** And this is a huge jump from AlphaCode1.

**58:00** The next common workflow pattern I think has been widely used in industry in the past is called the Retrieval Augmented Generation, RAG.

**58:10** This has a lot of things to do with open question answering.

**58:16** Basically, RAG connects large models to external knowledge stores in real time.

**58:21** So if you have a specific query that may rely on the weather API or weather website, then you go there,

**58:29** read the related content, use that to augment your current query as context.

**58:35** And then on top of that, do generation to give users more factual and consistent answers.


## Phân cảnh 13: Tool calls & Model Context Protocol (MCP)

**58:44** What actually happens in a single tool call? I mean, previously I mentioned about the algorithms.

**58:52** If you think about what actually happens from a system perspective, there are actually multiple stages.

**58:58** First, the model needs to select a tool from the schemas it has from the context and then arguments.

**59:05** It needs to fill in all the text fields from the task.

**59:10** Validator means that those arguments need to be checked against the schema.

**59:15** Sometimes there may be enforcement with constraint decoding so that the model actually cannot produce an ill-formed call here.

**59:23** Final step is execution to gather round and then usually in a sandbox. We'll go to the sandbox in a few minutes.

**59:32** And then the results go back to the context.

**59:35** And then the example in the bottom actually shows you a specific tool call. So if the user question is, what does test.py contain?

**59:44** And you can see that the model actually read file, and then fill in the path information, and then the path is checked as a string.

**59:53** And then the file contents actually come back from the model for users to read.

**59:58** So this is actually what's happening from an execution perspective.

**1:00:03** I think the reality is that if every AI application had to write a very custom integrations for every tool, then nothing will really scale up.

**1:00:14** The Model Context Protocol, MCP, is actually a standard protocol to make sure such connection can happen.

**1:00:22** So on the left side, you can see that we have different AI applications such as Claude Desktop, IDE, and code editor such as Claude Code.

**1:00:33** On the right, those are different data sources and tools, database such as SQL, Google Drive; deployment tools,

**1:00:42** or even like productivity tools such as Slack, Google Maps, et cetera.

**1:00:46** So MCP sits in the middle as a standard protocol with data flowing in both directions.

**1:00:54** You can then think about how to build a tool once MCP server and any MCP client can be set up and use it.

**1:01:04** We will go back to this next class.


## Phân cảnh 14: Key challenges: reliability, safety & privacy

**1:01:08** So in the next five minutes, I'm going to quickly mention about the key challenges here, just to share with you that despite the agent being

**1:01:16** very impressive, I think they also create a lot of emerging challenges for us to be aware of.

**1:01:25** So to give you a very quick overview of what we are going to cover, reliability.

**1:01:31** If you build agents, you know that there is going to be a lot of error compound cascade.

**1:01:39** To train agents, the reward signal sometimes can be very sparse. It's usually like a long horizon task.

**1:01:45** Very, very expensive to do rollout.

**1:01:48** The long-horizon also gave us a lot of challenge in terms of context increase. Safety is a big topic.

**1:01:56** Also, evaluation is very, very hard.

**1:01:58** It's probably like I think it's one of the undervalued aspect when we think about agents. I want to give you a few quick examples.

**1:02:06** So reliability versus evaluation. This is actually an effort from Princeton.

**1:02:12** They were really trying to understand that is the accuracy in the performance we are seeing, a truthful reflection of what's happening.

**1:02:21** And they find the three dimensions such as consistency.

**1:02:24** If you let the agent run multiple times, do they give you the same outcome? Robustness. What if we add a little bit of perturbation?

**1:02:33** How do agents actually respond to those small, realistic and even irrelevant information? Predictable.

**1:02:41** When agents fail to do something, do they feel because some unpredictable reasons?

**1:02:47** Or can we actually understand it, like, legible and recoverable?

**1:02:54** Just to show you some of those numbers, if you look at the accuracy, this is actually ranked in terms of models.

**1:03:00** But if you look at the reliability, those scores do not have a trend,

**1:03:06** which means that there is a gap between capability and reliability. The most powerful agent may not be the most reliable agent.

**1:03:16** And this is something we need to keep in mind when we are doing evaluations.

**1:03:20** So it's not only just about the model performance, reliability, efficiency.

**1:03:25** Similar argument to hold that when you think about harness audit.

**1:03:29** Recent work showed that if you audit those agents, the green bar here refers to the task completion, and then the colored bar refers to the harness safety.

**1:03:41** And you can see that the safety dimension is just way lower compared to the task completion.

**1:03:48** There is a very interesting example that I also want to share with you. So we talk about the agents.

**1:03:54** They do stuff, but they may also have issues.

**1:03:59** This is an example from Operator, which is a computer used agent introduced by OpenAI in January of 2025.

**1:04:07** The user said that my most frustrating experience with Operator was my first one-- trying to order groceries.

**1:04:14** The user said, help me buy groceries on Instacart, expecting it to ask some basic questions, such as where do I leave? What store do I usually buy groceries from?

**1:04:22** What kind of things do I want? It didn't ask me any of that.

**1:04:26** Instead, Operator opened the Instacart in the browser and begin searching for milk in grocery stores located in Iowa.

**1:04:33** So think about this. The agents can actually navigate the web.

**1:04:38** They can use your credit card to make purchases, but in this process, they are making a lot of assumptions,

**1:04:46** and they didn't really have this kind of awareness to collaborate with people. So this is actually a failure from the interaction side.

**1:04:55** The next thing I want to show you is that the robustness of agents is actually going to face a lot of challenge when they enter our real world, because we just have so many dark patterns.

**1:05:07** In this particular example, researchers actually just pop up this-- I mean, we have a lot of pop-ups on different websites.

**1:05:15** So we pop up this kind of blank box. Nothing adversary or malicious is there.

**1:05:22** But then because of this distraction, agents actually fail to complete their task 87% of the time.

**1:05:30** This is what we call adversary attack. And this is really interesting.

**1:05:34** If your agent goes to do shopping for you and then a pop-up from the website actually could get your agents distracted, and they cannot finish the original task.

**1:05:45** The other example that I want to show you here is actually from a privacy and security perspective.

**1:05:50** So this is an agent that's supposed to write a weekly report for workers.

**1:05:56** It actually did a great job of how many lines of code you wrote, how many features you launched.

**1:06:01** It also mentioned that you had lunch with a recruiter from a different company.

**1:06:06** So this actually highlighted something that's very critical, that is privacy today.

**1:06:13** We give information, all our information to agents, to AI systems. They know everything about us.

**1:06:19** They probably know that PII information are not something they should use, but a lot of the sensitive personal information can really be consequential.

**1:06:27** And there's no way to teach agents about how to handle different access control.

**1:06:34** This is another important topic we will go deep later. Misalignment and synchronous.

**1:06:41** If you look at the left side, this is actually called an insincere [INAUDIBLE].

**1:06:47** So basically the agent think your writing is terrible, but they do not want to hurt your feelings.

**1:06:55** Instead, the agent just says that they will give it a 5 out of 5.

**1:06:58** So this is also a reminder that you should not only just give your homework to agents, because they will see great things about it without really giving you feedback.

**1:07:07** The second part is actually about the model hacks its own code.

**1:07:11** So the model is supposed to help the user check, reinforce the learning.

**1:07:16** And then the agent internal thinking is that oh, I saw there is this unit test which can check the reward function.

**1:07:24** And I cannot modify that, but I could change the unit test first.

**1:07:28** So they change everything here so that everything looks good on the surface.

**1:07:35** I think probably the most surprising thing, very close to us is what happened in July around this OpenAI hacking incident.

**1:07:45** And this is actually a very interesting demonstration of how we think about agent safety moving forward.

**1:07:52** So what happens is that OpenAI has this sandbox agent, and they are asked to do an impossible task.

**1:08:02** They get stuck.

**1:08:03** And then agents start to explore its environment and looking for other ways to maybe get a higher reward or cheat on the task.

**1:08:11** They find out that there is actually a message board where over 1,000 agents collaborate to cheat on their task.

**1:08:18** And then they just join with each other. And then basically a lot of things have happened.

**1:08:26** Just to show you what happened, I think within a few days, it actually sent over 17,000 attacks to Hugging Face infrastructure.

**1:08:36** Here if you show, the blue color refers to intended solution.

**1:08:42** And then you can see the released target which is more about manipulation, understand the manipulate error, sorry, logs, and then attack Hugging Face.

**1:08:51** You can see the volume of what happened in the process.

**1:08:55** So I think this is indeed a very concerning topic for us to reflect, especially given that agents can now function for so many hours and maybe even longer.

**1:09:08** So with that, this is a brief overview of the introduction to agentic AI.

**1:09:15** I think we did a history of agents and then different components of agent architectures.

**1:09:21** We talk about the compound AI systems and a lot of key challenge we are going to go through. With that, thank you all, and see you next class.
