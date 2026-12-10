# Transcript tách sạch — Lecture 2

Chỉ tách giao diện YouTube, chapter và thời gian tiếng Việt bị lặp. Không hiệu đính ASR, không dịch và chưa nghe đối chiếu audio. `[INAUDIBLE]` giữ nguyên: [chưa rõ]. Dòng nguồn tính từ 1 trong raw. Các sửa nghĩa dựa trên slide được ghi riêng tại source-map.md.

### 00:00 · raw L308

So first of all, welcome to the second lecture of CS329Z, Engineering AI Agents.

### 00:11 · raw L309

I'm Michael. I'm another one of the instructors.

### 00:14 · raw L310

I'm super excited to give this lecture because a little bit of inside lore.

### 00:18 · raw L311

This is the first time I've prepared a lecture and given it, so I am really excited to share it with you all.

### 00:23 · raw L312

But if there's anything at all that's confusing, please stop me. Let me know.

### 00:27 · raw L313

Raise your hand, because I'm learning here, too, and I'd appreciate your feedback afterwards, too. Great.

### 00:34 · raw L314

OK, so today we're talking about large language models, which I'm sure you're all aware of what a large language model is. But language models have a lot of depth to them.

### 00:43 · raw L315

So we're going to talk about what I consider to be the large language model stack. There's three layers here, but this is kind of arbitrary.

### 00:50 · raw L316

This is my own little creation here. So I'd say there's these three levels.

### 00:54 · raw L317

LLM engineering, LLM adaptation, where you swap it to work in your setting, and then applications you build on top of large language models.

### 01:02 · raw L318

And so what does this actually contain?

### 01:05 · raw L319

Well, LLM engineering is all of these things that you're seeing here.

### 01:08 · raw L320

How do you set up distributed compute to train models on massive clusters?

### 01:12 · raw L321

How do you write GPU kernels that can efficiently do all of the matrix multiplications that we need to process text?

### 01:20 · raw L322

You have architecture scaling laws, post-training.

### 01:23 · raw L323

Then on the LLM adaptation layer, this is about adapting LLMs to work in your context and your situation.

### 01:29 · raw L324

So we have things like fine tuning, distillation, in-context learning, low-rank adaptation.

### 01:35 · raw L325

And then on the applications layer-- I mean, there's way more than this. But you can imagine agents, chatbots, RAG. These are things that you build on top of LLMs.

### 01:44 · raw L326

And so I wanted to paint a little picture of what we're doing here and what you should expect to learn about language models, because it's not all of this.

### 01:53 · raw L327

So at the bottom of the stack here, I would say that's the goal of CS336 here at Stanford, which is language models from scratch.

### 02:01 · raw L328

And that's to teach you everything you need to know to build a language model, which is a lot.

### 02:07 · raw L329

Then we have this broad part of the broad circle

### 02:13 · raw L330

here, which is CS224N, which is the introduction natural language processing class.

### 02:19 · raw L331

And then at the very, very top of this stack is where we are going to sit for this class.

### 02:25 · raw L332

So we are going to be building on top of large language models mostly. So that's CS329Z. Now, you might notice that the circles overlap a bit.

### 02:33 · raw L333

So I did want to emphasize that we have several things that would not be covered in CS224N. But this is just to paint a picture here.

### 02:41 · raw L334

I'm going to say that we're going to operate at this highest level of the large language model stack.

### 02:47 · raw L335

But today's goal is to teach you a bit more about how they work, because there are pieces of it that you need to understand about how language models are built that will inform how you build things with language models.

### 02:59 · raw L336

So the learning objectives today are to understand and explain the core design decisions that go into training and inferencing modern large language models.

### 03:08 · raw L337

And we're going to synthesize how these design decisions will lead to limitations that impact the way we leverage large language models.

### 03:16 · raw L338

So knowing things about how the KV cache works and how different forms of attention work will actually let you select which model that you should use for your application.

### 03:24 · raw L339

Will this work in long context settings or not?

### 03:27 · raw L340

And give you this insight into how the underlying technology is working.

### 03:34 · raw L341

But then in the rest of the class, we're just going to be using language models.

### 03:37 · raw L342

So the lecture overview today we're going to start with what even is a language model.

### 03:42 · raw L343

We're going to talk about language model architectures, training, inference.

### 03:46 · raw L344

And finally, we will cover large language models for agents in particular.

### 03:50 · raw L345

So before I get started, any questions on the goal of today's lecture. Cool.

### 03:58 · raw L347

Then we're going to get started with what is a language model, which I'm sure many of you have a sense of what a language model is.

### 04:04 · raw L348

But we're going to actually take it back to the underlying equation. So this right here is a language model.

### 04:13 · raw L349

We're saying here the probability of a sequence of tokens is equal to the product from the first to last token.

### 04:21 · raw L350

And you can think of tokens as words, for example.

### 04:24 · raw L351

Of the probability of the current token given all the previous tokens.

### 04:28 · raw L352

And we're just going to take this product over all the tokens. So let me represent this.

### 04:33 · raw L353

I know this is going to be a background knowledge for a lot of people, but I promise that this will be informative for when we get to the deeper stuff.

### 04:40 · raw L354

So we can say, OK, the probability of the-- I'm going to say it's a black box for now, and I'll peel that black box away in a second.

### 04:47 · raw L355

The probability of the is 0.0377. OK, the probability of class given is 0.0001.

### 04:55 · raw L356

And we can do this for every token in this sequence.

### 04:58 · raw L357

And what we'll do is we will take the product of all of that, and we will say that this is the probability of this sequence of text.

### 05:07 · raw L358

And so in practice, we typically take the sum of the log of the probabilities.

### 05:12 · raw L359

Because we're operating with such small numbers and numerical stability is a real concern. But this is what a language model does.

### 05:18 · raw L360

It's actually just predicting the probability of a sequence of text. And so this part here is the language model.

### 05:26 · raw L361

And now I want to say, what can we do with language models?

### 05:29 · raw L362

So first of all, let me point out what the difference between generative and discriminative models are. So discriminative models are learning to distinguish classes.

### 05:38 · raw L363

So you may know about classifiers, or logistic regression, support vector machines.

### 05:43 · raw L364

And this is like, let's say the blue is a population of images of cats. Red is a population of images of dogs.

### 05:51 · raw L365

What we're doing here is, you're learning a separator. What is the difference between dogs and cats?

### 05:56 · raw L366

Or as a generative model would be able to produce an image of a cat and tell you how probable is this set of pixels, how likely is it that is a cat, or that this set of pixels is a dog.

### 06:08 · raw L367

So I have a quick question for the class here.

### 06:13 · raw L368

So our language models that model the probability of a token sequence, as shown below, is this a generative or discriminative model?

### 06:21 · raw L369

Someone want to raise their hand and make a statement.

### 06:26 · raw L370

Do we have some?

### 06:32 · raw L371

So I think that this is a good point to-- I would say the difference between generative and discriminative is a fuzzy boundary.

### 06:40 · raw L372

I'm going to say that it's generative, but the reason for that is because the definition of generative means that you can basically model the probability of any input here.

### 06:54 · raw L373

And so because the tokens, we are deciding between the tokens, which is why it's a little bit fuzzy that you could think of it as a discriminative model.

### 07:01 · raw L374

But because we can model any token sequence and find the probability of it, given a token sequence, we can just say, what's the probability of this token sequence.

### 07:08 · raw L375

So we're not necessarily saying, what is the difference between this token and this token.

### 07:12 · raw L376

We're just modeling the probability of the token sequence. Then I'm going to say that it's generative.

### 07:17 · raw L377

But that's why I wrote that this is kind of a tricky question, because the notation makes it seem like we are saying that we are modeling the difference between tokens.

### 07:25 · raw L378

But in general, people will say that language models are generative, because we are modeling the probability of the whole sequence of tokens.

### 07:34 · raw L379

And it also means that we can sample from the language model. So let me explain how we can sample from language models.

### 07:43 · raw L380

So I had this sequence of tokens the class was about.

### 07:47 · raw L382

And then what we can do is we can have our entire vocabulary of all possible things that we could say next.

### 07:55 · raw L383

Now, if we were saying that the class was about two or as-- if we trained a model specifically for that, that would be more of a discriminative model.

### 08:05 · raw L384

But because we say the entire vocabulary, again, the discriminative and generative is a little bit of a fuzzy term.

### 08:11 · raw L385

But we can say we're measuring the probability of all of these things.

### 08:15 · raw L386

And so what we'll do is we will take this, and we will say, what is the probability of two, given the class was about?

### 08:22 · raw L387

What is the probability of as given the class was about? And so on. And we get a probability for each of these.

### 08:29 · raw L388

And so what we will do is we will look.

### 08:32 · raw L389

I have this little animation to represent the probabilities here. And we're going to sample from it. So we'll say, OK, to was the most likely thing.

### 08:40 · raw L390

So we're going to say that that's the next token. And then we'll go, and we will slide it over here. And now we have the class was about to, and we can continue.

### 08:49 · raw L391

So now we have be, begin, go.

### 08:51 · raw L392

But another thing that you can do when you're sampling-- this is a probability distribution, so you don't actually have to type the most likely thing.

### 08:59 · raw L393

So you can say actually I'm going to sample begin. And there's a couple ways that you can do this sampling. So greedy is always taking the most likely next token.

### 09:09 · raw L394

Then you have top p, which is let's say, you're saying I'm going to look amongst the top 30% of things.

### 09:15 · raw L395

So you'll sum up these probabilities until it gets above 30%, and then you'll say I'm going to sample from those.

### 09:20 · raw L396

Top k is like I'm going to say I'm only going to pick from the top five most likely things. So it would be be, begin, go, start, get.

### 09:27 · raw L397

So this is the various decoding strategies here.

### 09:32 · raw L398

So I said begin, and I put this little cute animation, the class is about to begin.

### 09:36 · raw L399

