# Transcript lecture-05

ASR text preserved; timestamp labels removed, raw line numbers retained. Audio not verified.

**00:00 | line 5** Today's lecture is on Frameworks and Orchestration.

**00:09 | line 6** It's a very, very practical lecture. So I'm excited for you all.

**00:12 | line 7** We're going to get our hands dirty, with some programming today. So I'm going to start with a quick poll. By a show of hands, who in the room has used PyTorch before?

**00:22 | line 8** You want to raise your hand. Awesome, so almost everybody. It's fine if you haven't. We're not using PyTorch today.

**00:27 | line 9** But then you'll be familiar with what an abstraction means in a framework.

**00:32 | line 10** So what I'm showing here on this slide is what it would take to write backpropagation by hand, if you were to write it in just Python and NumPy.

**00:40 | line 11** And you have to do all of this math to calculate the derivative.

**00:45 | line 12** And then figure out how we're going to get the derivative, with respect to each of the weights in the model and apply them.

**00:53 | line 13** In PyTorch, all you have to do to write backpropagation is you write your forward pass, where you say what needs to be multiplied together and produce the outputs.

**01:00 | line 14** And then you just call loss.backward.

**01:02 | line 15** And this is nice because there was a lot of underlying math that's still going on, when we write things in PyTorch. And that it's still good to understand.

**01:10 | line 16** But we don't want to have to do this all by hand, every single time.

**01:12 | line 17** And so frameworks abstract away some of the underlying system details.

**01:18 | line 18** And in the rest of the course, our goal is to implement and understand these system details. That's what we're doing, in most of the lectures in this course.

**01:24 | line 19** But our goal for today is to understand these abstractions and the frameworks that make writing code for agents a lot easier.

**01:31 | line 20** So the learning objectives today are going to be to identify common frameworks used in agent system engineering, relate these abstractions introduced by the frameworks

**01:40 | line 21** back to the underlying system designs-- that we've been discussing throughout the course and we'll continue to discuss-- and assessing the usefulness of different tools for agent orchestration and reliability.

**01:50 | line 22** So hopefully, you'll get a taste of what these different tools can do.

**01:53 | line 23** We're going to start by talking about what does it mean to engineer agents.

**01:58 | line 24** We're going to talk about frameworks for writing workflows and agent programs.

**02:02 | line 25** Open source agent harnesses, that will be a brief summary of what exists in the space.

**02:07 | line 26** And then we'll talk about different libraries for orchestration, telemetry, and observation of agent workflows.

**02:14 | line 27** And then, finally, we'll conclude with some best practices and ongoing challenges in the space. So one thing-- I'll leave this up, for a second.

**02:22 | line 28** So if you want to take a picture or type this into your terminal, we're going to have code, today.

**02:27 | line 29** And if you want to scroll through the code, locally, I've posted the slides on the website. They should be up. And then, also, can use this GitHub repository.

**02:36 | line 30** We have a Jupyter Notebook.

**02:38 | line 31** If you put your open router key in, that we've sent to you all, it should cost less than $1 to run this. So you can follow along with the code.

**02:46 | line 32** But that's up to you, if you want to do that.

**02:49 | line 33** All right, so let's get started with what does it mean to engineer agents? I would say, there are these three pillars of AI systems.

**02:58 | line 35** We talked about this, a little bit, in the first lecture. But there are three things. There's the system, itself. So the language model or the compound AI system or the agent.

**03:07 | line 36** It's something that you have to build. You also have your data.

**03:10 | line 37** This could be like training data rollouts, demonstrations, human feedback-- all of these things that are passed into your system to make it better or actually produced by your system, in the case of rollouts.

**03:20 | line 38** And you also have your evaluation and metric, which you have to define for your system.

**03:24 | line 39** So it could be things like pass rate or we have exact match, if it's like an information extraction task, the LLM as a judge could be your metric.

**03:33 | line 40** And so building an AI system, all that you need is, you can throw a system together. You can build your agent.

**03:41 | line 41** And I'll show you, today, how you can build an agent, without any data or any evals.

**03:44 | line 42** But if you want to engineer an AI system, then you need all three.

**03:48 | line 43** And I'm going to talk about how all of these three are built into the frameworks.

**03:52 | line 44** So we talk about these, throughout the course, just to give you a sense of where we are coming from, where we're headed.

**03:58 | line 45** These are all the lectures that we will be covering in this course. And we're still in the system part of the course.

**04:03 | line 46** But soon enough, we'll be talking about data, metrics, and later, emerging topics.

**04:08 | line 47** So I want this to be clear that when you're engineering AI systems, it's not just about building the system, which is still what we're talking about, right now.

**04:15 | line 48** But you really do have to think about your data and your evaluations. So I'm going to talk about the Framework Landscape.

**04:23 | line 49** So here, let me get my animations up.

**04:26 | line 50** So basically, what we're going to look at, here, is a spectrum of agency. So on the left, we have models.

**04:35 | line 51** These are small parts of a larger system. Then we have workflows or compound AI systems.

**04:42 | line 52** And so this is like, you have multiple model calls strung together to complete a task. There could be some sort of looping and control flow.

**04:50 | line 53** The main thing is, that the control flow lies in the program. So you are writing what goes into the logic. So we need to call the model, three times.

**04:59 | line 54** We need to route to this model, for this case, this model, for the other case.

**05:03 | line 55** So you're writing a program that gets stepped through, and the model is just a piece of that program. And then, finally, all the way to the right, we have agents.

**05:10 | line 56** And here, the control flow is in the AI model, itself. And so, here, you might specify the task.

**05:18 | line 57** But it's actually the model that's deciding, I need to use this tool to complete this task.

**05:22 | line 58** Or I need to make this function call, and I need to call another model.

**05:27 | line 59** So where the control flow lies is what changes on this spectrum. And we have different frameworks for all of these things.

**05:34 | line 60** So we have OpenAI API, Anthropic API, LiteLLM. That's ways you can call a model.

**05:40 | line 61** If you want to build these workflows, where you chain together multiple calls of models to achieve some goal, then you could use something like DSPy or LangGraph.

**05:48 | line 62** And if you want to build an agent-- now, these things do blend together, because I'll show you how you can build agents with DSPy and LangGraph, also.

**05:55 | line 63** But there's specific libraries that are just about building agents. And then we also care about the reliability of these systems.

**06:03 | line 64** So there's tools like Temporal that make sure that the system can run, over long periods of time and stay functional. And then there's observability tools.

**06:11 | line 65** So we want to see what is actually happening, under the system, under the hood. When we're running it, are there errors? What does the trace look like?

**06:19 | line 66** That's what these Langfuse MLflow type tools are for.

**06:22 | line 67** And so in this lecture, we're going to start, by talking about the workflows of compound AI systems.

**06:27 | line 68** I guess I'm making somewhat of an assumption that you can figure out how to use the OpenAI API for yourself. But we will talk about these workflows and compound systems.

**06:36 | line 69** Then we're going to talk about these open source agent harnesses.

**06:39 | line 70** And finally, we're going to conclude by talking about these reliability and observation observability tools.

**06:46 | line 71** So any questions about the roadmap for this lecture?

**06:49 | line 72** This slide will come back, as I remind you of where we are on this spectrum. But yeah, any questions, here?

**06:56 | line 73** Cool, then I think one question I've gotten before is like, well, OK, like, are you just grabbing a bunch of libraries

**07:04 | line 74** and these are like random projects on GitHub and just showing these to us? I would say no.

**07:11 | line 75** And a quick slide to justify this is, like you can see these are very popular repositories. So they have a lot of stars on GitHub.

**07:16 | line 76** But actually, if you look for jobs in agent engineering and just Google it, you'll see DSPy and LangGraph are like on some job listings.

**07:23 | line 77** They are required skills or recommended skills.

**07:26 | line 78** So these are things that are actually practically used in the industry, if you're going to be an agent engineer.

**07:32 | line 79** So to recap on what we've talked about so far, engineering AI systems requires the three core components-- the data, the system, and the evals.

**07:41 | line 80** The spectrum of agency ranges from the models to the workflows to the agents.

**07:45 | line 81** And that's, where does the agency lie-- does it lie in your code or does it lie in the system deciding what code to run?

**07:51 | line 82** And then there's frameworks for each level of this spectrum.

**07:55 | line 83** And then there's also frameworks dedicated to the observability and reliability of these systems.

**08:00 | line 84** So now we're going to talk about some of the frameworks for workflows and programs. But before I jump into it, any questions so far?

**08:08 | line 86** Yes.

**08:13 | line 87** Are you distinct between the observability and the reliability differences? Yeah, that's a good question.

**08:20 | line 88** So the question is, what is the difference between observability and reliability? In practice, a lot of these things blend together.

**08:26 | line 89** So I'm creating a bit of a taxonomy, where there isn't necessarily one.

**08:31 | line 90** But the way I would draw the distinction is that the observability is meant to be about looking at what is happening and traces.

**08:38 | line 91** And if there's errors and stuff like that, it's surfacing it to you to go and fix it. Whereas the reliability tools, they do all of those things.

**08:46 | line 92** But on top of that, it's like I need to make sure that if this crashes, it comes back online.

**08:51 | line 93** And it's automatically healing the system and stuff like that to make sure it continues running.

**08:55 | line 94** So the difference is like, is it surfacing it to you or is it automatically handling it? And then you look at it later, basically. Yeah, good question.

**09:02 | line 95** Any other questions?

**09:05 | line 96** Cool, then we are going to start, here, on our Framework Landscape.

**09:09 | line 97** So we're going to talk about these workflows and compound AI systems. And first, I'm going to talk about DSPy.

**09:15 | line 98** Now, full disclosure I'm biased because I worked on DSPy for a time, a few years ago. But I think this is a really, really good library.

**09:23 | line 99** So you know I'm coming with a bit of bias, but I think it's really great.

**09:26 | line 100** So we're going to start by talking about what are the three core ideas that you need to know about in DSPy. So the first thing is signatures.

