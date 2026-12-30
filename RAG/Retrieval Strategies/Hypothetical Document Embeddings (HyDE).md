A question and its answer often look different. **HyDE** asks a model to **write a guess** at the answer, and searches with that.

**You need:** [[Dense Retrieval]].

![Question to a made-up answer, that answer is embedded, and real passages near it are retrieved.](_figures/hyde.svg)

## Why it can help

```python
import re
passage = "Employees get 24 days of paid leave each year. Unused leave carries over."
question = "What is my holiday entitlement?"
guess = "Employees are usually entitled to around 20 days of paid leave per year, and unused days may carry over."

words = lambda s: set(re.findall(r"[a-z]+", s.lower()))
for name, text in (("question", question), ("made-up answer", guess)):
    overlap = words(text) & words(passage)
    print(f"{name:15} shares {len(overlap)} words with the passage: {sorted(overlap)}")
```

```output
question        shares 0 words with the passage: []
made-up answer  shares 8 words with the passage: ['days', 'employees', 'leave', 'of', 'over', 'paid', 'unused', 'year']
```

The guess says "20", which is wrong, and that does not matter: it is used only to **find** the real passage. The answer must come from what is retrieved.

## When it backfires

If the model knows nothing about the topic, its guess can point the search somewhere else entirely; it also adds a model call. Source: [Gao and others, 2022](https://arxiv.org/abs/2212.10496).

## Practise

<details><summary>Should the made-up answer ever be shown to the user?</summary>
No. It is a search query, not an answer.
</details>

## Key terms

* **Hypothetical document:** generated text used only for retrieval.
