Instead of people judging every answer, write down principles and let a **model** critique and compare answers against them.

**You need:** [[Direct Preference Optimization (DPO)]].

## Two stages

1. **Revise:** the model answers, critiques its answer against a principle, and rewrites it. Fine-tune on the rewrites.
2. **Compare:** a model picks the better of two answers by the principles. Train on these AI-labelled preferences (**RLAIF**).

## The loop, mimicked by rules

```python
principles = {"no insults": lambda a: "idiot" not in a, "admit uncertainty": lambda a: "not sure" in a or "because" in a}
answers = ["Only an idiot would ask that.", "Definitely 1847.", "I am not sure; around the 1840s."]

def judge(a):
    return sum(check(a) for check in principles.values())

for a in answers:
    print(judge(a), a)
print("preferred:", max(answers, key=judge))
```

```output
0 Only an idiot would ask that.
1 Definitely 1847.
2 I am not sure; around the 1840s.
preferred: I am not sure; around the 1840s.
```

Here the judge is two rules. In the real method it is a language model reading written principles.

```bench
id: constitutional-judge
title: Judge by principles
fallback: Switch principles on and off and see which answer is preferred.
```

## Reading the choice

The rude answer is rejected for tone, and the confident date loses to the hedged one. Notice what the toy judge cannot know: whether 1847 is in fact correct. A rule that always prefers hedging would train a model to sound unsure even when it knows. Principles need to say when caution is **not** wanted, and their effects must be measured, not assumed.

## Trade-offs

Scalable, and the principles can be read and debated, unlike thousands of silent ratings. But the judge's own blind spots are inherited, and someone must still decide the principles and check the results. Source: [Bai and others, 2022](https://arxiv.org/abs/2212.08073).

## Practise

<details><summary>Where are humans still involved?</summary>
Writing the principles, evaluating the outcome and deciding what counts as success.
</details>

## Key terms

* **RLAIF:** reinforcement learning from AI feedback.
