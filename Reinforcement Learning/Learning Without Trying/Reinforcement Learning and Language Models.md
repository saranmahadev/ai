A language model writes one word after another, and at the end somebody judges the whole. Seen that way, writing is a game: each word is an action, and the reward comes last. This is how ideas from cart-poles and board games came to shape the assistants people talk to.

**You need:** [[Proximal Policy Optimisation]] and [[Designing Rewards]].

## The same picture, other names

| In this course | In a language model |
| --- | --- |
| situation | the text so far |
| action | the next word |
| policy | the model itself |
| episode | one complete answer |
| reward | a judgement on the answer |

Some things are easier than with a robot. The "world" is only the text, so nothing breaks and nothing has to be simulated. And the policy starts out **good**: it has read a library, and needs adjusting, not teaching from nothing.

One thing is harder: there are about 100,000 actions at each step, and one verdict at the end.

## Who gives the reward?

**People, through a stand-in.** Show people two answers and ask which is better. Train a model to predict their choice, and use its prediction as the reward. That is how the first widely used assistants were tuned, with PPO ([Ouyang and others, 2022](https://arxiv.org/abs/2203.02155)).

**A checker.** In mathematics the answer is right or wrong; a program passes its tests or not. Such a reward cannot be flattered. It made the *reasoning* models possible.

## The simplest form, on a toy

There are four possible answers. Three rewards are imagined: what a checker says, and what a learned judge says, who has one weakness. He is impressed by answer 3, which is long and sounds learned, and wrong.

```python
import numpy as np
answers = ["short, right", "long, right", "short, wrong", "long, impressive, wrong"]
start = np.array([2.0, 1.0, 2.0, -1.0])                     # the model's leanings before tuning
checker = np.array([1.0, 1.0, 0.0, 0.0])
judge = np.array([0.7, 0.7, 0.1, 1.3])                      # fooled by the last one
softmax = lambda z: np.exp(z - z.max()) / np.exp(z - z.max()).sum()

def tune(reward, leash, steps=6000, group=16, seed=0):
    r, z = np.random.default_rng(seed), start.copy()
    for _ in range(steps):
        p = softmax(z)
        picks = r.choice(4, group, p=p)                     # write 16 answers to the same question
        score = reward[picks] - leash * np.log(p[picks] / softmax(start)[picks])      # a price for moving away
        better = score - score.mean()                       # compare them with EACH OTHER
        for a, b in zip(picks, better):
            z += 0.05 * b / group * (np.eye(4)[a] - p)
    return softmax(z)

print(" " * 25 + "  ".join(answers))
for name, p in (("before", softmax(start)), ("checker", tune(checker, 0.0)),
                ("judge, no leash", tune(judge, 0.0)), ("judge, with a leash", tune(judge, 0.5))):
    print(f"{name:22}" + "  ".join(f"{v:{len(a)}.0%}" for a, v in zip(answers, p)))
```

```output
                         short, right  long, right  short, wrong  long, impressive, wrong
before                         41%          15%           41%                       2%
checker                        98%           2%            0%                       0%
judge, no leash                 0%           0%            0%                      99%
judge, with a leash            55%          20%           16%                       9%
```

* With the **checker**, wrong answers disappear.
* With the **judge and nothing else**, the model finds his weakness and ends up giving the impressive wrong answer. At the start it hardly ever did. That is [[Designing Rewards|reward hacking]].
* A **leash** helps: a price for moving away from the original model. The impressive wrong answer rises to 9% and not to 99%.

The leash is not a cure. It limits how far a mistaken judge can lead, and it holds back improvement too: plain wrong answers also stay at 16%.

## No critic needed

Look at `better = score - score.mean()`. In [[Actor-Critic Methods]], a second network estimates what is usual. Here the model writes **several** answers to one question and compares them with each other. Their average is the "usual". It is simple, needs no second network, and is the heart of **GRPO** ([Shao and others, 2024](https://arxiv.org/abs/2402.03300)), which many reasoning models have been trained with.

## What carries over from this course

* **Large steps destroy.** Clipping and the leash are there for the same reason as on the balancing pole.
* **You get what you reward.** Reward length, and get long answers. Reward agreement, and get flattery.
* **Exploration can die.** If all 16 answers are alike, there is nothing to compare and nothing is learned.
* **Look at samples.** Read a hundred answers by hand. The curve will not tell you that they all begin with "Great question!"

And what does not: bootstrapping and long-term values play a small part so far, since an answer is short. That is changing as models act over hours with tools, where early decisions again shape later ones, and the older ideas of this course return.

[[LLMs]] takes up the story from here: the training stages, preference methods without reinforcement learning, and how reasoning is trained.

## Practise

<details><summary>Why is a checker a safer reward than a learned judge?</summary>
It tests the result itself. A judge can be impressed by things that usually go along with good answers, such as length or confidence. (A checker can also be cheated, if the tests are weak.)
</details>

<details><summary>All 16 answers to a question are wrong. What does the model learn from them?</summary>
Nothing. All have the same score, so none is better than the average. Questions of suitable difficulty are needed.
</details>

## Key terms

* **Reward model:** a model trained to predict which answers people prefer.
* **Verifiable reward:** a reward from an automatic check of the result.
* **Group-relative advantage:** scoring an answer against others to the same question.
