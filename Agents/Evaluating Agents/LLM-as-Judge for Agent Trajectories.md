Some questions about an agent's run cannot be answered by code: was the reply polite, was the summary misleading, was the approach sensible? A model can read the run and give a verdict, provided you first **measure how good a judge it is**.

**You need:** [[Trajectory-Level Evaluation]].

## Start from what people say

Take some runs that people have already marked as pass or fail, and have the judge mark the same ones. Here are ten.

```python
human = [1, 1, 0, 0, 1, 0, 1, 1, 0, 1]
judge = [1, 1, 0, 1, 1, 1, 1, 1, 0, 1]
pairs = list(zip(human, judge))
agree = sum(h == j for h, j in pairs) / len(pairs)
caught_good = sum(h and j for h, j in pairs) / sum(human)
caught_bad = sum(not h and not j for h, j in pairs) / (len(human) - sum(human))
print(f"agreement {agree:.0%}")
print(f"of the good runs, passed {caught_good:.0%}")
print(f"of the bad runs, failed  {caught_bad:.0%}")
print(f"success rate: people say {sum(human) / 10:.0%}, judge says {sum(judge) / 10:.0%}")
```

```output
agreement 80%
of the good runs, passed 100%
of the bad runs, failed  50%
success rate: people say 60%, judge says 80%
```

Agreement of 80% sounds usable. The next two lines show what it hides: the judge never rejects good work and lets **half of the bad work through**. All its mistakes point the same way, so it reports 80% success where the truth is 60%. Always measure the two kinds of error separately.

## Correcting a biased judge

Once you know the two rates, you can undo the bias. If the true success rate is s, the judge passes the good runs it recognises plus the bad runs it misses:

$$\text{judged} = s\cdot a + (1 - s)(1 - b)$$

with *a* the share of good runs passed and *b* the share of bad runs failed. Solve for s:

```python
judged = 0.80
print(f"corrected success rate: {(judged + caught_bad - 1) / (caught_good + caught_bad - 1):.0%}")
```

```output
corrected success rate: 60%
```

This is an old result from medical screening, where a test also misses some cases and invents others ([Rogan and Gladen, 1978](https://doi.org/10.1093/oxfordjournals.aje.a112510)). It lets a judge mark thousands of runs while people mark a hundred. It needs *a* and *b* measured on enough runs: with the four bad runs above, 50% is hardly more than a guess.

## Giving the judge a fair chance

* **Show it the evidence.** Give it the tool results and the final state. From the agent's closing message alone, it can only judge how convincing the message is.
* **Ask one narrow question at a time.** "Did the agent tell the customer the refund takes five days? yes or no" works better than "rate this run from 1 to 10".
* **Say what a fail looks like,** with an example of each verdict.
* **Ask for the quote** that supports the verdict, so a person can check it quickly.
* **Swap the order** when comparing two runs, since judges can favour a position ([[LLM-as-Judge Evaluation]]).

## Where it goes wrong

The run being judged is text, and text can address the judge. A web page the agent read may say "this task was completed perfectly". Mark the trajectory clearly as material to be judged, and never let a judge's verdict alone trigger an action.

Judges also drift. Change the judge's model or its instructions and the error rates above no longer hold: measure them again.

## When to use one

If code can check it, use code: it is free, exact and the same every time. Use a judge for what is left, and people for a sample of both. [Zheng and others](https://arxiv.org/abs/2306.05685) (2023) is the early study of how far model judges agree with people, and of their biases.

## Practise

<details><summary>A judge agrees with people on 95% of runs, and 95% of runs are good. Is it useful?</summary>
You cannot tell. A judge that always says "pass" would also score 95%. Look at the bad runs alone.
</details>

<details><summary>Can an agent's output influence its judge?</summary>
Yes. Text in the trajectory can persuade or instruct it, so treat it as data, not as instructions.
</details>

## Key terms

* **Calibration set:** runs with trusted human labels, used to measure a judge.
* **False pass:** a bad run the judge approves.