**09:33 | line 101** And don't worry, I'm going to show you code for all of this, in a second.

**09:36 | line 102** So it's not like you have to internalize this and fully understand it, right on this slide. But the signatures are what the language model sees.

**09:44 | line 103** So it's strictly defining the inputs and outputs to the language model. Then we have modules.

**09:50 | line 104** And these define how the model is going to actually do the inference on these signatures.

**09:55 | line 105** So you can compose signatures and program logic into these callable functions. And that's a module.

**10:02 | line 106** And then we have optimizers, which will automatically improve the prompts and the weights in your system. So we're going to do, now, the live programming demo.

**10:10 | line 107** So if you have cloned the repo, you can follow along. If not, no worries. We're going to be doing it, up here. OK, I have a notebook here.

**10:18 | line 108** So we are going to start.

**10:20 | line 109** I'm just going to run some setup code that just loads all of the libraries.

**10:24 | line 110** And it's also going to open up something here that I want to show you all.

**10:29 | line 111** I had Claude build a little calendar application that we're going to refer back to today.

**10:34 | line 112** So this is going to be our external tool calling environment.

**10:40 | line 113** So the tools will be things like adding to the calendar, deleting from the calendar, moving events around and stuff.

**10:45 | line 114** So this is just to make things a little bit more visually interpretable, instead of just like all text, today.

**10:52 | line 115** But we'll come back to this calendar, here. So we're going to start with DSPy.

**10:59 | line 116** And within DSPy we're, going to start with signatures. So right here, this is a signature. And it's very simple.

**11:07 | line 117** I mean, I'll show you a class-based signature in a bit. But this is extremely simple. We're just defining the inputs and outputs.

**11:12 | line 118** We're saying the input to the model is going to be a message, and the output will be a response.

**11:17 | line 119** And so this is like you can imagine a little chat that we've just built here.

**11:21 | line 120** We specify predict-- We'll get into in a moment. But this is a module, here. And this is telling us how we should process the signature.

**11:30 | line 121** But predict is the simplest one.

**11:31 | line 122** So we're just basically giving the model a prompt that's framed around this. And so I'm going to send. I have built my chat module. So I pass a message to it.

**11:40 | line 123** And I say, "Hello, how are you?" And I ask for the response. So notice that the response, here, matches this. The message, here, matches this.

**11:48 | line 124** And if I run this, we should see-- well, there we go. "Hello, I'm doing well.

**11:54 | line 125** Thanks for asking." So I'm talking to, I believe, I set this up with GPT-5.4 Nano or something like that.

**12:01 | line 126** And so now the thing that's great about signatures is it's useful for structured input and output.

**12:07 | line 127** So you can imagine, before I would have to write a prompt-- if I want to do sentiment classification I'd have to write a prompt that describes, answer in this format, and make sure you respond in a specific way.

**12:18 | line 128** But if I just say, I want message, and I want to get sentiment, I can run this on I'm happy, I'm angry, I'm confused, I'm confused.

**12:24 | line 129** And we get positive, negative, negative. But something's actually bad, here. I'll answer your question, in a second.

**12:30 | line 130** I just want to point out what's bad is like, look, we've got positive lowercase, negative uppercase, negative-- like we didn't actually do a very strict way of defining what we wanted the output to look like.

**12:40 | line 131** And I'm going to show you, in a second, how we can make this more strict. But there was a question.

**12:43 | line 132** To enforce the signatures, whose libraries, because I see, you have both in the library. Like, what's the [INAUDIBLE] of enforcing the signature?

**12:52 | line 133** Yeah, yeah, yeah. Is it the same with chat-based base this on the LLM? That's a good question.

**12:57 | line 134** So the question, for anyone who didn't hear is like, how do you actually enforce that it follows the signature?

**13:02 | line 135** So there's something in DSPy that I'm not going to talk about, today, in depth, but it's called adapters.

**13:06 | line 136** Adapters are what turn your signature into a prompt that allows it to be processed and strictly adhered to.

**13:13 | line 137** Basically the adapter-- and I'll show you what a prompt actually looks like-- but it enforces either JSON following or following a certain format.

**13:22 | line 138** And then DSPy, itself, does the validation to make sure that it hit the format, correctly. Good question. Is there another question? I maybe saw a hand.

**13:31 | line 139** Yes.

**13:32 | line 140** Because when you explained, refusing this messages, just sentiment?

**13:36 | line 141** Or are we just relying on-- well, it's so the LLM is just assigning what it thinks the sentiment means, like I saw there? So I will show you in just a moment.

**13:44 | line 142** Oh, the question was, is the LLM just deciding what sentiment means?

**13:47 | line 143** Yes, but I'll show you, in a second, how we can do type enforcement on the outputs. Good question. And in fact, that's the next thing.

**13:55 | line 144** So we can apply types. So here's a type signature.

**13:59 | line 145** I feel that the string signatures are starting to get a little messy, here.

**14:03 | line 146** So in a second we're going to switch this to be something a little more class-based.

**14:07 | line 147** But here, we say the message is a string and the sentiment is a literal, which is positive, negative, neutral.

**14:14 | line 148** And here, I'm actually also adding comma here, which says we want another output. And we want the confidence, which is a float.

**14:22 | line 149** And you could also do things to specify that I want a float between x and y or stuff like that.

**14:28 | line 150** But now, if I run this, we get these predictions, which says sentiment positive, with confidence 0.98; sentiment negative, 0.9.

**14:38 | line 151** So you get this structured output, here. And now to the question of how does this actually get enforced?

**14:45 | line 152** We can look at how the prompt is actually written.

**14:48 | line 153** So you can see the adapter converted your prompt into something like this, which is your input fields are this, this, and this. All interactions will be structured like this.

**14:56 | line 154** You have message, then the sentiment. This is where you put your sentiment.

**15:00 | line 155** And then you can see respond with the following output fields. And then the response is in this format.

**15:05 | line 156** And then DSPy parses this back into the format-- or the prediction that you can actually use.

**15:12 | line 157** Any questions about how this works or what's going on, here? Yes.

**15:18 | line 158** If, say, the LLM does not follow the prompt, will it catch that, and then force it, like repeat, until it gets something valid?

**15:26 | line 159** Yeah, the question is, like if the LLM does not follow the prompt, will it catch it and repeat, and how does it handle that? Yes, so the adapters built into DSPy have fallbacks.

**15:36 | line 160** So the chat is the first thing it tries. This is considered the chat adapter. If that fails, it has a JSON adapter. You can also add custom adapters, eventually.

**15:45 | line 161** If it just can't do it, it will error. But yeah, it tries several things to get the output.

**15:53 | line 162** Any other questions? Cool.

**15:56 | line 163** Then all right, so now, how about when your signature gets more complicated, maybe let's stop using a string to define our signature.

**16:05 | line 164** You can do this. Now this is a signature class. And we're saying, the email is a dspy.Input of type string.

**16:13 | line 165** And so this is going to be about extracting event details from an email.

**16:16 | line 166** So let's say you get an email saying, there's a talk at 5:00 PM. Then what this can do is take that email.

**16:23 | line 167** It will extract what is the event name, what is the date. This is just coming from this date-time package.

**16:30 | line 168** And you can see we can do somewhat arbitrary types.

**16:33 | line 169** And DSPy will figure out how to format the model outputs to adhere to these types. So we say the date. We say the time.

**16:40 | line 170** Here we can give it a little hint, like use a 24-hour clock.

**16:43 | line 171** So this also goes into the prompt and gets formatted by DSPy.

**16:47 | line 172** And then we say duration in minutes and how long the event is, if it's in the email. With all of these types, you'll also see I did string or none.

**16:56 | line 173** And this is like, if it's not included, it can also just output none.

**16:59 | line 174** So there's a little bit of a nice complicated type handling, here. Yes, question.

**17:03 | line 175** Is the name of the variable the only thing that gives it a description as to what to look for? Like what if there were two dates in the email? That's a good question.

**17:11 | line 176** So the question is like is the name of the variable all it uses to know what to look for? Or what if there are two dates?

**17:19 | line 177** Now, the answer to that is, yes, you're limited to the signature.

**17:25 | line 178** So if there was, oh, it would have been really nice to tell the user this other thing about the email, but it's not in the signature-- it can't do that.

**17:32 | line 179** And the other thing is, the only thing it knows that it should put here is this word, "date." Like this is what defines what goes here.

**17:39 | line 180** Now if you add a description, it gets other descriptions of what should go into this slot.

**17:44 | line 181** But otherwise, it's just, literally, using the word "date" and its type. It knows its type, too, to decide what goes here.

**17:50 | line 182** So this is maybe the difference between an agentic thing, where it's making a lot of decisions about what it should tell you about versus we've told it, very strictly, this is what we want as inputs and outputs.

**18:01 | line 183** It's a good question. Another question?

**18:03 | line 184** Like you have like a system prompt, like I know that it says, like this is the name, and is how you extract names, this is where to find it. Yeah, yeah.

**18:11 | line 185** The question is, could you have a system prompt that tells you some of these details about how to do this?

**18:16 | line 186** So yes, and in fact, this is the equivalent of a system prompt in DSPy. This is a little bit of a weird, like a hack.

**18:23 | line 187** But we take the docstring from the function or the class and use that as a system prompt.

**18:29 | line 188** So if I was like, if there are multiple dates, pick the first one-- like I could put that here, or something like that. So that's how you can do those things.

**18:37 | line 189** Yeah, another question. It's better to be less descriptive with that string? Or is it does that help it? Good question.

**18:44 | line 190** The question is, like is it better to be less descriptive or should you put a lot of detail into that string? I think it depends on your task. Another thing I'll show you, in a moment, is optimizers in DSPy.

**18:53 | line 191** And what optimizers do is take this string and optimize it for you.

**18:56 | line 192** So I think the most important thing is to put every thing that's key and essential to your task here. And then the little details, let the optimizer figure it out.

