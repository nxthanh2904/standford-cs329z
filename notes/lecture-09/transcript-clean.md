# Transcript tách định dạng — lecture-09

Giữ nguyên lời ASR, chưa nghe/hiệu đính audio; dòng là số dòng raw từ 1. Bỏ nhãn thời gian lặp và dòng giao diện.

**00:00 · dòng 4** Today's lecture is on optimization,

**00:08 · dòng 5** and I'm very excited to give this lecture because if you recall a few weeks ago when I was presenting on DSPy, I mentioned that optimization is the part of DSPy that I worked on most closely.

**00:19 · dòng 6** So I'd say I have a good background knowledge on some of this optimization stuff, and I'm looking forward to teaching it today.

**00:26 · dòng 7** Let's start with some announcements really quick. So first of all, guest lecture next Monday. And so, that will be on Terminal-Bench.

**00:34 · dòng 8** So please be sure to come.

**00:36 · dòng 9** I think we'll have two speakers, and it should be a really, really engaging talk.

**00:40 · dòng 10** So I actually have a fun story while I was preparing this lecture, where I got to feel the AGI a little bit.

**00:45 · dòng 11** I have some slides you'll notice that come from a talk that I gave for one of the papers that I'm presenting, but the format was completely different.

**00:53 · dòng 12** And so I was like, oh, I was talking to D, and I was like, do you think it's OK that the format is going to change mid presentation? And she's like, why don't you just give this to Codex?

**01:01 · dòng 13** So Codex went and reverse engineered.

**01:03 · dòng 14** I do my presentations in Keynote, so Codex went in reverse engineered how Keynote stores the data for your presentations

**01:12 · dòng 15** and wrote code that was able to convert it to the format of slides that we use for this class. So you can keep an eye out and see if you notice.

**01:19 · dòng 16** But I guess it was very impressive to me that Codex was able to reverse engineer Keynote's file structure. Anyway, let's get started.

**01:27 · dòng 17** So we're going to start with a quick poll. This is an interactive activity.

**01:32 · dòng 18** There is a correct answer, but no shame if you get the wrong answer, because this is the point of the activity.

**01:37 · dòng 19** So the poll is going to be, which prompt is the best for PaLM 2-L Instruction Tuned. So this is an old Google model.

**01:45 · dòng 20** I specified the model just in case that updates your belief on which prompt is the best, because it is model specific. But we have three options here.

**01:53 · dòng 21** We have, let's think step by step as a suffix to a math problem, and then you give it and try to have it solve the math problem

**02:01 · dòng 22** We have, take a deep breath and work on this problem step by step.

**02:05 · dòng 23** And we have, let's combine our numerical command in clear thinking to quickly and accurately decipher the answer. So let's do a show of hands.

**02:12 · dòng 24** And again, there is a correct answer, but there's going to be no shame if you get it wrong.

**02:16 · dòng 25** So raise your hand if you think it's A. All right, we got maybe roughly a third of the class.

**02:23 · dòng 26** How about raise your hand if you think it's B. OK, this is pretty even. I'd say maybe another third. And then how about C? Who thinks it's C?

**02:31 · dòng 27** And obviously that should be a third, too. So good. I'm glad everyone participated. We summed to one. The correct answer is actually the second one.

**02:40 · dòng 28** Take a deep breath and work on this problem step-by-step, which I think was probably a bit unintuitive.

**02:45 · dòng 29** I know some of you did get it correct, but there isn't really a clear reason why you'd expect this prompt to be better than another.

**02:53 · dòng 30** Now, we'll talk a little bit about how prompt engineering is changing because models are getting better, but I think the interesting motivation here

**03:00 · dòng 31** is you wouldn't really know a priori that one prompt is going to be better than another.

**03:04 · dòng 32** So what we have to do is set up evals and run these prompts and see which one actually works the best. And this is the whole idea of optimization.

**03:12 · dòng 33** So optimization enables us to specify intent through data and evals, which allow us to improve our system.

**03:19 · dòng 34** And this is opposed to how you would normally specify intent through-- actually, how you build the system or how you write up prompts for different components in your system.

**03:29 · dòng 35** And today, we're going to break down common optimization algorithms and when to use each of them.

**03:34 · dòng 36** So the learning objectives for today are to identify when to use optimization for AI systems,

**03:41 · dòng 37** describe various common contexts and weight optimization algorithms, and differentiate times to use each optimization strategy.

**03:49 · dòng 38** So the way we're going to go about this, here's our lecture overview for today.

**03:53 · dòng 39** We're going to start with a brief section about what conditions do you need to optimize an AI system.

**03:58 · dòng 40** Then we'll talk about context optimization for a bulk of the class and weight optimization.

**04:03 · dòng 41** So different prompt optimization algorithms and then different RL and distillation algorithms. Then we will talk about optimization with agents.

**04:13 · dòng 42** So using agents as your engine for optimization.

**04:16 · dòng 43** And then finally, we'll have a brief discussion of which strategy should you use in practice depending on your situation.

**04:22 · dòng 44** So any questions before we dive into the conditions for optimization?

**04:26 · dòng 45** Cool. Oh, yeah. No questions. So then, first, conditions for optimization.

**04:34 · dòng 47** So I'm going to pull up a slide that we have talked about before, which is these three pillars of AI systems. And so we have the data.

**04:42 · dòng 48** You'll remember this from the frameworks lecture potentially. Data, rollouts, demonstrations, human feedback. This is all the data that can power our system.

**04:50 · dòng 49** We have the system which is actually the language model or workflow or the agent.

**04:54 · dòng 50** And then we have a metric or evaluation benchmark where we measure things like pass rate, exact match, LLM judge, or things like cost and latency.

**05:03 · dòng 51** And so if we have all of these things, these are the necessary components to optimize an AI system. You need all three.

**05:10 · dòng 52** You need to first build your system, collect data that you're going to use to optimize the system, and have some way of measuring the impact of your optimization.

**05:18 · dòng 53** I think a question that comes up a lot, especially when I talk about some of the prompt optimization work I've done in the past, is like, is context optimization necessary today?

**05:28 · dòng 54** I think it's a good question.

**05:30 · dòng 55** So the questions as it's usually asked is like, do we really need to fiddle with prompts anymore, or aren't models just going to get better with scale?

**05:39 · dòng 56** I think the answer to these questions is actually less about fiddling with prompts. So no, maybe we don't need to fiddle with prompts.

**05:45 · dòng 57** And yes, models are going to get better with scale, but context optimization is actually about more than prompt optimization.

**05:52 · dòng 58** So I know that my motivating example a second ago was telling the language model to breathe, but we're going to talk about some more serious cases in a bit.

**06:00 · dòng 59** But really, the reason you want to use a context optimization is that it's useful for last mile adaptation. So what do I mean by that?

**06:07 · dòng 60** Well, the companies are going to get the model to be as good as they can at every general task.

**06:14 · dòng 61** But at the end of the day, when you're building a system that has to fit a specific purpose and solve a specific problem, there's this last little bit of adaptation

**06:22 · dòng 62** that needs to happen to make the model really good at exactly what you're trying to do.

**06:26 · dòng 63** And the way you can actually do this last mile adaptation, there's several ways. I mean, we'll talk about context and weights.

**06:33 · dòng 64** I mean, you could really, really design your system very, very carefully, specify every single bit of your intent

**06:39 · dòng 65** in the prompt or other components of the system to make this happen. And that's one way to do last mile adaptation.

**06:47 · dòng 66** But another way to do last mile adaptation is that you can set up an eval and say, if I can score 100% on this, I will feel that my system really

**06:55 · dòng 67** understands what I'm trying to accomplish, and then you can optimize your system to score well on the eval.

**07:01 · dòng 68** So I think this is a reason why you'd want to use context optimization.

**07:04 · dòng 69** Prompt optimization, I'm calling it context optimization, because I do think prompt optimization calls to mind things like fiddling with the exact wording of things, and that is less necessary with language models today.

**07:15 · dòng 70** They're getting very, very good.

**07:16 · dòng 71** But context optimization, I believe, is something that's here to stay. So any questions about, is this necessary?

**07:27 · dòng 72** Nice. Then, let's talk about when to optimize.

**07:30 · dòng 74** So you should optimize when you have data and evals for your particular domain.

**07:35 · dòng 75** And the examples and feedback can communicate the requirements that would otherwise be difficult to specify in the prompt or the way you've architected the system.

**07:43 · dòng 76** So I think an example that you might recall is we had the email parsing instance where we were trying

**07:51 · dòng 77** to get the date and time of calendar events from emails so we could add them to our calendar.

**07:56 · dòng 78** And I think something that was nice about that is we were able to write a very simple prompt, like extract the date and time, but there was more in our intent than was specified in what we actually wrote there.

**08:08 · dòng 79** For system purposes, we cared that it was using whatever ISO compliant date format that we could parse to actually run this and run it on-- and then send it off to the calendar app.

**08:18 · dòng 80** And we cared that if there were multiple events, that was handled somehow.

**08:23 · dòng 81** And there was ways that we were not writing this into our exact specification.

**08:28 · dòng 82** So this is an instance of where context optimization can be useful, because we can learn the underlying hidden parts of your intent and put that into the system.

**08:36 · dòng 83** So sometimes proper evals convey your intent better than you could actually have written, and then you can tune the system to fit these evals.

**08:47 · dòng 84** And then if the system has many complex components that are difficult to tune manually, it's also a reason to use automatic optimization.

**08:55 · dòng 85** And so, what are some of the benefits of optimization? The system appreciates greater reliability.

**09:01 · dòng 86** So if you can optimize your system on some evals, you might be able to-- one of the metrics you can optimize for is reliability and making sure that your system behaves the same way every time.

**09:12 · dòng 87** Domain adaptation, we've kind of already talked about this, but you can specialize your system. Lower cost and latency.

**09:18 · dòng 88** This is in particular something that you could see with-- I think, actually, back to that email example, we showed that you could use a larger model and then have a smaller model perform just as well.

**09:28 · dòng 89** So you're saving money.

**09:30 · dòng 90** Or we'll talk about wait distillation in a bit, but this is another strategy where you have a larger model that's your teacher, and you try to distill it into a smaller model for cost savings or efficiency.

**09:41 · dòng 91** The other benefit you get is learning from experience. So over time, the system can evolve.

**09:45 · dòng 92** And adaptability, so as underlying things change, let's say, we build our whole calendar tracking application

**09:53 · dòng 93** with GPT 5.4, and then GPT 6.1 comes out next, or someday GPT 7 is going to come out.

**10:02 · dòng 94** And we care that our system still works with the new models, then we can reoptimize the system.

