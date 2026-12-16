# Transcript tách định dạng — Lecture 18

Giữ lời ASR, bỏ nhãn thời gian tiếng Việt lặp và tiêu đề phân cảnh. Dòng tính từ 1 trong raw. Mốc cuối 01:22:26 trống. Chưa hiệu đính audio.

**00:00:00 · dòng 3** Hi, everybody. I hope you had a fantastic Thanksgiving break.

**00:00:09 · dòng 4** Thanks for joining. I know it's like a little bit of a rainier day. This is the last lecture, I'll give for this class. So thanks for sticking around for this segment.

**00:00:18 · dòng 5** Hopefully, it was very interesting.

**00:00:20 · dòng 6** But for today, we're going to end on-- or at least, my last lecture will be about coding agents.

**00:00:26 · dòng 7** I'm very excited about this section because A, this is where my personal research has focused a lot.

**00:00:34 · dòng 8** And B, in the past couple weeks, we've talked about data

**00:00:42 · dòng 9** and how to properly create data, and then how to properly create evaluations, and how one flows into the other one.

**00:00:49 · dòng 10** And with this class, there's going to be a great opportunity to see how all of these separate components that we've talked

**00:00:57 · dòng 11** about, including the agent stuff from the beginning of class really weaves together.

**00:01:03 · dòng 12** And you'll see how this theme of agents, data, and evaluation pops up in different ways and at different moments

**00:01:12 · dòng 13** in the arc of creating coding AI, that there's emphasis on these different phases.

**00:01:18 · dòng 14** So a lot of this content in here, I think you'll be like quite familiar with it's not like you won't have heard of HumanEval and SWE-bench and terminal bench by virtue of doing the homework.

**00:01:31 · dòng 15** You're definitely quite familiar with those benchmarks at this point.

**00:01:35 · dòng 16** So I think the way to digest this lecture is don't think of it as, oh, there's plenty of novel material

**00:01:43 · dòng 17** here, but it's almost just revealing the overarching research thesis and how that thesis evolved over time and changed.

**00:01:53 · dòng 18** What actually led to people then doing Termnal-Bench after SWE-bench?

**00:01:58 · dòng 19** Or when we did harnesses, you're working with harnesses that are pretty simple now.

**00:02:04 · dòng 20** Like mini-suite agent, does that mean we just never did complex harnesses? No. We explored a lot of different variations to this.

**00:02:12 · dòng 21** We agent tooling, but the arrival upon the more simplistic harness that you're using today is very intentional.

**00:02:20 · dòng 22** So anyway, we're going to do this general outline today.

**00:02:25 · dòng 24** So I'll just briefly talk about how are we going to define coding agent.

**00:02:30 · dòng 25** I think you guys have probably seen coding agent or software engineering agent pop up in a lot of contexts. There's a lot of different definitions.

**00:02:38 · dòng 26** We'll just decide on one that we'll use today. And then we'll talk a little bit about where it comes from.

**00:02:44 · dòng 27** I think these machines that code thing like this is. Using AI to code is not a recent desire that people have had.

**00:02:54 · dòng 28** We've explored this question a lot, especially in the programming languages and software engineering community. So we'll look at where it came from.

**00:03:02 · dòng 29** If anything, the content is very independent of language models and agents. But I think it's good to know the build up.

**00:03:08 · dòng 30** And then we'll talk about the first spurt of evaluations that led to the modernization of AI coding as we know it.

**00:03:19 · dòng 31** The evolution of those agents that come from this evaluation.

**00:03:23 · dòng 32** And then finally, people have been creating super challenging evals. When we say super challenging, what has that meant?

**00:03:32 · dòng 33** And then maybe from those, you will have some takeaway of what it means for the future.

**00:03:37 · dòng 34** What do the evals of 2027, and 2028, and maybe 10 years from now, do we even need coding evals?

**00:03:45 · dòng 35** And if so, what would that look like. Cool. So starting with the basics. There's plenty of billboards.

**00:03:52 · dòng 36** If any of you have driven up to SF, I'm sure you've seen like 101 scattered with all these different advertisements.

**00:04:01 · dòng 37** I'm certain some of you have maybe even probably used Claude Code and Codex.

**00:04:07 · dòng 38** And there's a new coding harness every month for a bit. There was one every day.

**00:04:13 · dòng 39** What do we mean by this huge potpourri of different kinds of products and agents available out there?

**00:04:22 · dòng 40** So you'll probably get variations of this answer, but I'll just go with the most core stripped down MVP version definition.

**00:04:33 · dòng 41** You guys remember ReAct at this point. It's been drilled in pretty heavily within this class. And so with ReAct, it's more general.

**00:04:43 · dòng 42** Here's this prompting paradigm.

**00:04:44 · dòng 43** You tell the model to provide an action and then it receives an observation.

**00:04:49 · dòng 44** The ReAct paradigm is a conceptual framework in that sense.

**00:04:53 · dòng 45** It doesn't actually dictate what the environment, the action, or the observations need to be.

**00:04:59 · dòng 46** Coding agent, I would define as basically a ReAct setup, but instantiated for the terminal.

**00:05:05 · dòng 47** So if you guys remember, from the Termnal-Bench guest lecture, or the SWE-bench guest lecture, this concept of the environment is a CLI and the model issues

**00:05:16 · dòng 48** bash actions and it receives standard output as observations.

**00:05:21 · dòng 49** Or it can go and poke around the environment and look for what files changed. This is what we generally define as a coding agent.

**00:05:30 · dòng 50** It's just ReAct instantiated for the terminal. And so we evaluate coding agents on these kinds of tasks.

**00:05:38 · dòng 51** And we'll get to it a little bit more.

**00:05:41 · dòng 52** But complementary to the definition of the scaffold itself, there's also the tasks that we ask it to do.

**00:05:47 · dòng 53** And these tasks started out more focused on function completion or software engineering for the sake of software engineering.

**00:05:58 · dòng 54** But as we've mentioned in prior lectures, and Alex and Ryan mentioned in their Termnal-Bench lecture,

**00:06:04 · dòng 55** turns out, this setting is very amenable to putting all sorts of different types of tasks in here.

**00:06:10 · dòng 56** So you'll see early on with the evaluations, the scope of those evals are a little bit more narrow.

**00:06:18 · dòng 57** They're more focused on traditional software engineering. Traditional meaning, oh, writing code to fix unit tests.

**00:06:27 · dòng 58** And then it just balloons into a lot more domains. So this is the close up.

**00:06:34 · dòng 59** I'll skip this, but just to drill this through. You've seen this a bunch of times in class already. So action and you get some observation.

**00:06:42 · dòng 60** And then you do this across a series of interactions.

**00:06:46 · dòng 61** So the trajectory that we went through right here is from ProgramBench, which is this eval where models are asked

**00:06:53 · dòng 62** to write a code base that mimics the behavior of some target executable. It's like reproducing FFmpeg or something like that.

**00:07:01 · dòng 63** So at the very beginning of the task, it's looking around and seeing what's available.

**00:07:06 · dòng 64** It's starting to read things, and then it starts playing with the executable and invoking different actions. Anyway, this is more just like a refresher.

**00:07:14 · dòng 65** I'm sure folks like are pretty dialed in at this point. Any questions about this? No.

**00:07:22 · dòng 66** So I think understanding the history of this is quite compelling.

**00:07:27 · dòng 68** And if you do decide to examine AI coding more closely, I think it is always good to understand the prior literature

**00:07:36 · dòng 69** and understand, even for the more seminal language models that code works, where all of that was inspired from.

**00:07:43 · dòng 70** So roughly speaking, I think using AI to code or--

**00:07:51 · dòng 71** in the past, not even AI, just using heuristics or a lot of formal methods to generate code is an idea that goes back a long, long time.

**00:08:02 · dòng 72** Basically, since we've had programming languages, this is something people that have thought about. And so we'll talk about a couple of these.

**00:08:10 · dòng 73** But generally, the past-- from 1960s to now-- I guess past 80 years, the build up

**00:08:17 · dòng 74** to this has been people looking at systems that can generate code more procedurally, given the specification

**00:08:26 · dòng 75** being l a bunch of input output pairs, or a formal specification, or constraints.

**00:08:33 · dòng 76** You define the space of coding solutions that you want with respect to the problem.

**00:08:40 · dòng 77** And then you usually have a method that goes through that search space and identifies a good candidate.

**00:08:47 · dòng 78** More and more so, we went from these more symbolic methods to more neural methods, meaning you train a neural network and you actually ask a dense model to generate code.

**00:09:00 · dòng 79** So to really ground it, if you think about it, compilers are a really early version of this.

**00:09:07 · dòng 80** I take high level code that is a friendlier abstraction to the human developer, that is easier for folks

**00:09:16 · dòng 81** to wrangle, and to understand, and you can add comments and whatever.

**00:09:20 · dòng 82** And I compile it into a lower level representation that is actually ingestible by the CPU, by the processor, and then it runs the program.

**00:09:31 · dòng 83** So from just the jump from assembly, and instruction--

**00:09:38 · dòng 84** computer instructions from ISAs, to Fortran, and then later C, and all these programming languages,

**00:09:45 · dòng 85** I think in a very rough, overly generalized way, you could almost think of programming languages as building abstractions for a layer below it.

**00:09:56 · dòng 86** And so I think the concept of, how do you take a general phrase

**00:10:03 · dòng 87** and then turn it into an executable program has long existed.

**00:10:07 · dòng 88** It's just that before, we operated at a much lower level, and we're nowhere close to natural language at that point.

**00:10:13 · dòng 89** Now people have thought about this where it's like, oh, wouldn't it be really cool if you could take natural language or a higher level specification and have the program be developed automatically.

**00:10:25 · dòng 90** So I think people from the beginning were thinking, how do you just not have to deal with the implementation and just focus on defining the problem, and then have the implementation be automatically derived?