**19:06 | line 193** Good question. I think I'm going to move on, just in the interest of time. But save your questions. And I'll leave a spot to ask questions, again, in a moment.

**19:13 | line 194** Oh, yeah, so I want to actually run this.

**19:15 | line 195** So you can see here we have a meeting scheduled for this Friday, October 9 at 10:00 AM. And it extracted it. It said the event name is meeting.

**19:23 | line 196** Here's the date. Here is the time. And we don't know the duration. So that's how that worked.

**19:29 | line 197** And then you can see, it did the same thing, where it formatted this into a prompt, where this is what the prompt looked like.

**19:36 | line 198** And then we got the output from the model for that.

**19:39 | line 199** Cool, I guess maybe if there is one question about signatures, just anything that's confusing.

**19:45 | line 200** Anyone have a final question about signatures, before I move on? Cool, OK. Oh, yes. Last question?

**19:52 | line 201** Does DSPy handle signatures in an LLM way or in a deterministic way?

**19:59 | line 202** OK, the question is, maybe, if I'm understanding correctly, the question is like is the conversion from the signature

**20:06 | line 203** code to the prompt done by an LLM or is it done deterministically? The answer is that it's done deterministically, yeah, mm-hmm.

**20:14 | line 204** Cool.

**20:15 | line 205** So modules-- so sometimes you might want a different inference strategy than the default predict that I showed you. So here, I have a chain of thought.

**20:24 | line 206** And so all this does-- I think it's easiest, if I just show you.

**20:28 | line 207** This is the same signature, the extract event one that we just defined.

**20:32 | line 208** And we're going to run this with a chain-of-thought, instead of predict. And you'll see that it added this reasoning. The order, here, kind of matters, actually.

**20:40 | line 209** So if the prediction, the first thing it produced was reasoning, to say, OK, the email stated this, this, this, this-- all of these details-- and now it's going to put these other fields.

**20:50 | line 210** So what chain-of-thought does is it just simply actually adds a reasoning output to make sure that the model reasons through what it's going to output before it says the rest of the output.

**21:01 | line 211** And then I'm going to show you, this is not to demonstrate anything about modules.

**21:06 | line 212** But I just want to have two signatures for the next part, where I compose stuff. So here's another thing.

**21:12 | line 213** This is a signature I wrote to pick one emoji that best represents a calendar event.

**21:16 | line 214** And so we'll say the event name as input and the emoji as output. So I'm going to say dentist.

**21:22 | line 215** And you can see, it decided that a tooth emoji would be something that relates nicely to that. Yeah, we have a quick question.

**21:30 | line 216** I'm just curious, kind of like architectural standpoint.

**21:32 | line 217** Why have that system run it as a-- and not as a comment, rather than another variable that's like prompt? What's the advantage of this message?

**21:40 | line 218** Yeah, the question is like why have it as a system prompt, instead of another variable? I think that's a reasonable question.

**21:47 | line 219** So my role in the library was about the optimizer. So I didn't have a ton of sway over here.

**21:53 | line 220** I think this is somewhat-- I do think calling out the system prompt, there's only one system prompt per module.

**22:00 | line 221** And calling it out is a very easy to read thing for someone scrolling through.

**22:04 | line 222** Maybe it is intuitively nice, so when you look at the code-- oh, I'll just finish the thing I was going to say, and then you can share. But it's like nice that it's one thing.

**22:12 | line 223** It's when you're looking at the code, you can read, this is exactly what this signature is supposed to do. So there's some properties there.

**22:18 | line 224** But I guess maybe you have-- Under the hood, with that, of course, are dataclasses.

**22:22 | line 225** So what dataclasses do is that they read each of their arguments.

**22:25 | line 226** They read into their fields to do various things with the argument.

**22:28 | line 227** You'll notice, that each of the fields, right now, is some kind of input and output.

**22:31 | line 228** Imagine the validator would then say, oh, OK, we're going to look at the inputs, look at the outputs. And there can be an arbitrary number of them.

**22:40 | line 229** Suppose you wanted to design a scheme for which system prompt, you would have stage colon string is equal to DSPy system prompt, that's just great.

**22:48 | line 230** But then, maybe a different user showed up and say, you know what?

**22:51 | line 231** What we're going to write is-- user is going to write system prompt, colon, float is equal to DSPy dot system prompt.

**22:59 | line 232** And suddenly, that's a type error.

**23:00 | line 233** And then to be able to guard against this, then the adapter has to expend all of this work.

**23:04 | line 234** Then try to scan across every one of their fields, check the types, check if it's a string. OK, the user uses correctly. The user only get one system prompt, instead of many.

**23:12 | line 235** Or it's like this, structurally, makes it so that a mistake is literally impossible about how to put the system prompt. And so it makes more structural sense to the end user.

**23:20 | line 236** Yeah, that makes sense.

**23:21 | line 237** It's just maybe, it'd be like it blurs the line between executable and non-executable.

**23:25 | line 238** Yeah, yeah, I think it is confusing, a little bit, that it blurs the line between-- you're using documentation as an executable part of code. And I think that's a totally fair point.

**23:34 | line 239** It is kind of an interesting decision, yeah. Cool, all right.

**23:37 | line 240** So the next thing is that we can compose modules and include Python logic. So here, we have a dspy.Module.

**23:45 | line 241** And so I'm calling it update calendar from email.

**23:48 | line 242** So you can imagine what I'm going to try to accomplish here is we're going to call some Python code to update our calendar based on the email.

**23:54 | line 243** So I'm going to initialize it with two modules, here-- self.extract and self.pick_emoji, which is going to be a chain-of-thought for extracting the event and a chain-of-thought for picking the emoji.

**24:05 | line 244** So hopefully, everyone understands like everything that built up to here so, that we can get to this point. We have the signatures, we have the modules.

**24:12 | line 245** And now we're storing them, within this module.

**24:15 | line 246** And now we're going to define a forward pass, which is it's important that you call it a forward pass. This is kind of inspired by PyTorch.

**24:24 | line 247** And so we're going to say, the input is going to be an email, and the output will be a dspy.Prediction.

**24:32 | line 248** And so first thing we're going to do is extract from the email to get these details.

**24:35 | line 249** And so we call this module, here, self.extract with an email. And remember, this will return the date, the time, the name.

**24:43 | line 250** And so what we're going to say is, if the event name is none or the details or the date is none

**24:49 | line 251** or we don't have a start time-- we'll just say, this is like, you could probably poke holes in my code, here, but this is not something about the library.

**24:57 | line 252** This is like, I've made the decision, if I don't have the date, time, and name, I can't put it on my calendar. And so we're going to say, we're going to return event as None.

**25:04 | line 253** And the status was no event was found in the email.

**25:07 | line 254** So this is just Python, right?

**25:11 | line 255** So if there was an event found in the email, now I'm going to pick an emoji for it.

**25:16 | line 256** And I will use this tiny calendar API, SDK thing that I had Claude make for me, to say, add event-- which is the title date, start duration, minutes, and an emoji.

**25:27 | line 257** And we'll assume one hour, if it wasn't specified in the email.

**25:30 | line 258** And here, we'll return this event, which is just like some event type returned by tinycal.

**25:38 | line 259** I guess it's a dict. And then we'll say that we added it to the calendar. So let me run this to define the module.

**25:46 | line 260** And now you can see, we create the module.

**25:49 | line 261** And now we can pass-- remember, the input was email. So we're just going to pass an email, here.

**25:56 | line 262** We have a meeting scheduled for this Friday at 10:00 AM. So look quickly at the calendar, here. You can see Friday, there is no events.

**26:04 | line 263** But now, I will run this.

**26:05 | line 264** And you can see-- and the second thing was an email that doesn't have an event. So we ran it.

**26:12 | line 265** The first one said that it added to the calendar with some details about the event. And the other one says None, no event found in email.

**26:19 | line 266** And now if I look back at my calendar, you can see we have a meeting scheduled, here. So any questions about this?

**26:28 | line 267** Awesome, OK.

**26:30 | line 268** Now we're going to talk about optimizers, which is the part of the DSPy library that I'm actually most familiar with. This is what I did some research on, two or so years ago.

**26:41 | line 269** So the question that I want to motivate you in this section is like, OK, I just did this, but I used GPT-5.4 Nano.

**26:49 | line 270** Is there like-- maybe small is a weird thing to say to compare against Nano because we don't know how big it is and stuff-- but maybe, let's say, can a local or open weights model do this task, too?

**26:59 | line 271** And let's say it's something that would be efficient enough to be able to run on reasonable hardware.

**27:05 | line 272** So what we're going to do is, I've created 50 synthetic emails that are somewhat realistic. That have these gold labels.

**27:13 | line 273** So I have a folder of all these emails. So if you have the repo, locally, you can look at this.

**27:18 | line 274** But I'll show you an example, here, which is like OK, we have this, Dear Professor, My thesis committee meeting is here, at this time.

**27:30 | line 275** And it will last one hour. And so the gold label for this is thesis committee meeting. The name doesn't matter.

**27:38 | line 276** I'll show you, in a second, what our metric is, but we ignore the name.

**27:41 | line 277** But we want to make sure that we get the date, the start time and the duration correct, for every email in our data set, here.

**27:47 | line 278** So if you think back-- remember, I had the three pillars-- I had the data, the system, and the metric. This is the data, in this case.

**27:55 | line 279** So we have data. We have all these emails that are labeled. And now we're going to turn them into dspy.Examples.

**28:00 | line 280** This is just necessary for making sure that it's the right input format. So the DSPy knows how to operate on it.

**28:07 | line 281** And so we're going to say the inputs are the email field. And then the rest we aren't labeling. So they're going to be our outputs.

**28:15 | line 282** And so what we just do is split this up into a train and test set. So 30 examples in the train set, 20 in the test set.

**28:22 | line 283** And now I'm going to define a metric. And the metric has to have this particular signature.

**28:28 | line 284** So this is actually important for using DSPy metrics. You take the gold as input, the prediction as input.