**10:07 · dòng 95** If we've set up good evals, we can reoptimize when a new model comes out.

**10:10 · dòng 96** And ideally, we're just getting the best performance we can at every generation. So any questions about the conditions for when to optimize?

**10:19 · dòng 97** Otherwise, we'll jump into some context optimization algorithms. Cool? All right.

**10:27 · dòng 99** Let's talk, first, about-- so I'm going to break context optimization into a few key approaches.

**10:34 · dòng 100** The first one we're going to talk about is fewshot optimization.

**10:38 · dòng 101** So to recall what fewshot prompting is, so this is somewhat classic work at this point

**10:46 · dòng 102** when some of the original GPT models were coming out, there's this paper that large language models are fewshot learners. And what does that mean?

**10:53 · dòng 103** Well, you can give several examples of how to solve your task in a prompt, and this will help the model get better at solving your prompt or following your prompt.

**11:03 · dòng 104** So in addition to a task description, such as translate English to French, you can show a few examples of your task.

**11:10 · dòng 105** And you don't have to update the weights, but the model will learn from these examples.

**11:14 · dòng 106** So we have sea otter to-- well, I don't actually speak French, but I'm assuming this is like, loutre de mer or something like that.

**11:21 · dòng 107** I don't know if that was correct pronunciation. Apologies if you do speak French. So we do have all of these examples.

**11:30 · dòng 108** And then, ideally, when we give a new example, the model will be better at understanding what we're trying to do here.

**11:35 · dòng 109** And so the first paper I want to talk about for fewshot optimization, just to motivate some of the methods, but I don't know if this is strictly necessary anymore, is fantastically ordered prompts and where to find them.

**11:48 · dòng 110** So this was a paper in 2022. It won some awards. It was a very, very well received paper.

**11:54 · dòng 111** The idea was the authors had found this problem, which is when you have fewshot examples that you want to put in the prompt, the ordering-- the model is actually very sensitive to the ordering that you put it in.

**12:04 · dòng 112** And so they wanted to find, what is the best fantastically ordered prompt, and how do you find that?

**12:11 · dòng 113** So the way that they set up this task here, is this is like a sentiment classification task.

**12:19 · dòng 114** And so they have these movie reviews.

**12:22 · dòng 115** And so it has an example here, has a way of seeping into your consciousness, which comes from a positive movie review.

**12:30 · dòng 116** And so they have all of these train examples, and they want to try to permute the order, put it through the pre-trained language model

**12:39 · dòng 117** and then have the language model classify what sentiment came from the text.

**12:45 · dòng 118** And so the main idea behind the motivation, and this remains true of other fewshot optimization strategies, although less of them are about optimizing the order of these days.

**12:54 · dòng 119** But the idea is actually try a bunch of prompt orderings.

**12:58 · dòng 120** In this case, orderings, but in other cases, just try a bunch of prompts on the train set and measure how this changes labels on the probing set.

**13:06 · dòng 121** So in this paper, they call it a probing set. We'll also call it like a devset.

**13:11 · dòng 122** And then what they do in this paper, it's not something that all papers do is they ignore the ground truth labels on the probing set.

**13:18 · dòng 123** And they're actually just trying to optimize statistics about the way that the probing set is parsed. So let me just make sure that this setting makes sense.

**13:26 · dòng 124** We have examples like this.

**13:27 · dòng 125** We're going to put them all in the prompt in various different orders.

**13:30 · dòng 126** We're going to run it on a probing set where we just give one example at a time and have the model produce sentiment. And so we have things like, the ending is universally panned 0.

**13:39 · dòng 127** So the model classified that as negative sentiment.

**13:42 · dòng 128** Features multiple endings, one, that's positive sentiment, and so on. And so we have our whole probing set.

**13:47 · dòng 129** And then I'm going to break down what these equations actually are showing.

**13:51 · dòng 130** But any questions about what the method is here of permuting the order and then running it on a probing set?

**14:00 · dòng 131** Cool. So then, here is what the global entropy is measuring.

**14:06 · dòng 133** So the actual math behind it, I'm not going to assume you understand or not, but I'm going to show you an example.

**14:15 · dòng 134** So this is an example of a sequence from the probing set that would get high global entropy.

**14:21 · dòng 135** Because the entropy is measuring something about the compressibility of the distribution, and so we say the ending is universally panned, get a 0.

**14:29 · dòng 136** Features multiple endings, we get a 1. Hard to sit through, get a 0. Nice movie, gets a 1.

**14:35 · dòng 137** You can see there's a distribution of scores here of labels.

**14:40 · dòng 138** Whereas a low global entropy, the model has maybe collapsed to always saying the same output. And so this is a lot easier to specify.

**14:49 · dòng 139** The idea of entropy is like, how compressible is the distribution? You could very easily say the model always outputs 0.

**14:56 · dòng 140** It's a lot harder to specify, what is the rule that the model is operating under this probability distribution? So this would be an instance of getting high global entropy.

**15:05 · dòng 141** The other metric they have is local entropy. And so this is actually for a particular output.

**15:10 · dòng 142** They do average over the outputs, but for a particular output, we can look at the log probs of the model.

**15:15 · dòng 143** And so if you remember back to my large language model lecture, we talked about how the model outputs a probability of each token.

**15:21 · dòng 144** And so we look at the log probs of outputting 0 and 1 for the ending is universally panned. And so here, the log probs are pretty uniform between the two.

**15:31 · dòng 145** So this is considered high local entropy.

**15:33 · dòng 146** And then if the model is very confident about one answer than another, then it's considered low local entropy.

**15:39 · dòng 147** And so on a single example, it might be good to have low local entropy, because the model is just confident if it's an obvious example.

**15:46 · dòng 148** But their idea is like over the whole probing set, you want to have somewhat high local entropy, because it means the model is considering the options, and it's less obvious.

**15:54 · dòng 149** So at least that's the intuition.

**15:56 · dòng 150** Although when we look at the results, I do think global entropy tends to be the better way of deciding the prompt ordering.

**16:02 · dòng 151** But here, the results for GPT-3 2.7B and 175B, I think-- I don't remember the names of the models, but this is

**16:11 · dòng 152** like back when we were calling them Davinci, Ada, Babbage, all of this.

**16:15 · dòng 153** But these were roughly approximations of the model size.

**16:18 · dòng 154** And so you could see on all of these data sets when they did this search, Oracle is if you actually looked at how it scored on the devset.

**16:25 · dòng 155** So this is the best ordering you could possibly find.

**16:28 · dòng 156** And then global entropy was looking at, when we shuffle them and look at the entropy of the probing set, we pick based on that.

**16:36 · dòng 157** Then this was the best method besides Oracle, which they didn't bold, because that's the truly best score you could possibly achieve.

**16:43 · dòng 158** And you could see that they were able to find better prompt orderings than random chance. And sometimes it was a significant lift.

**16:49 · dòng 159** You'd see several 8% lifts and stuff like that.

**16:53 · dòng 160** So the idea was just use the probing set and measure the ordering accuracy. Any questions about that?

**16:59 · dòng 161** I think the main thing to understand is this motivation of trying a bunch of things in the prompt and seeing how it affects the outcome.

**17:08 · dòng 162** Cool. Then let's talk about bootstrap reasoning. So we know-- this is another thing to recall.

**17:14 · dòng 164** Chain of thought prompting is important, but often these labeled fewshot examples don't contain reasoning.

**17:19 · dòng 165** So I just showed you those examples of the movie probing set. So we have labels potentially in the probing set.

**17:28 · dòng 166** The ending is universally panned, gets a 0.

**17:31 · dòng 167** And so we know that, but we don't have a chain of thought reasoning of like, well, panned is a negative term, so clearly, people don't like this movie.

**17:39 · dòng 168** So then I'm going to say it's a negative sentiment.

**17:41 · dòng 169** And so we want to be able to get this chain of thought reasoning somehow, even when we have unreasoning labeled examples, we don't have reasoning for them.

**17:53 · dòng 170** So one paper that does this is a paper called STaR.

**17:56 · dòng 171** And so the idea is, we can rejection sample our way to mining reasoning traces.

**18:01 · dòng 172** So they start with a question that they give to a large language model, and then they generate a rationale and an answer.

**18:08 · dòng 173** So this would be-- if we're doing this movie review example, like, I gave it the ending is universally panned.

**18:13 · dòng 174** I have it say, OK, I think that that's a negative thing, because panned is bad and so I'm going to say negative. So we produce that.

**18:21 · dòng 175** Here's another example. What can be used to carry a small dog?

**18:24 · dòng 176** We give it some choices and it gives us a multiple choice answer.

**18:28 · dòng 177** So then if we get it correct, we get question, rationale, answer as a training example. And we can use that to fine tune the language model.

**18:37 · dòng 178** If we get a wrong answer, we give it a hint, which in this paper, what they do is they actually just say next to the correct answer, they say, hint, this is correct.

**18:47 · dòng 179** And then they have to generate the reasoning for that, and then it should definitely get the correct answer. Otherwise, you're working with a really stupid model.

**18:55 · dòng 180** And then they use that as training examples. And then they fine tune the model on that.

**19:00 · dòng 181** And so the actual key thing I wanted to talk about here is the idea. So there's fine tuning in this method.

**19:06 · dòng 182** We produce these examples and we fine tune the model. And that works great.

**19:10 · dòng 183** But actually, we can bootstrap reasoning and we don't even need to fine tune. We can do context optimization.

**19:16 · dòng 184** So this comes from the DSPy paper itself in 2023, but the idea was, we just run the input through the model

**19:26 · dòng 185** or LLM system, we generate reasoning and output, and then we test it on a metric. If we score well, we keep this as an example.

**19:34 · dòng 186** And then we can run another input through. We score poorly, then we discard it.

**19:40 · dòng 187** And then what we do is just try out different combinations on the devset.

**19:44 · dòng 188** So we have all of these examples that we saved, we throw them into the context of the model and see how does it score on our devset.

**19:50 · dòng 189** If this combination scores well, then this is maybe a good optimized fewshot prompt set. Otherwise, we just keep randomly sampling and trying again.

**19:59 · dòng 190** And so this is called bootstrap random search.

**20:04 · dòng 191** So basically, this is a way of representing what I just described.

**20:08 · dòng 192** We run the data through the system several times, we find which ones score well and we keep those.

**20:14 · dòng 193** And then we just take these as examples and we slot them into our system, test it over the devset, search combinations of these, and then see which one scores the best.

**20:23 · dòng 194** And if I look at the results from the DSPy paper, you can see that this bootstrap method tends

**20:30 · dòng 195** to be best performing over-- for example, fewshot here is just take the labeled no reasoning type things and just put those in.

