A dataset is a table: one **example** per row. The columns the model reads are **features**; the one it predicts is the **label**. Deciding what goes in which is where many projects succeed or fail.

**You need:** [[What Is Machine Learning]], [[Features and Labels]] and [[Tensors and Shapes]].

## Shapes

X has n rows and d columns; y has n entries.

```python
import numpy as np
X = np.array([[60, 2], [80, 3], [100, 3]])      # size in m², bedrooms
y = np.array([170, 220, 260])                   # price in thousands
print(X.shape, y.shape)
print(50 + 2 * X[:, 0], "vs", y)
```

```output
(3, 2) (3,)
[170 210 250] vs [170 220 260]
```

## The question to ask of every column

**Will I know this value at the moment I make the prediction?** An agent's final quote is recorded in old data, but does not exist when you need the price. A model given it looks superb in testing and is useless in use. This is **leakage**.

```python
rng = np.random.default_rng(0)
n = 400
size = rng.uniform(40, 150, n)
age = rng.uniform(0, 60, n)
price = 40 + 2.1 * size - 0.7 * age + rng.normal(0, 20, n)
quote = price + rng.normal(0, 3, n)              # set after the sale is agreed
listing = np.arange(n) + 1000.0                  # an identifier

def test_error(*columns):
    A = np.column_stack([np.ones(n), *columns])
    w = np.linalg.lstsq(A[:300], price[:300], rcond=None)[0]
    return float(np.sqrt(np.mean((A[300:] @ w - price[300:]) ** 2)))

for name, cols in [("size", (size,)), ("size, age", (size, age)), ("+ listing number", (size, age, listing)), ("+ agent's quote", (size, age, quote))]:
    print(f"{name:18} typical error {test_error(*cols):5.1f}")
```

```output
size               typical error  21.9
size, age          typical error  20.0
+ listing number   typical error  21.1
+ agent's quote    typical error   2.7
```

A held-out test set does **not** catch this leak, because the test rows have the quote too. Only knowing where each column comes from catches it.

## Reading the four errors

Size alone misses by 21.9 on average and size with age by 20.0. Adding the listing number makes it slightly worse, noise with nothing to offer. The agent's quote cuts the error to 2.7: a result that good from one column is a reason to investigate, not to celebrate.

## Other traps

* **Identifiers** can carry accidental information, such as the order rows were collected.
* **Proxies** for sensitive attributes, such as a postcode, bring them back in.
* **Labels** can be wrong or inconsistent; a model cannot be better than what defines "right".

## Practise

<details><summary>Is "number of support calls in the month after sign-up" a safe feature for predicting churn at sign-up?</summary>
No: it is not known at sign-up.
</details>

## Key terms

* **Feature:** an input column.
* **Label:** the value to predict.
* **Leakage:** training on information that will not be available when predicting.