**28:36 | line 285** Some of these are like you can optionally use them or not. Like trace would show you the actual calls to the model.

**28:43 | line 286** And these, you could have actually ended this, here, because those are the default. So you really just need to care about gold and predicted.

**28:52 | line 287** But I'll leave it just because stuff is cached, in this notebook. So I don't want to change things, right now. And then we'll say, these are the checks.

**28:59 | line 288** So the first check is going to be-- but you don't have to write-- this part is just Python code OK. So you don't have to write this exactly how I wrote it.

**29:05 | line 289** But we said the date-- we want to check that the prediction date matches the gold date.

**29:10 | line 290** We want to check that the start time matches the gold start time and the duration of the event matches. So want this is an exact match metric.

**29:18 | line 291** We're trying to make sure that all the details in the email are the same.

**29:21 | line 292** And so we will just do this all function, which is built into Python, that returns True if every if all the things are True in it.

**29:28 | line 293** And it's just going to loop over these three criteria and say, are these all True and turn it into a float, which would just be 0 or 1.

**29:35 | line 294** If it's wrong, then we can actually format. So this is an optional thing in the DSPy metrics.

**29:43 | line 295** But you can actually format it into plain text feedback.

**29:46 | line 296** And so, here, this is just doing all this formatting to say like what is wrong. You don't have to do that. You just have to return a score.

**29:52 | line 297** But if you return the feedback, it's going to really help the optimizer.

**29:54 | line 298** And we'll have a lecture, specifically, talking about how the optimizers work. But then you can run this dspy.Evaluate on the test set.

**30:02 | line 299** On this event metric, you can just say how many threads and if you want a progress bar. And so I'll run this. And so now we've built our evaluator.

**30:11 | line 300** But you actually you have to call the evaluator. So that's why nothing happened, there. We just initialize the evaluator.

**30:16 | line 301** And so what I'm going to do is take GPT-5.4 Nano and show that if you evaluate it on our test set, we get 100% accuracy.

**30:26 | line 302** So nice.

**30:27 | line 303** Our big quote unquote, in this analogy, big model works great, but let's see if we can get a small model to do the same.

**30:34 | line 304** So we have Gemma 3 12B, which I chose because it was one of the smaller available models on an open router that seemed

**30:41 | line 305** like it could at least do the task somewhat out of the box, but needs some pushing.

**30:45 | line 306** And so all we do is we make an extract small thing on this extract event. We set the LLM for it.

**30:54 | line 307** And now we score before our optimization. So I will run this. And you see, we got 55%.

**31:01 | line 308** So 11 out of the 20 emails, we got the correct details on.

**31:05 | line 309** And so, again, just to show you the instructions before-- it was just extract event details from the email, which was that doc string, remember, that we specifically typed out.

**31:16 | line 310** We had a little discussion about it, the exact thing in quotes. So this was our instruction. And then we had the full prompt, here.

**31:22 | line 311** So now what we're going to do is optimize with the GEPA optimizer.

**31:26 | line 312** I'm not going to tell you guys how this works, because in two weeks, we'll have a lecture in depth talking about optimizer algorithms.

**31:31 | line 313** But just know that it's going to roll out a bunch of times, reflect, and try to update the prompt. So I'll run this.

**31:38 | line 314** Now if you're following along locally, this is not going to just take 0.6 seconds. It's going to take a lot longer.

**31:44 | line 315** But I have everything cached, so that this can be an efficient lecture. This might take five minutes. And now it rewrote the prompt. And so I run this.

**31:53 | line 316** And you can see, our small model, now, is getting 100% accuracy. And what changed? It's just the instruction.

**32:01 | line 317** So this is the new instruction that it came up with. So it said, you're given a single email. Your job is to extract events. This is how you should format it.

**32:10 | line 318** These are the output fields.

**32:11 | line 319** So you could have written this all by hand and put all the details into your docstring there. But instead, we let the optimizer figure it out.

**32:20 | line 320** And it wrote a prompt that gets us a lot better accuracy on our test set. Or I guess it optimized on the train set, but on the test set.

**32:28 | line 321** Yes. How many tokens does that take? Sorry, how many tokens does it take? So yeah, this is a good question.

**32:33 | line 322** Off the top of my head, I don't know how many tokens this run took.

**32:37 | line 323** But in general, it actually run your thing a couple hundred times.

**32:45 | line 324** It could take on the order of a million or so tokens. Or it depends on what you set your budget to.

**32:52 | line 325** But yes, you want to be careful about this because this is like a cost, for sure.

**32:56 | line 326** But it's something you run once, and then now your system is optimized. So I think there's a trade-off to it. Good question, yeah. Yes. Another question.

**33:04 | line 327** I did overfit to your evaluation set because I believe it's taking the use of in-context learning. Yeah, it can.

**33:12 | line 328** Well, actually, in this case, the prompt that it came up with, here, did not put any examples in it. But some DSPy optimizers will do in-context learning.

**33:21 | line 329** Sorry, to recap, the question was, is this overfit to your set? Train dev test split all still applies.

**33:28 | line 330** Just like you're optimizing, like you would do, if you were training the weights of a model. So this only looked at the train set.

**33:35 | line 331** So that 100% accuracy is on the test set.

**33:38 | line 332** So this is an important thing to be thoughtful of, though, is like designing this, making sure you have a trained dev test split and all of the same practices that apply to any ML engineering question.

**33:50 | line 333** Yes. How much do you optimize prompt, like prompt is stored.

**33:53 | line 334** Like if you run it again, it's going to generate the exact same? So the question is, how is this stored? Like if you run it again, will it generate the same thing?

**34:01 | line 335** So DSPy has a cache, which I won't talk about too many details about how it works.

**34:05 | line 336** But essentially, every call to a language model, if you use the exact same input, exact same hyperparameters, it will get the exact same output because it saves it to your disk.

**34:13 | line 337** If you did not save that cache, it would not be deterministic. And you would get a different prompt, yeah. Good question. Cool, yes, last question.

**34:21 | line 338** [INAUDIBLE] if the prompt jailbreak random words, like some jailbreaking different [INAUDIBLE]. Good question.

**34:28 | line 339** So the question is, have you seen the prompt just become random words, like it's like some sort of jailbreaking thing? In the past, yes. I have seen weird things.

**34:36 | line 340** So an example I can remember is, one time, I was opti-- or I didn't do this, but somebody else used the optimizer that I wrote to optimize a model to be good at math.

**34:44 | line 341** And it wasn't random words, per se, but it made the model-- it wrote something like, "You are a captain on a Starfleet." Like it wrote this really, really wacky scenario.

**34:56 | line 342** It was like based on Star Trek. And it did make the model better at math. But it is weird that that works.

**35:02 | line 343** [LAUGHTER]

**35:02 | line 344** This is no longer as much of a problem. Models have gotten better. This was like two years ago.

**35:07 | line 345** I don't see this as much, but it's certainly feasible that you could get a weird prompt out of this. So we don't really care about like, if this prompt exists.

**35:15 | line 346** We only care about the test, if it [INAUDIBLE]. Well, we do care about how that test accuracy and stuff.

**35:22 | line 347** So I think it's like, you should just be careful that your metric and your data is measuring what you care about.

**35:27 | line 348** And then a weird prompt that does better on a good evaluation, maybe, is a good prompt.

**35:33 | line 349** But if your evaluation is hackable, then you might get a bad prompt that isn't doing what you want it to do. So I think that's the part to be careful about. Good question.

**35:40 | line 350** I'm going to move on because I think I'm spending a lot of time on DSPy because I like it so much. But we do have other libraries we want to talk about.

**35:48 | line 351** So now, I just want to show quickly how you build an agent in DSPy. So remember this breakdown of data system evals?

**35:56 | line 352** There's also the spectrum that I was talking about, model workflow agent.

**36:00 | line 353** So I just showed you how to build a workflow, which is where all of the orchestration logic is in your Python code that described this is the inputs and outputs.

**36:07 | line 354** And this is how I'm going to call the model.

**36:09 | line 355** But what if we wanted the model to actually make decisions about how it calls tools and everything, itself? Well, DSPy has a solution for that.

**36:16 | line 356** You might remember in lecture 1, D introduced the ReAct architecture for agents. So this is built into DSPy.

**36:25 | line 357** If you don't remember, it's OK, because on Monday, I'm going to teach it again, in more depth. But react is an agent architecture.

**36:34 | line 358** It's also built into DSPy, as a module. So now, we say, I want to go from a request to a summary.

**36:40 | line 359** And the way, at least that I interpreted this-- and it seems like DSPy understood what I meant and the model understood what I meant-- is I give a request, you do all of the things I put in the request and produce a summary, at the end.

**36:50 | line 360** But you can imagine, probably doing a better signature. This is a little hand-wavy. And then I specify my tools. So this is tinycal.TOOLS.

**36:57 | line 361** And these are all the tools that are built into tinycal, which is like the calendar thing. And essentially, these are just functions.

**37:07 | line 362** So these are all callable functions.

**37:08 | line 363** They all have their own signatures, all have their own inputs and outputs.

**37:11 | line 364** And essentially, this one line is all that it takes to build an agent in DSPy. So it's very simple.

**37:19 | line 365** And we can say, OK, I want to schedule a 30-minute coffee with John on October 7 in the afternoon, after my lectures and put a book emoji on all my lectures, too.

**37:29 | line 366** So I'm going to run this and let's see.

**37:33 | line 367** It'll take a little bit of time, but not very long because it's just making a few calls, here. And there we go.

**37:41 | line 368** OK, so here's the summary that I wrote. Remember, I wanted a summary. This is the output, as I requested it.

**37:47 | line 369** So it said, I added a book emoji to the two lectures, and I scheduled coffee with John.

**37:51 | line 370** So now if I go back to my calendar, you can see, we now have a book emoji and Coffee with John. So we built a little agent, here.