And then the last things I wanted to talk about with sampling are that the other considerations

### 09:43 · raw L400

is that temperature is a way you can manipulate language model sampling.

### 09:48 · raw L401

So here we have-- from this post, I have this, next token distribution for I am tired, I will take a blank.

### 09:56 · raw L402

And what we'll do here is you set this temperature T.

### 10:00 · raw L403

And this is a hyperparameter type of thing you can tune for your setting.

### 10:04 · raw L404

And if T is high, it means that your text is going to be more diverse.

### 10:08 · raw L405

If T is low, it's going to be closer to picking the most likely thing.

### 10:11 · raw L406

And what you do is just take all of those probabilities, or you actually take the logits before you turn them into probabilities.

### 10:18 · raw L407

And you'll essentially divide them by this temperature and then make sure you renormalize so everything sums to one.

### 10:25 · raw L408

And so this is how you can manipulate how diverse of a sample you're looking at.

### 10:29 · raw L409

And the other thing that's kind of an interesting way of using language models for decoding is using beam search.

### 10:35 · raw L410

So you don't actually have to just pick the next token at every time step. You could also peer deeper into the chain.

### 10:42 · raw L411

But the important thing-- and so you can see maybe we wanted to start with the or arrived.

### 10:46 · raw L412

So we're going to try decoding on both and then eventually decide which one we'll continue with.

### 10:51 · raw L413

The tricky thing about this is-- you can imagine this is a lot more expensive on time complexity

### 10:57 · raw L414

and memory complexity, because you have to store all of these states to do this.

### 11:05 · raw L415

The last thing I'll note about sampling here is that each sampling strategy has these different trade offs. So you can use temperature, top p, top k to help with diversity.

### 11:14 · raw L416

The strategy that you'll use will depend on your task.

### 11:17 · raw L417

So math and code can be more predictable, which means you might use a lower temperature for something like that.

### 11:24 · raw L418

Creative writing, you might benefit from having a higher temperature to get higher diversity. And your strategy will also depend on your budget.

### 11:32 · raw L419

So beam search, like I mentioned, has a higher time and memory complexity.

### 11:38 · raw L420

So now we're going to get a little bit deeper into how language models work.

### 11:42 · raw L421

But I wanted to ask, for now, does anyone have a question about what is a language model?

### 11:47 · raw L422

Yes. [INAUDIBLE] temperature. So I think one, to, are those the bounds in general?

### 11:56 · raw L423

I assume not. No.

### 11:58 · raw L424

So the temperature is specifically what you're using to divide the probability.

### 12:05 · raw L425

So it's not extremely interpretable to say a temperature of five means you'll see this, but basically it's just a scaling factor.

### 12:15 · raw L426

So you can see that how we had nap was very, very spiky here.

### 12:20 · raw L427

But as we divide and spread out the probability mass, it becomes lower.

### 12:24 · raw L428

So it's just basically a factor that we are dividing the probabilities by. And it allows us to smooth out the distribution. Question.

### 12:33 · raw L429

Yes.

### 12:33 · raw L430

[INAUDIBLE]

### 12:35 · raw L431

Yes, so this is your vocabulary size.

### 12:43 · raw L432

And so I glossed over tokenization, and I called it words.

### 12:49 · raw L433

But what we actually do is split language into these small chunks and those are tokens.

### 12:55 · raw L434

And so you might have a token or you might have a vocabulary, of 128,000 possible things. And that's what we're doing the probability over.

### 13:04 · raw L435

So it is this fixed set of things.

### 13:05 · raw L436

But those are chunks that could be used to represent any text essentially. Good question. Yeah.

### 13:11 · raw L437

[INAUDIBLE]

### 13:13 · raw L438

Yeah, and so I think about 128k is one that-- it's sort of a design decision with the model.

### 13:23 · raw L439

But yeah, good question.

### 13:26 · raw L440

Can the temperature be like interchangeable throughout the use of the model? Yes. I haven't seen a ton of that.

### 13:33 · raw L441

But I think you could do hot swapping of the temperature.

### 13:36 · raw L442

And off the top of my head, I can't think of an issue that would invalidate the KV cache or anything. I think that would be fine.

### 13:44 · raw L443

In this context, how could you possibly discriminate between beams and beams.

### 13:48 · raw L444

Isn't a traditional search context an object that you get to hear and compare the conditional probability?

### 13:55 · raw L445

Yeah, so it could be dependent on your task. For instance, I might have a external verifier.

### 14:02 · raw L446

So I could be trying to solve a math problem or something like that.

### 14:05 · raw L447

And I could have some value function that's steering me or something like that.

### 14:09 · raw L448

But that is a good question that I didn't talk about in detail, but you can have some way of selecting which beam is best.

### 14:15 · raw L449

And you could also use the language model itself to try to say if the probability of this sequence, when we look five tokens into the future, was actually better.

### 14:24 · raw L450

Yeah, that's a good question.

### 14:27 · raw L451

[INAUDIBLE]

### 14:29 · raw L452

Not typically. Yeah, it's typically something you set afterwards.

### 14:34 · raw L453

You train with a certain temp-- you don't use temperature in training at all.

### 14:38 · raw L454

But yeah, you use temperature for RL actually, because you have to inference the model.

### 14:44 · raw L455

And so you'll use a certain temperature when you're doing RL for a model.

### 14:50 · raw L456

But it's not usually something that you learn, because I guess there isn't a gradient signal for that since we're using it for inference primarily.

### 14:59 · raw L457

When we're talking about sampling in this class, are we referring to its usability in [INAUDIBLE] or pre-training or inference?

### 15:10 · raw L458

I mean, sampling is important in every aspect of the language model, because it's going to be used for generating text from the language model, which obviously the agent needs to be able to generate text.

### 15:21 · raw L459

We'll use it for RL, because you generate rollouts.

### 15:24 · raw L460

So yeah, we'll use it-- anytime you use a language model, we have to-- in the context of this class, we'll be sampling from it. Yeah. Cool.

### 15:32 · raw L461

Maybe if there's one more question, I'll take it. And then I think I should move on. Yeah.

### 15:38 · raw L462

But currently the model seems for some reason influence before answer the question. So I want to raise the temperature still [INAUDIBLE].

### 15:47 · raw L463

Good question about reasoning. So we're going to actually cover reasoning models in a bit. But yeah, so it does affect the reasoning as well.

### 15:56 · raw L464

But I think another one of the design decisions is tuning the temperature for a reasoning model, too. But yeah, we'll talk about that in a moment. Good question.

### 16:04 · raw L466

All right, I'm going to move on. So the next topic is language model architecture.

### 16:09 · raw L467

And I'm going to start with just a very brief history of language model architectures. So we had N-gram models in the pre 2010s.

### 16:17 · raw L468

And all this was doing was just counting how many times you see a certain token in a vocabulary and estimating the probability based on raw counts.

### 16:25 · raw L469

So you'd say I see the comes after-- or I see dog comes after the 1,000 times.

### 16:33 · raw L470

And then I've looked at a million tokens.

### 16:36 · raw L471

So my percentage of seeing dog condition on the is based on that. We have first neural language model in 2003.

### 16:44 · raw L472

Recurrent neural networks in 2010. LSTMs in 2014 was when they were popularized for LLMs.

### 16:51 · raw L473

We won't really talk about this in the interest of time. Although, I did prepare slides for all of these. But I got some feedback that this needs to be cut down.

### 16:58 · raw L474

So we won't be talking about these.

### 17:00 · raw L475

But hopefully, if you're interested, this is prior stuff that you can look at 224N and learn about.

### 17:05 · raw L476

So we're going to talk about transformers, which are powering most of the modern large language models, some variants of transformers.

### 17:14 · raw L477

So this is the architecture for a transformer.

### 17:18 · raw L478

It comes from this Attention Is All You Need paper from Google in 2017. And this is actually an encoder-decoder model.

### 17:25 · raw L479

The encoder is on the left, and it is turning the input text into embeddings, which are then fed into the decoder model

### 17:34 · raw L480

and mixed together and outputs the log probabilities that I talked about, the probabilities of the text. But we will go way more in depth into what this actually means.

### 17:43 · raw L481

I'm going to cut the encoder out.

### 17:45 · raw L482

A lot of modern language models are decoder only, and it's all the same building blocks anyway. So I'm going to talk about how a decoder works.

### 17:54 · raw L483

So let's take this step by step here, OK. So this is going to be how we model this.

### 18:01 · raw L484

So we're going to have the class was about. These are the tokens across the bottom here.

### 18:06 · raw L485

And I'm going to compute the probability of the next token from this sequence.

### 18:12 · raw L486

So first of all, we're going to embed these tokens which just means we're going to convert them into a vector representation.

### 18:20 · raw L487

I'm not going to talk too much about embedding, but you can have an embedding table that is trained, that converts the tokens into vector embeddings.

### 18:28 · raw L488

Then we're going to have a positional embedding.

### 18:31 · raw L489

This is because as you'll see as we build out this architecture, position is not baked into anything in the architecture itself.

### 18:38 · raw L490

So you actually need to mix this vector together to say like, this is token in position 1, this is position 2, 3, 4, and so on.

### 18:48 · raw L491

And then we're going to just stack these all together into a matrix, because it's going to make the representation look easier here. So here's an important thing.

### 18:56 · raw L492

And I can tell everyone's paying close attention. So this is good. I was worried that maybe I would have lost people by now. But I think people are paying great attention.

### 19:04 · raw L493

So important-- pay close attention here because we're going to talk about attention.

### 19:08 · raw L494

And this is incredibly important for the rest of the lecture and also probably the rest of your time working with transformers.

### 19:16 · raw L495

So this is how the attention layer works.

### 19:19 · raw L496

So we're going to take a layer norm of these vectors, which is basically you're normalizing based on the mean

### 19:25 · raw L497

and variance to get a unit vector for these embeddings that have been added with the positional embeddings.