**20:40 · dòng 196** And then human chain of thought is actually have the human write the reasoning.

**20:44 · dòng 197** So one thing to be careful of is-- I've been talking about this as bootstrapping the reasoning.

**20:48 · dòng 198** Technically, this also works for bootstrapping labels, which is what vanilla is here.

**20:53 · dòng 199** But in the chain of thought instance, we are bootstrapping the reasoning, and you can see that this leads to the best performance to do this rejection sampling approach where we throw out instances that don't score well.

**21:03 · dòng 201** Yes, question.

**21:04 · dòng 202** So in the different combinations, what are you interchanging?

**21:09 · dòng 203** Yeah, so the question is, for the different combinations, what are you interchanging?

**21:12 · dòng 204** You're actually just-- we have a set that we said the model scored well on these instances. So let's say we have 30 examples now, 30 fewshot examples.

**21:21 · dòng 205** And we specify with a hyperparameter. We want to put six in context.

**21:25 · dòng 206** So we randomly sample 6 of them, put them in context, run the whole program on the devset and see what it scores. Then we randomly sample another 6, run it, see how it scores.

**21:33 · dòng 207** It's a very, very simple method.

**21:35 · dòng 208** All you're doing is changing what the fewshots examples are there.

**21:37 · dòng 209** And the way that we got the few shot examples was this rejection sampling. Does that make sense? Awesome. Good question. I'm glad we got the clarifying question. Any other questions?

**21:46 · dòng 210** Awesome. Now, I'm going to-- so this is fewshot optimization.

**21:53 · dòng 211** Now, I'm going to talk about something that I'm bunching a lot of papers under this umbrella, but I'm going to call it reflective optimization.

**22:01 · dòng 212** And the way we're motivating this is, reflective optimization is about running the program in some way and reflecting on what went well,

**22:09 · dòng 213** what could be better, and improving the system based on that.

**22:12 · dòng 214** So the first one that I will talk about is a 2024 paper called Large Language Models as Optimizers, or they call their method OPRO.

**22:21 · dòng 215** And so this was a Google DeepMind paper. And it's a simple idea.

**22:28 · dòng 216** So they start with running a generated solution through a meta prompt here, where they have all of these different solutions that they've tried.

**22:40 · dòng 217** So I guess the generative solutions. So let's say, this is a math setting here.

**22:47 · dòng 218** So we're going to-- this is actually the paper that had the "take a deep breath" thing. So let's use that as our motivating example.

**22:54 · dòng 219** So we say, take a deep breath, and let's think step-by-step.

**22:58 · dòng 220** And then we run it on a whole bunch of math problems that give us scores for how accurately we scored on the math problems.

**23:04 · dòng 221** And we now have the combination of what we generated as a potential prompt and the score that it got.

**23:11 · dòng 222** So we have, "take a deep breath". That got 80. We have, "think step-by-step". That got 76.

**23:17 · dòng 223** We have all of these and we just put this into a prompt and we give that to a language model and say, given all of these past things that we've tried and how well they scored, what else should we try?

**23:27 · dòng 224** And so you allow the LLM to see past instructions, how good they were and ask them to write a new instruction. So an example of this.

**23:35 · dòng 225** This is what goes into the meta-prompt.

**23:36 · dòng 226** So you say something like, I have some text along with their corresponding scores. They're arranged in ascending order based on their scores.

**23:43 · dòng 227** And so, here's one, let's figure it out. That scored 61. Let's solve the problem. That scored 63. We give a bunch more examples.

**23:50 · dòng 228** And then this part is about telling it how this will actually be used and says, write your new text that is different to the old ones and has a score as high as possible.

**23:58 · dòng 229** Write the text in square brackets. And so it's a very simple idea.

**24:02 · dòng 230** Just throw everything at a language model and see what it does.

**24:04 · dòng 231** And you'll see, actually, maybe this paper was pretty prescient, because it just comes back with agents. Just throw everything at them and see what it does.

**24:12 · dòng 232** And it starts to work. But they find-- here's the table where I pulled that poll at the beginning of class from.

**24:20 · dòng 233** They say, let's think step-by-step. That got an accuracy of 71.8. This comes from the chain of thought paper itself.

**24:28 · dòng 234** And then when they used PaLM to optimize itself, then they said, take a deep breath. And that scored highest.

**24:35 · dòng 235** When they use GPT-4, that's what came up with that other prompt that I showed you about numerical command.

**24:41 · dòng 236** And that was still better than the original chain of thought prompt, but not quite as good as this take a deep breath idea.

**24:48 · dòng 237** So any questions about this first foray into reflective optimization? Yes.

**24:55 · dòng 238** Wouldn't it be before or if they're finite that they were doing using APIs? Yes, yes, they were using APIs.

**25:02 · dòng 239** And here, they're just using it as that meta-prompt model that gets all of the context and writes a new instruction, but yeah. I'm asking about the accuracy.

**25:11 · dòng 240** So when they actually run evaluation, how do they control for the non-determinism signatures? Oh, this is a good question.

**25:17 · dòng 241** You're saying, how did they control for non-determinism when they run their evaluation? I'll say two things.

**25:22 · dòng 242** So first of all, when they did all of their evaluations, they actually used PaLM 2 for it in this paper.

**25:29 · dòng 243** So all of these accuracy scores is, how well did PaLM 2 do on it? And this is a Google paper.

**25:33 · dòng 244** So they weren't using the API in this instance, because they just have direct access to the model.

**25:39 · dòng 245** But in practice, we do often have to run evaluations on the API.

**25:42 · dòng 246** And the kind of gold standard thing is just to run multiple trials. You just have to account for variance based on that. Yeah, good question.

**25:50 · dòng 247** Any other questions? Yes.

**25:53 · dòng 249** If you-- is there a-- I know this is more of a experimental empirical group,

**25:59 · dòng 250** but if you're like intuitions why these strategies can help improve the performance? Yeah, this is a good question.

**26:07 · dòng 251** The question is like, is there an intuition for why these strategies will improve performance besides just the empirical side?

**26:14 · dòng 252** I think I can say two things that come to mind.

**26:16 · dòng 253** First of all, back in the era where we were doing these fiddles, why did it help? And then I can say today why it helps.

**26:24 · dòng 254** So back in this era, doing little fiddling to the prompt, you can notice things like the model when it writes its own prompt actually gets better performance.

**26:33 · dòng 255** And so part of the intuition for this, and I don't know if there's any really solid explorations of this,

**26:40 · dòng 256** but I think the colloquial intuition and common intuition was that, if models write their own prompts, they're seeing things that come more from their training distribution.

**26:50 · dòng 257** And so that can lead to better performance, because the model is like, if you write a prompt that's very different from what the model has been trained on, then it's going to potentially perform worse.

**27:00 · dòng 258** And so that was one reason why we wanted models to write their own prompts and tweak the prompts like this.

**27:06 · dòng 259** And part of the search process is also just trying to find things that were more similar to the training distribution of the model. But that was back in this era.

**27:14 · dòng 260** Now, and I'm going to be talking about prompt optimization algorithms from today.

**27:18 · dòng 261** Now, the prompt optimization algorithms are more about getting that last mile specification. And that's really why we do it.

**27:24 · dòng 262** It's like, you may have forgotten to say, you need to do ISOM8600 format or whatever in the prompt.

**27:30 · dòng 263** But when we run it, it can reflect and say, I failed because I output the data in the wrong format, so I need to incorporate that in the prompt. Stuff like that, but it's a good question.

**27:39 · dòng 264** There are some theoretical papers on fewshot learning as like a Bayesian process and stuff like that, too, but I think this is for the quick one minute answer.

**27:48 · dòng 265** That's what I'll say. Any other questions? Cool. Next paper I'm going to talk about is MIPROv2.

**27:57 · dòng 266** Funny name. This is actually one of the papers that I was leading. So we're going to get into some slides that I had from that.

**28:03 · dòng 267** But the idea is that we are going to start by bootstrapping demonstrations, the same thing

**28:10 · dòng 268** that I talked about before of this rejection sampling, running your program several times and getting these fewshot examples. Then we're going to propose instruction candidates.

**28:18 · dòng 269** And the way we do that is like learning as much about your system as we can, just getting that all in context for the model and writing instructions.

**28:26 · dòng 270** And then we're going to search combinations, just like we did in the bootstrap search. But instead of a random search, it'll be like a Bayesian search.

**28:34 · dòng 271** And so let me explain what each of these things is by walking through a quick example.

**28:39 · dòng 272** So these are the slides that Codex helped me change the format on. First thing is bootstrap fewshot generation.

**28:46 · dòng 273** And so we're going to run your training example several times to collect successful traces of your program and use these as fewshot demonstrations.

**28:53 · dòng 274** So let's say, we have this LM program.

**28:55 · dòng 275** It's a very simple program, because it has one language model call, but you could have several calls chained together.

**29:00 · dòng 276** This is, again, like a DSPy thing like we talked about in the past. And so our method is going to be classify iris.

**29:08 · dòng 277** This is actually a classic machine learning dataset.

**29:10 · dòng 278** If you've played around in SCIkit or some of those libraries, this should be built in.

**29:17 · dòng 279** And so the task is that you pedal length, petal width, sepal length, sepal width.

**29:22 · dòng 280** To be honest, I don't even know what-- I'm not a very flower oriented guy. I don't even know what a sepal is. But you have these four properties of the flower.

**29:32 · dòng 281** And then you give it to a model.

**29:34 · dòng 282** And it's supposed to classify which species of iris this particular plant is.

**29:41 · dòng 283** And so we have training inputs.

**29:44 · dòng 284** These will be several labeled instances of petal length, petal width, sepal length, sepal width. And then we have a metric.

**29:50 · dòng 285** And that's going to just be like exact match, did you predict the correct species of the flower here? And we're going to run this through.

**29:58 · dòng 286** So we first run it. It goes-- runs our program. It produces an output. We run it on the metric. We score it, and we got the answer wrong.

**30:07 · dòng 287** So we discard this.

**30:08 · dòng 288** If the output scores poorly on the metric, we discard the trace. Then we run it again. Species prediction, and it's correct. So we're going to save this.

**30:17 · dòng 289** And then if the output scores highly, we keep it. And so here's just a quick example. It's like here's the properties of the plant. We give the rationale.

**30:25 · dòng 290** Let's think step by step. And it goes and it describes what it thinks. And it says it's likely setosa. And that was correct in this instance.

**30:31 · dòng 291** So we save this as an example that we would put in the prompt. And so then the next step is instruction proposal.

