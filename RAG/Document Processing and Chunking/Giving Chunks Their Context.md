"Revenue grew by 3% over the previous quarter." Which company? Which quarter? The page said so at the top, and the chunk was cut from the middle. **Contextual retrieval** writes the missing words back in before the chunk is indexed.

**You need:** [[Semantic and Structure-Aware Chunking]] and [[Metadata Extraction and Enrichment]].

## What gets lost in the cut

People write so as not to repeat themselves. A document names its subject once, and then says "the company", "it", "this policy". That is good writing, and it ruins chunks: cut out of its place, a sentence no longer says what it is about.

The heading path helps when the headings carry the information. Often they only say "Results" or "3.2 Exceptions".

## Write one sentence for each chunk

Give a model the whole document and one chunk, and ask for a sentence or two that place the chunk within the document. Put that in front of the chunk, and index both together.

Here are four chunks from two reports. The context lines are written by hand, where a model would normally do it.

```python
import re
from sklearn.feature_extraction.text import TfidfVectorizer

chunks = [  # (the chunk, a sentence that places it)
    ("Revenue grew by 3% over the previous quarter.", "From the ACME report for the second quarter of 2026, on revenue."),
    ("Revenue fell by 8% over the previous quarter.", "From the Borealis report for the second quarter of 2026, on revenue."),
    ("It opened two factories and hired 400 people.", "From the ACME report for the second quarter of 2026, on expansion."),
    ("It closed its office in Oslo.", "From the Borealis report for the second quarter of 2026, on cuts."),
]
questions = {"How did ACME revenue change in the second quarter?": 0, "How did Borealis revenue change in the second quarter?": 1,
             "How many people did ACME hire?": 2, "Which office did Borealis close?": 3}

def ranking(texts, question):
    v = TfidfVectorizer(stop_words="english")
    scores = (v.fit_transform(texts) @ v.transform([question]).T).toarray().ravel()
    return scores.argsort()[::-1].tolist(), scores

for name, texts in (("chunks alone", [c for c, _ in chunks]), ("with context", [f"{w} {c}" for c, w in chunks])):
    print(name)
    for q, right in questions.items():
        order, s = ranking(texts, q)
        tied = sum(abs(s - s[right]) < 1e-9) > 1
        print(f"   {'found' if order[0] == right and not tied else 'tie  ' if tied else 'WRONG'}  {q}")
```

```output
chunks alone
   tie    How did ACME revenue change in the second quarter?
   tie    How did Borealis revenue change in the second quarter?
   found  How many people did ACME hire?
   found  Which office did Borealis close?
with context
   found  How did ACME revenue change in the second quarter?
   found  How did Borealis revenue change in the second quarter?
   found  How many people did ACME hire?
   found  Which office did Borealis close?
```

Alone, the two revenue chunks cannot be told apart: neither names a company, so the first two questions end in a tie, and the system would answer one of them with the wrong firm's number. With one added sentence, every question finds its passage.

That wrong answer would have been **confident and well cited**. The passage really does say "3%".

## How much it helps

Anthropic [published measurements](https://www.anthropic.com/engineering/contextual-retrieval) in 2024 over several collections. The share of questions whose passage was missing from the top 20 fell from 5.7% to 3.7% with contextual embeddings, to 2.9% when word search used the context as well, and to 1.9% with re-ranking on top. Yours will differ, and the order of the steps is a sensible one to try.

## What it costs

One model call per chunk, when indexing. That sounds like a lot, since each call must read the whole document. But it is the **same** document for all its chunks, so the provider can reuse the work ([[KV-Cache Reuse Across Sessions]]), and a small model is good enough.

It costs nothing when a question is asked. The index grows a little, and every changed document has to be processed again.

## Show the model what?

Send the original chunk, with the context line clearly marked as added. The line was written by a model, and can be wrong. It must not be **cited** as if it stood in the source.

## Compared with the alternatives

| Method | Adds | Cost |
| --- | --- | --- |
| title and heading path | what the author wrote | almost none: do this first |
| a written context line | what the reader of the whole document would know | one call per chunk |
| [[Late Chunking]] | context inside the vector only | none extra, needs a long-input encoder |

If your documents are short and complete in themselves, such as answers to common questions, skip it. It pays for reports, contracts and minutes, where the subject is named once and then assumed.

## Practise

<details><summary>Why does this help word search as well as search by meaning?</summary>
The added line contains the actual words "ACME" and "second quarter", which the chunk lacked. Word search can only match words that are there.
</details>

<details><summary>A context line names the wrong year. What happens?</summary>
The chunk will be found for the wrong questions, and missed for the right ones. Check a sample of the lines before indexing everything.
</details>

## Key terms

* **Contextual retrieval:** adding a short explanation of its place in the document to each chunk before indexing.