**00:10:38 · dòng 91** So there's two kinds of program synthesis, but generally, at a high level, you would just automatically generate a program from a specification.

**00:10:49 · dòng 92** These two classes, they vary by what the specification is. So for deductive, it's given a formal specification.

**00:10:57 · dòng 93** Roughly, you can think, imagine you're writing a proof, and you're writing in lean.

**00:11:04 · dòng 94** And sometimes in math proofs, you're going to establish the constraints of the problem.

**00:11:10 · dòng 95** I don't know if you've done any sort of convex optimization in math and stuff like that. You establish a set-- you define a set of constraints.

**00:11:19 · dòng 96** And then deductive program synthesis is this repetition of like, can you actually find a program and then prove that it satisfies the constraints?

**00:11:29 · dòng 97** Inductive is a little bit less strict in some sense. It's what we're more used to.

**00:11:38 · dòng 98** Early LeetCode.

**00:11:39 · dòng 99** Given these input output pairs, can you actually write a program that covers and satisfies them properly?

**00:11:48 · dòng 100** Let's not go through these two in depth, but inductive synthesis, like programming from examples, there's a whole series of works here.

**00:11:55 · dòng 101** But you can typically-- I think the general idea is that you take the input/output pairs and you model them as some sort of graph or tree structure.

**00:12:07 · dòng 102** And then by virtue of navigating the tree, you can arrive upon the program. This is pretty old school methods.

**00:12:14 · dòng 103** If people have heard of genetic programming or stuff like this, where you can evolve the program to satisfy more constraints.

**00:12:20 · dòng 104** So there's this more iterative approach of like, you have 10 input/output pairs.

**00:12:27 · dòng 105** Let's first just get a program that satisfies the first input/output pair.

**00:12:33 · dòng 106** And then we'll then introduce the second input/output pair, and we'll see how we can modify that program to account for that one.

**00:12:40 · dòng 107** And then you just rinse and repeat until you've covered all of the input/output pairs that you care about. And so you can model this as a search space.

**00:12:49 · dòng 108** Deductive synthesis is something that honestly still sticks around within the regime of like mathematics and things that are more formal.

**00:13:00 · dòng 109** There's plenty of programming that exists where if you're doing very high precision things, like you're sending a satellite to the moon

**00:13:07 · dòng 110** or something like that, you can't really afford to write a bunch of input/output pairs that don't exhaustively cover what you want your program to do.

**00:13:16 · dòng 111** You want it to be provably correct.

**00:13:18 · dòng 112** So I think the word provably refers to this whole field of formal methods and PL that we won't cover today.

**00:13:27 · dòng 113** But generally, you can understand it as, how do you show that?

**00:13:32 · dòng 114** Within this input/output space, there's no inputs that this program doesn't solve properly.

**00:13:40 · dòng 115** Now, a little bit of a pivot.

**00:13:44 · dòng 117** I think this paper, at least for me, and at least for a couple people I know in the space, was a pretty fun idea where

**00:13:53 · dòng 118** before language models and right around when neural methods were taking off, but not really for language, more for computer

**00:14:02 · dòng 119** vision and stuff like that, there was this concept of, OK, the naturalness of software.

**00:14:08 · dòng 120** In the past 50 years, up until like the 2010s, you see more and more programming languages get introduced.

**00:14:17 · dòng 121** We go from things that are more amenable to the machine that you have to code in, to things that are more amenable to people to code in.

**00:14:25 · dòng 122** And you have software best practices, you have documentation, you have Python and JavaScript that were designed very much for readability.

**00:14:33 · dòng 123** And in Python removes the boilerplate that Java had.

**00:14:38 · dòng 124** And the observation that was made in this particular paper was this general argument that, actually, maybe we're not that far off from natural language being a specification.

**00:14:48 · dòng 125** Maybe the last layer where the software engineer exists, which is to translate these natural language

**00:14:55 · dòng 126** specifications into some sort of functional program, can we close that gap? And so that's where this paper stood out.

**00:15:04 · dòng 127** And then things started to kick off a bit.

**00:15:07 · dòng 128** So these papers are still in the 2010s, but this is when people were like, all right, we've been exploring a bunch of these programming language

**00:15:16 · dòng 129** methods where you build a context grammar, or a tree of the program, or an AST of the program, and then you do symbolic stuff there.

**00:15:26 · dòng 130** You can code a bunch of rules or do some meta learning about what the rules are to mutate your programs.

**00:15:33 · dòng 131** That's a whole class of methods. People are getting excited about this. Deep learning neural net stuff. Well, why don't we try that? And so I think this is-- the early coding papers.

**00:15:43 · dòng 132** If you look, the models are more specific.

**00:15:47 · dòng 133** Maybe they'll take a classification model and they'll apply it towards classifying

**00:15:53 · dòng 134** a code as different languages or classifying predicting, OK, this next entity in the code, is it supposed to be a type definition?

**00:16:04 · dòng 135** Is it supposed to be a variable name and assignment?

**00:16:06 · dòng 136** Still in the programming space, but using neural methods to start to benchmark them as to whether they're better than the heuristics.

**00:16:15 · dòng 137** So these are really early papers.

**00:16:19 · dòng 138** And then when the BERT and ELMo in 2017 and 2018 came around, and in the NLP space when people were like,

**00:16:28 · dòng 139** oh, we have pretty good methods to turn models into vectors and then do stuff against those vectors.

**00:16:36 · dòng 140** Then a natural question that arised was like, code is also represented in text. What if we ran the same set of objectives against code?

**00:16:46 · dòng 141** Does this produce a model that can make code retrieval easier or something like that?

**00:16:53 · dòng 142** So from these figures, like what you see code2vec from Uri Alon, who's done a lot of really good coding work at CMU and Google.

**00:17:04 · dòng 143** This is very taking from the word2vec stuff that you guys might have heard about.

**00:17:10 · dòng 144** And then from there, you also have NL2Bash, which when Termnal-Bench, which is--

**00:17:19 · dòng 145** if you guys know the history, this was initially proposed by Ludwig, who's a professor at Stanford. And when he was talking about it, I thought, oh, OK.

**00:17:28 · dòng 146** How is it different from NL2Bash? Turns out, it's way better and way more different.

**00:17:33 · dòng 147** But even in 2018 from Victoria Lynn, I think this was a paper out of UW, or Salesforce, or something like that.

**00:17:41 · dòng 148** It was like, all right, let's not just take embeddings and try to do something with them. Let's go end to end.

**00:17:49 · dòng 149** Let's just take a natural language specification, see if models can generate a Bash command for it.

**00:17:54 · dòng 150** So right now as a reminder, we're still nowhere close to the agentic phase.

**00:18:00 · dòng 151** Now, we're still in this very seek to seek era.

**00:18:04 · dòng 152** In NL2Bash, which is meant to be a benchmark, there's no sense of the model iteratively trying against an environment.

**00:18:12 · dòng 153** It's just given the natural language command here.

**00:18:16 · dòng 154** And then the authors derive, here's a bunch of bash commands that would satisfy this.

**00:18:21 · dòng 155** And then you ask the model to generate, and you grade by doing some sort of fuzzy text matching between the two to check correctness.

**00:18:32 · dòng 156** But there's a whole wave of things.

**00:18:34 · dòng 157** So then now you have encoder models, and then you have decoder models.

**00:18:38 · dòng 158** So with encoder models, we try to take code, we try to represent them as a bunch of vectors.

**00:18:44 · dòng 159** And then a bunch of papers talk about, can we make code retrieval better?

**00:18:48 · dòng 160** If we try to retrieve code, or if we try to query code by turning natural language encode into embedding space and then doing similarity

**00:18:57 · dòng 161** at the embedding level rather than at the text level, does that give you better matches? And generally, the papers show, yes in this era.

**00:19:05 · dòng 162** With decoder or encoder to decoder models, you start to have more exploration of,

**00:19:11 · dòng 163** if I give you a program that has a fill in the blank, can you actually fill in the program with the correct answer?

**00:19:20 · dòng 164** So if that sounds interesting to you, there's a paper from Daniel Fried when he was at Meta, where he talked about fill-in-the-middle as an objective.

**00:19:29 · dòng 165** So if you look at a lot of language modeling, the way it's typically taught is causal language modeling. You're predicting the next token.

**00:19:37 · dòng 166** But fill-in-the-middle is more this objective of, you have the code that comes before the target fill in the blank and code that comes after.

**00:19:45 · dòng 167** So you take in the context from both and you try to decide what to put in there.

**00:19:49 · dòng 168** And code ended up being a really good space to try and show that fill-in-the-middle as an objective was pretty solid.

**00:19:58 · dòng 169** And then of course, in this class, we emphasize verification and evaluation a lot. So at the time again, CodeBLEU.

**00:20:07 · dòng 170** We took like BLEU score, and a lot of these text similarity things, and then people figured out, this is how you have to adapt it for code.

**00:20:18 · dòng 171** In the same way that BLEU score is kind of like a weighted score of a bunch of different ways

**00:20:23 · dòng 172** to quantify similarity, they also did the same adjustment for code BLEU.

**00:20:29 · dòng 173** And then you just prove that the metric is good by showing that it scores high on pairs that are supposed to be well-aligned according

**00:20:37 · dòng 174** to some human Oracle or according to execution, and that they score low on pairs that aren't supposed to do the same thing.

**00:20:46 · dòng 175** Cool. Any questions about that section? Good. All right.

**00:20:52 · dòng 176** So let's move into the evaluation section, which is where things start to get fun. So as a reminder, again, you're going to see all these papers.

**00:21:00 · dòng 178** You're going to be like, oh, man, we've drilled into these so much at this point. That's true.

**00:21:05 · dòng 179** I will try to emphasize, and on your end, try to pay attention to more of why these things led to each other.

**00:21:13 · dòng 180** And I think with the goal of if you're interested in code, then after this class, you can try to publish your own coding benchmark.

**00:21:20 · dòng 181** And I think that'd be really cool.