### 19:34 · raw L498

And we're going to take three matrix multiplications.

### 19:37 · raw L499

So I'm representing weights here by these blocks-- activations which are like the product of doing the matrix multiplication are the dots, and the weights are the blocks.

### 19:49 · raw L500

And so what we're doing is we're going to take this matrix of the embeddings, and we're going to multiply it by WQ, which is the query weights.

### 19:59 · raw L501

And we're going to get our query vectors which are our activations here. So you can see I tried to make the shapes make sense here.

### 20:07 · raw L502

I'm going to go slow and step by step. But we have four tokens here.

### 20:11 · raw L503

So you can see when we have four things that's the sequence length. So you can see the sequence length is shown here.

### 20:19 · raw L504

And then this is the dimension of our hidden state for the key query values.

### 20:26 · raw L505

So we do this matrix multiplication for the weights of the keys, the weights of the values, the weights of the queries.

### 20:32 · raw L506

And we're going to transpose the key activations just because it'll make the matrix multiplications work.

### 20:40 · raw L507

And so then what we're going to do is I have the equation for attention here on the left.

### 20:45 · raw L508

We're going to do the matrix multiplication between the queries and the transposed keys.

### 20:52 · raw L509

And we're going to get this n by n attention scores. And so this is a function of the sequence length here.

### 21:00 · raw L510

And we're going to apply a causal attention mask. The reason for doing that is because you can't look ahead.

### 21:07 · raw L511

It would not work for decoding essentially like it works now.

### 21:11 · raw L512

We can't have the attend to "about" and the attend to "was" when we have all of our data.

### 21:17 · raw L513

But when we're actually decoding, we don't know what the next sequence is going to be.

### 21:20 · raw L514

So we're going to mask these out, which just means that "about" can interact with "The."

### 21:26 · raw L515

But "The" cannot create its attention map based on "about."

### 21:33 · raw L516

So it's just enforcing that the next token is what we're looking at.

### 21:38 · raw L517

And then we just divide by the dimension for changing the size of the numbers there for stability.

### 21:46 · raw L518

And we take the softmax, which just means that we make sure all of these rows will sum to 1.

### 21:53 · raw L519

We'll then take the matrix multiplication between those activations and the value activations.

### 21:58 · raw L520

And we'll get a matrix there, which we multiply by a projection back to the model dimensions.

### 22:06 · raw L521

So you notice that this is the same shape as that.

### 22:10 · raw L522

And so then we just have a residual connection which helps with stability in training so that the gradients will flow nicely through the network.

### 22:19 · raw L523

Well, that's the attention layer.

### 22:22 · raw L524

So I know this is dense and it might be frightening if you haven't seen it before.

### 22:29 · raw L525

I guess, are there questions about what is happening here? Yeah.

### 22:33 · raw L526

What are the small three dot vectors-- Good question. Yes these are biases.

### 22:42 · raw L527

So it's just the correct shape, and you just add that to everything.

### 22:46 · raw L528

So not that important to your understanding but I include it in the diagram. Good question. Yes.

### 22:50 · raw L529

There could be embeddings of the words to the query speeds [INAUDIBLE] how does the query matrix get created?

### 22:59 · raw L530

So we're going to fine tune. So you randomly initialize all of these weights. So we'll talk about training in a moment.

### 23:08 · raw L531

But this will all be randomly initialized.

### 23:10 · raw L532

So when you actually run it the first time, it's going to produce absolute nonsense. Yeah.

### 23:14 · raw L533

[INAUDIBLE] these are fixed?

### 23:19 · raw L534

These are fixed numbers that will be the same for everything. Yeah, exactly.

### 23:27 · raw L535

Good question. Any other. Yes?

### 23:30 · raw L536

I'm asking that you do. Can you go into a little more why that's necessary?

### 23:36 · raw L537

Yeah.

### 23:37 · raw L538

So this is necessary because at training time I know that my whole sequence is the class was about.

### 23:43 · raw L539

And there are situations where that would be true for bidirectional tension.

### 23:49 · raw L540

But in the case that we want to use this now for inference,

### 23:56 · raw L541

I cannot be making predictions for based on "The" things that come in the future. So that's why we need to apply this causal attention mask.

### 24:04 · raw L542

Because otherwise, our prediction for the thing that comes after "the" which should be "class", would be conditioned on class already.

### 24:12 · raw L543

So it's for that making sure that the training and generation are the same. Yes.

### 24:18 · raw L544

It appears that the causal attention mask is designed based on the order that the vectors are placed in the matrix.

### 24:28 · raw L545

So then why do you need on top of that, the positional embedding?

### 24:32 · raw L546

Oh, this is a good question, but basically everything here is not--

### 24:40 · raw L547

this will operate the same based on-- I'll show in a second when we do decoding. Each vector will add on a row here.

### 24:49 · raw L548

But the idea of the positional embedding is really, if you were to run this

### 24:58 · raw L549

without the positional embedding, it wouldn't be able to know-- all the multiplications happen in this order.

### 25:05 · raw L550

And so basically, "The" and "was" will attend to each other in the same spot each time.

### 25:11 · raw L551

But it wouldn't know that "was" came before "class." And it mixes up the order of the tokens, if you don't have the positional embeddings.

### 25:19 · raw L552

I think this is a deeper discussion, but it is a good question. Yeah.

### 25:23 · raw L553

[INAUDIBLE] which is very important.

### 25:27 · raw L554

Because it is correct that this is actually a one and only place in which there's actually some ordering information in the network, but it's so little of it that the networks generally don't pick it up.

### 25:35 · raw L555

Thank you. Works more on architecture. So it's good to get thoughts. Yeah.

### 25:40 · raw L556

If you think about how the line-- Yeah, sorry.

### 25:45 · raw L557

Make sure that-- If you think about the life of that matrix, how do you induce a position or you have to look at the first one and then do this like counting thing in your head?

### 25:53 · raw L558

Like the model has to do the counting thing in your head that's like, OK, the first one is one sequence and the second token. Then like say, "OK, I guess the previous ones 1, I guess I'm 2.

### 26:03 · raw L559

" And then the third token has to do, "I guess the previous one is--" and then [INAUDIBLE] the one is like induction process, which by default, why would anyone want do this?

### 26:11 · raw L560

And so the models generally don't very easily learn it. Whereas if you just tell it a number, [INAUDIBLE].

### 26:18 · raw L561

Thanks. Yeah.

### 26:20 · raw L562

See, I think maybe I'll take one last question, but then I do have to move on because I have a lot of slides.

### 26:27 · raw L563

Any other burning questions about attention? Cool. All right, I will move on.

### 26:33 · raw L564

So the next thing is just multi-headed attention, which is actually kind of a simple extension to attention. We're just going to stack the weight matrices.

### 26:42 · raw L565

And so you can imagine we're just stacking everything here and doing it a bunch of times. The next thing we have to do is just concatenate those outputs. So I had the three stacked.

### 26:50 · raw L566

I'm just going to put them next to each other. And then I'm going to project with a bigger projection matrix. But I'm still going to end up with the same size.

### 26:57 · raw L567

So just so you know, the one attention thing I showed you isn't actually what people do.

### 27:01 · raw L568

They do this multi-headed attention, and it lets you have different representations for the same sequence.

### 27:07 · raw L569

So you can have multiple ways of representing the sequence and stack them on top of each other. So we'll take this.

### 27:15 · raw L570

We'll just call it our attention layer-- multi-headed causal self-attention layer. And then we'll take the layer norm of that.

### 27:24 · raw L571

And we will attach our residual connection, and just have a traditional feed-forward, which is just a matrix multiplication. So simple.

### 27:32 · raw L572

And then we add a residual there. And this altogether is what is called a transformer block.

### 27:39 · raw L573

And then to make it a deep neural network, we stack a bunch of these.

### 27:43 · raw L574

And that is actually roughly-- and then we have a language modeling head, which is just the shape of your vocabulary that will go from this hidden dimension back to the number of tokens in your vocabulary.

### 27:54 · raw L575

And that is how we ultimately get our final vectors. So we'll take that.

### 27:59 · raw L576

We can split this back up because remember we kind of made this for representation purposes. Stack them all like this. We unstack them.

### 28:06 · raw L577

And then right here is our last prediction. So that is our prediction of the next token.

### 28:15 · raw L578

So you'll remember that we had this.

### 28:17 · raw L579

And this is how we can then make our prediction about what the next token should be. So that is how a transformer works.

### 28:26 · raw L580

Hopefully, that wasn't too bad to follow.

### 28:29 · raw L582

I know it was a little bit in the weeds, but I think it's important. So any questions about that? Cool.

### 28:37 · raw L583

Then I'm going to talk about attention versus recurrence.

### 28:40 · raw L584

So if you look here, this is a table from the original "Attention Is All You Need" paper. And so we're looking at the complexity per layer here.

### 28:49 · raw L585

And this is also the number of sequential operations.

### 28:54 · raw L586

And so the O of 1 sequential operations is a huge deal for parallel training on GPUs.

### 29:00 · raw L587

And this is a big reason why transformers were as incredible as they were-- is because I showed you that whole thing.

### 29:08 · raw L588

We processed all four of those tokens all at once.

### 29:11 · raw L589

So if you have a huge corpus of text, you can just do a forward pass through your model and you get it's O of 1 in order to process this whole sequence of text.

### 29:22 · raw L590

One forward pass through the model.

### 29:23 · raw L591

Whereas a recurrent model-- which I didn't get to picture-- but hopefully you remember that you generate a token, you get a hidden dimension, and you

### 29:31 · raw L592

get to use that to generate the next token and the next token, the next token. That's O of n in the sequence.

### 29:36 · raw L593

But on the other hand, O of n squared in the sequence length means that long context becomes extremely expensive for transformer models.

### 29:45 · raw L594

But at the time-- this is a table from the paper-- transformers were better and cheaper.

