Where information sits in a long prompt can change whether the model uses it.

**You need:** [[Context Window Extension Techniques]].

## The measurement

[Liu and others (2023)](https://arxiv.org/abs/2307.03172) gave models several documents, one containing the answer, and moved it around. Accuracy was often highest with it at the **start or end** and lowest in the **middle**. In one setting, GPT-3.5-Turbo with the answer in the middle did **worse than with no documents at all** (56.1% closed-book).

![Accuracy against the answer's position: high at both ends, lowest in the middle.](_figures/middle.svg)

Those are 2023 models. Newer ones have improved, but the size of the effect varies by model and task, so measure yours.

## Why this matters in practice

It is easy to assume that anything inside the window is used equally well. If that is false, a pipeline that stuffs in forty passages can do worse than one that sends five, and the failure is silent: the model simply answers as though the fact were not there.

## Test it yourself

Hide one fact at different depths in filler, ask for it, and score:

```python
filler = "The committee met and discussed routine matters. "
needle = "The access code for the archive is 7319. "
def prompt(depth, sentences=2000):
    parts = [filler] * sentences
    parts.insert(int(depth * sentences), needle)
    return "".join(parts) + "What is the access code for the archive?"

for depth in (0.0, 0.5, 1.0):
    p = prompt(depth)
    print(f"depth {depth:.1f}: needle at character {p.index(needle):6,} of {len(p):,}")
```

```output
depth 0.0: needle at character      0 of 98,081
depth 0.5: needle at character 49,000 of 98,081
depth 1.0: needle at character 98,000 of 98,081
```

Send each prompt to the model many times with different codes and plot accuracy against depth. A single repeated sentence is an **easy** version; realistic distractors that look like the answer are much harder.

## Reading the setup

The program only builds the prompts: the same fact at the start, middle and end of about 98,000 characters. The measurement needs a model. To make it meaningful, use a fact the model cannot guess, repeat each depth many times, vary the total length as well as the depth, and include look-alike sentences with other codes.

## What helps

* Put the instruction and the most relevant material at the ends.
* Send **less**: retrieve the relevant parts ([[RAG]]).
* Ask the model to quote the relevant passage before answering.

## Practise

<details><summary>Why is a needle test not enough to trust long-document work?</summary>
It tests finding one sentence, not combining or comparing many.
</details>

## Key terms

* **Needle in a haystack test:** finding a planted fact in a long input.