**00:21:23 · dòng 182** So right around the late 2010s, early 2020s, we have a bunch of these neural methods.

**00:21:30 · dòng 183** We can turn code into embeddings and we have some semblance of being able to operationalize those embeddings for retrieval and for generation.

**00:21:39 · dòng 184** Now, the way that we usually measure performance is not by execution. It's by surface form semantics.

**00:21:47 · dòng 185** So these two things are about to change. One is the methods themselves and what we use them for.

**00:21:54 · dòng 186** And then the other one, which is the bigger knob, is the evaluation.

**00:21:58 · dòng 187** And so basically, we're going to start-- so we're going to go through the series of the papers.

**00:22:04 · dòng 188** It's going to really just map to what you've done in the homework.

**00:22:09 · dòng 189** So the first observation is that code similarity doesn't really matter. I think this is probably quite obvious to everyone in the room.

**00:22:16 · dòng 190** But this was a fairly meaningful pivot about five to six years ago, which is that, similar code is not necessarily correct code.

**00:22:26 · dòng 191** The code can be very similar. but if it's missing a semicolon in Python, it's just as good as broken.

**00:22:32 · dòng 192** And so this objective is not something that A is representative, or B, was that truly hill climbable?

**00:22:39 · dòng 193** There were papers that later tried to see, well, if you just judge by the surface form, does that potentially proxy execution as a reward?

**00:22:49 · dòng 194** And I think the answers are quite varied, but generally, the conclusion is not really. And so this is an example put out there.

**00:22:59 · dòng 195** You can have candidate B which looks really, really close to the reference solution.

**00:23:06 · dòng 196** And this is the implementation of factorial.

**00:23:08 · dòng 197** And so if you use CodeBLEU or something like that between the reference and candidate B, you could get a really high score.

**00:23:16 · dòng 198** But the reality is, that this is incorrect.

**00:23:19 · dòng 199** If you were doing a coding interview, the interviewer would say, oh, man, this is off. You missed a very meaningful edge case.

**00:23:27 · dòng 200** Candidate A is obviously way better in a correct implementation, but CodeBLEU wise, it doesn't pick up on that.

**00:23:33 · dòng 201** And so I think something that is worth even thinking about here, because this idea probably seems quite obvious and basic to you guys.

**00:23:41 · dòng 202** And it is.

**00:23:43 · dòng 203** But I think what it also speaks to is that when you do think about coding models, the importance of the model coding like a human versus the model coding a task correctly.

**00:23:53 · dòng 204** When you use Claude Code and Codex, it's worth revisiting that thought from time to time.

**00:23:59 · dòng 205** When you build methods, do you actually care about the code aligning with how a human developer does it, or do you care about it solving the problem?

**00:24:08 · dòng 206** There's not necessarily a really correct situation here.

**00:24:11 · dòng 207** If people use Claude Code, a year ago, one of the complaints then was that Claude was just putting way too many tricep statements into the code.

**00:24:21 · dòng 208** And what happens-- or the hypothesis is that, the folks were doing post training of these models,

**00:24:30 · dòng 209** and the model was very incentivized in RL setting to not make mistakes and to not surface errors.

**00:24:36 · dòng 210** Now the problem with that is that, it's not actually solving the problem, it's just suppressing the errors.

**00:24:42 · dòng 211** So that's an example of, the model's not actually coding like a human, but it is accomplishing the task.

**00:24:48 · dòng 212** But then as we mentioned in the past, if your reward signal is misaligned, or not representative, or allows for some weird edge case or reward hack, you might see some weird behavior.

**00:25:00 · dòng 213** So I think there's this always this pendulum swing of, to what degree do you care about aligning with human code style? Do you want to optimize for readability?

**00:25:08 · dòng 214** And to what degree do you care about the model just solving the problem?

**00:25:12 · dòng 215** And I think there's correct answers in favor of both, but I think this is something that even early on is surfaced here.

**00:25:19 · dòng 216** So anyway, the big paper that put this out there.

**00:25:24 · dòng 217** And this is just for timeline purposes in 2021 from a bunch of OpenAI folks with Mark Chen.

**00:25:31 · dòng 218** And you can probably see some Anthropic folks on there too.

**00:25:34 · dòng 219** They say, all right, we got to just-- we need a new benchmark for coding.

**00:25:39 · dòng 220** If you know your language model history, before Codex was a coding harness, which, that's what it is right now in 2021, Codex actually referred to a coding model that OpenAI had put out.

**00:25:51 · dòng 221** And so HumanEval was the benchmark that came with the release of Codex or GPT 3 at that time.

**00:26:00 · dòng 222** And the idea was that it looks very much like LeetCode. These problems are all quite simple. There's not that many of them.

**00:26:08 · dòng 223** But the big pivot was, OK, we're not going to do CodeBLEU.

**00:26:11 · dòng 224** We're not going to do BLEU score, we're going to do execution. Execution meaning input output pairs.

**00:26:17 · dòng 225** This is what a typical problem looks like. You guys can probably do this.

**00:26:25 · dòng 226** And then beyond just using execution based evaluation,

**00:26:32 · dòng 227** another big thing that they formalized for the coding setting was the parsec metric, which we talked about two to three weeks ago.

**00:26:39 · dòng 228** So you've seen this in your homework assignment.

**00:26:42 · dòng 229** There's a reason why we ask you to run the model on the problem multiple times as opposed to one time.

**00:26:51 · dòng 230** And it's not even because it's an agent. This is more something that just comes from language modeling.

**00:26:57 · dòng 231** So this is observed very early on because of neural methods. So you don't really get this with symbolic methods.

**00:27:05 · dòng 232** It's pretty deterministic.

**00:27:07 · dòng 233** But with these neural methods, they notice, oh, if we run a model and have it generate solutions one time, there's just way too much variance.

**00:27:17 · dòng 234** So we generate 100 solutions, and then we have this nice calculation for pass@k, that gets rid of the effect of ordering on calculating this metric.

**00:27:29 · dòng 235** And we give you a nice order agnostic metric of what's the likelihood, given k rollouts that a model will solve this task correctly?

**00:27:37 · dòng 236** This is where the stat came from.

**00:27:39 · dòng 237** And now, if you read coding ancient papers, you'll see this come up a lot. They report a bunch of performances.

**00:27:45 · dòng 238** This is just five years ago, which I don't know if you guys find it crazy, but I think it's mind blowing that we went from 30%

**00:27:56 · dòng 240** on LeetCode problems that were pretty easy, to now, it's solving like crazy coding things from scratch kind of stuff.

**00:28:04 · dòng 241** So anyway, that's HumanEval.

**00:28:07 · dòng 242** The next thing that happened is coding, it should be interactive, So the next observation

**00:28:14 · dòng 243** that follows this one is HumanEval is still putting the model in this seek to seek setting. Given the problem, just directly generate the solution.

**00:28:23 · dòng 244** Don't worry too much about anything else. This is where the inspiration of like, well, we don't do that.

**00:28:31 · dòng 245** We write the program, and then we run it, and then we see a bunch of errors or segfaults.

**00:28:37 · dòng 246** That's the inspiration that led to, well, what happens-- along with ReAct and more agentic

**00:28:45 · dòng 247** LMS agent stuff emerging-- what happens if we put the model in a loop and give it the right equipment, meaning the tools and the environment and stuff like that, to actually iterate on the code and refine it?

**00:28:56 · dòng 248** So it's a pretty basic idea.

**00:28:57 · dòng 249** But to make it very, very obvious, HumanEval, APPS, MBPP, it's all this setting.

**00:29:04 · dòng 250** You just problem in, code out, run it against a bunch of tests. No interaction.

**00:29:11 · dòng 251** The paper-- this is a little bit of like a self advertisement-- but following ReAct, InterCode was

**00:29:18 · dòng 252** a paper where we ended up taking a bunch of these static or non-multiturn environments.

**00:29:27 · dòng 253** So it includes MBPP, includes HumanEval, includes NL2Bash.

**00:29:33 · dòng 254** And at the time, there was also a very popular coding benchmark called BIRD-SQL.

**00:29:37 · dòng 255** It was just a large-- given the natural language request, can you generate a SQL command that satisfies that command?

**00:29:46 · dòng 256** So the idea behind InterCode was, we're looking at and we're grading models in this very seek to seek setting.

**00:29:56 · dòng 257** Why don't we slap a terminal-- give it a terminal and have it do this ReAct loop on top of it?

**00:30:01 · dòng 258** So before SWE-bench was SWE-bench, and before Terminal-bench was Terminal-bench, there was InterCode.

**00:30:07 · dòng 259** And so pretty straightforward setup. You single turn, you have the initial query. And then this is what we're doing right now.

**00:30:17 · dòng 260** What happens if we put all of this stuff together?

**00:30:20 · dòng 261** Speaking from this personal experience, the trickiness about this project was more about literally just setting up the wiring.

**00:30:29 · dòng 262** I think Harbor and Dockerfile stuff is pretty straightforward and obvious now.

**00:30:35 · dòng 263** But back in the day, literally, you're just trying to figure out how to pipe a GPT call into terminal was not as straightforward as it was today.

**00:30:43 · dòng 264** But I think a lot of the building blocks really got introduced here, which is like you have a ReAct loop, you define the Dockerfile, spin up a Docker container as an environment.

**00:30:51 · dòng 265** Yeah.

**00:30:53 · dòng 266** I would be very interested to know how do you actually reward people for conversation.

**00:31:00 · dòng 267** How do you design this function let's say, for a customer recording or recording one on one.

**00:31:09 · dòng 268** Yeah.

**00:31:10 · dòng 269** To repeat the question, how would you reward a multi-turn conversation? What's the reward signal for this interactive loop?

**00:31:18 · dòng 270** It's a good question.

**00:31:19 · dòng 271** So I think coding today-- this hearkens back to our discussion about the evals and stuff.