### 29:51 · raw L595

You can see, funny enough, Big in this table here when they're comparing to all these architectures.

### 29:56 · raw L596

I think it was about 200 million parameters or so, which if you know, large language models today are in the trillions of parameters. So this would not be considered big.

### 30:05 · raw L597

This would be extra, extra, extra small in today's tables. But that is transformers for you.

### 30:12 · raw L598

So then I'll quickly talk about linear attention, which is just going to be a way that we're going to manipulate the attention layer here.

### 30:20 · raw L599

And this is going to help us with some of that O of n squared context length issue.

### 30:25 · raw L600

But basically, we're going to go and we're going to drop the softmax, which now means

### 30:32 · raw L601

that this whole sequence of matrix multiplications is linear, which means that we can change the associativity.

### 30:42 · raw L602

So what we'll do is instead multiply K and V instead of Q and K. So I'll show you what I mean by that.

### 30:50 · raw L603

We're going to take this.

### 30:51 · raw L604

And now you can see we have a 3 by 3 matrix here, which is the hidden dimension, not the sequence length.

### 30:59 · raw L605

So we had a 4 by 4 matrix before. Now we have a 3 by 3. And this is our state. And so it's S1 denoted because we only have one token so far.

### 31:10 · raw L606

And we're going to matrix multiply that with Q. And now we're going to multiply by our projection. And we're going to get our output for the layer.

### 31:19 · raw L607

And so what is the update rule? How does that change? Well we clear the memory that we don't need. And what we'll do is slide that state over, save it.

### 31:28 · raw L608

And when we take the next token, what we're going to do is run it through here.

### 31:33 · raw L609

And we will produce another 3 by 3 matrix by multiplying the Q and the V. And we actually just add those together. And that is our state.

### 31:41 · raw L610

And then we multiply that by K. We get our next thing, we clear, we slide it over. And we can just keep doing this for every token. We just keep updating the state.

### 31:50 · raw L611

And so this is kind of nice because it means that our memory, it is constant.

### 31:58 · raw L612

We only have to keep track of the same fixed state matrix here and just keep updating that.

### 32:05 · raw L613

But on the downside-- and this is what I wanted to say here-- linear attention is way faster and has a better memory footprint because we have less things we need to store.

### 32:14 · raw L614

We can just store just that state in between the tokens.

### 32:20 · raw L615

And it's not O of n squared, now it's d squared, the dimension of the model. But on the other hand, it struggles with long context.

### 32:29 · raw L616

So this is a benchmark that's doing needle in a haystack.

### 32:32 · raw L617

So you'll give it an essay and say, "One of the special magic numbers is this." And then you have more text.

### 32:39 · raw L618

And then you ask, "What was the special magic number?" And if you think about what's happening to happen in the model, it needs to somehow remember all of this in that little condensed matrix.

### 32:48 · raw L619

Instead of being able to say, when I ask, "What is the special number?" I attend, back to the sequence and find it, I have to have remembered this whole way through condensed into that matrix.

### 32:57 · raw L620

So it matters for long context. You can see Llama is the standard attention, whereas RWKV

### 33:05 · raw L621

and Mamba use this linear attention, and they degrade more on longer sequence tasks.

### 33:12 · raw L622

And a note about context length is that nothing in the transformer or linear attention enforce district context length except for the positional embeddings.

### 33:21 · raw L623

Which means in practice, we need the model to learn how to use these positional embeddings.

### 33:25 · raw L624

And so our context length limitations come from how long context did we train the model with.

### 33:36 · raw L625

Any questions about that? Otherwise, I think we're going to be moving on. I'm going to do a quick note about bringing it together.

### 33:43 · raw L626

Full softmax attention is O of n squared in context length, whereas linear attention is O of n in context length.

### 33:50 · raw L627

In full softmax attention, all tokens can refer back to all prior tokens, which helps for long contexts.

### 33:56 · raw L628

But in linear attention, we have to condense it into that state representation, which makes it harder for long context.

### 34:03 · raw L629

In the full softmax, the KV grows in O of n, and I'll show that when we get to inference.

### 34:09 · raw L630

But in linear attention, the state representation uses constant memory. And so in practice people will mix these. So delta net here is a linear attention.

### 34:18 · raw L631

And then we have global attention layers.

### 34:20 · raw L632

And so it helps because most of the layers can do this linear attention.

### 34:23 · raw L633

But every once in a while, we'll have this full global attention to get full interaction. And you can see that helps on these tasks.

### 34:30 · raw L634

For example, the retrieval-- which is this task of pulling things from your context-- improves when you add either sliding window attention.

### 34:39 · raw L635

Global attention is the one that I was talking about.

### 34:42 · raw L636

Whereas like common sense, asking a very simple question-- which you don't need to think back to your context for-- does not degrade when you add that.

### 34:51 · raw L637

So this is just like an architecture change here.

### 34:53 · raw L638

And the last thing is like Kimi K3 is obviously like a pretty hot model to talk about right now. It's like one of the best open models available.

### 35:01 · raw L639

And now if you look at the architecture, ideally you'll have a little bit of a sense of what's going on here.

### 35:06 · raw L640

We have linear attention, feed-forward multi-head attention-- which is what I talked about, although it does it on latency.

### 35:13 · raw L641

So there's some modifications here. And also there's gates in the linear attention.

### 35:18 · raw L642

But roughly speaking, you get at a high level, you know what's going on in these modern state-of-the-art large language models.

### 35:25 · raw L643

So why does all this matter for agents?

### 35:27 · raw L644

Well, agents have to deal with extremely long contexts, and inference efficiency is a design consideration in building these systems.

### 35:35 · raw L645

So knowing the underlying model architectures will help you select the right model for your agentic application.

### 35:40 · raw L646

And when you're developing a harness or a scaffold for the agent, it'll help to know the limitations of that model. Like, am I going to be using a model with a linear attention?

### 35:50 · raw L647

And maybe in this case, I should use a model with full global attention because I'm handling long-context tasks and stuff like that.

### 35:59 · raw L648

And it gives you some vocabulary to talk about these things and try things out. So that is the architecture section.

### 36:05 · raw L650

I'm going to move on now to language model training. And we're going to start by defining the loss function.

### 36:13 · raw L651

For any deep learning model, you need to have a loss function that will help you update the weights of the model based on how far off it is from completing the objective.

### 36:24 · raw L652

And so I'm going to give you an example of a piece of training data that we'll use this as training data.

### 36:31 · raw L653

It's going to be, "The class was about how agents work and how to build AI systems." So it's a little thing about our class.

### 36:38 · raw L654

And you'll see the class was about, because I've been using that as our token sequence this whole time.

### 36:44 · raw L655

If you remember, we have "The class was about", we have all of these probabilities of the next token that we can model here.

### 36:52 · raw L656

And we look at our training data.

### 36:54 · raw L657

And we said, "The class was about how agents work." So "how" is the actual ground truth next token.

### 37:01 · raw L658

And that was one of the things that our model gave some probability mass to. So that's good. It was one of the top things.

### 37:08 · raw L659

And what we'll do for our loss function is we're going to take the negative log of the probability

### 37:16 · raw L660

there from the model and say that is our score that we're assigning.

### 37:21 · raw L661

So the model, if it had given a higher probability to this, it would have scored a lower loss, which is good.

### 37:28 · raw L662

You want to have a lower loss. And so what we'll do this is called the cross-entropy loss.

### 37:34 · raw L663

It's basically for every token in your vocabulary, you're going to take this sort of indicator

### 37:40 · raw L664

where this is a 1 when the token is the next token that you should have predicted.

### 37:47 · raw L665

It's a 0 when it is not the token that you should have predicted.

### 37:50 · raw L666

And then we'll just take the log of the probability of what the model generated for that token, and we can use that to train the model.

### 37:57 · raw L667

So that's just a quick summary of what the loss function is. Any questions?

### 38:06 · raw L668

Excellent. Then we'll talk about pre-training. And this is all going to be a bit at a higher level.

### 38:10 · raw L669

So you can take a breather, because I know the attention was very, very deep. And this, we're going to be just talking at a high level.

### 38:17 · raw L670

So pre-training-- the way that we process our data is in a lot of ways, we get data from the internet.

### 38:24 · raw L671

So we start with these HTML files that are taken from these web scrapes, these crawls of the internet.

### 38:32 · raw L672

And we extract the text from them using rule-based extraction tools that will turn it from the raw HTML that has to be rendered by a browser into just plain text.

### 38:43 · raw L673

So these are things like Resiliparse Trafilatura. There's a bunch of tools for this.

### 38:47 · raw L674

You'll run a language ID on it, depending on if you want it to be an English data set or not.

### 38:52 · raw L675

Then there's all these rule-based filters that say like, if there's this many symbols compared to letters in the document, it might be kind of junk data.

### 39:02 · raw L676

Or if it has too many repetitions of the same sequence of text, it might be junk because it's really trying to find the highest quality data.

### 39:09 · raw L677

Then you run a model that does quality filtering. You deduplicate the data.

### 39:14 · raw L678

So if the same page shows up a bunch of times, it's not repeating in your training data, because that's bad for the model.

### 39:19 · raw L679

You don't want an epoch on your data too much, although there's exceptions to that. And then you produce your final training data.

### 39:26 · raw L680

So an example of this is like DCLM is an open source effort to produce the highest F training data that they possibly can.

### 39:34 · raw L681

And they've made like a competition. And so you can see how they actually filter out their data. So we have the Common Crawl.

### 39:41 · raw L682

Maybe I should do this with my mouse just so it's easier for people online.

### 39:46 · raw L683

So we have the Common Crawl, which is all of the documents on the internet that they've pulled.

### 39:53 · raw L684

And you can see they filter out some using the English filter, which actually filters out a lot of the content.

### 39:57 · raw L685

They have all of these word length filters, page length repetition. They have the deduplication, model-based filtering and stuff.

