When an answer is wrong, find **which stage** failed before changing anything.

**You need:** [[End-to-End RAG Evaluation Frameworks]].

![Was the fact in the documents? Was it retrieved? Was it in the prompt? Did the model use it?](_figures/diagnose.svg)

## Why go stage by stage

The symptom, a wrong answer, is the same whatever broke. Changing the model when the document was never indexed wastes days. Each question in the chain can be answered by **looking**: search the corpus, read the chunks, print what was retrieved, print the prompt.

## A diagnosis in code

```python
def diagnose(in_corpus, in_chunks_intact, retrieved, in_prompt, used):
    if not in_corpus:        return "missing content: add the document, and make the system decline"
    if not in_chunks_intact: return "parsing or chunking"
    if not retrieved:        return "retrieval: hybrid search, query rewriting, better embeddings"
    if not in_prompt:        return "ranking or budget: re-rank, raise k"
    if not used:             return "generation: prompt, ordering, model"
    return "correct: check the expected answer"

print(diagnose(True, True, False, False, False))
print(diagnose(True, True, True, True, False))
```

```output
retrieval: hybrid search, query rewriting, better embeddings
generation: prompt, ordering, model
```

## Reading the two cases

In the first, the fact is in the corpus and chunked properly but was not retrieved, so work on search. In the second it reached the prompt and was ignored, so work on the prompt, ordering or model. Do this for twenty or thirty real failures and count the causes: the largest group is where to start, and it is often not the one people expected.

## Others that are easy to miss

| Failure | Cause |
| --- | --- |
| stale answers | index not updated |
| answers from documents the user may not see | missing permission filter |
| mixed-up entities | chunks lost their headings |
| wrong totals | should have been a database query |

[Barnett and others (2024)](https://arxiv.org/abs/2401.05856) catalogue similar points from real projects.

## Practise

<details><summary>Why check retrieval before rewriting the prompt?</summary>
No prompt can recover a fact that was never supplied.
</details>

## Key terms

* **Error analysis:** reading failures and sorting them by cause.
