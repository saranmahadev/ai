Each step **resends the history**, so cost grows faster than the number of steps.

**You need:** [[Cost and Latency of LLM APIs]], [[Production Agent Architecture]] and [[Memory Compression and Forgetting]].

## Where the money goes

The model is stateless, so step 20 pays to read the system prompt, the tool descriptions and all 19 previous steps again. Input tokens therefore grow roughly with the **square** of the number of steps, while the useful new work grows only linearly.

## The growth

```python
def input_tokens(steps, system=2000, per_step=800, keep=None):
    total = 0
    for step in range(steps):
        history = step if keep is None else min(step, keep)
        total += system + history * per_step
    return total

price = 3 / 1e6                                # per input token, illustrative
for steps in (5, 20, 50):
    full, short = input_tokens(steps), input_tokens(steps, keep=5)
    print(f"{steps:2} steps: {full:9,} tokens (${full * price:.2f})   keeping 5 steps: {short:7,} (${short * price:.2f})")
```

```output
 5 steps:    18,000 tokens ($0.05)   keeping 5 steps:  18,000 ($0.05)
20 steps:   192,000 tokens ($0.58)   keeping 5 steps: 108,000 ($0.32)
50 steps: 1,080,000 tokens ($3.24)   keeping 5 steps: 288,000 ($0.86)
```

Ten times the steps costs far more than ten times as much.

```bench
id: agent-loop-cost
title: Cost of a long run
fallback: Change the number of steps and see total tokens grow.
```

## Reading the table

At 5 steps, keeping only the last five changes nothing. At 50 steps, full history uses 1.08 million tokens and the trimmed version 288,000, about a quarter. Latency follows a similar pattern, since each call reads more.

The cheapest saving is often **fewer steps**: a better tool that returns what would have taken three calls, or a plan that avoids wandering. Measure cost per completed task, since trimming that causes more retries saves nothing.

## Levers

Trim or summarise history, cache the unchanging prefix, use a smaller model for easy steps, run independent calls in parallel, and cap the budget. Compacting has a price: the agent may lose something it needed.

## Practise

<details><summary>Why keep the start of the prompt unchanged between calls?</summary>
So the provider's prompt cache can reuse it.
</details>

## Key terms

* **Prompt caching:** reusing computation for a repeated prefix.
