Which items are bought together? An **association rule** says "people who take A also tend to take B".

**You need:** [[Conditional Probability]] and [[Kinds of Learning]].

## Three measures

| Measure | Meaning |
| --- | --- |
| support | share of baskets with A and B |
| confidence | P(B \| A) |
| lift | P(B \| A) / P(B) |

```python
from itertools import combinations
baskets = [{"bread", "milk"}, {"bread", "butter"}, {"bread", "butter", "milk"}, {"milk"},
           {"bread", "butter"}, {"beer", "crisps"}, {"beer", "crisps", "milk"}, {"bread", "milk"}]
n = len(baskets)
support = lambda *items: sum(set(items) <= b for b in baskets) / n

for a, b in (("butter", "bread"), ("beer", "crisps"), ("milk", "bread")):
    conf = support(a, b) / support(a)
    print(f"{a:6} → {b:6}  support {support(a, b):.2f}  confidence {conf:.2f}  lift {conf / support(b):.2f}")
```

```output
butter → bread   support 0.38  confidence 1.00  lift 1.60
beer   → crisps  support 0.25  confidence 1.00  lift 4.00
milk   → bread   support 0.38  confidence 0.60  lift 0.96
```

Lift above 1 means together more often than chance. "milk → bread" has a respectable confidence and lift below 1: bread is simply common.

## Why lift is needed

If nearly everyone buys bread, then "whatever you buy, you also buy bread" looks confident. Lift asks whether A changes the chance of B at all.

## Finding rules efficiently

**Apriori** (Agrawal and Srikant, 1994): a set cannot be frequent unless all its subsets are, so prune early.

```python
items = sorted(set().union(*baskets))
frequent = [(i,) for i in items if support(i) >= 0.25]
pairs = [p for p in combinations([f[0] for f in frequent], 2) if support(*p) >= 0.25]
print(len(frequent), "frequent items;", pairs)
```

```output
5 frequent items; [('beer', 'crisps'), ('bread', 'butter'), ('bread', 'milk')]
```

## Cautions

With thousands of items, some rules will be strong by luck. And a rule is not a cause: moving crisps next to beer may or may not sell more.

## Practise

<details><summary>What does lift 1 mean?</summary>
The two items are independent.
</details>

## Key terms

* **Frequent itemset:** a set meeting the support threshold.