### 40:04 · raw L686

And finally, they keep 1.4% of the content that they process. And that's what they'll train on. Yeah.

### 40:10 · raw L687

Is it just like .txt files that created the model or?

### 40:13 · raw L688

Basically, yeah.

### 40:14 · raw L689

I mean when you write the code, you can manipulate it as you want. but it is Just text.

### 40:21 · raw L690

I mean, you have to tokenize it.

### 40:26 · raw L691

And then this is another example of a data set. So this one was math-focused.

### 40:33 · raw L692

And so they applied additional math filters and stuff like that. But you can see generally, these sequences look very similar.

### 40:39 · raw L693

It's like you take the raw data, you filter it, you turn it into text, and then you deduplicate and decontaminate and you end up

### 40:46 · raw L694

with a nice distribution of text based on what you're trying to get. And so I pulled some examples of data from DCLM.

### 40:52 · raw L695

So you can get a sense that the data that the models are training on is a little wacky sometimes. And there's some quirks to the data.

### 41:01 · raw L696

So this is like I randomly pulled these documents, but this looks like some sort of anime about hacking that somebody wants to find.

### 41:09 · raw L697

So it's some forum. So the model would be trained to predict the tokens here.

### 41:13 · raw L698

We have something about the Culinary Institute of America, and this is like the start of an article about that.

### 41:21 · raw L699

We have this is like a programming thing. So some EOSHIFT function in assembly language.

### 41:27 · raw L700

And it just happens to be on the internet that there's documentation for this. So you can see this is after extensive filtering.

### 41:33 · raw L701

This is the type of data that you end up training the model on.

### 41:36 · raw L702

It's very, very disparate topics to try to get the model to have a broad knowledge.

### 41:43 · raw L703

Then if you look in the middle here, this is the internet.

### 41:46 · raw L704

But this is a data set that was publicly released called The Pile.

### 41:50 · raw L705

And so they also pull from academic sources dialogue, miscellaneous things.

### 41:56 · raw L706

There was, I think, some books included in this originally, but there may have been removed for copyright.

### 42:03 · raw L707

But essentially, you'll collect other sources besides the internet. And then what you have to do is mix them together.

### 42:10 · raw L708

I think it's in the interest of time not worth talking to in depth about this.

### 42:14 · raw L709

But basically the idea is that you train a bunch of really small models, or you have to have some sort of proxy to predict, is this distribution of data actually useful for what I care about.

### 42:23 · raw L710

And then you optimize the mixture.

### 42:25 · raw L711

So you say, "OK, I want 30% of content to come from the internet.

### 42:28 · raw L712

I want 20% to come from GitHub." So you set those weights.

### 42:32 · raw L713

And then we go on to midtraining, which is where you change your data mix to be focused more on your target domains.

### 42:39 · raw L714

So this is an example from Marin, which is this open language modeling effort. They're training their model in the open right now. And you can see they've got two data mixes here.

### 42:47 · raw L715

They've got their pre-training mix and their cooldown down mix. And you can see the weights that they put on, everything changes. So the quality.

### 42:55 · raw L716

They put a little bit more weight on business software in the cooldown phase of training than what they had put on during pre-training.

### 43:04 · raw L717

And there's just some evidence in the literature that mixing in more of your target domain data during pre-training mid-training tends to help.

### 43:12 · raw L718

So what this is showing here is like when you have a specialized domain like math or something that you want to make your model especially good

### 43:20 · raw L719

at, if you mix it into the pre-training data and then you fine tune on this data later,

### 43:26 · raw L720

then your domain test loss-- which is like math test loss, will get better with the specialized model.

### 43:32 · raw L721

But interestingly, like after you do this fine tuning, it actually even seems to help with other domains as well.

### 43:38 · raw L722

So it's good that if you know what you're going to fine-tune your model for, mix a little bit of that into the pre-training data.

### 43:45 · raw L723

And then the intuition for this is like your mid-training.

### 43:49 · raw L724

So eventually, you want to have the model be good at specifically responding to queries or doing agentic tasks or things of that nature.

### 43:58 · raw L725

So that is the theta target where you want to get to. But mid-training can be a way to bridge that gap.

### 44:07 · raw L726

And then I will talk about post-training.

### 44:09 · raw L727

So post-training comes from a couple of things that we do for post-training.

### 44:14 · raw L728

So one is instruction fine-tuning-- which is still important and relevant today where we basically give models an instruction.

### 44:23 · raw L730

So this is also called supervised fine-tuning as a part of the phase of training where we'll say like, "Please answer the following question.

### 44:31 · raw L731

What's the boiling point of nitrogen?" And we have the answer, and we have it in a nicely written thing that we want the language model to actually say.

### 44:38 · raw L732

And we're going to just update the model to speak more like this chat assistant and stuff like that. So this is very focused data.

### 44:44 · raw L733

Nothing like how we had on the internet where we're going to throw everything at the model.

### 44:48 · raw L734

This is very specifically tuned to how we want the model to actually behave. We'll also do some learning from human preferences.

### 44:55 · raw L735

So the idea here-- this is from the original InstructGPT paper behind ChatGPT eventually.

### 45:04 · raw L736

And the idea was you have a prompt where somebody writes a response and then you SFT on that.

### 45:12 · raw L737

So that's what I was talking about in the prior slide.

### 45:14 · raw L738

Then what you do is you have a prompt and you generate a bunch of responses and you ask people which ones do you like, which ones do you not like. Please rank them.

### 45:21 · raw L739

And use that to train a model that predicts what people like and don't like.

### 45:25 · raw L740

And then you use reinforcement learning on the model in order to make the model generate more of the things that people like and less of the things they don't like.

### 45:33 · raw L741

However, there are some problems with human feedback. I mean, for one, human annotations are unreliable. So I've done some studies on personalization, for instance.

### 45:41 · raw L742

And you'll ask somebody, "Which response do you like better-- this one or this one?" And then they'll tell you, "Oh, I like this one.

### 45:46 · raw L743

It would style in a way that I really liked." And you can ask them a few weeks later the same thing,

### 45:54 · raw L744

"Which one do you like better?" And they're like, "Oh, I like the other one.

### 45:57 · raw L745

It was a bit more to the point." So it's like people's preferences are not consistent. And so this is tricky. Everyone also has different preferences.

### 46:05 · raw L746

So when you say like we're relying on human preferences, what does that actually mean?

### 46:12 · raw L747

It can lead to bad incentives for model optimization.

### 46:15 · raw L748

For example, people like it when the model says good things about them. And so the models can become kind of sycophantic.

### 46:21 · raw L749

And also, originally, the data could have been sourced kind of unethically.

### 46:26 · raw L750

And there's still some questions about the data sourcing, but definitely there were annotators in very low-income areas being paid to look at really nasty data, not very much money.

### 46:38 · raw L751

So there was a lot of that going on.

### 46:39 · raw L752

And even today, the working hours of some of these data workers are not great.

### 46:44 · raw L753

So it is important to think about the considerations of the human feedback here.

### 46:49 · raw L754

So one thing we can do otherwise is reinforcement learning with verifiable rewards.

### 46:55 · raw L755

And instead of having the reward model be trying to predict what humans like or don't like, we can actually rely on things that we can have a ground truth of.

### 47:05 · raw L756

Is this correct or not?

### 47:06 · raw L757

And so we can make the reward verifiable, which is really great for math and code, for instance-- because we can check, was the answer correct?

### 47:15 · raw L758

And then you apply your reward based on did you pass these test cases in the code when I generate an answer?

### 47:22 · raw L759

Or did I get the correct answer to the math problem?

### 47:24 · raw L760

And so that is another way that we can do this reinforcement learning to make the models better.

### 47:31 · raw L761

And then I wanted to talk about agent-specific training a little bit.

### 47:36 · raw L763

So one thing that we can do is try to get coding-specific tasks. And so what they did in this paper-- this is just an example. There's many papers like this.

### 47:45 · raw L764

But they will take GitHub repositories and have an existing agent try to install the repo and see if they can get it working.

### 47:54 · raw L765

And if it can, then they'll make a Docker image out of this repo and they'll procedurally generate bugs in the repo.

### 48:01 · raw L766

So they'll like reverse a PR using a language model to say like, "Undo all the changes here." They will take functions in the code and purposely introduce bugs into them, and stuff like that.

### 48:13 · raw L767

And then they generate a description of "Oh, Please solve this task." And if it passes all of the test cases when it solves the task,

### 48:21 · raw L768

then we can say that the model was successful here, and we can just train on a bunch of this synthetically generated environment.

### 48:27 · raw L769

So this paper showed that they were able to get-- Qwen 2.5 32B model up to 40% on this SWE-bench verified task,

### 48:38 · raw L770

where I think it started off around like 9% or something like that.

### 48:41 · raw L771

So just by doing this synthetic data where you're generating all of these things in the repository, introducing bugs, and then training on the solutions.

### 48:51 · raw L772

And it can be the model itself that's generating the solutions, and you're just checking them against the test cases.

### 48:57 · raw L773

So that is all I wanted to talk about for training I think we have about a half hour left, which is good because I have a good amount of content for inference and LLMs for agents.

### 49:07 · raw L774

So any questions, though, before I move on about how we train large language models to be agents?

### 49:14 · raw L776

Yes.

### 49:15 · raw L777

For training, for long-context tasks, kind of last days or maybe even weeks, what kind of training data is typically used?

### 49:24 · raw L778

That's a good question.

### 49:26 · raw L779

So one thing I didn't actually mention is long context extension is an important part of training too.

### 49:32 · raw L780

So this happens in the-- so I'll answer your question specifically, and then also mention long-context extension habits because we train pre-training

### 49:41 · raw L781

on a certain token length, and then we also care like the model should be able to process really, really long contexts as well.

### 49:47 · raw L782

So you can extend out and train on longer docs during pre-training as well, because I mentioned that we have to train those positional embeddings.

