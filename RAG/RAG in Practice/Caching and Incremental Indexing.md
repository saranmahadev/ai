Do not redo work: re-embed only what **changed**, and reuse answers where it is safe.

**You need:** [[Production RAG Pipeline Architecture]] and [[Vector Databases and Index Management]].

## How the comparison works

A fingerprint (hash) of each document's text is stored with the index. The same text always gives the same fingerprint, and any edit gives a different one, so comparing fingerprints finds exactly what changed without re-embedding anything.

## Re-embed only changes

```python
import hashlib
fingerprint = lambda text: hashlib.sha256(text.encode()).hexdigest()[:12]
indexed = {"leave": fingerprint("24 days"), "laptop": fingerprint("report in 24 hours"), "old-policy": fingerprint("x")}
current = {"leave": "26 days", "laptop": "report in 24 hours", "parental": "26 weeks"}

add = [k for k in current if k not in indexed]
update = [k for k in current if k in indexed and fingerprint(current[k]) != indexed[k]]
delete = [k for k in indexed if k not in current]
print("add", add, " update", update, " delete", delete)
```

```output
add ['parental']  update ['leave']  delete ['old-policy']
```

Forgetting **deletes** leaves withdrawn documents answering questions.

## Reading the plan

`parental` is new, `leave` changed from 24 to 26 days and `old-policy` is gone. Three small operations replace a full rebuild. Changes to your **chunking or embedding model** do require rebuilding, although the text is unchanged, so record their versions in the fingerprint or beside it.

Every cache answers a question with something computed earlier. Before adding one, decide what would make that answer wrong, and make that event clear the entry.

## Caches

| Cache | Saves | Watch out |
| --- | --- | --- |
| embeddings of text | repeated embedding | key by model version |
| retrieval results | search | invalidate on index change |
| prompt prefix | input cost | keep stable text first |
| whole answers | everything | permissions, freshness, near-duplicate questions that differ |

```bench
id: cache-incremental-savings
title: What caching saves
fallback: Change the hit rate and query volume and see the cost saved.
```

## The cache that leaks

```python
answers = {}
allowed = {"asha": {"all", "hr"}, "ravi": {"all"}}
secret = "Band 3 salaries start at 12 lakh."                    # visible to HR only

def ask(user, question, key):
    if key not in answers:
        answers[key] = secret if "hr" in allowed[user] else "I could not find that."
    return answers[key]

q = "What is the band 3 salary?"
print("keyed by question:     asha:", ask("asha", q, q), "| ravi:", ask("ravi", q, q))
answers.clear()
print("keyed by access groups: asha:", ask("asha", q, (q, frozenset(allowed["asha"]))),
      "| ravi:", ask("ravi", q, (q, frozenset(allowed["ravi"]))))
```

```output
keyed by question:     asha: Band 3 salaries start at 12 lakh. | ravi: Band 3 salaries start at 12 lakh.
keyed by access groups: asha: Band 3 salaries start at 12 lakh. | ravi: I could not find that.
```

Retrieval enforced permissions correctly the first time; the cache then handed the result to someone else. The key must include everything that can change the answer: the question, what the user may see, and the version of the index and prompt. A wider key means fewer hits, which is the price.

## Practise

<details><summary>Why is a shared answer cache risky?</summary>
One user's answer may contain documents another is not allowed to see.
</details>

## Key terms

* **Cache invalidation:** discarding entries that are no longer valid.