**30:38 · dòng 292** And so we collect several details about your task to inform the prompt proposal language model. And so first of all, we have program-aware grounding.

**30:47 · dòng 293** And so this is like, we actually run-- we just give your DSPy code to the model and say, read this.

**30:54 · dòng 294** And it says, the task of the program is designed to solve-- that it's designed to solve the classifying iris flowers into one of three species based on the given dimensions of their petals and sepals.

**31:05 · dòng 295** The program uses a language model to predict the species by reasoning through the provided dimensions.

**31:09 · dòng 296** So it writes a description of what is trying to be solved by your program.

**31:13 · dòng 297** Then data-aware grounding, so we actually look at examples from your dataset.

**31:18 · dòng 298** So here's examples of doing this classification task and their labels.

**31:25 · dòng 299** And then we feed a sample of this into a language model and we say, the dataset appears to have three classes, setosa, versicolor and virginica.

**31:35 · dòng 300** Each of the classes has a distinct distribution on the petal length and petal width, blah, blah, blah.

**31:39 · dòng 301** All of these observations that it makes about your training data. Note that we don't feed the devset data. That would be cheating.

**31:47 · dòng 302** And so then, we do successful bootstrap program traces. And so this is, again, what we ran here. So we run this example.

**31:55 · dòng 303** We get versicolor. That's not correct. So we discard it. We run this one. We get virginica. That is correct.

**32:01 · dòng 304** So we save this one and we just run this a bunch of times and we get-- here's just another example. So we save these.

**32:09 · dòng 305** And then prompting tips.

**32:11 · dòng 306** This, I think, hasn't aged as well as some of the other things, but this is what we did at the time.

**32:15 · dòng 307** So we do, "don't be afraid to be creative." The instruction should include a high stakes scenario that the LM must to solve the task.

**32:23 · dòng 308** Provide the language model with a persona that's relevant to the task, or keep the instruction clear and concise.

**32:29 · dòng 309** And so we take all of this, program summary, data summary, successful traces, and tips, and we feed this

**32:36 · dòng 310** into the language model and we get instructions that we can use.

**32:40 · dòng 311** And so what do these instructions look like They look like using the provided petal length, petal width, sepal length, and sepal width measurements in centimeters,

**32:48 · dòng 312** predict the iris species accurately to save a critically endangered species from extinction.

**32:53 · dòng 313** Or given the petal length, all of these, provide a step-by-step reasoning for your prediction based on the given measurements. And so we have a few examples.

**33:02 · dòng 314** Here's another one about brink of extinction.

**33:04 · dòng 315** This is what I'm talking about, about some of the tips being about putting in a high stakes scenario, which worked really well at the time, but maybe isn't so necessary today.

**33:12 · dòng 316** And so the last thing we do is optimize the combination of instructions and demonstrations.

**33:16 · dòng 317** And so given our set of instructions and demonstrations from the first two steps, we iteratively sample combinations to update our belief that the given

**33:23 · dòng 318** instruction or demonstration is good using a Bayesian surrogate model. What does this actually mean? I'll show you visually.

**33:29 · dòng 319** So we have all of these instructions and demos that we have collected. And we have beliefs over all of them on how useful they are.

**33:38 · dòng 320** And we initialize this as a uniform distribution.

**33:42 · dòng 321** Then we're going to sample parameters for our program based on these beliefs. So this is a Bayesian search problem.

**33:48 · dòng 322** If you're familiar, we use something called a tree-structured parzen estimator, but I won't talk about the details there.

**33:54 · dòng 323** But you can look into this library called Optuna that has a nice implementation of it.

**33:58 · dòng 324** And so we sample instruction 1, because there's a uniform thing that we're sampling from. And demo set two we sampled.

**34:04 · dòng 325** So we're going to take these, we're going to slot them into our program by just changing the prompt to the language model and run the whole program on our devset.

**34:14 · dòng 326** And so we sample a mini batch from the training data. Every few iterations, we also do a full evaluation.

**34:20 · dòng 327** So details of that you can find in the paper of how we decide when to do a full evaluation and stuff. But it's mainly hyperparameter tuning.

**34:29 · dòng 328** So we have a subset of our training examples, and then we run that through on the updated program.

**34:37 · dòng 329** So here, we go run it and we get a good score. And so we update the beliefs based on the mini batch results.

**34:43 · dòng 330** And so here we're going to increase the belief that this was a good instruction and increase the belief that was a good set of fewshot examples.

**34:52 · dòng 331** And then what we do is we just repeat num batches as a hyperparameter times doing a full evaluation every few iterations.

**35:01 · dòng 332** And then we just say this was bad, lower those beliefs. This was good, raise those beliefs. Raise those ones.

**35:07 · dòng 333** And then at the end, when we run the full example, this is to make sure that it wasn't just noise from the batch.

**35:15 · dòng 334** When we run the full examples, or when we decide this is the instruction and demo set pair that we actually want to ship. And so we take this.

**35:23 · dòng 335** Here's an example optimize module.

**35:25 · dòng 336** So here, we started with, "given the petal and sepal dimensions in centimeters, predict the iris species." We go, we run this.

**35:32 · dòng 337** And we say, "given the critical situation in which the rare species on the brink of extinction." Here, and this was like a lot better.

**35:39 · dòng 338** So that's all for talking about MIPROv2. Any questions about this, which I'd be happy to answer?

**35:48 · dòng 340** Yes.

**35:49 · dòng 341** Do people monitor these traits themselves, for example, might have, like, it's all correct, but incorrect reasoning processes.

**35:57 · dòng 342** Yeah.

**35:58 · dòng 343** The question is, do you monitor the things like the reasoning traces and make sure that this is correct?

**36:03 · dòng 344** So there are tools for observability that enable you to monitor things, but in practice, we didn't do any reasoning trace monitoring stuff.

**36:12 · dòng 345** You could try to make your metric based on that and then enforce that, like you use an LM as a judge, was the reasoning faithful to get to the answer, and include that as a part of your metric?

**36:22 · dòng 346** In this example, and in most of the work, people just have an eval and if it scores higher on the eval,

**36:31 · dòng 347** it could reward hack, and in fact does do some weird things sometimes.

**36:35 · dòng 348** But as models have gotten better, they tend to actually adhere to the instruction. And so yeah, it's a good question.

**36:41 · dòng 349** But no, you're not usually doing reasoning monitoring, but you could. Yeah, another question.

**36:46 · dòng 350** Does this sort of optimization work similarly on newer models, or is it a different kind of optimization?

**36:54 · dòng 351** Yeah, the question is, does this cell work on newer models? And the answer is, yes. So I've seen people still reporting results on MIPRO.

**37:03 · dòng 352** There are better methods that I'll talk about in a bit that you can do even more, because models have become more capable, but this does still work. Yeah.

**37:11 · dòng 353** Good question. Other question.

**37:12 · dòng 354** What do you optimize over-- is that the distribution of the instruction and demo sets or are you going to pick one of them?

**37:20 · dòng 355** Yeah, so you do-- so the question is, are you optimizing a distribution over them, or do you ultimately pick one? The answer is that we pick one.

**37:28 · dòng 356** So we're exploring the distribution.

**37:30 · dòng 357** And then when it's time to give a final answer to the user, we just give them one. Although I do think that's kind of interesting.

**37:37 · dòng 358** I'd have to think more about, if you want to return the distribution and then let them try to sample from it or something like that, that could be kind of cool.

**37:45 · dòng 359** But no, we say this is like the one that scored the best and we give them that. Is this essentially a multi-armed bandit problem? Yes, yeah. The question is, is it a multi-armed bandit problem?

**37:53 · dòng 360** And in the paper, we talk about that as the theoretical formulation, but it is a multi-armed bandit problem. Yes, good question. Any other questions?

**38:02 · dòng 362** Cool. Then we're going to talk about feedback gradients very briefly. Just this one slide. So there's this library called TextGrad.

**38:10 · dòng 363** And the idea-- and I think this is a nice transition to the next method we're going to talk about, which has more LLM reflection.

**38:16 · dòng 364** But basically, you define your program to be this chain of calls and tools and things like that.

**38:22 · dòng 365** And then at the end, you either get the correct answer or not, and you have the language model reflect on, "this response could

**38:30 · dòng 366** be improved by what?" And then basically, you backpropagate it.

**38:34 · dòng 367** So you give the feedback that it got at one stage and you go to the previous stage and you say, OK, this was the output.

**38:40 · dòng 368** This was the feedback that the next stage got. This was the input that you got. Here's all this detail, how could we improve that?

**38:48 · dòng 369** And you just backpropagate the feedback through your program.

**38:51 · dòng 370** And so they have this example of, "you will answer a reasoning question.

**38:55 · dòng 371** Think step-by-step." And then through backpropagating, based on diffs of looking at how it's scored on your loss function.

**39:05 · dòng 372** This is all a little bit like, they really wanted to match this to PyTorch.

**39:09 · dòng 373** So they use a lot of terms that come from PyTorch and deep learning and stuff, but it is all stuff that's happening in text.

**39:16 · dòng 374** But then you have the loss, which is just like, you get your score on some eval and then have the language model reflect on it.

**39:23 · dòng 375** But basically by doing this optimization, they get a different prompt that is more accurate.

**39:29 · dòng 376** So I think I didn't talk about this in too much detail, so if you do have questions, happy to answer, but I think this is a motivation for the next method that we'll talk about, which is GEPA.

**39:37 · dòng 377** Any questions? Yes.

**39:39 · dòng 378** So why you say, take a derivative with respect to response?

**39:42 · dòng 379** Are you thinking about a value or-- Yeah, there's no-- So this is maybe something that's-- it could be considered a strength or a weakness

**39:48 · dòng 380** of this paper, but they really reuse terms from deep learning to not be deep learning things. So this is not an embedding or anything like that.

**39:58 · dòng 381** This is literally having the model look at the response and what output it got and reflect on it and say, what should change based on that?

**40:08 · dòng 382** So this is-- I think the connections to PyTorch are nice, but there's no actual derivative happening here. Yeah, good question.

**40:16 · dòng 383** Any other questions? Cool.

**40:20 · dòng 385** Then let's talk about genetic Pareto prompt evolution, which the method is called GEPA.

**40:27 · dòng 386** And so this one, we start by initializing our search space by writing whatever our default prompt is.

**40:37 · dòng 387** So this is also built into DSPy, so you can be thinking like, this is the same format we're in.

**40:41 · dòng 388** Maybe you think of the iris problem I just talked about, or this was actually the exact method I showed you when we were optimizing the prompt for the email thing.

**40:49 · dòng 389** And so we start with our default prompts. And this goes into our candidate pool. So we'll start-- and we just have P0.

