With **open weights** you can download the model. With a **closed** model you send requests to someone else's server.

**You need:** [[A History of LLM Families (GPT, BERT, T5, Llama)]].

*Last reviewed January 2027.*

## The real choice

It is about **control** and **responsibility**. With weights you decide when the model changes and where data goes, and you also run the servers and answer for safety.

## What differs

| | Open-weight | Closed (API) |
| --- | --- | --- |
| Runs on your machines, offline | yes | no |
| Inspect and fine-tune the weights | yes | only what the provider offers |
| Version stays fixed | yes, you hold the file | until the provider retires it |
| Hardware and operations | yours | theirs |
| Safety measures | you add and maintain them | provider's, plus yours |
| Released weights can be recalled | no | access can be withdrawn |

## Open weights is not open source

Weights alone do not let anyone rebuild or fully audit a model. The [Open Source AI Definition](https://opensource.org/ai) (2024) also asks for the code and detailed information about the data. A few projects, such as [OLMo](https://arxiv.org/abs/2402.00838), publish data, code and checkpoints.

## How far behind?

At the end of 2026 [one estimate](https://magazine.sebastianraschka.com/p/the-state-of-llms-2026) put the best open-weight models three to six months behind the best closed ones, and noted that models able to run on a good laptop matched the closed leaders of about a year before. Such figures depend on the tests used. The direction is steady: what is exclusive today is usually downloadable within a year or so. For many tasks that is long enough to wait, and for many others last year's level is already sufficient.

## Cost crossover

```python
api_per_million = 2.00                      # illustrative prices
gpu_per_hour, tokens_per_second = 2.50, 2000
for millions_per_month in (10, 100, 1000, 5000):
    hours_needed = millions_per_month * 1e6 / tokens_per_second / 3600
    gpus = max(1, -(-hours_needed // 730))
    print(f"{millions_per_month:5}M tokens: API ${millions_per_month * api_per_million:7,.0f}   own GPUs ${gpus * 730 * gpu_per_hour:7,.0f}")
```

```output
   10M tokens: API $     20   own GPUs $  1,825
  100M tokens: API $    200   own GPUs $  1,825
 1000M tokens: API $  2,000   own GPUs $  1,825
 5000M tokens: API $ 10,000   own GPUs $  1,825
```

An always-on machine costs the same idle or busy. Self-hosting pays at steady high volume, or when data must not leave your control.

## Reading the crossover

The API bill grows with use; the machine costs the same $1,825 whether idle or busy. At 100 million tokens the API is about a ninth of the price. At 1,000 million they are close, and at 5,000 million self-hosting is over five times cheaper, provided one machine can serve that volume. The estimate leaves out the staff time to run it, often the largest cost.

## Practise

<details><summary>Name a reason to self-host that is not cost.</summary>
Privacy rules, working offline, or needing a version that never changes.
</details>

## Key terms

* **Open-weight model:** one whose trained parameters can be downloaded.
