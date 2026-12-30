A model trained on 4,000 tokens has never seen position 30,000. Extending the window means making new positions look familiar.

**You need:** [[Long-Context Transformers]] and [[Relative Position and RoPE]].

## Why it breaks

[[Relative Position and RoPE|RoPE]] rotates vectors by angles proportional to position. Beyond the trained length the angle differences are new, and attention can misbehave badly.

## The problem as a clock

Each pair of dimensions in RoPE behaves like a clock hand turning at its own speed. Fast hands distinguish neighbours. Slow hands distinguish far-apart places. A model trained up to 4,000 positions has only seen the slow hands move through part of a turn, and beyond that it meets angles it never learned to read.

## Three fixes

```python
trained, wanted = 4096, 32768
position = 30_000
print(f"use it as it is:       position {position}  (never seen)")
print(f"interpolate:           position {position * trained / wanted:.0f}  (inside the trained range)")

# raise the RoPE base, so every frequency turns more slowly
for base in (10_000, 500_000):
    slowest = base ** (-62 / 64)                    # frequency of the last of 32 pairs
    print(f"base {base:>7,}: slowest pair turns {position * slowest:7.2f} radians by position {position}")
```

```output
use it as it is:       position 30000  (never seen)
interpolate:           position 3750  (inside the trained range)
base  10,000: slowest pair turns    4.00 radians by position 30000
base 500,000: slowest pair turns    0.09 radians by position 30000
```

* **Position interpolation** squeezes positions into the trained range, then fine-tunes briefly ([Chen and others, 2023](https://arxiv.org/abs/2306.15595)).
* **[YaRN](https://arxiv.org/abs/2309.00071)** squeezes different frequencies by different amounts, keeping fine detail between neighbours.
* **A larger base** is used when training for long context in the first place.

```bench
id: context-extension-rope
title: Stretch the positions
fallback: Compare rotation angles with and without interpolation beyond the trained length.
```

## Reading the output

Interpolation by a factor of 8 makes position 30,000 look like 3,750, inside the familiar range, at the price of steps one eighth as large between neighbours. With the larger base the slowest hand turns only 0.09 radians by position 30,000 instead of 4.00, so nothing unfamiliar happens, but that is a choice made **at training time**.

## The cost

Interpolation packs positions closer together, so neighbouring tokens are harder to tell apart until fine-tuning adjusts. And the model still needs training examples in which distant information matters.

## Practise

<details><summary>Is changing the maximum length in a config file enough?</summary>
No. The model will run, but quality beyond the trained length can collapse.
</details>

## Key terms

* **Position interpolation:** rescaling positions to fit the trained range.