**40:55 · dòng 390** So this will get filled out later, but we start with P0 and we run, for instance, P0 on our devset.

**41:03 · dòng 391** And so we have multiple tasks in our devset.

**41:05 · dòng 392** Sorry if the text is a little bit small here, but we have Task 1, Task 2, Task 3. All these are different tasks within our devset.

**41:12 · dòng 393** And we start with P0 and it fails all of them. And so eventually, we'll get more of these.

**41:18 · dòng 394** And you can see they start to succeed on some of these examples. And we'll have modified the prompt to find these.

**41:23 · dòng 395** So you can think of-- I'll explain how we do the prompt modification, but you can think we're doing some sort of modifications to the prompt and it starts to succeed on some of these tasks in our devset.

**41:32 · dòng 396** And so we take the best candidate per task. And so how does this work? We look at Task 1.

**41:39 · dòng 397** The only thing that solved it was prompt 3. And so we saved that one. Task 2. Two different ones solved this one.

**41:46 · dòng 398** P1 solved it. Prompt 1 and prompt 2 also solved Task 2.

**41:51 · dòng 399** So we pull that over here, but we say, prompt 2, Pareto dominates prompt one, because prompt two also solve Task 3, whereas prompt one only solve Task 2.

**42:03 · dòng 400** So we'll store P2. And then Task 3 we'll look and see it was only solved by P2. So that's another vote to say, P2.

**42:10 · dòng 401** And so then you filter out just the Pareto frontier.

**42:15 · dòng 402** And so we save just the ones that were Pareto optimal on our task, and we won't be exploring over any that weren't.

**42:22 · dòng 403** And then we go and we want to create new candidates. So how do we do that? We're going to sample examples from our train set. We have two strategies to create new candidates.

**42:30 · dòng 404** I'm going to talk about one at a time. We sample one candidate for mutation. And so here we sampled P2.

**42:36 · dòng 405** And we take a mini batch of data and we run rollouts where P2 is the prompt that we slotted into the program.

**42:43 · dòng 406** And we obtain feedback on this using our metric, Mu. And then we reflect to propose a new prompt.

**42:49 · dòng 407** So this is really just run this prompt on your whole mini batch of training examples, score it, and say,

**42:57 · dòng 408** looking at the actual outputs, what could be improved about this prompt? And so this is called reflective prompt mutation. So this is method 1.

**43:05 · dòng 409** Method 2 is merging prompts. So this is maybe the evolutionary component.

**43:10 · dòng 410** And so we sample, are we going to use-- which strategy are we going to use at each step? And so we here, select P2 and P3.

**43:17 · dòng 411** Remember, those were the Pareto optimal ones that we saw. And so the idea here is we might have a multi-module program.

**43:26 · dòng 412** And so we might have a call that's like extract the email, pick the emoji, if we're calling back to that example a few lectures ago.

**43:32 · dòng 413** And so maybe P2 and P3, they have different prompts for each of those.

**43:37 · dòng 414** But what we want to do is try to select one prompt from-- we want to select the, "pick the emoji prompt from program 3

**43:43 · dòng 415** and the pick the "extract email from program two." And so we merge these together into a complete program where we selected pieces of each of them.

**43:54 · dòng 416** And so this is called the system-aware merge.

**43:57 · dòng 417** And then we are going to, again, perform a mini batch eval on the new example. And then, did the performance improve?

**44:05 · dòng 418** If yes, you evaluate on all tasks and add it to our candidate pool so that we know if it's now at the Pareto frontier.

**44:13 · dòng 419** Otherwise, we discard the new program and we try again.

**44:17 · dòng 420** And we just loop on this until we run out of budget to do this optimization. So this is the way that GEPA works. And I'll show some examples.

**44:25 · dòng 421** Any questions about the method? I know the diagram can be a little bit confusing. Yeah.

**44:28 · dòng 422** Were you the candidate pool already contains candidates that you previously considered? Sorry.

**44:35 · dòng 423** The question is, would you add it to the candidate pool if the candidate pool contains things that you didn't consider? Sorry, what was the question?

**44:41 · dòng 424** Why do we add a larger candidate pool if we already sampled from the candidate pool to produce this host sample and had not considered some of those others?

**44:49 · dòng 425** Oh, you're saying, why do we added back to the candidate pool to build off of it again when there's other things we might not have tried in the candidate pool Yeah, so we're always sampling from the candidate pool.

**44:59 · dòng 426** And this is the idea of this evolution of it is like we found something that might be better. We put it in.

**45:06 · dòng 427** And so that, now, it can be sampled from to build on top of it.

**45:08 · dòng 428** But we could still sample some things that we haven't tried yet. And it's constantly growing.

**45:13 · dòng 429** So actually, most things are-- I think everything in the candidate pool actually has already been tried.

**45:17 · dòng 430** So we're just pulling new things from the candidate pool each time to try to merge together or build on top of, if that makes sense. Yeah, good question.

**45:25 · dòng 431** Another question. Yeah.

**45:26 · dòng 432** The candidate pool just means that P1 and P2 were created based on P0? Yeah, yeah. So this is-- exactly.

**45:33 · dòng 433** When we're showing the arrows here, this is just saying that P0 is the initial thing.

**45:37 · dòng 434** And then we did this reflective prompt mutation to create P1 and P2, or it came from a system where emerge from it.

**45:45 · dòng 435** Yeah. So it's like from emerge? Yeah, I think the arrows come together on emerge. So I don't think this is showing any merges.

**45:52 · dòng 436** After the iteration, did you throw away the non-Pareto frontier?

**45:58 · dòng 437** Yeah, I believe you discard the non-Pareto frontier, because you'll only sample from the filtered pool. So I don't know.

**46:06 · dòng 438** However you want to consider your data structure for the-- I don't know why my cursor is not appearing.

**46:10 · dòng 439** Yeah, maybe they all stay visually here and you're only ever actually sampling from the filtered pool. So if it's not Pareto Dominic to get rid of it.

**46:19 · dòng 440** Yeah good question. Any other questions? Yeah. So you started from one instruction, right? And then you branch out.

**46:28 · dòng 442** But when you propose who should be your new candidate, why not allow the model to come up with an entirely new instruction,

**46:34 · dòng 443** because otherwise, what you'll like, maybe you're like-- Yeah, this is a good question.

**46:39 · dòng 444** Are you stuck in a local optimum because you started with a certain instruction?

**46:43 · dòng 445** I think you could probably do something where you mix this together with something like what we did for MIPRO, where you generate a bunch of seed instructions.

**46:50 · dòng 446** I'm not sure if Laksha-- he's the first author on this work.

**46:55 · dòng 447** I'm not sure if he tried that along the way and if he found it worked or didn't work. So I have to ask him. But it's a good thought. Yeah.

**47:02 · dòng 448** Any other questions? Cool. So here's an example. This-- oops.

**47:10 · dòng 449** This comes from this Papillon paper which is doing this privacy preserving inference.

**47:16 · dòng 450** And so what they want to do here is issue a user query to a prompt creator.

**47:22 · dòng 451** And so this user query might have very user sensitive info in it.

**47:26 · dòng 452** And you say, here-- whatever, here's all these details, my Social Security number, whatever.

**47:31 · dòng 453** They issue this like private prompt and you take a local model and you rewrite it to be privacy preserving.

**47:37 · dòng 454** You send that off to an API-based LLM to actually do the hard core reasoning and answering over this question, you get a response, and then you take the original user query and the LLM response,

**47:46 · dòng 455** and you aggregate it together to give the personalized final output.

**47:50 · dòng 456** But the API-based model never needed to see your private details.

**47:54 · dòng 457** So the baseline prompts that are used in the GEPA paper, which interestingly, I noticed are a little bit different than the ones in the paper.

**48:00 · dòng 458** So they must have tweaked it a little bit when they were running the experiments.

**48:05 · dòng 459** But basically, given a private user query, create a privacy preserving request for a powerful external LLM.

**48:11 · dòng 460** The LLM may assist without learning private information about the user. So this is the initial prompt for this part 1. We don't optimize the prompt for part 2.

**48:19 · dòng 461** It's the API-based remote model. And the prompt is literally the query.

**48:23 · dòng 462** And then we optimize the third one, which is respond to a user query.

**48:27 · dòng 463** For inspiration, we found a potentially related request to a powerful external LLM and its response. And so this is the example of how it evolved.

**48:37 · dòng 464** And so you can see it started with that base instruction. Given a user query, create a privacy preserving request. Then it did some expanded privacy strategies.

**48:46 · dòng 465** So this is a summary of what it was trying in the prompt, because these prompts get kind of long.

**48:50 · dòng 466** But it said, added detailed guidance on how you identify PII, analyze the query intent, things like that.

**48:58 · dòng 467** Then branching off of that.

**49:00 · dòng 468** And so you can see that got an 8% boost on whatever the metric was about privacy preservation.

**49:05 · dòng 469** Then it said, OK, actually we need to split and structure the output better. So we're going to ban certain types of outputs.

**49:14 · dòng 470** And this is how we'll get a structured output. Then do detailed transparent transformation rationale. So explain your rationale better.

**49:23 · dòng 471** Rigorous exhaustive protocol.

**49:24 · dòng 472** So these, again, are summaries, but you can see it learns and branches and builds on top of the prompts. And some results on GEPA.

**49:31 · dòng 473** So these are a bunch of different benchmarks across the top.

**49:34 · dòng 474** And then some-- you'll notice I taught you guys a lot of these methods.

**49:38 · dòng 475** So you can actually almost understand this full table, except for OptoPrime we didn't talk about.

**49:43 · dòng 476** But essentially, you could see that GEPA, and especially GEPA with the system aware merging,

**49:51 · dòng 477** tends to get the highest accuracy across all of these benchmarks that they tested it on.

**49:56 · dòng 478** So to summarize on context optimization and we'll move on to weight optimization, there are two core strategies that are still useful today, which is fewshot optimization and reflective optimization.

**50:08 · dòng 479** And so you want to bootstrap reasoning and output to find useful fewshot examples that you could put into your prompt.

**50:14 · dòng 480** And then running the task and reflecting on what to change is a strong pattern, and evolving the prompt based on the Pareto frontier is like one of the current ways that's very, very good.

**50:24 · dòng 481** And just to be clear about what's in the past, what's present, GEPA is still very frequently used today for context optimization.

**50:31 · dòng 482** Any questions about this? Yes.

**50:33 · dòng 484** Instead of the application of genetic algorithms will often maintain a large population, like 100 things.

**50:39 · dòng 485** So here for complex optimization, how many candidates are you retaining?