**38:00 | line 371** And then one other quick thing I'll mention, before moving on, is recursive language models--

**38:07 | line 372** which I talked about on the language model lecture-- can handle really long contexts, and this is also built into DSPy. So here, I'm loading all of the emails in my data set.

**38:17 | line 373** I'm just joining them together into a really long string.

**38:19 | line 374** And I'm saying, I want to go from my full inbox and a question to a list of event names, as an answer to the question.

**38:26 | line 375** And so my question is, which events are held in the Gates Building and on what dates?

**38:30 | line 376** And now I'm putting in 50 emails or something like that to the context, which wouldn't saturate the context of a small model.

**38:36 | line 377** But just like imagine, it could-- we could have done like a million emails or something like that.

**38:41 | line 378** And if I run this, it will tell me that there's a thesis defense on this date.

**38:48 | line 379** So it was able to process a really long input by-- I don't expect you to remember how this works, but it was basically like it built

**38:55 | line 380** a REPL environment, where it could treat the prompt as a variable. And then call tools on the prompt, itself.

**39:01 | line 381** Anyway, I want to move on, because we've spoken about DSPy for quite a while, but any final questions about DSPy?

**39:11 | line 382** We have two. And then I'll move on. So first, you.

**39:14 | line 383** So for that last thing where you were looking for the emails, were you putting all of the emails in the context or not?

**39:20 | line 384** So I'm treating context as a fuzzy thing, here. The model, itself, does not read all the emails, actually.

**39:27 | line 385** The model gets a variable that says inbox. Like you have an inbox variable.

**39:32 | line 386** And then it has a code execution environment, where it calls the inbox variable.

**39:36 | line 387** So might have done some sort of grep or something on that to look for the word "Gates." And that's what it's actually doing in that last example.

**39:43 | line 388** Every other example, the context is what the language model sees. Yeah, good question. Other question? Yeah, actually there's two quick questions.

**39:51 | line 389** But the first one is, did you specify the model?

**39:54 | line 390** Did you specify-- That was in the setup section. I put it at the beginning. There was like dspy.SetLM or something like that. Yeah, yeah, yeah.

**40:00 | line 391** And the second one, like you never really wrote your own prompt, right? That would be like Python code. And then you run this optimizer that creates a system property?

**40:09 | line 392** Yes.

**40:10 | line 393** OK, can you create your own prompt as well in like-- Yeah. [INAUDIBLE] and things like that?

**40:14 | line 394** The question is, can you write your own prompt and still use DSPy? And the answer is yes. You would have to put it in the docstring thing.

**40:24 | line 395** I try to find one of these. Yeah, this is where you'd write your own prompt.

**40:27 | line 396** If you didn't want to use an optimizer, you would just write it yourself, here.

**40:31 | line 397** I recommend using the optimizers, but there's reasons why you wouldn't, so yeah. Good question.

**40:36 | line 398** So if you write your own prompt, then use the optimizer, it will like update [INAUDIBLE]. Yes, it will start from your prompt.

**40:42 | line 399** If you write a prompt, and then use the optimizer, it'll start from your prompt and optimize, on top of it, yeah. Cool, all right. Let's move on, in the interest of time.

**40:51 | line 400** I think the other libraries will be quicker, though, because I'm less knowledgeable and less passionate about it.

**40:57 | line 401** But let's me skip to-- I have some slides. This is the code we just went through.

**41:04 | line 402** [VOCALIZES]

**41:06 | line 403** OK, so ReAct, just to remind you what it was. It was doing a thought, action, observation format.

**41:14 | line 404** So this is what happened when we used dspy.ReAct.

**41:16 | line 405** The RLM was something like this, where it was like, we put the prompt into a variable. And then let the model execute code on it.

**41:23 | line 406** So just so you know what was happening, under the hood. You can find this in lecture 2. You can find this, again, in lecture 1. And I'll talk about it, again, on Monday.

**41:31 | line 407** And so the DSPy summary is that signatures define the inputs and output contracts.

**41:35 | line 408** The modules compose and specify how the signature contract should be fulfilled. Three examples are dspy.Predict, chain-of-thought, BestOfN.

**41:42 | line 409** I didn't show you BestOfN, but there's documentation online, if you want to learn about it.

**41:46 | line 410** Optimizers can improve the prompts and weights of the program, given data in a metric. I showed you a prompt optimizer.

**41:52 | line 411** There's also weight optimizers, if you have access to the model weights. And then DSPy has built-in modules to enable agents.

**42:00 | line 412** So dspy.ReAct, dspy.RLM. Cool, any final questions about DSPy?

**42:06 | line 413** Yes. For the optimizer, what is the model being used?

**42:14 | line 414** You specify it. You specify a teacher model for the optimizer. In this case, I use GPT-5.4 Nano. Cool. So we're going to talk about LangGraph, now.

**42:22 | line 416** So this is an outline of what a LangGraph graph workflow looks like.

**42:28 | line 417** LangGraph, I would say, is somewhere between DSPy and some of the orchestration libraries we'll talk about.

**42:33 | line 418** But with LangGraph, the state is a shared workspace for the graph.

**42:37 | line 419** And you can think of it as an object that the graph will modify. So we define state.

**42:42 | line 420** And maybe it's like a set of variables that are fixed, throughout this whole workflow.

**42:48 | line 421** And then you need a start and end node for your graph.

**42:53 | line 422** And then you'll define nodes, which are functions that read from and write to the shared state.

**43:00 | line 423** So let's imagine the state is a list of variables that matter to us.

**43:05 | line 424** Then a node will update one of the variables in the state-- or read from that state to decide how it takes actions.

**43:12 | line 425** And then you have edges that define control flow. And in this figure, I've put dashed edges as conditional.

**43:18 | line 426** Let me do this with my cursor, so online people can see.

**43:24 | line 427** We may start, here, go to this node, and then make a decision that sends us to either this node or the end, for instance.

**43:33 | line 428** And then, here is what a LangGraph agent looks like. It's a very simple graph, here. We have the LLM and tools.

**43:42 | line 429** And you can loop as many times as you need to. And then you finally decide to end. And the state could be something like message history.

**43:49 | line 430** So I have a live programming demo for LangGraph well. Let's make sure to be efficient with it.

**43:55 | line 431** But let's go back. OK, so Defining a Graph.

**44:04 | line 432** So here we go. So structured output is possible in LangGraph, too.

**44:10 | line 433** So that you don't have to re-internalize the program, I'm going to be writing the same program again in LangGraph and Temporal, when we get to Temporal.

**44:17 | line 434** So we have event details, where we are going to extract the event details from an email. And then so this is the same thing.

**44:26 | line 435** We have the event name, date, start time, duration. And then you can lock in your LLM to have a structured output. So we say langchain_llm, which I defined at the top.

**44:35 | line 436** So you can look at how you initialize everything, later. But langchain llm.with structured output. And then you give it this structure, here.

**44:44 | line 437** And so I'll run this. And now we have our LLM that has a structured input and output.

**44:49 | line 438** And then we'll say, the state is going to be an email and details. So remember, the state is shared amongst the whole graph.

**44:58 | line 439** And so I'll run this. And now I want to define a node.

**45:02 | line 440** So the node will take the state as input and update the state as output.

**45:06 | line 441** So I'm going to say, I need an extract node, which will take the state. And it will add this details thing. So I have email, which will already be in the state.

**45:15 | line 442** So I'll use that. And then I will write details.

**45:18 | line 443** And the langchain engine will look at this and say, OK, the only field that you touched was details. So I will update the details field.

**45:27 | line 444** So this is what a node will look like. And then I'm going to build the graph. So I'll make a state graph builder.

**45:33 | line 445** I'll add an extract node, which just is this function. And then I need to add a start and an end.

**45:38 | line 446** And you can see, you're adding, basically, the edges between these. And then you can compile the graph. So I've compiled it.

**45:45 | line 447** And now I think it'll make a lot of sense, if I just show you what the graph looks like, so we can visualize it. It's a very simple graph.

**45:51 | line 448** We start, we go to this extract node that operates on the state, and it goes to the end node. And there's nothing conditional, here. We always follow the same path.

**45:59 | line 449** So I can invoke the graph on an email and say, "We have a meeting scheduled for this Friday," and I'll run it.

**46:05 | line 450** And now you can see that the output is this state. So the state is the email.

**46:12 | line 451** And now the details, which all the extracted details go here. So I know I went a little quicker, here.

**46:20 | line 452** Any questions about LangGraph?

**46:22 | line 453** And I will do my best to answer them, but I know DSPy a lot better than I know LangGraph. Yes. How would you make an edge conditional?

**46:28 | line 454** Good question, which is exactly what we'll talk about in a second. No, no, no, a perfect question. I like the transition. Any other questions though, before I do that? Yes.

**46:36 | line 455** What's unique utility of LangGraph or like putting it in this format? Yeah, what's the unique utility of LangGraph? Why would we put it in this format?

**46:43 | line 456** It's about the orchestration of the graph.

**46:46 | line 457** So you can do things like, oh, retry this node and stuff like that. It's easier for observability. And it's somewhat robust.

**46:53 | line 458** And I think state machines can be a nice way to think of a problem. It's also good for distributed computing, too.

**46:59 | line 459** Like you can have each node operate on a different machine and stuff like that. So there's some perks like that, essentially, but yeah.

**47:07 | line 460** So does LangGraph produce this graph for you? Or does the user need to put in that?

**47:12 | line 461** So the question is, does LangGraph produce this graph for you or does the user need to put it in?

**47:16 | line 462** I guess the way I would think about it is, that you define the graph in LangGraph.

**47:22 | line 463** So you have to do everything I did here, you have to do, when you're using LangGraph.

**47:27 | line 464** And then it depends on, do you-- I guess, to ask you a question, do you consider the user to be the person writing code with LangGraph or the person using your agent system?

**47:36 | line 465** The latter. The latter, the person using your system.

**47:40 | line 466** Then, no, they don't have to touch this graph or anything like that.