**00:31:25 · dòng 272** This is a question about process rewards versus outcome rewards.

**00:31:29 · dòng 273** So outcome rewards would purely just deal with, I don't really care how you develop the solution, as long as your solution is good, then you get reward signal from it.

**00:31:40 · dòng 274** Process reward would be more grounded in this idea of, don't just do it correctly.

**00:31:45 · dòng 275** Don't just get to the correct result, also do it the right way, and you might like grade the trajectory and stuff like that.

**00:31:51 · dòng 276** Within the regime of coding, so far, outcome rewards have just been more popular.

**00:31:58 · dòng 277** Typically, what happens is when people try to inject some sort of process reward, then if you put it under some sort of RL pressure, maybe some weird behaviors start happening.

**00:32:09 · dòng 278** If you say, oh, you should document the code and you give a reward for how many lines of documentation

**00:32:16 · dòng 279** there are under sufficient RL pressure, the model will decide, I'm just going to write you a paragraph and get a lot of reward.

**00:32:24 · dòng 280** So I think it's still a pretty enticing idea for those that believe the model should not only get the right answer,

**00:32:34 · dòng 281** but do it like a human, which is fair in the sense that the code that it writes is more readable and stuff than process rewards could help.

**00:32:43 · dòng 282** But TLDR, I think it's mostly outcome rewards now. Yeah, sure. Sure. Yes.

**00:32:49 · dòng 283** Customer support agents, I would be very interested to know.

**00:32:54 · dòng 284** [INAUDIBLE] Let's say you are responses to questions [INAUDIBLE].

**00:33:04 · dòng 285** And then how would you design rewards for that?

**00:33:07 · dòng 286** If you want to, I think there's a good paper called Tau-Bench-- t-a-u dash bench, that literally is this setting. For that one, they still use outcome rewards.

**00:33:15 · dòng 287** So the idea there is that you just check whether this request was satisfied.

**00:33:21 · dòng 288** And what that means concretely is you look at the databases that the model is supposed to operate against.

**00:33:27 · dòng 289** Let's just say a customer wants to cancel an order or something like that, then you check whether the database representing all the orders reflects that that order ID has a status of canceled.

**00:33:36 · dòng 290** So you can use unit tests to represent a lot of those things.

**00:33:44 · dòng 291** But I think Tau-Bench specifically doesn't introduce any sort of, oh, you have to do it within 10 turns, or oh, you have to be nice to the customer, or stuff like that.

**00:33:54 · dòng 292** I haven't seen that in more popular benchmarks, just because I think people don't like it when the benchmark is too prescriptive of how to get it done.

**00:34:05 · dòng 293** But that would be an example. Cool.

**00:34:07 · dòng 294** Of course.

**00:34:10 · dòng 295** So going back to it, for InterCode, it established a lot of these fundamentals.

**00:34:17 · dòng 296** And the takeaway from here is that we took a bunch of models at the time, and then we compared

**00:34:23 · dòng 297** the multi-turn setting to the single turn/directly generate setting on a bunch of benchmarks.

**00:34:31 · dòng 298** So this is just for InterCode-Bash, which is a bootstrap of like Nl2Bash.

**00:34:39 · dòng 299** And then we compared all of these models and their performance in the single turn setting where it doesn't have access to the terminal.

**00:34:47 · dòng 300** And then try again is just a-- in hindsight, poorly named version of the ReAct setting, which is, hey, we give it an environment where it can iterate on it.

**00:34:59 · dòng 301** The reason we called it, try again, as opposed to ReAct was that in this setting, we would give it some hint of like, oh, we're not going to tell you how your code failed,

**00:35:09 · dòng 302** but we're just going to tell you your solution is incorrect and you need to keep working on it.

**00:35:14 · dòng 303** And so certainly, if you read the paper closely and you want to be a good reviewer too, the problem with this is certainly, that represents a little bit of information leakage.

**00:35:25 · dòng 304** That's unfair.

**00:35:27 · dòng 305** But the numbers speak for themselves in that-- this iteration seemed to help.

**00:35:33 · dòng 306** The really cool thing about this is that, I think at the time, this also revealed, given the gains weren't that significant, between 40% to 60%.

**00:35:42 · dòng 307** It's a lot, but it's not 100%.

**00:35:44 · dòng 308** And so one of the takeaways from this paper was that the models at this time were actually not completely ready for this interactive setting.

**00:35:53 · dòng 309** This is what Carlos was kind of saying the other day about how for SWE-bench, we found that when building the SWE-agent harness, you had to do

**00:36:02 · dòng 310** a lot of this massaging of the prompts and massaging of the observations to make something that was a terminal observation look

**00:36:11 · dòng 311** more conversational because the models were trained as chat models. So that was a little weird phase.

**00:36:16 · dòng 312** But these kind of benchmarks started to expose it and then motivated a lot of the folks at the frontier labs

**00:36:24 · dòng 313** to say, OK, beyond chat dialogue, we should probably train for these kinds of settings too. And then that problem went away.

**00:36:32 · dòng 315** And then this is to show, this chart is pretty early. I think you'll get different examples of this.

**00:36:40 · dòng 316** But I think this is effectively, a very early test time compute chart.

**00:36:44 · dòng 317** The more turns you give a model, or the more compute, the more time, the more test time the model spends on the problem, how much better does performance get?

**00:36:56 · dòng 318** And so for these early models, what we found was that for the weaker models, they all flatline at some point.

**00:37:02 · dòng 319** But GPT 4, that trend was like particularly exciting.

**00:37:07 · dòng 320** This paper came out before GRPO and a lot of this DPO and RL stuff really took off.

**00:37:15 · dòng 321** But when you then read those papers, a lot of the why GRPO even works and why these people got excited about those

**00:37:24 · dòng 322** algorithms in the first place was very much because people looked at these curves and said, it's weird if you roll it out 100 times.

**00:37:32 · dòng 323** And sometimes it solves it, but sometimes it doesn't.

**00:37:35 · dòng 324** Given that there's this discrepancy, could you potentially shift the model weights over time to lean more towards the correct solution?

**00:37:42 · dòng 325** So I think this curve was a very, very early on inspiration for these kinds of things.

**00:37:49 · dòng 326** And then last but not least, so we talked in observation 1 about the grading not being realistic.

**00:37:56 · dòng 327** In observation 2, we talked about the setting not being that realistic.

**00:38:01 · dòng 328** And with observation three, now we're talking about the problems not being that realistic.

**00:38:06 · dòng 329** So this is the joke that, you don't actually use LeetCode day to day.

**00:38:15 · dòng 330** You just pass your merch store exam, and then you have good vibes with the interviewers, and then you get the job. I still wish well that that goes that way for you guys.

**00:38:25 · dòng 331** But certainly, after you do merge sort once, God forbid you have to do it again, because then that probably means you're interviewing again.

**00:38:33 · dòng 332** So this is-- we won't spend too much time on SWE-bench at this point, but this is the lead in for it.

**00:38:40 · dòng 333** We're still looking at LeetCode code completion. It's certainly quite useful and it's quite impressive. But what's the next big jump?

**00:38:49 · dòng 334** And I think this general research question of, the models can do this now, but what about this, really characterizes like how coding evals evolved over time.

**00:39:00 · dòng 335** So it's a simple but pretty powerful question. And so again, for SWE-bench, you guys know exactly what it is.

**00:39:07 · dòng 336** But the segue from HumanEval into SWE-bench was that, what is a realistic setting?

**00:39:13 · dòng 337** At the time, you can imagine, as Ryan and Alex talked about, creating Terminal-bench problems by hand is really difficult.

**00:39:20 · dòng 338** And if anything, that's what motivated all the data vendors that exist now.

**00:39:24 · dòng 339** But while AI for code and especially language models for code existed still more in the academic realm,

**00:39:32 · dòng 340** people still cared about the ability to scale up these tasks as well.

**00:39:37 · dòng 341** So in terms of SWE-bench is a problem, you're familiar with it, but in terms of the motivation, I think I'm just going to reemphasize how

**00:39:45 · dòng 342** with a lot of these problems, if you can find a natural test bed that's amenable to your setting, that's really advantageous.

**00:39:52 · dòng 343** So beyond, oh, we need to make coding tasks more realistic.

**00:39:57 · dòng 344** I think a very meaningful aspect of SWE-bench was, hey, we could either just sit there and have 15 people write a problem a day, and that would probably work.

**00:40:07 · dòng 345** There's nothing wrong with that. That is Terminal-bench. But at the time, it was OK.

**00:40:12 · dòng 346** MMLU, and SuperGLUE, and all these things are like hundreds to thousands of tasks.

**00:40:18 · dòng 347** If we want to sit there and write 1,000 tasks, it's going to take a really, really long time.

**00:40:23 · dòng 348** How can we observe this or find a problem that's not only realistic and difficult, but also scales really, really well.

**00:40:31 · dòng 349** And that was SWE-bench.

**00:40:32 · dòng 350** That was like looking and saying, oh, actually, there's a lot of these issue PR pairs that exist naturally.

**00:40:38 · dòng 351** And we can build an environment for these things, and we can make the model solve a GitHub issue.

**00:40:43 · dòng 352** And so the scalability, I think is something that gets a little bit lost these days just because we've already scaled our model so much.

**00:40:50 · dòng 353** But at the time when models were only millions of parameters, I think this was still a pretty important idea. But anyway, we'll go through this part really quickly.

**00:40:59 · dòng 355** You've seen these diagrams. I won't go through them again.

**00:41:02 · dòng 356** But just as a quick reminder, this is typically what the problem looks like.

**00:41:07 · dòng 357** It is still using that terminal setting from that InterCode put forth.

**00:41:13 · dòng 358** But compared to these-- compared to these function completion tasks, where usually the models just given one Python file, or one

**00:41:23 · dòng 359** Java file, or something like that, now, you have a whole code base.

**00:41:27 · dòng 360** And so something that was fun to see early on here is that, the models look at the code base and they spend 90% of the turn--