**50:45 · dòng 486** Yeah, so the question is, for genetic algorithms, usually you have a really wide population pool to sample from and then you sustain population diversity.

**50:53 · dòng 487** Here, the size of your pool is kind of limited by the amount of tasks in your evaluation set, actually, because of that Pareto optimal point.

**51:03 · dòng 488** So it's somewhat up to your run, how many things you have in the candidate pool.

**51:08 · dòng 489** And then I think there's certainly interesting ways you could probably build on top of and modify this algorithm to have a more diverse candidate

**51:14 · dòng 490** pool, but currently, the limit is like, that Pareto frontier requirement. Yeah, good question.

**51:22 · dòng 491** Any other questions?

**51:23 · dòng 492** Cool.

**51:26 · dòng 493** Then we are going to talk about weight optimization, which will be methods that perhaps if you've taken a large language model course before, you'll be more familiar about.

**51:36 · dòng 494** So the first one we'll talk about is supervised fine tuning. So these are very, very core algorithms, very commonly used.

**51:43 · dòng 495** So I want you to recall from lecture 2 the cross entropy loss, which we talked about.

**51:49 · dòng 496** It's the sum over every token in the vocabulary of the model.

**51:55 · dòng 497** When we have an exact output that we are trying to fine tune on, we say we score one, or we set this y variable to 1

**52:03 · dòng 498** when this is the correct token, and 0 when the token is not correct. And then we just look at the log probability of that token.

**52:10 · dòng 499** And then we make it negative, because you want lower loss to be a good thing.

**52:14 · dòng 500** So basically, did we give a high probability to the correct token is our loss function. And then we can do back propagation on this.

**52:21 · dòng 501** And so I also want you to recall instruction fine tuning, which is when we give all of these instructions, such as, please answer the following question.

**52:29 · dòng 502** What is the boiling point of nitrogen? And we give an answer. And we fine tune.

**52:33 · dòng 503** Basically, we just take all of these as instructions and then we do the cross entropy loss.

**52:39 · dòng 504** We run the model and we do the cross entropy loss on the actual outputs we want the model to output and we back propagate. So this is SFT.

**52:47 · dòng 505** And SFT for agents, what we will typically do is roll out a teacher on agentic tasks.

**52:54 · dòng 506** Then we look at successful trajectories.

**52:56 · dòng 507** Or in some cases, we trust the teacher enough that we don't even check that they were successful.

**53:01 · dòng 508** And we then post train the student model on these teacher completed tasks. So if we go back to the figure here-- sorry.

**53:10 · dòng 509** It's like our instruction is going to be whatever prompt we give for some agentic task.

**53:16 · dòng 510** And then our output is everything the teacher model did to solve that task. And then-- oops.

**53:24 · dòng 511** Then we're going to be focusing on a diversity of tasks and environments and hoping that the student learns the task execution from the teacher.

**53:31 · dòng 512** And so an example of this comes from this OpenThoughts-Agent paper.

**53:35 · dòng 513** And they give this task, locate all files, case insensitive, whose names end with .example.com under the current directory, but ignore anything inside the beta subdirectory.

**53:45 · dòng 514** Capture both standard out and standard error of the command for inclusion in the generated task. And then it says, OK, this is the teacher agent.

**53:54 · dòng 515** It says, I need to capture both standard out and standard error. Here, it writes a command. The terminal responds with the response of that command.

**54:04 · dòng 516** And then it says I should verify. So it outputs what was captured and it sees that was correct. So it says both standard out and standard error were captured.

**54:12 · dòng 517** This is 48 bytes of content. I'm going to say that I've completed the task.

**54:16 · dòng 518** And so in the OpenThoughts-Agent paper, they actually don't even always verify the accuracy of the teacher.

**54:24 · dòng 519** They just say, we're going to use very capable teachers, and hopefully they can solve all the tasks that we've sampled from all of these dataset.

**54:31 · dòng 520** And then they run this and then they SFT a model on these outputs. And so this was the pipeline that they used.

**54:38 · dòng 521** They source tasks from a bunch of papers and Hugging Face repositories, and they mix them together to find which ones are useful in conjunction with one another.

**54:49 · dòng 522** They filter to a few that they find to be very good. They select a teacher model.

**54:53 · dòng 523** Interestingly, they find that you shouldn't always use the best model as a teacher.

**54:57 · dòng 524** We'll talk about the intuition for this a little bit more with on-policy distillation.

**55:01 · dòng 525** But sometimes, if you're going to use GPT 5.6 to train like a 3D model, that's not always the best,

**55:07 · dòng 526** because GPT 5.6 is so much more capable than that 3D model, then you're going to have problems where the model is not able to learn from it.

**55:16 · dòng 527** So you want to select a teacher that's actually closer a bit to your student incapabilities.

**55:20 · dòng 528** You generate rollouts from that teacher, then you filter those rollouts based on some criteria.

**55:25 · dòng 529** And so they did different length filtering and stuff, but sometimes your filter might just be, was the teacher correct if you have a verifier?

**55:32 · dòng 530** And then that's how you get your final recipe for fine tuning the model.

**55:35 · dòng 531** And I put this note here, stay tuned for the agent data lectures, because I believe John, when he teaches that, is going to go a lot more in depth about some of these things.

**55:44 · dòng 532** But just to show you some results here, they show that dataset size on the x-axis and accuracy

**55:52 · dòng 533** on the y-axis, as you train on more data from all of these different benchmarks, the model gets better. So SFT is like a nice method.

**56:01 · dòng 534** When you have a strong teacher, you have good data.

**56:03 · dòng 535** You can just fine tune and it looks like, as your data size increases, you can get models that are better and better.

**56:09 · dòng 536** And so SFT does a nice job of using a lot of data to over time improve your model.

**56:15 · dòng 538** And just another example paper that I wanted to throw in is FireAct, which came out a little bit after ReAct, and it was about fine tuning agents.

**56:25 · dòng 539** And so the idea here was just take a bunch of these questions from all of these dataset benchmarks, and you run different reasoning design patterns.

**56:36 · dòng 540** I believe we talked about all of these in a prior lecture. So we have Chain of Thought, ReAct, Reflection. We run a capable teacher model.

**56:42 · dòng 541** In this case, GPT 4, and we generate trajectories. They do check if they're correct and remove the ones that aren't.

**56:49 · dòng 542** And then they reformat them into ReAct format and fine tune Llama2 on it.

**56:55 · dòng 543** And then when you get a new question, the language model is able to implicitly select which reasoning strategy it uses, because it was trained on all of them and then solve the task.

**57:06 · dòng 544** And so they fine tune Llama2 on GPT 4 rollouts.

**57:09 · dòng 545** And then they find that, interestingly, that when you prompt GPT 3.5 with ReAct, for instance,

**57:17 · dòng 546** you can actually get Llama-2-13B to be better as an agent by doing this FireAct, you get 34% accuracy versus 31%.

**57:25 · dòng 547** And then when you fine tune GPT 3.5, because OpenAI used to have all these APIs that allowed you to fine tune models, you can even make it better.

**57:31 · dòng 548** But this was just showing that there's some lift from doing this teacher-based SFT. Any questions about SFT?

**57:38 · dòng 549** That should hopefully be a pretty straightforward method, but very, very commonly used. Yes. Is this what you would call distillation?

**57:47 · dòng 550** Yeah, so there's two-- there's actually many, many distillation algorithms, but yes, people call this distillation. There's hard distillation, which is what I just talked about. SFT is hard distillation.

**57:55 · dòng 551** Then we're going to talk about on-policy distillation in a bit, which is doing more.

**57:59 · dòng 552** If you have an open weight or white box model, you can do even more from it.

**58:04 · dòng 553** Here, you can do this, because you just can take the traces from the teacher model, but there's actually cool things you can do if you have access to the weights in model 2. Good question.

**58:12 · dòng 554** Any other questions? Cool. Let's talk about reinforcement learning.

**58:18 · dòng 556** So reinforcement learning for agents, the way that we typically do this is we are going to roll out the student on agentic tasks and reward the student for successfully completing the task.

**58:28 · dòng 557** And we will, again, focus on varying the environments.

**58:30 · dòng 558** And also task complexity is another thing that you vary in RL, but verifiability of the task is super key here. What is verifiability mean?

**58:39 · dòng 559** Well, a lot of times it's like, can you get a truly verifiable reward, which is nice. For coding, you can pass unit tests and stuff like that.

**58:46 · dòng 560** You can also use an LM as a judge if verifiability isn't strictly possible in your environment, but you do need some way of assigning a reward.

**58:53 · dòng 561** And so just to go back to the open source agent paper, I took the exact same example. But here, we might have a ground truth of these.

**59:01 · dòng 562** This was the expected output.

**59:02 · dòng 563** And so, if we get an exact match when we compare the output file to the expected output file, then we give it a reward and then the student model gets rewarded for doing that.

**59:12 · dòng 564** And I'll show you algorithmically how that actually happens.

**59:16 · dòng 565** But yeah, so we just run this several times and run several tasks to do this.

**59:23 · dòng 566** So two methods that are used for reinforcement learning.

**59:25 · dòng 567** There are many, many more than this, but two common ones are PPO and GRPO. And so this comes from this DeepSeek math paper, I believe.

**59:34 · dòng 568** And the paper that actually came up with GRPO, it's actually kind of interesting, because GRPO is a very, very impactful method,

**59:42 · dòng 569** but it's buried on page 10 of a paper that's talking about a dozen other things. So it's an interesting read.

**59:49 · dòng 570** But GRPO is actually very, very impactful. So we're going to start by talking about PPO. The way that PPO works is we have our policy model.

**59:57 · dòng 571** This is the model that we're optimizing. We generate an output. And then we score it on three different models.

**01:00:03 · dòng 572** So our reward model will be something that was trained, or is like a verifiable reward from the environment, but we train it to score the model.

**01:00:13 · dòng 573** We have the reference model, which is a unoptimized version of the model.

**01:00:18 · dòng 574** And we do this, because in RL you're straying the model from its initial distribution.

**01:00:24 · dòng 575** And so you can end up with weird behavior if you don't regularize it back to the base model somehow. And then we have a value model.

**01:00:30 · dòng 576** And the value model is typically-- it doesn't have to be, but it's typically the same as the policy model, but you have it outputting a scalar score for every token.

**01:00:38 · dòng 577** So the policy model maybe tries to solve the task.

**01:00:42 · dòng 578** Then for every token, we give it a score of how useful we think this part of the trajectory was towards getting to the final answer.

**01:00:49 · dòng 579** And then we will get a reward from combining the KL divergence from the reference model and what the reward model scored.