**47:43 | line 467** You just hand off your output, and it'll run through the graph and stuff like that, yeah, mm-hmm. OK, so Conditional Edges.

**47:51 | line 468** So now I'm going to define this calendar state, which is going to be the emoji and the status.

**47:58 | line 469** So we're building a new graph here. This has a new state to it. And I'm going to create nodes.

**48:04 | line 470** So pick emoji is going to be a node on this graph and add to calendar is going to be a node on this graph.

**48:11 | line 471** And this will just be an LLM call to reply with emoji.

**48:16 | line 472** And then this is going to be a call to have our tiny calendar at an event.

**48:20 | line 473** So hopefully, you remember what all the nodes do and how that works.

**48:23 | line 474** And then to create a conditional edge, you actually define a function, and the function is going to-- or a method. I guess we're working in Python. So it's a method.

**48:31 | line 475** And we're going to say a route that takes a state as input.

**48:35 | line 476** And the output is going to be the name of the next node that you should go to.

**48:42 | line 477** So if the state contains details, if it has an event, name, date, and start time,

**48:49 | line 478** then we are going to route to the pick emoji-- because remember that logic that we wrote in Python, earlier, where we tried to extract the event. If we didn't get an event, we say no event.

**48:58 | line 479** If we do, we pick an emoji, and we add it to the calendar. So we're writing that same program, here. And so we say pick emoji, if we have one. Otherwise, route straight to the end.

**49:07 | line 480** And so this is now a conditional edge.

**49:09 | line 481** And we can build the graph, where we say, we're going to add an extract_node, a pick_emoji_node, and add_to_calendar_node.

**49:15 | line 482** And our edges are going to be-- we're going to start, go straight to extract.

**49:19 | line 483** We'll add a conditional edge that goes from extract to the root, which is this function that we defined.

**49:25 | line 484** And now we will go from pick emoji to add to calendar and from add to calendar to end.

**49:31 | line 485** And I think the easiest thing to do is just look at what this looks like. This is the state machine that we've built. So we always extract.

**49:38 | line 486** If we have an event, we pick emoji, add it to calendar. Otherwise, we go straight to the end. Does this make sense?

**49:47 | line 487** Cool. So now I'm going to invoke this.

**49:50 | line 488** And I'm going to say, the dentist appointment confirmed for this time. And then this was added to the calendar.

**49:58 | line 489** And if you remember our calendar, it should be over here. Now we've added a dentist appointment onto here. Yeah.

**50:05 | line 490** What is the primary difference between LangGraph and DSPy?

**50:09 | line 491** Is it better for context management because it uses graphs?

**50:12 | line 492** Yeah, the question is, what is the primary difference between LangGraph and DSPy? I think DSPy is more built around this.

**50:20 | line 493** regular control flow in Python, sort of like optimize your prompts. These are the use cases that people come to DSPy for.

**50:29 | line 494** LangGraph is more about orchestrating, building these robust graphs that follow some certain control flow.

**50:38 | line 495** I think the interesting thing is you could actually compose them.

**50:41 | line 496** Like you could actually have DSPy calls be a node in your LangGraph graph.

**50:46 | line 497** So the use case is like-- they fit similar problems, but you can have different reasons that you would want to use each one.

**50:54 | line 498** And it's somewhat, also, a matter of preference, yeah. Cool. And the last question? Does LangGraph have optimizers? Does LangGraph have optimizers?

**51:01 | line 499** To my knowledge, it does not. But I don't want to say that with extreme confidence. Yeah, yeah. Cool.

**51:11 | line 500** And then, here, I have an email about open router credits have arrived. This one should not add to the graph.

**51:17 | line 501** So you'll see, this one returned just the event name, but it didn't actually add an event to the calendar. Cool.

**51:25 | line 502** And then how do you do agents in LangGraph?

**51:29 | line 503** So similar to DSPy, we can make an agent in just two lines, here. We say from langchain.agents.

**51:35 | line 504** I won't get into it, but LangGraph and LangChain are connected. And you can say, create agent.

**51:44 | line 505** And then you say what the LLM is going to be and you list your tools. Very, very similar.

**51:50 | line 506** And I believe, under the hood, it's doing something like ReAct.

**51:54 | line 507** And so the image, here, is we have start, it goes to the model, loops over the tools, conditionally, and gets to the end.

**52:01 | line 508** And now if I say, please move my coffee with John to be 30 minutes later-- just so you remember, the coffee is very shortly after class, so I need a little bit of a breather.

**52:10 | line 509** So we're going to run this. And ideally, it will go. And here's the list of all the actions it took in the messages.

**52:17 | line 510** And it ultimately said, I moved the coffee with John. And let's see that it actually did it. And now it's 3:30 to 4:00.

**52:23 | line 511** So That is LangGraph. Any final questions? Otherwise, I'll move back to the lecture slides.

**52:32 | line 512** Yes.

**52:33 | line 513** [INAUDIBLE]

**52:34 | line 514** No, yeah, yeah, yeah.

**52:37 | line 515** OK, so if you want-- let's say, you're doing a massive data processing project, I need a consistent output format from the LLMs, which tool would you choose?

**52:48 | line 516** Yeah the question is, like if you had a massive project-- or massive, lots of data that you want to do data processing, which one would you use?

**52:55 | line 517** [INAUDIBLE]

**52:55 | line 518** Consistent format.

**52:57 | line 519** I actually don't think that the strength of either lies in the structured format. I think they both do a pretty good job of that.

**53:03 | line 520** So I would say, the thing that you maybe lean to LangGraph for is you want to execute like a massive thing, distributed parallel, like run like this huge graph orchestration.

**53:15 | line 521** So maybe that would be a reason to use LangGraph.

**53:19 | line 522** And again, though, you could use DSPy within LangGraph, to like optimize your prompts and stuff. And then have the graph do the massive orchestration of that.

**53:26 | line 523** And so that would be one reason to use that. Good question. You had a question, too? Just small.

**53:33 | line 524** First one, I assume you can use chain-of-thought pretty soon? Yeah, yeah. I don't, off the top of my head, I don't know but how to. But yeah, there's a way to do that in LangGraph.

**53:41 | line 525** So you said you could assign those two-- I think it was different. Can you assign different models? To different nodes? Yes, yeah.

**53:49 | line 526** So the question was, can you assign different models to different nodes? Yes. What you do within a node is kind of just freeform code.

**53:57 | line 527** So you can have multiple LLMs and stuff like that. Good question. OK, sweet. I think this is a question. And then I'm going to move on.

**54:04 | line 528** When you're defining the graph for the agent in the new chain, can you modify it to be more than just the model tool loop or is that the only thing that it supports?

**54:14 | line 529** Yeah, the question is, can you modify the agent in long chain to be more than the model tool loop? Yes, I think so.

**54:20 | line 530** They have some package called deep agents or something like that. And I think that's what fits the use case you're describing.

**54:27 | line 531** I don't know the details on that, but I believe it is possible. Yeah, cool. Let's get back to the slides.

**54:34 | line 532** I think it was valuable because I feel, hopefully, we all learned a lot about how to write these things. But I do have a lot more slides. So let's go to the slides.

**54:43 | line 533** So LangGraph summary. LangGraph operates on this shared state over a graph. Nodes will read and write to the state.

**54:51 | line 534** Edges define the control flow. And some edges can be conditional. And then we have built-in tooling to create agents.

**54:57 | line 535** So the recap is that workflows will compose model calls, tools, program logic into larger AI systems. The frameworks expose different abstractions.

**55:06 | line 536** So DSPy has signatures and modules.

**55:08 | line 537** LangGraph has the states, nodes, edges, but you can use them to solve the same problems.

**55:14 | line 538** Or you could compose them and use the strengths of both of them.

**55:17 | line 539** So we designed the control flow and choose where the model makes decisions within this. And improvement is going to require data and evaluation.

**55:26 | line 540** So DSPy makes this explicit, through the optimizers.

**55:28 | line 541** But even if you were optimizing the system yourself by hand and redesigning the system, you still want the data and evaluations to do that.

**55:36 | line 542** Now we're going to talk about Open Source Agent Harnesses. This is actually a relatively quick section. And if it's taking too long, I may skip some of these.

**55:43 | line 544** But basically, now you are here in the Framework Landscape. So these are like pre-built agents, essentially.

**55:51 | line 545** And so what is an agent harness? This comes from lecture 1. So DSPy-- I don't know.

**55:58 | line 546** I think I'm thinking of DSPy D introduced what an agent looks like, where it has planning and reasoning, memory, tools, all these things.

**56:07 | line 547** Everything except for your external environment is what you would consider the agent harness.

**56:12 | line 548** So it's like things that are built around the LLM to make the agent work. And what differentiates these different agent harnesses?

**56:20 | line 549** Well, there's a lot of design choices.

**56:23 | line 550** The tools that you provide to the model, the memory management, context management, how the tools are executed, how the tool executions go back into the context after the tool returns.

**56:35 | line 551** Different harnesses make different trade-offs.

**56:38 | line 552** And a good harness must balance the success on the task at hand, the cost, the latency, what level of user control there is.

**56:46 | line 553** And this all depends on the use case.

**56:47 | line 554** Like Claude Code, for instance, it matters quite a bit how the user interacts with it.

**56:52 | line 555** But some agent harnesses that we'll discuss are really meant to be just like solving tasks and stuff like that. So it actually doesn't matter how much the user is involved.

**57:01 | line 556** So the first one I'm going to talk about is Mini SWE-Agent. This one is very simple. It doesn't have any tools, other than bash.

**57:09 | line 557** The history to the agent, so the context, is built, literally, by just stacking everything that is seen. So you have a tool call, you add it to the context.

**57:17 | line 558** You read a file, you add it to the context. So there isn't any super complicated context management. It's just, basically, what you are familiar with.

**57:25 | line 559** Like if you chat with ChatGPT, how it always adds to the conversation. That's how it handles context in Mini SWE-Agent.

