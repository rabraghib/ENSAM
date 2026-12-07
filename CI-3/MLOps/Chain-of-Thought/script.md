# Chain-of-Thought Presentation Script

## Slide 1: Chain of Thought

- Today we'll look at what to try when a good language model gets your task wrong.

## Slide 2: Overview

- I'll start with what changes when we change the prompt.
- Then we'll see whether we can trust the steps the model writes.
- We'll also see what happens when we ask more than once and vote.
- I'll come back to demo the methods and compare their costs.

## Slide 3: The Model Is Ready

- Imagine you've followed all previous presentations 
- you just built your own Transformer-based language model.
- You trained to large data to be a good general-purpose language model.
- and You trained it to follow instructions.
- and optimized it so it runs faster.
- It did perform well on a wide range of tasks.
- So your model is ready

## Slide 4: GPT-3 as a Black Box

- From now on, we'll treat the model as a black box.
- We put a prompt in and get a response back.
- For next few slides, we'll use GPT-3 as an example.
- Which is a 175 billion parameter model released by OpenAI in 2020.
- So it must be good, right?

## Slide 5: A Good Model Can Still Get It Wrong

- Let's see how it performs on a few prompts.
- First (read from slides)

## Slide 6: A Good Model Can Still Get It Wrong

- Second (read from slides)
- The model had all the information it needed.
- and still got the answer wrong.
- So 

## Slide 7: What Can We Change?

- How can we get a better answer?
- One option is fine-tuning, which we covered in Post-Training presentation with Imane & Mohamed.
- Fine-tuning updates the model's weights using task-specific examples.
- But that is not always possible since it requires a lot of data and computational resources.
- and doesn't always work.
- Another option is just to write a better prompt.
- Keep the same model, but change the input to get a better result.

## Slide 8: What If We Add Examples?

- First, show the model what a table lookup looks like.
- (Read example from slides)
- (Read new question from slides)
- And this time, GPT-3 gets Bengaluru right.

## Slide 9: Few-Shot Prompting

- So what we just did is called few-shot prompting.
- A shot is an example you put in the prompt.
- Zero-Shot means no examples, just the question.
- One-shot means one example
- and few-shot means a few examples.
- and it's the idea behind GPT-3
- which was introduced in the paper "Language Models are Few-Shot Learners"
- and the performance is pretty good.
- For the GPT-3 model, we see that it even outperforms fine-tuned SOTA on some tasks like this TriviaQA benchmark.

## Slide 10: Can Few-Shot Prompting Solve This?

- However, for some other types, socially those that involve arithmetic
- we can see that the answer is still wrong.
- For example for this question with 8 examples in the prompt:
- (read from slides)

- It still said three days.
- How would you solve such problem?

*Pause before giving the solution (in next slide).*

## Slide 11: Can Few-Shot Prompting Solve This?

- Ofc, it's easy for us.
- (read it from the slides)
- Now, Could we get the model to do those two steps too?

## Slide 12: Can the Model Do the Same?

- Why don't we just ask it nicely?
- We keep the candy question but remove the examples.
- We add one sentence: “Let's think step by step.”
- This time, the model starts by finding the total number of candies.
- Then it uses eight candies per day to get two days.
- That's what we call reasoning.
- And if we combined with the few-shot examples..

## Slide 13: Chain-of-Thought Prompting

- That's Chain-of-Thought prompting.
- (read from slides)
- Now that we know how to get those steps, can we trust them?

#########

Othmane Parts

#########

## Slide 15: CoT in Practice

- 

*Switch to the notebook.*

## Live Demo: Jupyter

-

*Return to Canva.*

## Slide 16: What Do We Gain, and What Do We Pay?

<!-- - Let's compare accuracy, response time, and tokens.
- Direct Prompting got only one of three right.
- It was also fastest at 0.63 seconds.
- Zero-Shot CoT got two of three right.
- Few-Shot CoT got eight of nine right.
- Few-Shot used three runs per question, so it has a different denominator.
- Both CoT methods took longer in this demo.
- They also produced more tokens.
- These three questions show the trade-off, not a universal ranking. -->

## Slide 17: Is Another Attempt Worth It?

<!-- - On the printers question, one attempt already got 144 pages.
- That took 4.68 seconds and 339 tokens.
- Three sequential attempts took 15.02 seconds and 1,070 tokens.
- Here, voting used about three times the time and tokens for the same answer.
- First, hit your accuracy target.
- Then cut latency and cost without falling below it.
- Next, we'll look at how to check a model's answer before relying on it. -->
