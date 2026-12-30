These compare generated text with a **reference** by counting shared word sequences.

**You need:** [[Perplexity as a Generation Metric]].

* **BLEU:** what share of the candidate's n-grams are in the reference (precision), with a penalty for being short.
* **ROUGE:** what share of the reference's n-grams are in the candidate (recall), used for summaries.

## What counting words can see

The measure knows nothing about meaning: two sentences are close if they share word sequences.

## Where they mislead

```python
from collections import Counter
import math

def bleu(candidate, reference, max_n=2):
    c, r = candidate.split(), reference.split()
    logs = []
    for n in range(1, max_n + 1):
        cg = Counter(tuple(c[i:i + n]) for i in range(len(c) - n + 1))
        rg = Counter(tuple(r[i:i + n]) for i in range(len(r) - n + 1))
        overlap = sum((cg & rg).values())
        logs.append(math.log(max(overlap, 1e-9) / max(sum(cg.values()), 1)))
    brevity = min(1, math.exp(1 - len(r) / len(c)))
    return brevity * math.exp(sum(logs) / max_n)

reference = "the medicine is safe for children"
for name, text in (("identical", "the medicine is safe for children"),
                   ("same meaning", "kids can take this drug without harm"),
                   ("opposite meaning", "the medicine is not safe for children")):
    print(f"{name:17} BLEU {bleu(text, reference):.2f}")
```

```output
identical         BLEU 1.00
same meaning      BLEU 0.00
opposite meaning  BLEU 0.76
```

One added word reverses the meaning and barely lowers the score, while a correct paraphrase scores almost nothing.

## Reading the three scores

Identical text scores 1.00. A faithful paraphrase scores 0.00, because no long sequence of words is shared. The reversed meaning scores 0.76, because all but one word match. Averaged over many sentences with several references these problems shrink, and they do not disappear.

## When to use them

For narrow tasks with good references, such as tracking a translation system from one version to the next. For open-ended generation, use human or model judges with a rubric, or checks of facts.

Source: Papineni and others, *BLEU* (2002); Lin, *ROUGE* (2004).

## Practise

<details><summary>Does more references help?</summary>
Yes, several valid phrasings reduce the penalty for paraphrase, but never cover them all.
</details>

## Key terms

* **n-gram:** n consecutive words.