**57:31 | line 560** It executes actions with a subprocess.run, which means that instead of having a stateful shell,

**57:38 | line 561** which is like the agent writes something to the terminal, all of the state is preserved, the next time it writes to the terminal--

**57:45 | line 562** in Mini SWE-Agent, it's actually every single time it's starting up a new terminal, which means you don't have to worry about all these complicated

**57:53 | line 563** things for evaluating agents with Docker environments and stuff like that. So this is meant to be like a minimalist agent.

**58:00 | line 564** We have Open Hands. This is one where it stores every step as this event. And then rebuilds the context from these events.

**58:08 | line 565** So it has this whole lookup of events to put these together.

**58:13 | line 566** And so instead of that linear history, this is a more complicated way of managing the context.

**58:17 | line 567** In this case, it keeps the persistent terminal which is the contrast of Mini SWE-Agent.

**58:22 | line 568** And it has different ways of stopping itself, if it's failing. So I put a few of these details in. I mean, I think you get the idea.

**58:31 | line 569** Like Pi Agent is another simple one. It only has four tool calls, no permissions system.

**58:37 | line 570** This one stores the context history as a tree, instead of a list. Very simple.

**58:42 | line 571** And then you've probably heard of OpenClaw, which is very mainstream.

**58:50 | line 572** People beyond the community of AI engineers, is like something that people have set up, where this is an agent that operates on your machine.

**58:58 | line 573** It wakes itself up every 30 minutes. That's an interesting design decision.

**59:02 | line 574** It runs as one long process, where it's like consistently coming back to the main agent that's running.

**59:09 | line 575** Builds its own identity from these markdown files. Stores memories, every night. So they tried to make like something kind of unique, here.

**59:17 | line 576** But these are different design decisions.

**59:19 | line 577** So my point in showing you all of these was just to say, these are design decisions that go into an agent harness. There is no one way to build an agent harness.

**59:27 | line 578** And it's very interesting. You can put a lot of trade-offs into what goes into it. And it also does make a big difference.

**59:34 | line 579** So I think I showed this figure before, on lecture 2.

**59:38 | line 580** But basically, this was showing that Pi, Codex, Claude Code, you run the models on it-- and the success rate on Terminal-Bench, which is this agent terminal benchmark

**59:48 | line 581** evaluation, changes based on which harness you use and which model. So these are things to check and optimize for.

**59:57 | line 582** And then another interesting type harness-- this one's from a research paper-- is Meta-Harness.

**01:00:05 | line 583** And the idea here is, the LLM can write its own code to write its own harness.

**01:00:11 | line 584** And you can then, basically, optimize for downstream tasks.

**01:00:15 | line 585** So you have, I want an agent that's really good at writing code for science. And so you set up some evals, some science evals. And you say, write your own harness.

**01:00:23 | line 586** And it builds its own tools. That's like, oh, I need tools that have to do with chemistry. I need to build these things and stuff.

**01:00:28 | line 587** And they show that on TerminalBench-2, which is the same benchmark I was showing on the other side. It can evolve to make itself better at this task.

**01:00:36 | line 588** Although, I would say comparisons between a Meta-Harness and Claude Code and stuff is a little unfair because the way they do this is like they look at tasks from TerminalBench and optimize it to be good at TerminalBench.

**01:00:47 | line 589** Whereas, Claude Code is supposed to be good at everything. So take some of that with a grain of salt.

**01:00:51 | line 590** But it's just an interesting research idea I wanted to expose you all to. So to bring it together, there's no one way to build an agent.

**01:00:58 | line 591** In this course, you'll be experimenting with the design decisions. And that's what homework 1 is all about. So you are building an agent harness for homework 1.

**01:01:06 | line 592** And you will have to think about these things, about how do you manage context, what tools to expose. Although we tell you some required tools.

**01:01:12 | line 593** How do I handle memory, all of these things, we'll go into the agent harness.

**01:01:16 | line 594** And so hopefully, you can build the next popular agent harness, if it's something you desire to do. Any questions about that?

**01:01:25 | line 595** Cool, OK. Yeah, one question.

**01:01:27 | line 596** Just [INAUDIBLE] so are there like existing processes that actually uses like, let's say, on Claude subscription credits instead of individual API calls?

**01:01:42 | line 597** Oh, good question.

**01:01:43 | line 598** Is there some that use your subscription, instead of using API calls?

**01:01:46 | line 599** So they'd have a subscription, instead of like paying, every time. Yeah, yeah, I think this sort of works.

**01:01:54 | line 600** I think there are people that have set up stuff to do this.

**01:01:58 | line 601** It's maybe against the terms of service of some of these providers. So you have to be careful to read into that. But I mean, a very simple answer to your question is Claude Code.

**01:02:07 | line 602** I mean, it works with your subscription, instead. But open harnesses?

**01:02:11 | line 603** Maybe not in a way that abides by the terms of service, I guess, yeah. Cool.

**01:02:18 | line 604** I'm going to talk quickly about Orchestration and Telemetry. So this is, here, on the Framework Landscape.

**01:02:26 | line 606** And so why is orchestration and telemetry needed?

**01:02:30 | line 607** This is a plot that shows you LLM release date on the x-axis and task duration on the y-axis.

**01:02:36 | line 608** And you can see that LLMs are solving longer and longer tasks.

**01:02:40 | line 609** Now, one thing that is important, if you look closely at this, you'll notice this is human time on the y-axis, not model time.

**01:02:47 | line 610** But you can imagine, these are things that take a longer time to solve, too. So we have models trying to solve longer and longer tasks.

**01:02:55 | line 611** And so agents are running for long periods of time.

**01:02:57 | line 612** And so the infra supporting them must be reliable-- or else you're certainly going to fail the task, if the machine running the agent has some issue.

**01:03:06 | line 613** So it's useful to have logs and observability for debugging these long-running processes.

**01:03:12 | line 614** And this is also lessons that are taught from software engineering that transfers over to agent engineering. So I'm going to talk about Temporal.

**01:03:21 | line 615** And so Temporal has your code, on one side of this. And the server will be on the other.

**01:03:29 | line 616** And we have these activities, which are functional units that can fail.

**01:03:34 | line 617** And so you build workflows by linking these activities together. And then you have workers.

**01:03:41 | line 618** So every activity can have its own worker. Every workflow can have its own worker. And these are actually executing the code.

**01:03:50 | line 619** And then on the server, you have a cue that says, OK, next I'm going to dispatch to this worker and this worker, based on everything that you've linked together.

**01:03:57 | line 620** And it stores all the execution history in state.

**01:04:00 | line 621** So I think based on how much time we have, I don't actually think we have time to run the Temporal code.

**01:04:06 | line 622** But maybe what I'll just quickly do is a quick demo.

**01:04:09 | line 623** I think if you want to learn how to use Temporal, it's a very, very popular tool. I've spoken to many agent engineers that use this.

**01:04:17 | line 624** So I do recommend you take a look at this, but I'm just going to run it and show you what the output is. So essentially, I'll run these three things.

**01:04:27 | line 625** And I want to pull up the Temporal server, so I can show you the observability aspect. So suffice it to say, I rewrote the same program in Temporal.

**01:04:36 | line 626** So if you're looking at it, on your own time, we did the same thing where we add events to the calendar.

**01:04:41 | line 627** And I'm going to go, I think, up at the top here, I have a local host server that was set up for Temporal.

**01:04:49 | line 628** So let me open this up and make sure I have the correct port. OK, should be localhost 8233.

**01:04:59 | line 629** So now I will go back here and open this up. And so when I go, here, you'll see the interface for Temporal.

**01:05:08 | line 630** And you can see all the things that we ran.

**01:05:11 | line 631** And some of the things were like adding things to the calendar, under a flaky worker.

**01:05:18 | line 632** So you can imagine let's say, my pick emoji function fails, every once in a while.

**01:05:23 | line 633** I can look at this retry workflow, and you can see I started by extracting the event.

**01:05:28 | line 634** And then I had to retry selecting the emoji, three times, before I added it to the calendar, which took two seconds. And then it finally did it.

**01:05:35 | line 635** And so you can do things like this to look at it and try to debug.

**01:05:38 | line 636** Look through the event history and see how the timestamps of everything and how things executed. So this helps you observe what happened.

**01:05:48 | line 637** And also it has these robust mechanisms built in, to retry when parts of the system fail.

**01:05:54 | line 638** So I encourage you, if you have some of your own time to clone the repo and try this out or at least just look at the code.

**01:06:00 | line 639** But you can see, this is another example, I guess, of what a timeline will look like.

**01:06:07 | line 640** So how it extracted the event and different things to look at, here.

**01:06:12 | line 641** But I think I want to make sure we finish talking about all the things I have prepared for today. So I won't go through the code for Temporal, at the moment.

**01:06:21 | line 642** So the last topic, I wanted to talk about the Different Observability Frameworks.

**01:06:31 | line 643** So essentially, we have other things, like MLflow. You can see these are all doing similar things. Like it's showing you the inputs and outputs.

**01:06:38 | line 644** You can look in and look at what actually executed. We have LangSmith. This one is related to the LangGraph ecosystem.

**01:06:46 | line 645** So it's for observing LangGraph programs, especially. But you can see it ran. You can see how many tokens it used, the latency.

**01:06:55 | line 646** You can look at evaluation scores.

**01:06:57 | line 647** So these are all about debugging your system, understanding your system better.

**01:07:01 | line 648** LangFuse is another one that you can use to measure, like look over time. Like how reliable was your system?

**01:07:08 | line 649** How expensive were things?

**01:07:11 | line 650** So these are just this is the point of observability frameworks is to be able to look and appear behind what is happening under the hood and under your system.

**01:07:22 | line 651** So the recap is orchestration keeps agents reliable and observability enables debugging and monitoring.

**01:07:29 | line 652** We pull best practices and tools from software engineering. And these carry over into engineering.