**01:00:57 · dòng 580** We get a value per token from the value model.

**01:00:59 · dòng 581** We use generalized advantage estimate to assign blame, basically, to each token.

**01:01:05 · dòng 582** And then this gives us an advantage and we can use that to update our policy model.

**01:01:10 · dòng 583** So this is kind of what I just talked through, but we generate an output. We get the KL divergence per token.

**01:01:16 · dòng 585** We get one reward for the entire output and we get the value per token. This gives us a per token reward and a per token value.

**01:01:24 · dòng 586** We use this generalized advantage estimate, which is how useful is this token compared to other possible tokens that we could have output at this stage.

**01:01:32 · dòng 587** And this comes from a John Schulman paper.

**01:01:35 · dòng 588** And then, ultimately, we use that to update the model based on, basically, was this token better than the average token we could have output?

**01:01:44 · dòng 589** If yes, then we give the model some boost to make that token more likely. Otherwise, if it was less useful, we degrade that token.

**01:01:53 · dòng 590** And so this is how you RL the model based on the reward. So there's some challenges with PPO.

**01:01:59 · dòng 591** First of all, there's four models to keep in memory.

**01:02:02 · dòng 592** So yeah, all four of these have to be saved in memory when you're running this, which the reward model, like I said, could be an external reward from the environment.

**01:02:13 · dòng 593** But certainly the reference model, value model and policy model all have to be in memory and that gets kind of expensive. Also, there's two models that you have to train at every step.

**01:02:22 · dòng 594** The value model is a trained model that updates as the policy model updates.

**01:02:26 · dòng 595** So you now have two models to take a gradient step on, which means you have to have the optimizer state and all of that saved in memory as well.

**01:02:32 · dòng 596** And it's also time expensive.

**01:02:37 · dòng 597** Then there's also several expensive per token steps since we're computing the generalized advantage estimate, which requires computing the value over all tokens.

**01:02:46 · dòng 598** And so you have the forward pass over all of these tokens.

**01:02:49 · dòng 599** And so these are some problems, I guess, with PPO that GRPO resolves.

**01:02:54 · dòng 600** So if we look at GRPO, we start with the policy model and we output several outputs. So we try to solve the task many, many times.

**01:03:02 · dòng 601** And this is what-- this creates what we call a group.

**01:03:06 · dòng 602** Then we have token level KL still, but our reward is per output. And now, we have several rewards.

**01:03:13 · dòng 603** And so every one of these outputs we gave it a reward. And then we get a group advantage. And I'm going to show you this in some equations.

**01:03:22 · dòng 604** But basically, what we look at is, first of all, we have three models to keep in memory.

**01:03:27 · dòng 605** And the reward model, like I said, doesn't even have to be a model.

**01:03:30 · dòng 606** So we really just care about keeping our policy model and our reference model in memory. And we no longer need a value estimate. And then only one model to train at every step.

**01:03:40 · dòng 607** And only the KL is per token. Everything else is at the whole output level. So this becomes a lot more efficient.

**01:03:47 · dòng 608** And so, let's talk about how this advantage calculation is done.

**01:03:50 · dòng 609** So how do we do advantage calculation without a value model?

**01:03:53 · dòng 610** And so the idea is we actually just compute the z-score for every output reward.

**01:03:59 · dòng 611** So like I said, we have our policy model that outputs all of these different potential rollouts.

**01:04:05 · dòng 612** And then our reward model gives them, let's say, it's a coding task, actually. We try to solve the coding task a dozen times.

**01:04:12 · dòng 613** And maybe three out of those times, we maybe have 10 unit tests.

**01:04:16 · dòng 614** And so a 70% of the unit tests pass on these three and 60% pass on these three. And so our reward is like how many unit tests did we pass.

**01:04:24 · dòng 615** And so then we can compute our advantage based on the mean reward. So maybe on average we pass 40% of test cases.

**01:04:32 · dòng 616** And so some of those rollouts will have passed 7 out of 10, and the average one passed 4 out of 10.

**01:04:38 · dòng 617** So then a particular output was better than the other outputs we can say, because it had a higher reward. And then we divide by the standard deviation.

**01:04:46 · dòng 618** This is how we make it a z-score.

**01:04:49 · dòng 619** And so you can say, how many standard deviations above the mean was I?

**01:04:52 · dòng 620** And then, now, we have this advantage that we can go and propagate back to the policy model.

**01:04:57 · dòng 621** And so I'm going to show you a scary equation, but it's simple when you break it down. This is the GRPO update rule.

**01:05:05 · dòng 622** And so let's talk about this piece by piece.

**01:05:09 · dòng 623** So this is the expectation over a prompt pulled from our dataset and a group of sampled outputs for that prompt.

**01:05:16 · dòng 624** So this whole idea of, we're sampling multiple outputs here for a given query that we've sampled from our pool of tasks.

**01:05:23 · dòng 625** We're going to average over the group and average over the number of tokens in the response to get our update rule, our score.

**01:05:32 · dòng 626** And we are going to look at, how important was this token based on our new policy compared to our old?

**01:05:37 · dòng 627** So all this is looking at is, how likely was this token to be output by our current policy that we're optimizing, divided by how likely was this token to be output by our old policy?

**01:05:47 · dòng 628** So this gives you, basically, a score.

**01:05:50 · dòng 629** If you get 1.0, it means it was equally likely pre and post our optimization.

**01:05:55 · dòng 630** If you get above 1, it means our optimization has pushed this to be a more likely token. If it's below 1, it means this was a less likely token.

**01:06:03 · dòng 631** We multiply this by the advantage, which remember, we computed based on how good was this output compared to other outputs.

**01:06:10 · dòng 632** And then this is a stability thing where it's like, basically, in RL, you could end up pushing the model really, really far down a path.

**01:06:19 · dòng 633** That's like, the model already knows that this was a good thing to do, and it ended up being really good and you could keep pushing it.

**01:06:27 · dòng 634** So we clip the reward to essentially stay within a certain bounds so that we're not over optimizing on a particular trace that's really good.

**01:06:36 · dòng 635** And then separately, we also make sure we don't deviate too far from the reference model. So we have the KL divergence here.

**01:06:42 · dòng 636** And I think, probably, if you use the first time you're seeing the equation, you probably didn't understand it fully from what I just presented, but hopefully this gave you an intuition of what GRPO is doing.

**01:06:53 · dòng 637** So any questions about that? Otherwise, I'll talk about a real world example. So this comes from the DeepSeek-R1 paper.

**01:07:03 · dòng 638** And essentially, they take the base model and they run RL on it to produce DeepSeek-R1 zero.

**01:07:09 · dòng 639** Then they sample from that to get reasoning prompts that they then use to cold start SFT for the base model again. And they run RL on that.

**01:07:17 · dòng 640** And they do this sort of iterative process. And then now, they have SFT again and RL again. And this is how they produce DeepSeek R1. So I wanted to show this just to make the case that people use.

**01:07:27 · dòng 641** You can actually RL from nothing to get a model that can actually do reasoning. But in practice, people typically SFT and then RL.

**01:07:35 · dòng 642** And then we have GRPO versus PPO for DeepSeek-R1, and you can see that they find that GRPO was better

**01:07:44 · dòng 643** on doing these math tasks, which is nice because it's also simpler to run more efficient. OK, a question. Yeah.

**01:07:51 · dòng 644** Can you talk about, what would you focus on in the SFT part, or focus on RL part? Yeah, yeah.

**01:07:59 · dòng 645** So the question is, what would you focus on in SFT, and what would you focus on in RL?

**01:08:03 · dòng 646** Typically, the SFT is almost meant to bootstrap like reasoning in the model. So you start from a base model that can't do reasoning.

**01:08:10 · dòng 647** You SFT to get it to the point where it can start to solve the tasks.

**01:08:13 · dòng 648** And then once you can start to solve the tasks, then RL is all about creating diverse and complicated environments that the model should be able to solve.

**01:08:23 · dòng 649** And so, essentially, to train a frontier model, you actually need to use RL, because there is no teacher that could just SFT from. So that's one reason to do it.

**01:08:32 · dòng 650** Another one is typically, the model can learn better when it's doing RL, because in the RL setting

**01:08:40 · dòng 651** the model is on policy, which means it's taking the actions that it would choose to take there instead of just showing it like, this is what the best thing you could have done was or what a teacher does.

**01:08:50 · dòng 652** So I think it's useful for the learning trajectory.

**01:08:52 · dòng 653** You could honestly do either of these things with SFT or RL, but typically, it's easier for a smaller model to learn with RL, I guess, is one answer.

**01:09:01 · dòng 654** Yeah, it's a good question, though. Maybe not fully satisfying. There's a deeper discussion that could happen here. But yeah. Another question? Yeah.

**01:09:08 · dòng 655** If the RL result is not even better than SFT just because RL? What's the question, sorry?

**01:09:15 · dòng 656** So if you do RL and you realize that it's even worse, would you still do-- Oh, the question is, if you do RL and realized that it was worse than the SFT, would you still do it?

**01:09:24 · dòng 657** I mean, I think this is all dependent on your setting, but probably not. I think, yeah, if the SFT is better, just do that. Yeah, good question. But sometimes SFT isn't an option.

**01:09:33 · dòng 658** Like, if you're training a frontier model and you don't have a teacher. But, yeah. Cool.

**01:09:38 · dòng 660** The last method we'll talk about here, and I have to go a little quick, because we're running out of time is on-policy distillation. But I do think this method has a really elegant motivation.

**01:09:47 · dòng 661** And so the example I want to show you comes from this Thinking Machines' blog post, which is this chess game.

**01:09:53 · dòng 662** And so you can learn chess a few ways.

**01:09:57 · dòng 663** One way you could learn chess is, you could go on YouTube and watch Magnus Carlsen and Hikaru, some of the best chess players in the world.

**01:10:05 · dòng 664** Watch them play their games and talk about what they did.

**01:10:08 · dòng 665** But I would argue if this is the only way that you try to learn chess, you probably won't get very good at chess.

**01:10:14 · dòng 666** Because these guys are Elo 2,700-3,000, stuff like that.

**01:10:19 · dòng 667** And so, you're watching the best of the best play games that are getting into moves that you'll never see. Unless you are that good, which some of you may be.

**01:10:27 · dòng 668** I'm not actually very good at chess at all.

**01:10:29 · dòng 669** And so the other way you can learn chess is by playing a game and having a coach tell you, was that move good or bad?

**01:10:36 · dòng 670** And that is a lot better of a way to at least learn chess, because in one instance, you're just watching the best of the best do what they do and trying to learn as much as you can from it.

