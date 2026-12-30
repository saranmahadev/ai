Not all sources are sampled equally. The **mixture weights** decide what the model becomes good at.

**You need:** [[Data Deduplication and Quality Filtering]].

```python
available = {"web": 10_000, "code": 500, "papers": 300, "books": 200}       # billions of tokens
budget = 3000

def plan(weights):
    for name, share in weights.items():
        used = budget * share
        print(f"  {name:6} {share:4.0%} of training → {used / available[name]:4.2f} passes over its data")

print("proportional to size:")
plan({k: v / sum(available.values()) for k, v in available.items()})
print("upweighted code and papers:")
plan({"web": 0.6, "code": 0.2, "papers": 0.12, "books": 0.08})
```

```output
proportional to size:
  web     91% of training → 0.27 passes over its data
  code     5% of training → 0.27 passes over its data
  papers   3% of training → 0.27 passes over its data
  books    2% of training → 0.27 passes over its data
upweighted code and papers:
  web     60% of training → 0.18 passes over its data
  code    20% of training → 1.20 passes over its data
  papers  12% of training → 1.20 passes over its data
  books    8% of training → 1.20 passes over its data
```

Upweighting a small, valuable source means reading it **several times**, which is useful up to a point and then leads to memorising it. The best weights are found by training smaller models and testing them ([DoReMi, 2023](https://arxiv.org/abs/2305.10429)).

## Order matters too

Data is shuffled so each batch is mixed. Some recipes end training on a higher share of the best data, which measurably shapes the final model.

## Practise

<details><summary>Why not train only on the highest-quality data?</summary>
There is not enough of it, and breadth matters.
</details>

## Key terms

* **Epoch:** one pass over a data set.