**01:07:35 | line 653** And then setting up the evals, monitoring durable execution, that's the things that separate building agents from engineering agents.

**01:07:45 | line 654** So last topic I want to talk about is just best practices. And I felt this was important. So I did want to leave some time to talk about it. But are there any questions?

**01:07:53 | line 656** I know, sorry that we had to skip the code demo for Temporal. Hopefully, it's interpretable at home, if you want to.

**01:07:59 | line 657** Cool, all right.

**01:08:04 | line 658** So Best Practices-- first of all, I would say, keep it simple.

**01:08:09 | line 659** So you might not always need to build an agent to solve your task.

**01:08:14 | line 660** You may want to actually build a workflow, instead, or a compound system.

**01:08:18 | line 661** There's a lot more reliability and ability to debug a system, when you have a workflow.

**01:08:25 | line 662** And so if you have a very niche thing, like for all my emails, I want them added to my calendar, that is a case, where I feel a workflow is a good fit.

**01:08:33 | line 663** Whereas, like if you have some more open-ended things like, oh, I want an assistant to manage my calendar for me, that's a little harder to find.

**01:08:42 | line 664** Maybe, then, you do need to build an agentic system.

**01:08:45 | line 665** When you do build an agent, you should think carefully about what tools you should include in the agent.

**01:08:52 | line 666** And if you have a lot of data, you actually might find yourself back all the way on the left. It does depend on the tasks, how many steps there are.

**01:09:00 | line 667** But sometimes, you might find yourself wanting to have something where I just have one input, one output, and it's a model that's been specifically trained for this task.

**01:09:10 | line 668** I think an example could be some things around like information extraction or something like that.

**01:09:15 | line 669** Instead of building a workflow that has multiple chain steps to extract a document, if you wanted to fine-tune a model to be really good at extracting information

**01:09:22 | line 670** from a document-- like that might be a case where you find yourself all the way on the left, where you actually want to train a model, if you have the data for it.

**01:09:29 | line 671** Another tip is to make failures observable and recoverable.

**01:09:33 | line 672** And this is where the observability frameworks come in.

**01:09:35 | line 673** So you should always be tracing the model calls, tool calls, state changes, errors, logging these, somewhere.

**01:09:42 | line 674** You should be setting timeouts, having retry limits, execution budgets, log the outputs, diagnose failures, and then just overall monitor the state of your system.

**01:09:52 | line 675** An example here is in Claude Code, for instance.

**01:09:58 | line 676** Well, one thing is, you can raise the error to the agent to try again. So you may be familiar.

**01:10:02 | line 677** I'm not sure you can read this, but basically, the model executed a tool call. It failed.

**01:10:07 | line 678** And then the Claude Code harness passed that back to the model, and said like, look, this tool call failed or this code failed, try again.

**01:10:15 | line 679** And so this is another way you can make things recoverable in agents. So this is just a good practice. An example of this is Shepherd.

**01:10:24 | line 680** So this is again like Meta Harness. I'm showing a research example.

**01:10:27 | line 681** Although this lecture is very practical industry kind of focused. But here's another research example.

**01:10:33 | line 682** So Shepherd defines these meta-agents, which will do which will do the observability layer for you. So it's actually an agent that does the observability.

**01:10:42 | line 683** And you can have your agent that does a tool call. It may have a bug. The meta-agent can intercept this and say, OK, try again.

**01:10:49 | line 684** Fork this into another branch. And then suddenly things work.

**01:10:54 | line 685** So you have a meta-agent that oversees what's going on and does this observability layer.

**01:11:00 | line 686** And so these are just different coding benchmarks, again.

**01:11:05 | line 687** And you can see, that they show that, as compared to without having this meta-agent observing what the task agent is doing, then you get lower performance.

**01:11:17 | line 688** So you want to have some sort of observability layer. And that's the idea with this. And the next tip is to run evaluations.

**01:11:26 | line 689** So I think the best way to make design decisions about your agent is to ground them in evals. And evaluations enable optimization.

**01:11:34 | line 690** So earlier, I showed you, we can define data for a task. And we run an optimizer to make our system better at that task.

**01:11:42 | line 691** This is all possible because we built in evaluation. We had defined that exact match score for our email data. And now we can actually optimize, on top of it.

**01:11:51 | line 692** So building a proper evaluation is one of the most important steps in building an AI system.

**01:11:56 | line 693** And with your project proposals, I really, really encourage you to deeply think about what the evaluation is going to look like for your project, because this is like a somewhat underrated thing.

**01:12:06 | line 694** To build a good system absolutely need a good evaluation.

**01:12:09 | line 695** Otherwise, you're just kind of shooting in the dark, like I think this would be a good way to build this.

**01:12:13 | line 696** So if you have a good evaluation, you can test your hypothesis and see is it actually helping. So spend a lot of time on your evals.

**01:12:20 | line 697** Probably one of the first things you should do in your project, too, is really build a good eval. And so definitely think, deeply, about this.

**01:12:27 | line 698** I'd also say choose your metrics, wisely. Obvious things would be things, like accuracy.

**01:12:32 | line 699** But depending on your application-- the cost, latency-- all of these might matter, too, especially if it's user-facing for latency.

**01:12:39 | line 700** And then make sure that when you're testing, you test representative cases, diverse cases, edge cases, different failure scenarios, and put your system into these really challenging scenarios.

**01:12:50 | line 701** So don't just put it on the happy path-- because you might make design decisions incorrectly, if you think it's always going to work a certain way.

**01:12:58 | line 702** One thing I'll mention is it can be tempting to look at these headline benchmarks that all the companies run their agents on and say, that's what I need to optimize for.

**01:13:07 | line 703** I would actually argue, you should focus on your custom domain.

**01:13:11 | line 704** So whatever you're trying to build, in particular-- like for your project or something-- if you're trying to build an agent that's really good

**01:13:17 | line 705** at helping you schedule your calendar-- I'm on this because that's what we just talked about-- then you should build a calendar eval.

**01:13:26 | line 706** Don't try to show that your agent is really good at SWE bench because that's not what matters. That's not what you're using your agent for. Now, I have this caveat.

**01:13:34 | line 707** If you're building a general coding agent harness, yes, these are the right benchmarks because that's what the purpose of these benchmarks is.

**01:13:40 | line 708** But if you have a specific domain that you're optimizing for, that's the type of eval that you should be running.

**01:13:47 | line 709** Last point, here, is on Challenges and Limitations.

**01:13:52 | line 710** So abstractions are lifting you further from the underlying system details. I showed you this, with PyTorch, earlier.

**01:13:59 | line 711** Somebody who just learned PyTorch can write a neural network, without having to ever learn backpropagation. But it's important, sometimes, to know backpropagation.

**01:14:08 | line 712** And so similarly, you could use the frameworks I just showed you today and write code for an agent without having taken this class.

**01:14:16 | line 713** But hopefully, you should want to peer under the underlying system and understand how it works.

**01:14:22 | line 714** And I think it's important because you can build better systems, when you really understand what's going on. And that is the point of this class.

**01:14:28 | line 715** So I guess you already understand this, but it is an important limitation to bring up about frameworks.

**01:14:33 | line 716** Also, when building a complex AI system, it can be challenging to identify where the failures come from. So I showed you very simple systems, today.

**01:14:41 | line 717** But let's imagine we're stringing together a dozen or 100 language model calls. It's important to look at the traces. And you can use observability tools to help with this.

**01:14:49 | line 718** You can also use agents to help you do this.

**01:14:52 | line 719** So make sure you try to really understand where failures are coming from and diagnose them.

**01:14:57 | line 720** And then building on top of frameworks adds dependencies and reliance on external libraries to be maintained.

**01:15:02 | line 721** So the three libraries I showed you, today, are very actively maintained.

**01:15:06 | line 722** And they can be good picks, but maybe some library comes along that does something in a really elegant way that you really like.

**01:15:12 | line 723** Another consideration is just like, if I'm building this system that I want to last for five years, 10 years, more-- is this library going to always be around?

**01:15:21 | line 724** And is this always going to be maintained? So there's a limitation there.

**01:15:24 | line 725** And I showed-- I have this little meme from a blog post that's talking about some of the limitations of frameworks.

**01:15:28 | line 726** Where it's like, oh, look, we have a framework that does this magic stuff with LLMs. And it's like, well, you should understand it. Like, make sure you know what's actually happening.

**01:15:36 | line 727** Show me the prompt is the headline the blog post had.

**01:15:40 | line 728** So to recap, you engineer AI agents by building, running, evaluating, improving. This is like a cycle here.

**01:15:47 | line 729** You build the agent, you run the agent, run your evals, improve the agent, and then just iterate on that.

**01:15:52 | line 730** Don't just think that the first system you build is going to be the one that you should ship. Start simple and justify any added complexity.

**01:16:01 | line 731** You should design for failure and recovery.

**01:16:03 | line 732** Use tools like Temporal, for instance, that will help you recover from failures. And think about what you're going to do, if a system fails.

**01:16:14 | line 733** And then use evidence and evaluation to assess quality, cost, and latency.

**01:16:18 | line 734** So my point here is set up your evals, run the evals, make your design decisions based on the evals.

**01:16:24 | line 735** And just, overall, fully understand how your system works, because if something breaks, it might have been an underlying thing.

**01:16:30 | line 736** The same motivation I had for giving the lecture on LLMs, we should understand how the system works. The same applies here.

**01:16:36 | line 737** So in summary, today we talked about what does it mean to engineer agents. We talked about frameworks for workflows and programs. We spent a lot of time on DSPy.

**01:16:44 | line 738** So hopefully, I've converted you all to be interested. We talked about open source agent harnesses. We briefly talked about orchestration and telemetry.

**01:16:53 | line 739** So if you're interested in more there, I do recommend you check out the repo and read the code, yourself.

**01:16:58 | line 740** And then lastly, we went over the best practices and challenges that go along with using frameworks.

**01:17:04 | line 741** So that's the end of my presentation today, and I'll remain after, for questions.