**00:41:35 · dòng 361** 90% of an ancient trajectory aimlessly looking around and not finding at all what's necessary.

**00:41:42 · dòng 362** And so I think this idea of, here's a code base.

**00:41:47 · dòng 363** You have to not only solve the bug, but you have to actually localize and find the right files to begin with in the first place.

**00:41:53 · dòng 364** This was a subproblem that wasn't really a thing in the function completion setting.

**00:41:58 · dòng 365** So this is like echoing, like, oh, sweet benches, a long context evaluation that Carlos talked about when they came for the guest lecture.

**00:42:09 · dòng 366** But cool. Anyway, yeah, you guys have seen these charts at this point.

**00:42:13 · dòng 367** The performance was really bad in-- this is September 2023.

**00:42:18 · dòng 368** And then people stopped using SWE-bench verified as of like 2025 when the performance became insanely good.

**00:42:24 · dòng 369** But for a while, it was a really good for tracking performance improvements.

**00:42:30 · dòng 370** Now, we're at this point where we went from function completions without interaction, the models just generating.

**00:42:39 · dòng 371** It's literally like if I asked you here and now, without touching your laptop, write merch store on the board. And you just get one go at it.

**00:42:47 · dòng 372** And that was the setting.

**00:42:48 · dòng 373** And now we've gone from, give the model a laptop, have it actually try to interact.

**00:42:56 · dòng 374** Very, very primitive forms of interaction and have it try to edit the code base and do some more realistic tasks.

**00:43:03 · dòng 375** So evals, the settings, and the problem itself all got more interactive, more realistic, and more difficult.

**00:43:11 · dòng 376** Are there any questions about this before I move on?

**00:43:17 · dòng 377** So next in this ancient section, we're going to hone in a little bit more on that segue

**00:43:24 · dòng 378** there, which is, OK, yes, we have these settings that are interactive, but clearly, the models are not that good at it so far.

**00:43:32 · dòng 379** We saw from InterCode, even from these simple models with these simple problems, most of these models

**00:43:41 · dòng 380** are not actually improving in terms of performance given more iterations. So how do we deal with this?

**00:43:49 · dòng 381** And so around this year is when a lot of investigation into harnesses started.

**00:43:57 · dòng 382** And so 2024 is the year of the coding agent harness-- it's birth.

**00:44:03 · dòng 383** And then 2025, if you look at Darwin Godel machine and Meta-Harness from Stanford, this

**00:44:12 · dòng 384** is when people were like, OK, in 2024, we explored a lot about what a harness should look like and what tools it should have.

**00:44:21 · dòng 385** 2025, it's, what if we point the harness at itself?

**00:44:24 · dòng 386** 2025 was also like, let's generate a lot of traces and then see if the models can learn how to do these problems armed with this harness.

**00:44:33 · dòng 387** So in terms of 2026, now that we're at the year's end and people are very trigger happy about the word RSI,

**00:44:42 · dòng 388** I think a way to potentially think about RSI because a lot of it is based on coding agents.

**00:44:47 · dòng 389** If you don't have a coding agent, you can't really make an argument for RSI.

**00:44:53 · dòng 390** If you really want to trace back where RSI came from, it started from a lot of this harness development

**00:45:00 · dòng 391** stuff of like, OK, starting at the layer that's closest to the evaluation, closest to inference time, can we like recursively make the harness better?

**00:45:10 · dòng 392** And once there was some evidence and confidence in that, then the question was like, OK, can we back propagate? Can we go even before that?

**00:45:19 · dòng 393** Can we intervene at the post train level?

**00:45:21 · dòng 394** And then you see post train bench evaluations for this, data for this starts to emerge.

**00:45:26 · dòng 395** Certainly, it's pretty much pushed all the way back to pre-train right now.

**00:45:31 · dòng 396** If you take deep learning alchemy with Tatsu or if you take 336 with Percy and Tatsu, now the question is, well, can AI do AI research?

**00:45:42 · dòng 397** And that literally just means encoding agent trying to make the harness better, trying to make the post training better, or trying to make the pre-train better.

**00:45:48 · dòng 398** So this is collapsed everything into a three-minute spiel.

**00:45:53 · dòng 399** But this is understanding the significance of coding agent harnesses.

**00:46:00 · dòng 400** So to retell the story properly with SWE-bench as we mentioned a lot, the initial baselines in the paper were not agentic.

**00:46:11 · dòng 401** So we did use the infrastructure from InterCode, but we actually didn't go full InterCode.

**00:46:16 · dòng 402** It was just still a retrieval augmented generation, like a RAG setup. So take the code base.

**00:46:23 · dòng 403** This is what you guys did in homework 1, of building an index and then having the model use that index as a tool

**00:46:31 · dòng 404** to then search over emails, or search over memory, or stuff like that, and then come up with a solution.

**00:46:38 · dòng 405** The thing that's different is that in homework 1, the agent-- it's still an agent. In this case, it's RAG, which is just retrieve.

**00:46:47 · dòng 406** And then the model doesn't actually get to iterate.

**00:46:49 · dòng 407** It's just like, OK, the retrieval is just to identify which files are buggy. And then the generation is to paint the models.

**00:46:58 · dòng 408** Given these files that BM25 identified as being the most relevant to this particular GitHub issue, and the model edits it and produces a patch.

**00:47:10 · dòng 409** So this is a super, super-- it's a very, very simple, straightforward, but very, very weak baseline in hindsight.

**00:47:20 · dòng 410** And so the question at the time was like, all right, well you have InterCode, you have SWE-bench, why don't you just put two and two together and it will work.

**00:47:28 · dòng 412** InterCode showed that it worked.

**00:47:30 · dòng 413** And so the problem that came up for why it didn't work was that, we took InterCode as a setting, but then we put a much more difficult problem into it.

**00:47:42 · dòng 414** And it wasn't just iterating on a file. It's iterating on a whole code base. What are the failure modes that pop up?

**00:47:48 · dòng 415** And this is when you start to see, OK, language models do silly things.

**00:47:52 · dòng 416** If you do rm-rf, technically, that doesn't give you any standard output in the terminal, but the model-- but if you just pass

**00:47:59 · dòng 417** that back without saying anything, the model is going to think it's like a chat dialog, and that the user didn't say anything.

**00:48:05 · dòng 418** I remember one trace from this that I thought was funny was like, this is like ChatGPT 3.5, and the model removed a file.

**00:48:16 · dòng 419** And then the initial version of the agent was just to pipe in the empty output directly.

**00:48:22 · dòng 420** And we saw the model go, oh, the user must be upset at me because they're not saying anything.

**00:48:29 · dòng 421** I should probably make sure I remove it properly this time.

**00:48:33 · dòng 422** And it's just like gaslighting itself into thinking it's not doing a good job.

**00:48:37 · dòng 423** 10 turns later, it's like, oh, my God, I've tried to remove this file 10 times and the user still not saying anything. I've done a terrible job.

**00:48:45 · dòng 424** So it's funny, but I think this is one of those examples.

**00:48:52 · dòng 425** It precursors this idea of, OK, you try the language model in a new setting, you find out it's like not good for some set of reasons.

**00:49:01 · dòng 426** Usually, it's because it doesn't have the right actions or it's not ingesting the observation properly. The harness is almost the first level of defense against this.

**00:49:11 · dòng 427** You use the harness to apply interventions.

**00:49:13 · dòng 428** In that particular case, we realized, OK, we need to make it a little bit more conversational.

**00:49:18 · dòng 429** We need to just say, if the standard output is empty in parentheses, no standard output or something like that.

**00:49:26 · dòng 430** Now, the harness-- so SWE agent as a paper is more about harness.

**00:49:32 · dòng 431** How can you do harness level interventions that enable a model to perform very, very well?

**00:49:38 · dòng 432** And these are things like, OK.

**00:49:41 · dòng 433** Think about it, if you're using terminal at the time to edit a file, the model doesn't have access to a VS Code.

**00:49:49 · dòng 434** So canonically, if you just use the terminal to edit a file, you're going to have to use this command called s-e-d or sed.

**00:49:57 · dòng 435** It's a find and replace command. And it's very, very finicky when it comes to spacing.

**00:50:02 · dòng 436** And so if you just have the terminal setting, it's very difficult for a model to-- A, it's not good at Bash.

**00:50:08 · dòng 437** And B, it's also-- hasn't been trained enough to actually look at long context files, isolate the correct part, and then edit it.

**00:50:16 · dòng 438** And so one of the things that came up was, OK, you need to build a file editor and stuff like that.

**00:50:21 · dòng 439** So again, there's two diagrams that are case studies here.

**00:50:27 · dòng 440** So in this one, it's just showing that beyond needing to provide an edit function-- because if you

**00:50:36 · dòng 441** look at this sed command, basically, you need to use these backslashes to delineate the space. You can't just put a space if you want to replace a space.

**00:50:45 · dòng 442** You have to use a delimiter to identify that. And this syntax was very, very difficult.

**00:50:51 · dòng 443** So the first change was, actually, we need to write this editing tool that's

**00:50:59 · dòng 444** more amenable to how models converse with humans, where it's like, OK, you specify the beginning line and the end

**00:51:05 · dòng 445** line, replace lines 1055 to 1058 with whatever I'm going to put here.

**00:51:13 · dòng 446** The problem that we found with this is that the model is more successful at making edits just because the generation can be

**00:51:19 · dòng 447** formatted more actual lines, but then models get confused about, 1058 to 1058, is this inclusive or exclusive?

**00:51:30 · dòng 448** Is this you're replacing 1058 also? Or it's up to 1058, what happens with the lines afterwards?

**00:51:39 · dòng 449** One was an understanding problem.

**00:51:41 · dòng 450** Two, with the understanding problem you have models then potentially introduce new bugs into the code.

**00:51:49 · dòng 451** And so something on top of this was, OK, we can't just write an edit function.

