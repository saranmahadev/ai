RAG adds search and a longer prompt to every question, and an indexing cost up front.

**You need:** [[Cost and Latency of LLM APIs]] and [[Production RAG Pipeline Architecture]].

## Two kinds of cost

**Indexing** is paid once per document version. **Answering** is paid on every question, so it dominates as soon as the system is used. Extra model calls (rewriting, re-ranking with a language model, checking the answer) multiply the per-question part.

## Add it up

```python
# illustrative prices, dollars
embed_per_million, in_per_million, out_per_million = 0.02, 3.0, 15.0
corpus_tokens, questions = 50_000_000, 100_000
index_once = corpus_tokens / 1e6 * embed_per_million
embed_q = questions * 20 / 1e6 * embed_per_million
prompt = questions * (300 + 5 * 500) / 1e6 * in_per_million
output = questions * 300 / 1e6 * out_per_million
for name, dollars in (("indexing, once", index_once), ("embedding questions", embed_q), ("prompt tokens", prompt), ("answer tokens", output)):
    print(f"{name:20} ${dollars:9,.2f}")
```

```output
indexing, once       $     1.00
embedding questions  $     0.04
prompt tokens        $   840.00
answer tokens        $   450.00
```

The **model's tokens** dominate. Sending fewer, better passages saves more than optimising search.

## Reading the bill

Indexing 50 million tokens costs $1 and embedding 100,000 questions four cents. Sending five passages of 500 tokens with each question costs $840 and the answers $450. Halving the passages sent would save about $375; a free search engine would save nothing. Not included, and real: hosting the index, a re-ranker's compute, and the people who keep documents current.

## Levers

Smaller k with a re-ranker, a smaller model for easy questions, cached prefixes, and skipping extra model calls (rewrite, grading) where they do not improve measured quality.

## Practise

<details><summary>Agentic retrieval makes five model calls. What should justify it?</summary>
A measured quality gain on your test set that is worth about five times the model cost and delay.
</details>

## Key terms

* **Unit cost:** the cost of answering one question.