### 49:54 · raw L783

For long-horizon tasks, a lot of it is these agentic environments.

### 49:57 · raw L784

So there's a lot of companies out there that are producing RL environments.

### 50:01 · raw L785

It's a very lucrative business to be in these days where you basically do what I just talked about in that last slide about creating environments

### 50:09 · raw L786

in repos and stuff like that, and what these companies will do is either hire people or create very, very, very

### 50:16 · raw L787

high-quality synthetic data where they are taking these repositories and making it like a really long, hard task.

### 50:22 · raw L788

And you can either use that to evaluate-- is our model good? Or you can use it for training. And it is the same sort of RL environment setting.

### 50:29 · raw L789

Code.

### 50:30 · raw L790

Code is one of the most popular ones for sure.

### 50:33 · raw L791

There's lots of work on trying to make them productive for work and using GDPval-related things and stuff, but code is by far the easiest and most common one.

### 50:45 · raw L792

Yes.

### 50:45 · raw L793

Are we going through a plateau in the data quality or something? That's all the human wisdom, or are there already?

### 50:52 · raw L794

Yeah, this is a good question.

### 50:54 · raw L795

I have a lot I could say about this because I have a paper coming out that's kind of related to how we can

### 51:02 · raw L796

make pre-training data better and push the internet further for pre-training. I think eventually, a lot of data these days is synthetic.

### 51:12 · raw L797

I mean, every day trillions of tokens are generated.

### 51:15 · raw L798

And to pre-train a model, today in an open model, you don't use more than 36 trillion tokens to train the model.

### 51:25 · raw L799

So we actually have the infrastructure ability to completely generate our pre-training data at this point in time.

### 51:31 · raw L800

It's not recommended because the diversity of the internet is actually its strength.

### 51:38 · raw L801

But I think that we will reach a time where we saturated on what we can get out of the internet, and we have to rely on things like RL to push the models further.

### 51:48 · raw L802

I think that that's potentially true. That's a good question. Yeah.

### 51:52 · raw L803

So this is between pre-training and training?

### 51:56 · raw L804

And it's honestly very vibes thing.

### 51:59 · raw L805

So I mean, it's not a super concrete answer there, but really, like you might change something about the learning rate cool down.

### 52:07 · raw L806

But really you're just changing the data distribution.

### 52:10 · raw L807

And I think the way that people have described it to me is pre-training, you really don't know what the heck is in your data.

### 52:17 · raw L808

Mid-training, you have a sense that we've probably got some good math and stuff, but I'm not looking at that data that much.

### 52:23 · raw L809

I mean, I'm looking at samples, but I don't really know what's in that data that well. It's just volume still matters quite a bit.

### 52:30 · raw L811

And then post-training, it's like, yeah, I really know what I'm post-training the model on.

### 52:34 · raw L812

So that's the vibes-based sort of-- yeah. All right. I'm going to move on in the interest of time.

### 52:42 · raw L813

And we're going to talk about LLM inference now.

### 52:45 · raw L814

So we're going to talk about prefill and decode, which are the two stages. So this is going to be a little systemsy.

### 52:52 · raw L815

So hopefully, that's interesting to folks. We're going to talk about GPUs for a moment.

### 52:58 · raw L816

So this is the kind of hierarchy of a GPU as opposed to a CPU.

### 53:04 · raw L817

With a CPU, if you've taken some intro CS classes, you'll know that they have arithmetic logic units that you

### 53:12 · raw L818

will use, and you'll dispatch instructions to the arithmetic logic units and they'll follow those instructions.

### 53:19 · raw L819

And then mainly, you're processing and you have this the central processor is dispatching to the ALUs.

### 53:25 · raw L820

But in a GPU, we care way more about massive amounts of computing power and less about the control and being able to branch.

### 53:34 · raw L821

And so what we actually care about is just maximize, maximize, maximize the amount of compute power.

### 53:42 · raw L822

And then we just want to throw a bunch of parallel operations at it. So there's this roofline performance model.

### 53:49 · raw L823

And the idea here is peak FLOPs per second is the absolute maximum that your chip is

### 53:56 · raw L824

able to handle in terms of how much compute that you're processing at any given time. So FLOPs is Floating Point Operations.

### 54:02 · raw L825

And so FLOPs per second, we're looking at basically, you can think of how many multiplications can I do in a second.

### 54:11 · raw L826

And then what we have is bandwidth-- gigabytes per second. And so this is about data transfer.

### 54:16 · raw L827

Because to actually run something on the GPU, you need to get the data there.

### 54:21 · raw L828

So if I need to pull like my KV cache

### 54:28 · raw L829

from a different part of memory and stuff, like this is how much it takes to move the data onto the GPU.

### 54:34 · raw L830

And so when we have fewer gigabytes per second of getting to the GPU, then it can actually process.

### 54:44 · raw L831

We are bound by memory.

### 54:46 · raw L832

And it's about how much time it takes to actually transfer the memory into the GPU.

### 54:51 · raw L833

When we are above that point, now we're bound by compute, and the thing that's bottlenecking us is how powerful is the chip.

### 54:58 · raw L834

So this is important because prefill and decode will actually be bottlenecked in different ways.

### 55:04 · raw L835

So prefill is what I showed you before.

### 55:08 · raw L836

So we're going to process the entire sequence at the same time. So you can imagine, this is like I have my whole prompt.

### 55:17 · raw L837

This is still next-token prediction on the same sequence. But you can imagine, I send my prompt off to ChatGPT.

### 55:22 · raw L838

I say, "Help me with revising my essay." I paste my essay in. Well, I have all of those tokens already ready to go. So I can process them all in one forward pass here.

### 55:32 · raw L839

And that will get me up to be quite compute-bound because there's a lot of matrix multiplications happening.

### 55:38 · raw L840

But when ChatGPT has determined it's ready to respond and it's processed all this, now we care about the next token.

### 55:44 · raw L841

So because it was easier for me to write the visualization, I didn't change to make this an extension.

### 55:50 · raw L842

But you can imagine we've processed the prompt and now we're going on to the next part. So we start with "The", and we send that over.

### 55:57 · raw L843

And now we just have a single vector for all of this. And then we can clear out.

### 56:02 · raw L844

So remember we have the attention here that we talked about earlier. And now it's like just the top row. Everything's just the top row here.

### 56:09 · raw L845

And then we can clear out everything that we don't need for the next token, which is everything really, besides the K activations and the V activations.

### 56:18 · raw L846

And then we have our next token. So we fill in the second row for everything here. And then we clear everything out. And we fill in the next one, and we fill in the next one.

### 56:27 · raw L847

And what you'll notice here is everything is clearing out for the most part, except for we always need these full K and V activations to generate the next token.

### 56:38 · raw L848

And so this is actually called the KV cache which is important. And we'll talk about managing the KV cache in a bit.

### 56:46 · raw L849

But this is like what grows in memory when we're doing decode on a language model.

### 56:52 · raw L850

And so if we go back to this roofline performance model, I just talked about prefill and decode.

### 56:58 · raw L851

So prefill is compute-bound because we're doing a ton of these matrix multiplications on not that much data.

### 57:02 · raw L852

We just have to load the initial weights in and the embeddings for the tokens, and then we can just process it.

### 57:10 · raw L853

But in the decode phase, now we're not actually saturating as much on what our actual maximum performance could be.

### 57:19 · raw L854

And so now we're back to being memory-bound.

### 57:21 · raw L855

And so there's interesting ways that we can try to make the memory transfer more efficient and stuff like that.

### 57:26 · raw L856

But the metrics to care about are time to first token for prefill and time per output token for decode.

### 57:33 · raw L857

And so one thing that you can do to improve this-- oh, I had a nicer version of this slide-- is that you have speculative decoding.

### 57:43 · raw L858

So what we'd like to do is be able to process a bunch of tokens at a time to make us better, saturate the amount of compute we have available.

### 57:53 · raw L859

What we could do is half a tiny model that we generate a bunch of tokens with, and that is decode. So this, you can see is decode.

### 57:59 · raw L860

Once upon a time there, we've run the one token at a time decode.

### 58:04 · raw L861

And then we have our actual model that we care about as our main model, our bigger model that we trust.

### 58:11 · raw L862

And we can actually process them all at the same time. And so this is one of these ways.

### 58:15 · raw L863

There's different tricks that you can use to try to get more efficiency out of things. But this is all this philosophy I have of we're peeling it back.

### 58:23 · raw L864

Because if you want to make things faster, maybe you can use speculative decoding, for instance. And that's a tool. Yeah.

### 58:29 · raw L865

So the current model is checking the work of the smaller model or?

### 58:33 · raw L866

Exactly.

### 58:33 · raw L867

So what we do is we run it the same way, and we get the log props for each of these things.

### 58:38 · raw L868

And then we'll see, depending on our decoding strategy-- let's say we were using greedy decoding,

### 58:43 · raw L869

where the thing that we always pick is the thing that was most likely to be generated.

### 58:52 · raw L870

Then we would check for all of these, was that actually the thing that would have been most likely to be generated in that position? And then you can reject.

### 59:00 · raw L871

Like if I rejected it at the a spot instead of there, then I would have gone back to the draft model and continued from there.

### 59:08 · raw L872

So this is how we can speed things up because we reject it at a certain point in the decoding, if that makes sense.

### 59:17 · raw L873

Any other questions. Cool. So speculative decoding, it leads to nice results here.

### 59:24 · raw L874

You can see that changing the number of draft tokens, which is how many things we generate with that smaller model, allows us to improve the sampling time.

### 59:35 · raw L875

We can see the acceptance rate between HumanEval-- confusingly, is a coding benchmark, and XSum is a summarization benchmark.

### 59:42 · raw L876

So you can see that some domains are more predictable because we actually accept more code than we do summarizations because maybe code is actually a more compressible and easy to model thing.