**00:51:53 · dòng 452** We have to arm the edit function with this automatic Python linter check that is fired off on the file that was just edited.

**00:52:05 · dòng 453** And so this kind of thing would say, OK, if you edited a file and because you were confused about the inclusive exclusivity

**00:52:13 · dòng 454** of the bounds, and you accidentally introduce an extra curly brace or something like that, instead of letting the model edit go through, run the linter

**00:52:22 · dòng 455** and then tell the model, hey, I actually blocked your edit because you would have introduced a bug.

**00:52:27 · dòng 456** The failure mode in this, which is pretty funny, was there's another one of these instances where, if you looked at the trace,

**00:52:34 · dòng 457** I think there was one trajectory I remember with 17 of these closing braces in a row, and it just kept making the same mistake over and over again.

**00:52:44 · dòng 458** And there's some additional examples of this, but for sake of time, I won't go through it.

**00:52:49 · dòng 459** And then another thing that was introduced was memory management.

**00:52:54 · dòng 460** So if you have failures and stuff like that, do you take it out of the trajectory?

**00:53:00 · dòng 461** If the model did an incorrect action, and then let's just say, it recovered from that action, do you

**00:53:06 · dòng 462** keep the mistake and the recovery in context or do you remove it? I think there's arguments to both.

**00:53:12 · dòng 463** Maybe you want to keep these corrections in context because then the model can refer back to it. And oh, I made a mistake there.

**00:53:21 · dòng 464** The counterargument to it is, oh, the model sees this mistake and it's maybe overfitting a bit on, oh, this is the right way to do it.

**00:53:29 · dòng 465** I need to first make a mistake and then correct it. So I think models have gotten way better. This is certainly not an issue anymore.

**00:53:37 · dòng 466** But you guys have played with memory, and you're thinking about multi-agent systems and memory, and memory has gotten a lot more complicated.

**00:53:45 · dòng 467** I think a lot of these design choices come from-- are baked into the harness.

**00:53:51 · dòng 468** SWE-agent makes the performance a lot better.

**00:53:54 · dòng 469** The same model improves from just solving 1.31% of problems-- this is out of 2294 problems-- to 12.47%.

**00:54:09 · dòng 470** And this is a pretty exciting time. This is early 2024. And then Devin came out right before this.

**00:54:16 · dòng 471** And this is when coding agents really, really took off.

**00:54:18 · dòng 472** So I think obviously, the actual case studies themselves, used to be way simpler, but just going forwards,

**00:54:26 · dòng 473** when you guys do your own harnesses or if you want to put out some sort of coding agent competitor,

**00:54:33 · dòng 474** at the end of the day, a lot of these harness design decisions that really make or break how good your harness is.

**00:54:42 · dòng 475** And so here, we do a bunch of ablations that show, oh, if you vary the tooling or if you vary certain different parameters in the tooling,

**00:54:50 · dòng 476** oh, with the edit tool, the performance is a lot better on some subset of the full task.

**00:54:57 · dòng 477** With the file viewer, oh, if you show different amounts of the file, then performance will increase or decrease.

**00:55:06 · dòng 478** So for example for file viewer, I think this is interesting in that, it turns out at the time, there was some sort of Goldilocks number for this.

**00:55:16 · dòng 479** You can't show too little of the file context when you have a cat command or a file viewer command.

**00:55:22 · dòng 480** But let's just say you have 1,000 line file and the model just cats the whole file, it's going to overwhelm itself. So I think something interesting.

**00:55:30 · dòng 481** If you control O and look at your Codex traces, you'll even see a lot of these decisions within the model commands themselves.

**00:55:38 · dòng 482** Sure, it doesn't use these kind of overcomplicated harnesses anymore, but if you even look at how today's models inspect a file, you'll typically see they're not going to cat the whole thing out.

**00:55:48 · dòng 483** Some models will be like, oh, let me look at how many lines are in this file first, by doing WC.

**00:55:54 · dòng 484** Or some models will be like, OK, cat file, pipe head, 100 tail 50, or something like that to examine a specific chunk.

**00:56:05 · dòng 485** And so that is also alluding to this idea that you have a lot of these harness level interventions.

**00:56:14 · dòng 486** But at some point when the model gets really good, even a lot of these design decisions end up in the model's behavior itself when you post train on the harness.

**00:56:25 · dòng 487** I'm writing the paper. The experiment first and then evolution.

**00:56:31 · dòng 488** Then when you have a score, no edits for 0.7.

**00:56:36 · dòng 490** What is the score that to verify if your experiment is good enough?

**00:56:42 · dòng 491** And when the evaluation test need to be not interpreted to your own experiment. Yeah. For sure.

**00:56:50 · dòng 492** For sure.

**00:56:51 · dòng 493** I guess this question is generally just about how do you execute the main results and the ablations properly. No, it's a very good question.

**00:56:57 · dòng 494** So if you guys do papers in the future, definitely do your main results first. That's the main paper.

**00:57:04 · dòng 495** For agent stuff, I would say, you want to run it three to five times to have confidence bounds. It doesn't have to be super small, but people want to know.

**00:57:12 · dòng 496** If I rerun your thing, how much is it going to vary?

**00:57:16 · dòng 497** And then with this particular ablation, we did a smaller subset of the eval set.

**00:57:23 · dòng 498** So in this case, it's literally just because it was too expensive.

**00:57:26 · dòng 499** But you could probably do this now where it's like, you run your ablations where you vary

**00:57:33 · dòng 500** your main results table set up in meaningful ways, but you run against a part of-- or the entire test set.

**00:57:41 · dòng 501** So in this case, it would be, the reason these ablations we carried out them-- we carried them out the way we did

**00:57:49 · dòng 502** was to show the positive effects of all of these harness design decisions that we made.

**00:57:56 · dòng 503** But then also we ran it five times on a subset of 300 tasks to show that the gains are real and they're not just to chance.

**00:58:08 · dòng 504** Great question. Cool.

**00:58:09 · dòng 505** And then of course, the beginnings of agent analysis and harness analysis.

**00:58:16 · dòng 506** You guys are about to do your homework 2 quizzes this week, and for your final projects, if you're doing benchmarks and stuff like that.

**00:58:24 · dòng 507** I think trajectory analysis is quite cool.

**00:58:28 · dòng 508** And especially these days with people caring not just about capabilities but also safety,

**00:58:35 · dòng 509** something that is quite interesting to think about is how do you do like trajectory monitoring at scale. Here, this is pretty tractable.

**00:58:45 · dòng 510** You just have 2000 JSON files, and you can compile Matplotlib things.

**00:58:49 · dòng 511** But if you have evals or RL and you're doing like millions of rollouts a day, how do you think about building systems that can actually monitor those things properly?

**00:59:02 · dòng 512** So anyway, it's a little bit of a digression.

**00:59:04 · dòng 513** But this page is just meant to communicate that a good way to validate that your task is interesting is to really go deep and analyze the trajectory.

**00:59:13 · dòng 514** And if you have more tasks and more rollouts, all the better.

**00:59:16 · dòng 515** You can take a look at all of them and see what the aggregated trends are.

**00:59:20 · dòng 516** And so something nice about this paper was, the model is not just doing random stuff all the time.

**00:59:26 · dòng 517** You can see early on, typically, in the very first turn, it's doing one of two things.

**00:59:33 · dòng 518** Either it's running a search query of OK, given the GitHub issue, I'm going to try to find exactly what the problem is,

**00:59:41 · dòng 519** or it's going to do a create-- create is just a shorthand that we did for touch, which is to create a file.

**00:59:47 · dòng 520** The reason that it did that is that some of the GitHub issues include reproduction code.

**00:59:53 · dòng 521** And so the model takes the code, present it in the GitHub issue, puts it in a new Python file, and tries to run that code to reproduce the problem.

**01:00:03 · dòng 522** So the great thing about trajectories and doing this kind of analysis, I strongly encourage it, is to show that your model is not just doing random things and shooting in the dark.

**01:00:13 · dòng 523** There's actually something structured, something meaningful going on.

**01:00:19 · dòng 524** And then after that, if you look at least I think SWE-bench verified, especially between 2023 and 2026

**01:00:30 · dòng 526** when it was used, does a pretty good job at tracking both the models and the harness innovations that came at this time.

**01:00:37 · dòng 527** So basically, this is a little bit of a speed run through the next couple, but you have both these SWE-agent styled

**01:00:47 · dòng 528** things, which if you remember, this is-- SWE-agent is a setting where it's very much left to the models devices.

**01:00:53 · dòng 529** The model is not told to first reproduce, then do this, then do this. There's no prescribed workflows. It's just like, here's the terminal. Figure it out yourself.

**01:01:01 · dòng 530** If you want to reproduce the bug first, you can reproduce the bug. If you want to run a search query first, you can. There's no restriction there.

**01:01:10 · dòng 531** The opposite of this is a workflow based system.

**01:01:13 · dòng 532** Oh, you are having the model solve this task, but you're telling it, phase one, you should be figuring out what files are problematic.

**01:01:22 · dòng 533** Phase two, whatever.

**01:01:24 · dòng 534** There is a little bit of a debate at the time of which one to proceed towards.

**01:01:29 · dòng 535** I think as the models get better, the agent based systems have become much more popular than the workflow based systems, but they're still interesting to compare.

**01:01:37 · dòng 536** So AutocodeRover was basically the one that came right after SWE-agent, and this was more a workflow based system.

**01:01:45 · dòng 537** So as you can see, the models were-- their approach was OK.

**01:01:49 · dòng 538** The models aren't super capable to decide for themselves what the overarching plan is, but they can do more specific things if I give it the right information.

**01:01:58 · dòng 539** So there's this whole graph of like, oh, we're going to do context retrieval.

**01:02:04 · dòng 540** And then this is basically, taking the SWE-bench baseline-- the RAG baseline, but making the retrieval a lot better,

