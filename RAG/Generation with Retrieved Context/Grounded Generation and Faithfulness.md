An answer is **grounded** when its claims follow from the supplied passages. Retrieval does not guarantee it.

**You need:** [[Citation and Source Attribution]].

## Why retrieval is not enough

The model still writes from two sources, the passages and its own memory, and does not mark which is which. It may smooth a gap with something plausible, merge two passages into a claim neither makes, or drop a condition ("for full-time staff") that changes the answer.

## Two different things

| | True in the world | Not true |
| --- | --- | --- |
| **Supported by the sources** | good | faithful to a wrong source |
| **Not supported** | right by luck or memory | hallucination |

Faithfulness is the row; accuracy is the column.

## Good and bad answers

With the source *"Employees get 24 days of paid leave each year"* (examples written for illustration):

| Answer | Verdict |
| --- | --- |
| "You get 24 days a year [leave]." | faithful |
| "You get 24 days, about two a month, which you accrue monthly." | the accrual rule is invented |
| "Most companies give 20 days." | answers from memory |
| "The sources do not say whether part-time staff differ." | faithful and honest |

## A crude automatic check

```python
def support(claim, source):
    words = lambda s: {w.strip(".,").lower() for w in s.split() if len(w) > 2}
    return len(words(claim) & words(source)) / len(words(claim))

source = "Employees get 24 days of paid leave each year."
for claim in ("Employees get 24 days of paid leave.", "Leave is accrued monthly by employees.",
              "Employees never get paid leave."):
    print(f"{support(claim, source):.2f}  {claim}")
```

```output
1.00  Employees get 24 days of paid leave.
0.50  Leave is accrued monthly by employees.
0.80  Employees never get paid leave.
```

The last claim **contradicts** the source and still scores high: word overlap cannot see negation. Real checkers use an entailment model or a language model as judge.

## Reading the check

The first claim uses only words from the source: 1.00. The invented accrual rule shares half: 0.50. "Never get paid leave" reverses the meaning and scores 0.80. A threshold that accepts the first also accepts the third, so this method can only flag claims that bring in **new material**, never prove that a claim follows.

## Improve it

Instruct the model to use only the sources and to quote first; allow it to decline; verify claims afterwards.

## Practise

<details><summary>Can a perfectly faithful answer be wrong?</summary>
Yes, when the source is out of date or mistaken.
</details>

## Key terms

* **Entailment:** the source logically supports the claim.