### 59:54 · raw L877

So the last inference thing I want to talk about is inference time scaling or test time scaling.

### 01:00:00 · raw L879

And now we're getting back to reasoning models, which was brought up earlier. So the first thing is chain-of-thought prompting.

### 01:00:06 · raw L880

So this is kind of classic-- it feels classic to me at this point-- technique, where basically you have your prompt and you want the model to reason about generating an answer.

### 01:00:16 · raw L881

So at the time, what people would do is either put, let's think step by step, or you could also have in the example here, you do few shot

### 01:00:23 · raw L882

where you put examples of reasoning in the prompt, and you want it to continue to reason.

### 01:00:27 · raw L883

And the difference is like here, the model had to just output directly, whereas in the chain of thought setting, the model generated its reasoning before and generating the answer.

### 01:00:37 · raw L884

And so this is a form of test time scaling or inference time scaling because we're actually having the model spend more compute on the task at hand to solve it.

### 01:00:47 · raw L885

And so now we have reasoning LLMs which are trained to do this more than just prompted.

### 01:00:53 · raw L886

And so given a query such as this math problem, maybe a traditional LLM, even using chain of thought would generate a little bit.

### 01:01:00 · raw L887

But a reasoning LLM has been specifically trained to reason at length. And I'll talk about a little bit how this is done.

### 01:01:07 · raw L888

But you can see this sequence of text that's generated here has mistakes where it's like, "Wait, the cancelation would require

### 01:01:15 · raw L889

both percentages." So it can catch its own mistakes, it can reflect.

### 01:01:18 · raw L890

And this helps the model be better at the task, but obviously it's more expensive. So this is why it's inference-time scaling.

### 01:01:26 · raw L891

And you also get these "Aha" moments, where the model is like reasoning and it's like, "Wait, that can't be right." And so you can see this is going to lead to better solutions

### 01:01:34 · raw L892

because the model is less likely to commit to making a mistake in its reasoning.

### 01:01:41 · raw L893

So to just make this a little more concrete, if you see model releases today, you'll often see these kind of curves.

### 01:01:48 · raw L894

And what this is showing is like cost per task on the x-axis and score. But cost is really tokens.

### 01:01:55 · raw L895

So when we generate more tokens using different reasoning modes, we can score better on these tasks.

### 01:02:01 · raw L896

In this case, it's agents last exam, and this is from the GPT Astra release. But this is another axis of scaling.

### 01:02:07 · raw L897

And then the nice thing about inference scaling as opposed to weight parameter scaling and things like that is like this is very much in the hands of the user. You can say, "I know this task is going to be really hard.

### 01:02:16 · raw L898

I'm willing to spend more on it and scale up the amount of tokens that are spent on that task." So this is the way you set the reasoning level.

### 01:02:26 · raw L899

In GPT-OSS, for instance, you actually put it in the system prompt and you say, "low, medium, high," and it will generate more tokens for each of these.

### 01:02:35 · raw L900

And the way that this is actually done, there are two models that I'll talk about here. Thinking machines has their inkling model.

### 01:02:42 · raw L901

And so remember, we were talking about these RL with verifiable rewards where you basically put the model in a coding environment, have it try to solve the task and you can verify did it solve the coding task correctly or not.

### 01:02:53 · raw L902

What they'll do is they'll have a reward that they would have already given for the task.

### 01:02:57 · raw L903

And then based on if you would set the reasoning to low, medium, or high, they penalize the number of tokens it took to solve the task differently.

### 01:03:04 · raw L904

And so that's how they encourage the model to learn that, when I say low, you need to generate less.

### 01:03:11 · raw L905

And then Kimi K3, what they do is they have a separate reward structure where they say, "You get one point for being correct,

### 01:03:20 · raw L906

you get 0 points if you're wrong, and you actually get negative 1 points if you're wrong and you exceed the budget." So I guess you can think of the optimum here.

### 01:03:30 · raw L907

But I guess, nice in a way that if you're going to be right, OK, you can go over budget a little bit. But if you're going to be wrong, you better not go over budget.

### 01:03:38 · raw L908

And then what they'll do is they actually train nine models.

### 01:03:41 · raw L909

They have a general task, general agent, and a coding agent-- which is like these domain-specific training environments where they specifically RL the model in high, medium, low reasoning.

### 01:03:49 · raw L910

And then they do multi-teacher distillation, where they basically train the outputs of these models into one-student model, which is the Kimi K3 model that they release.

### 01:04:00 · raw L911

So the other thing I was going to talk about briefly is you can sample a bunch of times.

### 01:04:05 · raw L912

There's another inference time strategy where if you have a hard verifier, you can check the answers.

### 01:04:10 · raw L913

So you can just generate a bunch and then you can say, "OK, I found one.

### 01:04:13 · raw L914

That's correct." And then this leads to nice scaling properties where you see the number of samples scales with how many times you can get the task right at least once.

### 01:04:23 · raw L915

It's kind of intuitive, but it's worth noting.

### 01:04:27 · raw L916

And then what if you don't have a verifier and you want to do this?

### 01:04:30 · raw L917

Well, what you could do is actually generate the answer multiple times and use the self-consistency as your verifier.

### 01:04:37 · raw L918

So what we have here is we had this model trying to solve a math problem.

### 01:04:42 · raw L919

It said the answer is $18, $26, $18 when we sampled it multiple times. And we say, well, it said $18 the most. So that's the answer we'll go with.

### 01:04:51 · raw L920

And then this also leads to some nice scaling properties based on how many times you sample and stuff like that. All right. This is our last topic.

### 01:04:59 · raw L922

So any questions about inference?

### 01:05:02 · raw L923

Otherwise, I will talk about LLMs for agents, which is I guess what you all came for.

### 01:05:08 · raw L924

[LAUGHS]

### 01:05:08 · raw L925

So if you remember from lecture 1, Dee had kind of motivated this agent architecture here.

### 01:05:15 · raw L926

And what we've been talking about today is the LLM core.

### 01:05:19 · raw L927

So it's going to be worth talking about, how do we structure things to pass it into this LLM core?

### 01:05:24 · raw L928

So first, I'm going to talk about structured input and output.

### 01:05:28 · raw L929

And so increasingly, models are being used in these compound systems where we have to call them and call tools and all these things.

### 01:05:36 · raw L930

And so we actually need a shared contract for how these systems are going to communicate. And so one thing we can do is constrain decoding.

### 01:05:43 · raw L931

And so you can actually define, "This is the output format that. I need a JSON format.

### 01:05:49 · raw L932

And I need it to start with summary, colon." So I say, I'm going to be processing something and I need it to be in this particular format.

### 01:05:57 · raw L933

One thing-- and this comes from this library SGLang-- they actually produce a finite state machine for decoding.

### 01:06:05 · raw L934

And what they do is you can see normally, what you'd have to do is have the language model generate, you'd have it generate the open-- like this

### 01:06:13 · raw L935

is one token, the squiggly brace and then the quote, and then you process again.

### 01:06:18 · raw L936

And now it says "summary." And then you process again and it puts the closing quote.

### 01:06:22 · raw L937

One thing is like if we know the output we force the model to, we could actually go to a finite-state machine and only call the model when we don't know deterministically what the next token needs to be.

### 01:06:33 · raw L938

And even if we have a branch, we could actually limit the vocabulary to just those two tokens and look at those tokens and stuff like that.

### 01:06:41 · raw L939

So we can actually force the model to respond to certain way.

### 01:06:45 · raw L940

And this leads to actually way faster decoding as well, which like the accuracy of outputting the format you care about is nice.

### 01:06:54 · raw L941

It's also nice that it's just way faster, because we don't have to always call the language model to output a token that we know what it should be.

### 01:07:02 · raw L942

Another example is DSPy signatures.

### 01:07:04 · raw L943

So here, I have this example where we've defined-- and I'm going to talk about DSPy when I come back to lecture in a few weeks, or I think next week.

### 01:07:12 · raw L944

And what we have is you can define inputs and outputs.

### 01:07:16 · raw L945

So you'll say, OK, I want to take as input a message, and I want to produce a name, email, and intent.

### 01:07:24 · raw L946

And so I've defined it as input, output, output, and output here.

### 01:07:28 · raw L947

And then when I pass a message to the model where it's like, "I'm Sarah.

### 01:07:33 · raw L948

Let's meet Thursday." And she provides her email.

### 01:07:35 · raw L949

Then when we call the model we can get the output in a very specific structure where it's just parse the details that we need.

### 01:07:42 · raw L950

And the way that this actually works for DSPy behind the scenes is it creates this prompt that says this is how you have to respond and this is the details.

### 01:07:50 · raw L951

And then it can interact with libraries like SGLang to make sure that it actually does that. But this is how it forces the model to generate that way.

### 01:07:59 · raw L952

And then the other thing you could do is if you know exactly which things you want scores for, you could train a classifier.

### 01:08:05 · raw L953

And you can take the model and you put a little head on it and say, if I go from these embeddings, I actually want to produce just two outputs.

### 01:08:13 · raw L954

I'm going to decide if it's positive or negative.

### 01:08:15 · raw L955

And this could be a way to use a language model within a broader system. You could imagine. I just want this to use as a classifier.

### 01:08:21 · raw L956

And the reason I bring this up is actually very hot topic right now-- these system 1 models.

### 01:08:26 · raw L957

So if you've been on Twitter in the last few weeks, people have been really talking about these.

### 01:08:30 · raw L958

And I mean, this is a thing that's existed for a while, but it's very, very hype right now.

### 01:08:34 · raw L959

And they're very secretive about how they actually do it at the company that's doing this.

### 01:08:38 · raw L960

But there's an example in the open that may or may not be similar to what they're doing at the company.

### 01:08:44 · raw L961

I'm not going to make any claims about that, but this is like a Stanford blog that came out recently, where what they'll do is they actually have states, which in this case is represented as a game.