**01:02:13 · dòng 541** a lot stronger, and then also making the generation a bit more informed, and having a bit of a loop here.

**01:02:20 · dòng 542** So with SWE-bench in the original paper, one detail that you might have caught

**01:02:28 · dòng 543** was that the model's not actually asked to modify the code base, it's actually asked to generate a patch directly.

**01:02:35 · dòng 544** And if you just go in your GitHub repo and you have some uncommitted changes and you do git-diff, and you see all those lines of plus plus,

**01:02:42 · dòng 545** minus minus, whatever, that's what it's asked to generate, which is a pretty tricky format. So they applied some interventions there.

**01:02:50 · dòng 546** Of course, the SWE agent, the model's not generating a patch like we just do git-diff for. Or you just take the whole code base.

**01:02:59 · dòng 547** So that's one workflow oriented approach. OpenHand soon came out after and was very, very SWE-agent-esque.

**01:03:07 · dòng 548** I think a lot of the stuff that OpenHands did very well was to show that there's a whole infrastructure ecosystem that you can build out.

**01:03:15 · dòng 549** SWE-agent is like, all right, we're just keeping it simple. Here's a harness. This is just the ReAct loop operationalized in the terminal.

**01:03:24 · dòng 550** OpenHands did a lot of plumbing to say, oh, actually, you can plug-in this tool, plug-in a web browsing tool, plug-in an image inspection tool.

**01:03:35 · dòng 551** And then this is a symbiosis between the harnesses being given different tools or oh, you find out

**01:03:42 · dòng 552** if you give this kind of tool, the model actually can do this kind of thing.

**01:03:46 · dòng 553** Oh, the model can actually inspect images if you give it like an image view or a tool.

**01:03:50 · dòng 554** And then a lot of these capabilities went very hand in hand with then motivating benchmarks that go beyond the scope of original SWE-bench.

**01:03:58 · dòng 555** So SWE-bench multimodal was like the GitHub issue actually is just an image or a video.

**01:04:04 · dòng 556** Assuming the model has the right tooling to actually then look at those visual components. Can it actually understand and solve visual bugs?

**01:04:11 · dòng 557** And so OpenHands did a good job of building out the harness really showing what you can do at this layer.

**01:04:20 · dòng 558** And then also, by virtue of that, starting to show that coding agents are actually just generalist agents.

**01:04:27 · dòng 559** They're not just for SWE-bench.

**01:04:29 · dòng 560** You can accomplish-- you can bootstrap a lot of different kinds of benchmarks into the terminal setting.

**01:04:37 · dòng 561** And you can accomplish those tasks with this coding agent framework.

**01:04:41 · dòng 562** So this hinted at this idea that, it's not just solving LeetCode problems or GitHub issues.

**01:04:49 · dòng 563** The implications here are a lot more vast.

**01:04:52 · dòng 564** And I think that idea has very much played out over the last two years. And then Agentless is another pretty neat one.

**01:05:00 · dòng 565** I think, if you had to rewind about a workflow based approach, I would choose Agentless. I think they do a lot of cool stuff.

**01:05:08 · dòng 566** This is from a group at UIUC led by Professor like Lingming Zhang, and they do-- they've done a lot of PL work in the past.

**01:05:16 · dòng 567** So with this paper, beyond the workflow stuff, it's very interesting to see how they incorporated more traditional PL and SWE techniques.

**01:05:27 · dòng 568** In here, it's like, OK, it's not just retrieval with a sparse BM25 retriever-- like a dense retriever, what if you leveraged a code base graph.

**01:05:37 · dòng 569** Or what if you leveraged like an AST.

**01:05:40 · dòng 570** For example, what if you ran a language server and you were able to build a whole graph of your code base and understand the relationships between all

**01:05:48 · dòng 571** the classes, and the functions, and which things call which things, and callee and caller relationships, does that graph as context allow the model to solve the problem more easily?

**01:05:59 · dòng 572** The answer is, yes. I think Agentless gets really good performance.

**01:06:02 · dòng 573** For a long time, when OpenAI was doing their reasoning models, they wouldn't use SWE agent or these more agentic harnesses.

**01:06:10 · dòng 574** They would actually use these workflow-oriented approaches that constrained the problem solving space to be a little bit more defined.

**01:06:19 · dòng 575** Again, in general, I think it's a little bit faded away in favor of more hands off harnesses like SWE agent.

**01:06:27 · dòng 576** But there's a lot of really, really cool ideas that they inject in that paper. And then beyond this, then SWE search.

**01:06:36 · dòng 577** And then if you look at a paper from Azalia, and some of the folks at Stanford like Jordan Juravsky, and Bradley Brown, they talk about code monkeys.

**01:06:46 · dòng 578** And this idea of, well, pass@k shows us that if we do 100 rollouts, then the model will solve one of them.

**01:06:55 · dòng 579** Well, why don't we just do this at inference time where the model literally just like does 100 rollouts at inference time and then picks between them.

**01:07:03 · dòng 580** So it's like, OK, the models solve it at least once.

**01:07:07 · dòng 581** Let's just see if we can add a step or a phase to our agent harness where it generates all 100 rollouts,

**01:07:14 · dòng 582** and then it picks the correct solution between the two to improve performance. Does that make sense? Did I lose anybody?

**01:07:22 · dòng 583** And so SWE-search and CodeMonkeys. If you read those papers, it's more like this.

**01:07:27 · dòng 584** And then these papers really show that, oh, you can get the more test time compute and the more tokens you throw at the problem, the better the performance gets.

**01:07:37 · dòng 585** That leans very well into, hey, why don't we try to do post-training on these kinds of things.

**01:07:44 · dòng 586** And then last but not least, to end this section with two more slides before we do a final run of evals

**01:07:52 · dòng 587** today is that there is a little bit of like return to turn to simplicity in the past one or two years.

**01:07:58 · dòng 588** So I think this happened because you have a lot of these complicated harnesses and they expose different tools.

**01:08:05 · dòng 589** And a lot of the concern at the time was, oh, if you have this harness with this set of tools,

**01:08:12 · dòng 590** and this set of prompts, and this type of customization, is it potentially too overfit or over-catered for a Claude model versus a GPT model?

**01:08:23 · dòng 591** Now, this is more on the application facing side.

**01:08:26 · dòng 592** Underneath the hood, I think what happened is that within a lot of these frontier labs, they decided, oh, hey, at the end of the day,

**01:08:35 · dòng 593** we probably just need a model that's robust and works well with anybody's harnesses.

**01:08:41 · dòng 594** If you look at the business model today, a lot of these things are, bring your own harness.

**01:08:46 · dòng 595** Our model can do well whether you connect it to OpenCode, or Pi, or Claude Code, or Gemini CLI, or Quan CLI, it doesn't matter.

**01:08:55 · dòng 596** The model can do very, very well.

**01:08:57 · dòng 597** And so the trend that happened was then you see these models and they're doing rollouts on SWE-bench problems, and they're throwing it into a post-training loop where it's like solving the problem.

**01:09:08 · dòng 598** But then on top of that, they're also post training the model to solve that problem using a bunch of different harnesses.

**01:09:15 · dòng 599** So it's not just OpenAI as fine tuning just on Codex, it's OpenAI is fine-tuning, or RLing, using Codex as a harness,

**01:09:26 · dòng 600** using SWE-agent as a harness, using open code, using any popular-- I don't know-- Devin or Cognition as a harness.

**01:09:34 · dòng 601** And so there's a lot of coverage that you get.

**01:09:37 · dòng 602** And then if you think about it, at a more conceptual level, you can make the argument that, yeah, by the model solving the same problem with different sets of tooling, it just becomes better at solving that problem too.

**01:09:48 · dòng 603** I think the effect of this is then the model is almost like consuming the harness.

**01:09:53 · dòng 604** And I think this is a theme that you might see continues to appear over time, which is the harness is almost a stopgap for something that the model doesn't do well.

**01:10:05 · dòng 605** But then when you do enough post-training, all of those sort of stopgaps and issue, you can back-prop them into then the model being very good at it.

**01:10:14 · dòng 606** So now, the model doesn't have SED issues. It doesn't have, doing silly cat issues. It's not really reliant on the harness anymore.

**01:10:21 · dòng 607** Then the Dionysian swing is that, you went from very complicated harnesses that are really babying and really guard railing the models, to now, the models are very robust to these simple errors.

**01:10:34 · dòng 608** You can actually afford to just make the harnesses simpler now.

**01:10:37 · dòng 609** So if you poke under the hood, or like Claude Code earlier this year, there is-- I won't say whether I encourage this or not.

**01:10:46 · dòng 610** But technically, it was Open-Source due to some sort of vulnerability. I don't know if Open-Source is the right word. The software was leaked or something like that.

**01:10:55 · dòng 611** If you actually go and dive into that code, you'll see the ReAct loop for Claude Code is actually really, really simple.

**01:11:02 · dòng 612** Most of that code base is more like the plugins, and the rewind action, and all like the slash, whatever things that the user would want to do.

**01:11:12 · dòng 613** If you actually look at the harness, meaning, the tools, and the looping, and the memory management, or whatever, with the exception of some compaction, it's actually quite simple.

**01:11:21 · dòng 614** And so I think what this communicates is that at least within the regime of coding agents, you see this return to, no more crazy toolkit of 50 different tools that we need.

**01:11:33 · dòng 615** As long as the model can write bash actions and have access to the internet, that's pretty much all it needs to operate.

**01:11:41 · dòng 616** So mini-SWE-agent, which is a direct descendant of SWE-agent represents this.

**01:11:48 · dòng 617** SWE-agent at some point was hundreds of thousands of lines of code. Mini-SWE-agent says, OK, we're not doing this anymore.

**01:11:55 · dòng 618** Let's just do a harness that's super simple, super customizable.

**01:11:59 · dòng 619** But really, the selling point is that it's literally just 100 lines.

