The prime minister has changed. The model still names the old one. Training it again for that would be absurd. Could you open it up, find the place where this fact is stored, and **correct** it? Surprisingly, you can. Whether you should is another matter.

**You need:** [[Interpreting Language Models]] and [[Catastrophic Forgetting in Fine-Tuning]].

## Where is a fact?

Meng and others ([2022](https://arxiv.org/abs/2202.05262)) gave a model the sentence "The Space Needle is in the city of", and disturbed the inner values, so that it no longer knew. Then they put back the right values at **one** place after another. In which place does this bring the answer back?

It was at the last word of the name, in the feed-forward layers in the middle of the network. So these layers act like a table: in goes a **key** that stands for the subject, and out comes a **value** with what is known about it.

## Changing one entry

A layer multiplies by a matrix W. For the key k of this subject, we want a new value v. And for all other keys, as little change as possible. This has an exact solution: add a matrix of rank one, built from the two.

$$W' = W + \frac{(v - Wk)\,(C^{-1}k)^{\mathsf T}}{k^{\mathsf T} C^{-1} k}$$

C says which keys are in common use. Dividing by it turns the change away from directions that other facts need.

```python
import numpy as np
rng = np.random.default_rng(0)
d, facts = 64, 2000
common = rng.normal(size=(d, 12))                                     # keys lie mostly in a few common directions
keys = rng.normal(size=(facts, 12)) @ common.T + 0.5 * rng.normal(size=(facts, d))
W = rng.normal(size=(d, d)) / 8
values = keys @ W.T
k, v = keys[0], rng.normal(size=d) * np.linalg.norm(values[0]) / 8      # what fact 0 should say from now on

def edit(W, k, v, C):
    u = np.linalg.solve(C, k)
    return W + np.outer(v - W @ k, u) / (k @ u)

def report(name, W2):
    new = np.linalg.norm(W2 @ k - v) / np.linalg.norm(v)
    others = np.linalg.norm(keys[1:] @ W2.T - values[1:], axis=1) / np.linalg.norm(values[1:], axis=1)
    print(f"{name:24} fact 0 off by {new:.0%}   other facts moved by {others.mean():.1%} on average")
report("before", W)
report("ignoring other keys", edit(W, k, v, np.eye(d)))
report("sparing common keys", edit(W, k, v, keys.T @ keys / facts))
```

```output
before                   fact 0 off by 156%   other facts moved by 0.0% on average
ignoring other keys      fact 0 off by 0%   other facts moved by 37.1% on average
sparing common keys      fact 0 off by 0%   other facts moved by 16.5% on average
```

Both edits set the new fact exactly. The second does less than half the harm to the others, and still some.

## Did it really learn it?

The model now says that the Space Needle is in Rome. Then ask on:

| Question | After an edit |
| --- | --- |
| the same sentence | "Rome" |
| the same in other words | usually "Rome" |
| "What can I see near the Space Needle?" | often still Seattle |
| "Which famous towers are there in Rome?" | the Needle isn't mentioned |
| other buildings | mostly fine |

A fact isn't an island. If a person moves, their journey to work, their postcode and their neighbours change as well. The edit changes a single entry and none of what **follows** from it. What you get is a sentence that has been put right, and not a changed view of the world.

After dozens of edits, one after the other, models begin to fray: first other facts go, and then the language. Later methods spread many edits over several layers, and last longer.

## What should you do in practice?

* **Facts that change belong outside the model.** Put today's prime minister into the prompt or into a search. It's quick, can be checked, and can be undone. That's what [[RAG]] is for.
* **Many facts of one kind:** fine-tune, with many wordings and with what follows from them.
* **Editing** fits if something single has to be fixed in a model that runs without a network, and you can test it thoroughly.
* **Removing** something, such as a person's address, is harder still. An overwritten entry often shows through when asked in other ways ([[Unlearning]]).

There's a dark side too. The same trick plants a **false** fact, in a model that passes every usual test. So take models only from sources you trust, and check that the file is the original.

The lasting gain is probably in understanding: edits are a test of whether we have rightly seen where something is stored. Later work showed some caution here as well. Editing can succeed in layers where the fact didn't seem to be.

## Practise

<details><summary>Why does a model answer "Seattle" to some questions after the edit?</summary>
What it knows about the surroundings is stored in many other entries, and these weren't touched.
</details>

<details><summary>You want your assistant to know prices that change daily. Edit, fine-tune or retrieve?</summary>
Retrieve. Everything that changes should be looked up at the time of the question.
</details>

## Key terms

* **Model editing:** changing single weights so that a certain fact is different.
* **Rank-one update:** adding a matrix made of two vectors, which changes the output for one direction.
* **Ripple effects:** all the other facts that ought to change along with one.