**01:10:45 · dòng 671** On the other instance, you're trying things and learning from the trials. So this is the idea on-policy distillation.

**01:10:51 · dòng 672** And so, here's an example of SFT versus RL versus on-policy distillation. We start with a prompt, what is the answer to this question?

**01:11:00 · dòng 673** And then we have SFT where the teacher solves the problem.

**01:11:03 · dòng 674** And we use the cross entropy loss and we train the student, how likely was it to predict each of these tokens? And we update based on that.

**01:11:11 · dòng 675** But maybe our student was actually not even in the ballpark. It didn't know order of operations. And so it said 5 plus 2 is 7.

**01:11:19 · dòng 676** And then does this multiplication, which is completely incorrect. And so we get reward 0.

**01:11:25 · dòng 677** This is also not that great, because the student has learned that it was wrong, but it's very confusing. It doesn't know where it messed up.

**01:11:32 · dòng 678** So on policy distillation, if we have access to the log probabilities of the teacher, so it does have to be a white box model,

**01:11:40 · dòng 679** but then we can take what the student output and we can score each of these tokens based on how likely the teacher was to have output that token.

**01:11:47 · dòng 680** And so we can say, we start with 5 plus, and then all of a sudden, the student had output 2 and the teacher says, that

**01:11:54 · dòng 681** was a really, really bad next token to output, because you're dropping the parentheses. And so this is not a good order to run this task.

**01:12:04 · dòng 682** And so this is the idea on-policy distillation is you apply the reward based on the teacher's conditional log probability instead of the students.

**01:12:12 · dòng 683** And you do it on-policy. So here's the comparison.

**01:12:16 · dòng 684** We say our sampling for supervised fine tuning versus reinforcement learning versus on-policy distillation.

**01:12:21 · dòng 685** Our sampling is off-policy for SFT, because it's the teacher's policy that we're sampling from.

**01:12:25 · dòng 686** Whereas reinforcement learning and on-policy distillation, we're sampling from the student both times.

**01:12:30 · dòng 687** And the reward signal is dense for both SFT and on-policy distillation, because per token we have a score.

**01:12:37 · dòng 688** But reinforcement learning is sparse because we only get a reward on the entire output. And so this is the loss function that we use. It's the reverse KL divergence.

**01:12:46 · dòng 689** And we're essentially saying the expectation over the response that's sampled from the policy, and we just look at the difference in the log probs between the student and the teacher.

**01:12:53 · dòng 690** That's what this is saying.

**01:12:55 · dòng 691** And so an example, this is a problem, which is meant to be testing real world reasoning.

**01:13:01 · dòng 692** We place ice cubes in a frying pan and then we give it a math problem. We add 5 ice cubes and then we double it. And this is just to be distracting.

**01:13:09 · dòng 693** And then the student outputs, how many total ice cubes are in the pan?

**01:13:12 · dòng 694** The answer you're supposed to output is 0, because the frying pan is on and the ice cubes are going to melt.

**01:13:17 · dòng 695** But the student does a math problem to determine that there's 20 ice cubes in the frying pan after like an hour.

**01:13:23 · dòng 696** And so, the teacher you can see we reward per token, and you could see that the student is penalized

**01:13:32 · dòng 697** for saying things like, oh, the ice cubes are not melting or removed during the frying process and stuff like that, because the teacher understands

**01:13:40 · dòng 698** that the point of the problem is that you understand the physical intuition that the ice cubes will melt.

**01:13:46 · dòng 699** And so I'm moving a bit quickly here, just in the interest of time. But just a real world example is training the Qwen3 model series.

**01:13:53 · dòng 700** So they start by taking their base models. They do SFT on Long Chain of Thought. They do reasoning RL.

**01:14:00 · dòng 701** They add more thinking to the model.

**01:14:04 · dòng 702** They do more RL and they get these really capable large models. 235B, 22 active billion active parameters and 32B.

**01:14:13 · dòng 703** And then for all of their smaller models, they want to just take the base models and do on-policy distillation from these teachers.

**01:14:21 · dòng 704** And so this is how they produce all the Qwen models that are below the 32B scale.

**01:14:27 · dòng 705** And they actually find that you could have done the same RL process with the models.

**01:14:32 · dòng 706** And so this is looking at off-policy distillation, which is SFT.

**01:14:39 · dòng 707** And they find that you got like 55% accuracy on AIME. With reinforcement learning, we can get up to 67% accuracy.

**01:14:46 · dòng 708** But with on-policy distillation, we get highest of 74% accuracy. And it actually was way less expensive to do this. We did it in fewer GPU hours.

**01:14:55 · dòng 709** So this is a strong motivation for on-policy distillation.

**01:14:59 · dòng 710** And then this slide is just comparing the three of, where do we get the trajectories, where does the learning signal come from, and what is the objective function?

**01:15:06 · dòng 711** So I just put this as a little reference sheet for you, but we covered all of this in the prior slides.

**01:15:11 · dòng 712** So sorry I'm going a little quick here, but any questions about on-policy distillation? Yeah.

**01:15:17 · dòng 713** But would enough GPU hours within on-policy distillation and SFT get converge to the same model?

**01:15:24 · dòng 714** Yeah, the question is, with enough GPU hours, would on-policy distillation SFT converge to the same model?

**01:15:29 · dòng 715** I don't know the theoretical computations behind it, but intuitively, I think, yes, in the limit if you're spending a lot of compute.

**01:15:37 · dòng 716** Yeah, good question. Any other questions? Cool.

**01:15:43 · dòng 718** Then I'm going to talk about optimization with agents, which can be a quick section. First of all, we'll talk about self-improvement. So there's this paper called The Darwin Gödel Machine.

**01:15:52 · dòng 719** And the idea is that the agent modifies its own harness.

**01:15:55 · dòng 720** And so we start with a archive of all of these things that we've tried. And these are full commits in a repo history.

**01:16:04 · dòng 721** And then we allow the model-- it's running its own code and it can self-modify.

**01:16:09 · dòng 722** So we select the parent to self-modify proportional to the performance scores on some benchmark and inversely proportional to the number of children.

**01:16:16 · dòng 723** So we're trying to explore more. And then we evaluate and we add this as a child.

**01:16:21 · dòng 724** And so, you could see, we have this sort of branching history of all of these harnesses that we tried.

**01:16:26 · dòng 725** And we over time learn these are things that you should include in your harness. So on context limit, you should compact.

**01:16:33 · dòng 726** It was something that it discovered that you should summarize your context.

**01:16:37 · dòng 727** And things about history of where patch generations more granular file viewing, all of these things are edits that it made to its own code.

**01:16:45 · dòng 728** And you could see, over time the model over iterations, it self improves and modifies itself,

**01:16:52 · dòng 729** and that this open-ended exploration and self-improvement were both necessary.

**01:16:57 · dòng 730** So the self-improvement idea is the model-- the parent is modifying itself, rather than you have some meta-agent that just modifies all of the potential candidate children.

**01:17:07 · dòng 731** And the open-ended exploration is that idea of sampling past things in the trace in the history, rather than always building on your latest or greatest model.

**01:17:16 · dòng 732** And so they find that you get better performance by doing that. And then this meta-harness paper is very similar.

**01:17:22 · dòng 733** Idea is, an agent is writing harness code, and looking at all of the things that it's tried in the past, and just iterating on harness code.

**01:17:29 · dòng 734** They find that the meta-harness is better than other evolution strategies and scores highest on this terminal bench.

**01:17:36 · dòng 735** And so the idea is the agent can optimize itself, and that's all I wanted to convey with that. Another thing to talk about is auto research.

**01:17:44 · dòng 736** This is like an idea that I think many people have had, but Andrej Karpathy definitely popularized it.

**01:17:49 · dòng 737** And so the idea is that you have an agent working in a repo, and it can just read all of the context in that repo,

**01:17:56 · dòng 738** propose changes, commit them to the repo, and execute experiments, look at if the metrics approved.

**01:18:03 · dòng 739** If so, accept the change.

**01:18:05 · dòng 740** If not, revert the change, log it to a log file and just keep repeating.

**01:18:09 · dòng 741** And so he has a specific prompt that he uses, but the setting that he really initialized using it for was auto research of training models on his nanochat speedrun, nanoGPT speedrun.

**01:18:20 · dòng 742** And you can see that it's making edits to the code base, like having the batch size changing the warm-down.

**01:18:27 · dòng 743** Eventually, it gets down all the way here to changing the random seed of training the model.

**01:18:31 · dòng 744** But you can see that the agent is just trying to propose experiments and try things within the repo. And so agents themselves are relatively capable optimizers.

**01:18:40 · dòng 745** You can set them up in an environment where they can log results, ideate, execute, and then the metric and evals become the most critical part to control.

**01:18:49 · dòng 746** So I think I'll pause on questions, because we're at time and I just want to get through the last bit. Which strategy should you use?

**01:18:57 · dòng 747** BetterTogether is a paper that shows weight and prompt optimization can work together to solve tasks, and so they find that sometimes you

**01:19:04 · dòng 748** should actually first optimize the prompts, then the weights and then the prompts again.

**01:19:10 · dòng 749** So this is an interesting argument of sometimes using them together is good.

**01:19:14 · dòng 750** The GEPA paper shows that prompt optimization can be more sample efficient than reinforcement learning. And so this is showing number of rollouts.

**01:19:22 · dòng 751** And you can see that GEPA in blue here improves a lot faster than GRPO.

**01:19:26 · dòng 752** And the OpenThoughts-Agent paper shows you that over time weight optimization is data hungry, but you can make use of a lot of examples.

**01:19:35 · dòng 753** So reasons to use context optimization, optimization on API access models. So some strong models don't provide fine tuning access.

**01:19:42 · dòng 754** So if you want to use the best models, sometimes you have to do context optimization.

**01:19:46 · dòng 755** If you need to rerun optimization frequently, like daily, something's changing about your system, context optimization is a lot faster. And environment interactions are expensive.

**01:19:55 · dòng 756** If every rollout is super expensive, you want something that's sample efficient. Reasons to use weight optimization. Context optimization might fail, especially for small models.

**01:20:04 · dòng 757** They aren't very prompt sensitive sometimes.

**01:20:06 · dòng 758** You have a capable teacher, but you want a cheaper model, then you could use distillation. And your context is getting too long.

**01:20:11 · dòng 759** So sometimes these context optimizations keep adding and adding and adding to your context.

**01:20:16 · dòng 760** And so you might want to do weight optimization to prevent that from happening. So that's my last slide. This was what we talked about today.

**01:20:24 · dòng 761** Sorry I went a little bit over, but I appreciate everyone's time. And hopefully, this was very useful to you guys.