**01:12:04 · dòng 620** And so if you look mini-SWE-agent is used by a lot of benchmarks these days.

**01:12:09 · dòng 621** But this just communicates harnesses maybe don't need to be that complicated anymore.

**01:12:14 · dòng 622** And to that point, a live-SWE-agent which builds on mini-SWE-agent basically uses mini-SWE-agent

**01:12:21 · dòng 623** and runs a model on SWE-bench with this additional line in the prompt saying that, hey, if you find that while you're

**01:12:31 · dòng 624** solving the problem, you would benefit from any sort of tools-- tools, meaning, hey, you're repeating like a lot of actions, why don't you just write a script that

**01:12:39 · dòng 625** does like five turns worth of work in one turn-- then you should create it. That's what's called live-SWE-agent.

**01:12:46 · dòng 626** And it's synthesizing its own tools on the fly. And the performance is even better than mini-SWE-agent.

**01:12:52 · dòng 627** So this is suggesting that not only do you get away with having a pretty simplistic harness, maybe

**01:12:59 · dòng 628** you don't really need human inductive bias in terms of building out your tools, or building out your harnesses.

**01:13:07 · dòng 629** You can just let the model do it in a way that is-- the model can take care of it.

**01:13:12 · dòng 630** And of course, live-SWE-agent-- we won't mention it here-- but this also led nicely to the Meta-Harness stuff, and the recursive improvement stuff at the harness level.

**01:13:25 · dòng 631** This is like-- and then the outcome of all of this was that a bunch of companies released a lot of-- coding agent companies came out of the woodworks.

**01:13:34 · dòng 632** SWE-bench went from 2%, to 90%-- 98% as of the Opus 5.5 model card.

**01:13:43 · dòng 633** And the basic GitHub issue as a task setting is borderline solved at this point.

**01:13:53 · dòng 634** And then the agent systems are super impressive.

**01:13:58 · dòng 636** So with the last five minutes, I'll do like a pretty quick round robin of, this is more using examples, but just to end on the note of,

**01:14:07 · dòng 637** you might be thinking to yourself, OK, well, this seems pretty cool.

**01:14:11 · dòng 638** Is there even any space to do a coding evaluation at this point, or an evaluation for coding agents? And the answer I would say is, yes.

**01:14:20 · dòng 639** I do think the problems are much more difficult to come up with now just because they're superhuman in many ways.

**01:14:26 · dòng 640** But there's plenty of empirical evidence to show that people are thinking about these things and putting out good works.

**01:14:34 · dòng 641** So this diagram, I like, because it just shows you the timeline of different evals, and when they were reported on model cards.

**01:14:43 · dòng 642** And the point of this is to show that building a good eval is important.

**01:14:47 · dòng 643** And so if you're really trying to break into working on AI and being very, very close to the frontier on these things, building an eval is a really, really good place to start.

**01:14:59 · dòng 644** And so as you can see, even now, this doesn't even include Termnal-Bench 4, it doesn't include DeepSuite,

**01:15:06 · dòng 645** doesn't include all these things that got reported this year and still get reported. So SWE-bench led to a whole lineage of things.

**01:15:15 · dòng 646** Different languages, different multimodal.

**01:15:18 · dòng 647** People looked at SWE-bench science, a live version contamination free version of SWE-bench where you like only take the problems

**01:15:26 · dòng 648** from the last month that definitely aren't in the models pre-trained data.

**01:15:31 · dòng 649** And then Terminal-bench is obviously, excellent as a benchmark.

**01:15:36 · dòng 650** I think Terminal-bench did a really excellent job of versioning.

**01:15:39 · dòng 651** Introducing this concept of benchmarks are living and you need to plug up the holes of different reward hacks or different problems with these tasks.

**01:15:51 · dòng 652** Terminal-bench of course, takes like a very hand-curated approach.

**01:15:54 · dòng 653** And so in the past year and a half that it's been around, I think it actually has been quite viable.

**01:16:01 · dòng 654** It's maybe a little bit debatable to what degree handwriting problems is still the future.

**01:16:06 · dòng 655** But I think even Terminal-bench nowadays, it's more about co-designing tasks with AI rather than just humans writing them from the ground up.

**01:16:18 · dòng 656** So that's worth thinking about. I think something also very cool.

**01:16:23 · dòng 657** I would encourage you to look at 1, and then 2.1, and 4.0, and look at the lineage of the problems. Because the problems are very different.

**01:16:32 · dòng 658** One started off as-- if you look at the original paper in 1, they have a nice table. It's 60% of the problems are software engineering problems.

**01:16:42 · dòng 659** So there's a big SWE-bench subset in there.

**01:16:44 · dòng 660** If you look at 2 and then 4, what happens is that these problems are becoming less about just like software for the sake of better software, and more about, can models wrangle really big artifacts?

**01:16:56 · dòng 661** So I think an observation of 4, which I think is potentially a good thesis to chew on is, don't think about evals as still in the regime of like, oh, my code is broken.

**01:17:08 · dòng 662** Can the model make it not break and resolve unit tests?

**01:17:13 · dòng 663** I think it's much more interesting to think, hey, is there a route from code to an artifact? Like for example, could you code a movie?

**01:17:21 · dòng 664** I think you could can use Blender, and Three.js, and you could have a model write a movie from scratch. You could have a model paint from scratch.

**01:17:30 · dòng 665** You could have a model create a Mac App from scratch.

**01:17:33 · dòng 666** And so there's a lot of-- any artifact that exists digitally, as long as you can hook it up to code at some point, then you potentially have an eval there.

**01:17:42 · dòng 667** The code is simply just the action space to accomplish that task.

**01:17:46 · dòng 668** So the reason I make this point is if you look at Terminal-bench 4 compared to 1, there's basically no more like, oh, software for the sake of better software.

**01:17:57 · dòng 669** It's all about, can the model create crazy artifacts, really cool stuff. Can it do a big post train run and edit things in between?

**01:18:05 · dòng 670** Can it take this-- can it write Ruby from scratch or something like that?

**01:18:12 · dòng 671** Can it build this game from this large PRD and then run like a tournament of different models against it?

**01:18:19 · dòng 672** And so this lineage, it's tracked very well, how the nature of problems have changed.

**01:18:28 · dòng 673** It went from code for the sake of better code to anything that can be accomplished with code as a task.

**01:18:36 · dòng 674** To close things up, you have MLE-bench, PaperBench, PostTrainBench.

**01:18:41 · dòng 675** Really, I think in some ways, RSI is just getting models to do AI research tasks.

**01:18:49 · dòng 676** So if the word kind of sounds very scary and fluffy, it's really just, can models do a pre-training run properly?

**01:18:55 · dòng 677** Can they do algorithm or data edits that lead to lower loss?

**01:18:59 · dòng 678** Or for post training, can it improve Qwen on MATH-500 or something like that.

**01:19:05 · dòng 679** So this is another regime, if you want to think about that and you have access to some GPUs. I personally really like the coding from scratch regime.

**01:19:15 · dòng 680** There's this whole lineage of projects now like Commit0 in 2024, NL2Repo in 2025, ProgramBench in 2026,

**01:19:23 · dòng 681** where the idea is at increasing levels of difficulty, can a model write a code base from scratch? The original motivation is, can we benchmark Vibe coding?

**01:19:32 · dòng 682** I think now, it's got into the point where it's like, hey, ProgramBench insinuates that models can maybe just create big artifacts.

**01:19:44 · dòng 683** It's not just, oh, can it reimplement SymPy or something anymore?

**01:19:50 · dòng 684** Can it code this thing as long as it's representable in code.

**01:19:55 · dòng 685** The more far fetched ideas like videos, or movies, or scripts, or something like that.

**01:20:04 · dòng 686** So coding from scratch, cybersecurity ties in very well with safety if you want to play with cybersecurity.

**01:20:12 · dòng 687** I think the thing I like about cybersecurity is that there is this competitive component to it.

**01:20:18 · dòng 688** So as opposed to these unit test metrics, you could have a cybersecurity eval where it's more about models red teaming.

**01:20:25 · dòng 689** Like someone's maintaining a website, the aggressor is trying to DDoS the website or something like that, and you have the models go at it.

**01:20:33 · dòng 690** And I think the competitive evals, as we talked about a couple weeks ago, at this point, a nice quality of competitive evals is that they saturate much, much less quickly.

**01:20:45 · dòng 691** And I think cybersecurity has some elements there.

**01:20:48 · dòng 692** And then last but not least, I think one thing that my colleague did-- this is still Killian's paper-- which is SWE-sweep

**01:20:55 · dòng 693** is this idea of proactivity, which I think is-- so for SWE-sweep, it's basically SWE-bench, but the problems have been vetted such

**01:21:04 · dòng 694** that you could meaningfully expect a model to be able to identify the problem without being given the problem statement.

**01:21:11 · dòng 695** So the model has to go and look for the problems in the code base.

**01:21:15 · dòng 696** So I think, we're still in this regime of people having to prompt the model, hey, do this, do this, do this.

**01:21:23 · dòng 697** And it's like you're nudging a thing forward.

**01:21:27 · dòng 698** It's like a workhorse, but you have to keep track of the workhorse, and make sure it keeps moving forward.

**01:21:32 · dòng 699** I think an interesting question is, can you build meaningfully motivated, proactive evaluations, where the model, as part of the problem formulation, also has to decide on what to fix in the first place?

**01:21:45 · dòng 700** Just to summarize today's lecture,

**01:21:53 · dòng 701** a lot has happened in the past like 70 years, with a huge inflection point within the past four to five years.

**01:22:02 · dòng 702** And so at this point now, hopefully, you have a good understanding of where we've come from and what the latest things are.

**01:22:09 · dòng 703** I think there's a lot of general concern about, what is there left for us to do? But I'll end on a more optimistic note.

**01:22:17 · dòng 704** I think in terms of evals, and agents, and building models, there's still things to do in the near term. Cool. Thanks, everybody.
