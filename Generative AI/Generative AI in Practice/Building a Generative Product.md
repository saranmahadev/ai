A model is one part of a product. The rest decides whether it is useful, affordable and safe.

**You need:** [[Parameter-Efficient Adaptation for Generation]] and [[Content Safety and Red-Teaming]].

## Why evaluation comes second

Without a set of cases, every change is judged by impression, and a fix for one complaint quietly breaks something else.

## The order of work

1. Name the user's task and how you will know it worked.
2. Build an evaluation set from real cases.
3. Start with the simplest thing: a prompt. Add retrieval, then fine-tuning, only if the tests demand it.
4. Add checks, limits and a way to correct mistakes.
5. Log, sample and review after launch.

## Cost per request

Prices are illustrative:

```python
def cost(input_tokens, output_tokens, price_in=1.0, price_out=4.0):     # per million tokens
    return (input_tokens * price_in + output_tokens * price_out) / 1e6

users, requests = 10_000, 5
for name, i, o in (("short answer", 500, 200), ("long context", 20_000, 500)):
    month = cost(i, o) * users * requests * 30
    print(f"{name:13} {cost(i, o) * 100:.3f} cents a request, {month:8,.0f} a month")
```

```output
short answer  0.130 cents a request,    1,950 a month
long context  2.200 cents a request,   33,000 a month
```

Long contexts, retries and unbounded output are the usual surprises.

## Reading the costs

The same number of requests costs 1,950 or 33,000 a month, a factor of 17, because of context length alone. Estimate with your expected traffic before choosing a design, and set limits on output length and retries so that one faulty loop cannot run up the bill.

## Design for errors

Show sources, let users edit before anything is sent or saved, keep a human decision where mistakes are costly, and have a fallback when the model is unavailable.

## Practise

<details><summary>Why pin a model version?</summary>
A silent change can break prompts that passed your tests.
</details>

## Key terms

* **Fallback:** what happens when the model fails.
