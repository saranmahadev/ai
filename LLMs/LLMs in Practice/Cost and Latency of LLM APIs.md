APIs usually charge per token, with output costing more than input. Time has two parts: reading the prompt, then writing the answer.

**You need:** [[KV-Caching for Autoregressive Inference]].

## Why output and input differ

The prompt can be processed in parallel. The answer is produced one token at a time, each needing a pass through the model, so output tokens are priced higher and dominate the waiting time for long replies.

## The formulas

```python
def cost(prompt, output, cached=0, in_price=3.0, out_price=15.0, cached_price=0.3):     # $ per million, illustrative
    return ((prompt - cached) * in_price + cached * cached_price + output * out_price) / 1e6

def latency(prompt, output, read_speed=10_000, write_speed=60):                        # tokens per second
    return prompt / read_speed + output / write_speed

for name, args in (("short chat", (500, 200)), ("long document", (60_000, 400)), ("same, cached", (60_000, 400, 59_000))):
    print(f"{name:14} ${cost(*args):.4f} per request   {latency(args[0] - (args[2] if len(args) > 2 else 0), args[1]):5.1f} s")
```

```output
short chat     $0.0045 per request     3.4 s
long document  $0.1860 per request    12.7 s
same, cached   $0.0267 per request     6.8 s
```

```bench
id: api-cost-latency
title: Price a request
fallback: Change prompt and reply length and see cost and time.
```

## Reading the three requests

The long document costs about forty times the short chat. Caching it brings the cost from 18.6 to 2.7 cents and halves the time, because the repeated part is not reprocessed at full price. Multiply by daily requests before deciding what matters: half a cent times a million requests is $4,500. Prices here are illustrative; use your provider's current list.

## Levers

A smaller model, shorter prompts, cached prefixes, shorter replies, batch processing for jobs that can wait, and **streaming** so the reader sees words sooner. Reasoning models also bill their thinking tokens.

## Practise

<details><summary>Which matters more for a chat interface: total time or time to first token?</summary>
Time to first token, when the reply is streamed.
</details>

## Key terms

* **Time to first token:** the delay before output starts.