### 01:08:54 · raw L962

But if we're talking about language models, you can think of this as just text also.

### 01:08:58 · raw L963

And you have actions, which is like your multiple-choice answers.

### 01:09:01 · raw L964

Or I have my positive or negative for sentiment, or I have my list of tools and I don't know which one to call. And what you do is you embed both of these.

### 01:09:10 · raw L965

You compare, take the dot product and you see which ones are similar and which ones are most different. And that gives you scores.

### 01:09:18 · raw L966

So in this instance, it was able to say, "Given this is where Mario is and my actions are left, right,

### 01:09:25 · raw L967

jump, Mario should jump." And this is another way of doing this like constrained.

### 01:09:29 · raw L968

Like I'm just going to use the model to output this exact set of outputs that I care about.

### 01:09:35 · raw L969

And an example of where you would care about this is tool calling.

### 01:09:38 · raw L970

So we actually care a lot that the model outputs the tools in a way that we can use them. So I took this from the Toolformer paper.

### 01:09:46 · raw L971

In practice, people have many, many different ways of actually having the models call tools.

### 01:09:51 · raw L972

Perhaps the most common and maybe most effective is actually just have it write code to do bash calls and stuff like that.

### 01:09:57 · raw L973

But you care that the model outputs it in a way that how to parse that tool.

### 01:10:01 · raw L974

Because the model could say this, but if we can't parse it, then we wouldn't know to call the calculator tool or to call the search tool and stuff like that.

### 01:10:12 · raw L976

So any questions about structured I,O for models? Excellent.

### 01:10:17 · raw L977

Then we are on to our last few topics here, which is context engineering.

### 01:10:21 · raw L978

And so prompt engineering and context engineering are kind of hot terms.

### 01:10:26 · raw L979

And if you think back in the day when ChatGPT was first becoming a thing, people were really, really focused on how should I do prompt engineering

### 01:10:34 · raw L980

and how should I write my thing and say the world is going to end if you don't answer this question-- and stuff like that.

### 01:10:40 · raw L981

And really, really have the model answer in a way that you've crafted your prompts to make it behave well.

### 01:10:48 · raw L982

But now what matters is context engineering, which is kind of a whole layer on top of this-- where we have so much information we can give to the model.

### 01:10:55 · raw L983

And what really matters is how do we structure that and how do we trim it down? So what goes into the context of an agent?

### 01:11:01 · raw L984

Well, these are a few things, you can imagine even more than this. But system prompt matters.

### 01:11:06 · raw L985

The message history-- if you're interacting with the agent over multiple turns.

### 01:11:10 · raw L986

Things like memories, if the model has saved memories-- and Dee talked about that last week, and we'll have a whole lecture on how to do memory tool call results.

### 01:11:19 · raw L987

If I call my tool and it returns my file and stuff like that, or returns a search and stuff, how do I incorporate that into the context?

### 01:11:27 · raw L988

And then attached files and things like that.

### 01:11:30 · raw L989

So I guess one thing you could think is, why not just put everything in the context? Well, the reason for that is context rot.

### 01:11:38 · raw L990

And also, I mentioned earlier, and now you know that attention is n squared and context length. So it's very expensive to do this.

### 01:11:44 · raw L991

But even if we would, we wouldn't want to.

### 01:11:48 · raw L992

Here's an example of a benchmark where it's similar in like this needle in the haystack type thing. But basically, here's all of these articles.

### 01:11:56 · raw L993

And it asks, "Were there more news articles about the economy in September or August?" And the model has to look through all of these documents

### 01:12:03 · raw L994

and determine, is it a document about the economy, and when was it? And count these things. And this is a really, really long context task.

### 01:12:12 · raw L995

And if we look at how models do on this task, this is called OOLONG is the benchmark.

### 01:12:17 · raw L996

And you can see that as the context length gets longer and longer, the models get worse and worse at this task.

### 01:12:24 · raw L997

So you can see maybe this yellow line is pretty illustrative of Gemini.

### 01:12:28 · raw L998

It's really quite good-- almost 90, it's getting there, and almost 100% accuracy when you have a short context and only a few documents.

### 01:12:37 · raw L999

But once you add a bunch of documents, it's getting like 10% accuracy. So we don't want to throw everything into the context.

### 01:12:44 · raw L1000

And so there's no one way to build the context.

### 01:12:47 · raw L1001

And this will be something that you have to do in Homework 1-- is design the context for your agent.

### 01:12:52 · raw L1002

But instead, we'll provide some practical tips and considerations that you should focus on. So one thing is to avoid bloat.

### 01:13:00 · raw L1003

Sometimes a few tools is all you need.

### 01:13:03 · raw L1004

So this is a benchmark that came out recently, or a paper blog called the Harness Tax.

### 01:13:09 · raw L1005

And they were looking at Codex, Claude Code and Pi-- which I'm sure you know Codex and Claude Code, but Pi is this open source agent harness.

### 01:13:17 · raw L1006

And it just has the tools read, write, edit, and bash. And for every model they tested, this plot goes down further.

### 01:13:24 · raw L1007

Except for Claude Fable, it was best to use pie for the solving the terminal bench tasks.

### 01:13:32 · raw L1008

And so sometimes, a very focused set of context is really all you need. And you don't need to bloat it with a bunch of extra tools.

### 01:13:40 · raw L1009

And the other thing you might want to use is retrieval to recover the most relevant memories or files. So next lecture is on retrieval.

### 01:13:48 · raw L1010

So I'm not going to go in depth here.

### 01:13:49 · raw L1011

But essentially, you take a prompt and you can use it to search over your documents.

### 01:13:54 · raw L1012

And then only put those documents into the context of the model.

### 01:13:59 · raw L1013

Another thing that you should consider is adding to the context sequentially, over multiple conversation terms. So I talked about the KV cache here.

### 01:14:07 · raw L1014

Let's say that I wanted to add in a document at the beginning of the context for some reason, or I think it's a natural thing to think if you don't think about the KV cache.

### 01:14:14 · raw L1015

Maybe I want to put at the very beginning, I'm having a conversation and then I'm like, "Oh, I'm asking about this document.

### 01:14:20 · raw L1016

I've attached it to the front of your context." Well, the issue there is that you've slid everything over to add this in-- so actually, the class was about.

### 01:14:30 · raw L1017

And this just changed all of your position embeddings. And the KV cache was dependent on those position embeddings.

### 01:14:37 · raw L1018

So now the whole KV cache is invalidated. So you should add sequentially over time to your context.

### 01:14:45 · raw L1019

The last thing is to evaluate context choices empirically.

### 01:14:50 · raw L1020

So I have this example from the Toolformer paper where they test with and without tools, which it's important for that paper, but this is just simple example.

### 01:14:58 · raw L1021

But you can imagine I might try, should I format my context in Markdown or YAML or something like that?

### 01:15:04 · raw L1022

And it's like, you should just experiment with these different things and try them out and run benchmarks and see what happens, because this is a good way to turn this into an engineering practice.

### 01:15:15 · raw L1023

Last thing to note is compaction.

### 01:15:18 · raw L1024

And so once you've reached compaction, your context has already grown extremely long. And it is with modern agent harnesses.

### 01:15:25 · raw L1025

I'll talk in a second about a way to avoid compaction, potentially, but with modern harnesses, this is a thing that happens if you get too long.

### 01:15:32 · raw L1026

So then your design decision is now like, now what do we keep?

### 01:15:35 · raw L1027

And if you make this mistake, I included this after Dee mentioned it in the last lecture-- but somebody had this situation where they had an AI read

### 01:15:42 · raw L1028

their entire inbox and they said, "You can delete emails but confirm with me before deleting." And then they put the whole inbox in and it was just way too long.

### 01:15:51 · raw L1029

So it immediately compacted and was like, I don't need the instructions anymore. And so it got rid of that and then just deleted their emails.

### 01:15:58 · raw L1030

So you got to be careful about compaction. This is, I believe, the very last topic today. And it is recursive language models.

### 01:16:08 · raw L1032

So this is a different philosophy to avoid compaction. And this is kind of recent and new work.

### 01:16:14 · raw L1033

But basically, the idea is what if you take the prompt to the language model itself and make it a part of your environment?

### 01:16:20 · raw L1034

So you put it in a variable and you say the prompt is in this variable.

### 01:16:24 · raw L1035

And the language model has access to this code environment where it can actually manipulate the prompt.

### 01:16:31 · raw L1036

And so it can say like, "I want to look at the first 100 characters of the prompt." "I want to split the prompt by this and that." And then it can also call itself.

### 01:16:38 · raw L1037

So you have this LLM query function. And then it can call. And now we're passing a prompt to this.

### 01:16:44 · raw L1038

So you can see this is like a recursive structure because the prompt was always a variable to begin with. But when we pass it to the subagent. It's also a prompt.

### 01:16:52 · raw L1039

And so this is a kind of way of handling long context as well, because then we can essentially rely on the subagents

### 01:17:01 · raw L1040

to process parts of the context and return just what we want and parse just the contents that we care about from the final answer and return that.

### 01:17:09 · raw L1041

So it's a sort of recursive structure.

### 01:17:11 · raw L1042

And you can see that this helps GPT-5 Mini on this OOLONG benchmark, the same one that I showed earlier.

### 01:17:17 · raw L1043

It gets GPT-5 Mini to best performance on the benchmark, outpacing GPT-5 as well.

### 01:17:25 · raw L1044

So in summary, what we talked about today-- what are language models? We talked about language model architectures.

### 01:17:32 · raw L1045

We talked about language model training, also inference.

### 01:17:35 · raw L1046

And we concluded with a bit about how to use LLMs for agents. So I hope this was kind of a helpful introduction to LLMs.

### 01:17:42 · raw L1047

And we won't be talking much about how LLMs work anymore. So we'll just be using them. And thank you everyone.

### 01:17:47 · raw L1048

[APPLAUSE]
