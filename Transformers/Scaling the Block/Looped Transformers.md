A deeper model thinks longer about each word, and needs more memory for its weights. A **looped transformer** gets the depth without the memory: it sends each word through the **same** layers several times.

**You need:** [[Counting a Transformer's Parameters and FLOPs]] and [[Residual Connections in Transformers]].

*Last reviewed January 2027.*

## Reading the same page twice

When a sentence is hard you do not buy a new brain. You read it again, now knowing what you understood the first time.

A looped model does that. The output of a group of layers goes back into the first of them, and around again. Twenty-two layers used twice make a model **44 layers deep** that stores the weights of 22.

| | Weights to store | Work per word |
| --- | --- | --- |
| 22 layers | 1× | 1× |
| 44 different layers | 2× | 2× |
| 22 layers, looped twice | 1× | 2× |

You save memory, and you do not save work. That is worth a good deal: a model often fails to fit on a device because of its size, not its speed.

## What depth is good for

Some questions need steps that build on each other. "Who is the manager of Ana's manager's manager?" Each layer can only combine what earlier layers have worked out. One thing a single pass can do is join two facts: if A leads to B and B to C, then A leads to C. Repeat the same step and the reach **doubles** each time:

```python
import numpy as np
r = np.random.default_rng(0)
people = 64
boss = r.permutation(people)                                 # boss[i] is the manager of person i
knows = np.zeros((people, people)); knows[np.arange(people), boss] = 1

def true_answer(hops):
    who = np.arange(people)
    for _ in range(hops):
        who = boss[who]
    return who

state = knows                                                # before any pass: one step up is known
for passes in range(1, 5):
    state = state @ state                                    # the same operation every time
    reach = 2 ** passes
    print(f"{passes} passes: answers '{reach:2} managers up' correctly for {np.mean(state.argmax(1) == true_answer(reach)):.0%} of people")
```

```output
1 passes: answers ' 2 managers up' correctly for 100% of people
2 passes: answers ' 4 managers up' correctly for 100% of people
3 passes: answers ' 8 managers up' correctly for 100% of people
4 passes: answers '16 managers up' correctly for 100% of people
```

One operation, reused four times, follows a chain of sixteen. Sixteen separate one-step layers would be needed to do it the slow way. (A real network learns its step instead of being given it, and learns it imperfectly.)

This is also why repeating helps with **reasoning** and hardly at all with **knowledge**. Going round again can combine facts in new ways. It cannot add a fact that the weights do not hold.

## Which layers to repeat

Usually the **middle** ones. The first few layers turn words into an inner language and the last few turn it back into words, and there is little point in doing either twice. The thinking happens in between.

The idea is old. The [Universal Transformer](https://arxiv.org/abs/1807.03819) did it in 2018, and could even stop early on easy words. It returned with [Ouro](https://arxiv.org/abs/2510.25741) (2025), whose authors report that models of 1.4 and 2.6 billion weights matched others several times their size. In 2026 several larger models [adopted it](https://magazine.sebastianraschka.com/p/the-state-of-llms-2026).

## What changes when thinking moves inside

Reasoning models write out their steps, and each written word costs time and money. A looped model does more of the work **per word**, so it may need fewer written steps.

That has a cost beyond money. Written steps can be read and checked by people (as [[LLMs]] explains), though they are not always faithful. Steps taken inside the loop cannot. Researchers who watch for models behaving badly have good reason to care which kind it is.

## Where it goes wrong

* **More is not always better.** Trained with two passes and run with six, a model may drift, since it has never seen a third-pass state. The number must be varied in training.
* **It is no faster.** If speed is your problem, a loop is not the cure.
* **Long training chains.** Gradients run through the same weights again and again, and can shrink or explode as in a recurrent network ([[Vanishing and Exploding Gradients]]). Residual connections and normalisation are what hold it together.

## Practise

<details><summary>A phone has room for 3 billion weights, and answers quickly enough. How could it give better answers to logic puzzles?</summary>
Loop the middle layers. The weights stay the same size, and each word gets more computation.
</details>

<details><summary>Would looping help a small model that does not know the capital of Bhutan?</summary>
No. The fact is not in its weights, and repeating layers adds no facts.
</details>

## Key terms

* **Looped transformer:** a model that passes its state through the same layers several times.
* **Effective depth:** the number of layers a word goes through, counting repeats.
