"How do I reset my password?" "I forgot my password, what now?" "password reset??" It's the same question, a thousand times a day. Why should the model think each time? Save the answer, and give it again when a **similar** question comes. That's a semantic cache. It's fast, cheap, and can be confidently wrong.

**You need:** [[Caching and Incremental Indexing]] and [[Cosine Similarity]].

## Similar isn't the same

An ordinary cache looks for exactly the same words. A semantic one compares vectors. If a new question lies close enough to a stored one, out comes the stored answer.

The trouble is in "close enough". These pairs lie very close together:

* "Can I return shoes **after** 30 days?" and "Can I return shoes **within** 30 days?"
* "Flights from Delhi to Mumbai" and "Flights from Mumbai to Delhi"
* "Is it safe for a 2-year-old?" and "Is it safe for a 12-year-old?"

Embeddings catch the topic. One small word turns the answer round, and hardly moves the vector.

## The threshold

Here are made-up similarities of the usual kind. Pairs that really mean the same mostly lie higher than pairs that only look alike, but the two overlap:

```python
import numpy as np
rng = np.random.default_rng(0)
same  = np.clip(rng.normal(0.90, 0.045, 4000), 0, 1)        # other words, same meaning
trap  = np.clip(rng.normal(0.85, 0.05, 1000), 0, 1)         # nearly the same words, other meaning
fresh = np.clip(rng.normal(0.45, 0.12, 5000), 0, 1)         # new questions
print("threshold   answered from store   of those wrong")
for t in (0.80, 0.88, 0.92, 0.96):
    good, bad = (same >= t).sum() + 0, (trap >= t).sum() + (fresh >= t).sum()
    print(f"{t:8} {(good + bad) / 10_000:18.0%} {bad / (good + bad):18.1%}")
```

```output
threshold   answered from store   of those wrong
     0.8                48%              18.0%
    0.88                29%              10.1%
    0.92                14%               6.0%
    0.96                 4%               3.2%
```

No threshold gives you much saving **and** no mistakes. And these aren't the mistakes of a model that is unsure. They're perfect, friendly answers to a different question.

What does one cost? For "what are your opening hours?" nearly nothing. For doses or contracts, a great deal. So the threshold isn't a technical setting.

## Make it safer

* **Ask once more.** If the similarity lies in the doubtful range, let a small model decide: "Do these two questions have the same answer?" That costs a fraction of a full answer.
* **Compare the hard facts in code.** Numbers, dates, names, "not", from and to. If they differ, it isn't the same question.
* **Only for some topics.** Allow it for a list of frequent, harmless questions, written and checked by you. Then it's really a set of ready answers with a clever search in front. That is often the best version.

## What belongs in the key

The stored answer was right for **this** person, on **this** day.

| Changes the answer | So |
| --- | --- |
| who is asking, and what they may see | never share between groups with different rights |
| anything personal: "my order" | never store |
| a changed document | delete all answers that were built on it |
| time: "today", "the current price" | don't store, or for minutes only |
| what was said before | store only questions that stand on their own |

The first point is the serious one. Without it, the cache hands one person's confidential answer to another, however carefully the search checks rights ([[Security and Data Leakage in RAG]]).

Keep with each answer the list of **documents** it came from. Then you know what to delete when one changes.

## Is it worth it?

Look at your log first. How many questions repeat in meaning? For a help desk, it may be 40%. For an assistant that helps people write, hardly any.

And compare it with the alternatives: the provider's own [[KV-Cache Reuse Across Sessions|prompt caching]] makes the long, fixed part of the prompt cheaper, and **never** gives a wrong answer. Start with that.

If you do use a semantic cache: mark such answers in your log, and have people check a sample each week. Users won't tell you. They just think that the assistant is stupid.

## Practise

<details><summary>Two customers ask "When will my parcel arrive?". Similarity 1.0. May the answer be reused?</summary>
No. The question is the same, and the answer depends on who asks.
</details>

<details><summary>You raise the threshold from 0.88 to 0.96, and savings fall sharply. What might you do instead?</summary>
Keep the lower one, and let a small model check the doubtful cases. Or use ready answers for the 50 most frequent questions.
</details>

## Key terms

* **Semantic cache:** reusing a stored answer for questions with a similar meaning.
* **False hit:** a stored answer given to a question that only looks similar.
