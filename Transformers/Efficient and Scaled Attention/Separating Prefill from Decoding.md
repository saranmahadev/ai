Reading a prompt and writing an answer are not the same kind of work. The first is a few large matrix multiplications. The second is thousands of tiny steps, each waiting for memory. Run them in the same batch and they get in each other's way: one user's long prompt freezes everybody else's text mid-sentence.

**You need:** [[KV-Caching for Autoregressive Inference]] and [[Batching and Serving Engines]].

## The two phases

| | Prefill | Decode |
| --- | --- | --- |
| Processes | the whole prompt at once | one token |
| Limited by | arithmetic | memory bandwidth |
| Work per pass | grows with prompt length | nearly constant |
| Users feel it as | time to the first word | how fast the text flows |

A chip has plenty of arithmetic and a fixed amount of memory bandwidth. Prefill uses the first and decode the second, which is exactly why putting them together looks attractive — and why it hurts.

## The interference

A decode step for a batch takes, say, 25 ms. Slot a 4,000-token prefill into the same batch, and that step now takes as long as the prefill. Everyone already mid-answer waits.

```python
def simulate(prefill_tokens=4000, users=16, steps=40, chunk=None):
    """Return the longest gap any user sees between two of their tokens."""
    decode_ms, prefill_ms_per_1k = 25.0, 90.0
    if chunk is None:
        pieces = [prefill_tokens]
    else:
        pieces = [chunk] * (prefill_tokens // chunk)
    gaps, pending = [], list(pieces)
    for step in range(steps):
        cost = decode_ms
        if pending:                                                  # one piece of prefill rides along
            cost += prefill_ms_per_1k * pending.pop(0) / 1000
        gaps.append(cost)
    return max(gaps), sum(gaps) / len(gaps)

for name, chunk in (("prefill in one go", None), ("prefill in pieces of 512", 512)):
    worst, average = simulate(chunk=chunk)
    print(f"{name:26} worst gap between tokens {worst:6.0f} ms   average {average:5.1f} ms")
```

```output
prefill in one go          worst gap between tokens    385 ms   average  34.0 ms
prefill in pieces of 512   worst gap between tokens     71 ms   average  33.1 ms
```

In one go, somebody sees a pause of nearly four tenths of a second in the middle of a sentence. Cut the prompt into pieces of 512 tokens and slip one piece into each step, and the worst pause is a fraction of that. The total work is the same. This is **chunked prefill**, and it is the default in most serving engines.

## Separating them completely

The stronger version is to use **different machines** for the two phases. One group does nothing but read prompts; it then ships the key–value cache over a fast link to a second group, which does nothing but generate ([Patel and others, 2023](https://arxiv.org/abs/2311.18677); [Zhong and others, 2024](https://arxiv.org/abs/2401.09670)).

What that buys:

* Each group can be tuned for its own bottleneck, and even use different hardware.
* No interference at all, so both time-to-first-word and steady flow can be promised.
* The two can be scaled separately. A summarising service is nearly all prefill; a chat service is nearly all decode.

What it costs: the cache must be moved, which for a long prompt is gigabytes, and you now operate two pools instead of one. It pays at large scale, and not on a single machine.

## Which dial to turn

Work out where your traffic sits. Long prompts and short answers, such as classification or summarising, are prefill-heavy: batch hard, and accept a slower flow. Short prompts and long answers, such as chat, are decode-heavy: the [[KV-Caching for Autoregressive Inference|cache]] and memory bandwidth are your limit, so grouped-query attention and quantization help most.

And measure the right thing. An average latency hides exactly this problem. Report time to the first word and the **worst** gap between tokens, at the 95th percentile ([[Inference Serving Trade-offs]]).

## Practise

<details><summary>Why does making the prefill chunks smaller stop helping at some point?</summary>
Each chunk carries a fixed overhead, and very small chunks stop using the chip's arithmetic efficiently. The prompt then takes much longer to read.
</details>

<details><summary>A service answers with one word per request, from very long documents. Which phase dominates, and what should you buy?</summary>
Prefill. Arithmetic is the limit, not memory bandwidth, and large batches are cheap for you.
</details>

## Key terms

* **Prefill:** processing the prompt and filling the cache.
* **Decode:** generating tokens one at a time from the cache.
* **Chunked prefill:** splitting a prompt so it can share steps with ongoing generation.
* **Disaggregated serving:** running the two phases on separate machines.
