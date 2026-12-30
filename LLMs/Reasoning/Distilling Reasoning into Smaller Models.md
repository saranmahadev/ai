A small model can learn to reason by imitating the worked solutions of a larger one.

**You need:** [[Chain-of-Thought Prompting]] and [[Continued Pretraining and Domain Adaptation]].

## Why it is cheap

The expensive part of reasoning training is the trial and error. Distillation takes only the successes and learns them by ordinary supervised fine-tuning, which a small team can afford.

## The recipe

1. The teacher solves many problems, writing its reasoning.
2. **Filter:** keep solutions that pass a check.
3. Fine-tune the student on them.

```python
import numpy as np
rng = np.random.default_rng(0)
correct = rng.random(100_000) < 0.7                       # the teacher is right 70% of the time
passes = np.where(correct, rng.random(100_000) < 0.98, rng.random(100_000) < 0.05)   # an imperfect check
print(f"unfiltered data correct: {correct.mean():.0%}")
print(f"filtered data correct:   {correct[passes].mean():.0%}, keeping {passes.mean():.0%} of it")
```

```output
unfiltered data correct: 70%
filtered data correct:   98%, keeping 70% of it
```

## Reading the filter

A teacher that is right 70% of the time would pass 30% wrong solutions to the student. Checking answers and keeping only those that pass leaves 98% correct data at the cost of discarding 30% of it, a very good exchange. The remaining 2% are wrong solutions that slipped past an imperfect check. The problems that survive also skew easy, since the teacher solved them, so hard cases may be missing from the training data.

## Results and limits

The [DeepSeek-R1 report](https://arxiv.org/abs/2501.12948) released distilled models that reached strong scores for their size, and [s1](https://arxiv.org/abs/2501.19393) got far with about 1,000 carefully chosen traces on an already strong base model. But imitation transfers form more easily than ability: a student can write confident, long working that is wrong, and it rarely exceeds what its base model can support. Check the teacher's licence before training on its output.

## Practise

<details><summary>Why filter by a check rather than by the teacher's confidence?</summary>
Confidence is not evidence; a test is.
</details>

## Key terms

* **Distillation:** training a model on another model's outputs.
