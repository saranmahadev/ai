Loss improves smoothly, yet some **tasks** seem to go from impossible to possible at a certain size. Such jumps were called **emergent abilities**.

**You need:** [[Compute-Optimal Scaling (Chinchilla)]].

## The observation

[Wei and others (2022)](https://arxiv.org/abs/2206.07682) listed many tasks near chance in small models and well above it in larger ones.

## Why it mattered

If abilities appear suddenly and without warning, testing a small model tells you little about a large one, which matters for planning and for safety. So it is worth asking whether the suddenness is in the model or in the measurement.

## One cause: the yardstick

If an answer has 10 parts and counts only when **all** are right, smooth improvement per part looks like a jump:

```python
for per_token in (0.3, 0.5, 0.7, 0.8, 0.9, 0.95, 0.99):
    exact = per_token ** 10
    print(f"per-token accuracy {per_token:4.2f} → exact match {exact:5.0%}  {'#' * round(exact * 30)}")
```

```output
per-token accuracy 0.30 → exact match    0%
per-token accuracy 0.50 → exact match    0%
per-token accuracy 0.70 → exact match    3%  #
per-token accuracy 0.80 → exact match   11%  ###
per-token accuracy 0.90 → exact match   35%  ##########
per-token accuracy 0.95 → exact match   60%  ##################
per-token accuracy 0.99 → exact match   90%  ###########################
```

[Schaeffer and others (2023)](https://arxiv.org/abs/2304.15004) showed that many reported jumps vanish under smoother measures.

```bench
id: emergent-ability-curve
title: Smooth or sudden
fallback: Change the number of parts an answer needs and watch a smooth curve become a step.
```

## Reading the curve

Exact match on 10 tokens is per-token accuracy to the tenth power. Raising accuracy from 0.50 to 0.70 moves exact match from 0.1% to 3%, which looks like nothing happening. From 0.90 to 0.99 it goes from 35% to 90%, which looks like a breakthrough. The underlying improvement was steady throughout.

## What remains

The metric explanation covers much, not necessarily everything: for a user, "all ten right" may be what matters, and some training dynamics do show sharp transitions ([[Grokking and Delayed Generalization]]). The practical lesson: capabilities of a larger model are **hard to predict in advance**, so test them.

## Practise

<details><summary>Why is exact match unfair to small models?</summary>
It gives no credit for partial correctness, hiding steady progress.
</details>

## Key terms

* **Emergent ability:** performance that appears abruptly with scale, under some measure.
