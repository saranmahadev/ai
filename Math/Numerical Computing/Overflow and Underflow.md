Each format has a largest and smallest magnitude. Beyond the top, results become infinity (**overflow**); below the bottom they become zero (**underflow**). Machine learning reaches both easily.

**You need:** [[Floating Point]], [[Exponents and Roots]] and [[Logarithms]].

## The limits

```python
import numpy as np
for t in (np.float16, np.float32, np.float64):
    i = np.finfo(t)
    print(f"{t.__name__:8} largest {float(i.max):.3g}   smallest normal {float(i.smallest_normal):.3g}")
```

```output
float16  largest 6.55e+04   smallest normal 6.1e-05
float32  largest 3.4e+38   smallest normal 1.18e-38
float64  largest 1.8e+308   smallest normal 2.23e-308
```

## A ruler with ends

Every format can only count so high and resolve so small. An exponential reaches the top with surprisingly small inputs: e raised to 1000 has over 400 digits.

## Exponentials overflow

```python
with np.errstate(over="ignore", invalid="ignore"):
    z = np.array([1000.0, 1001.0], dtype=np.float32)
    e = np.exp(z)
    print(e, e / e.sum())
```

```output
[inf inf] [nan nan]
```

One inf gives inf/inf = nan, and nan spreads through everything it touches, including every weight in one update.

## Products underflow

```python
p = np.full(400, 0.1)
print(np.prod(p), round(float(np.sum(np.log(p))), 2))
```

```output
0.0 -921.03
```

The product of 400 probabilities is 10⁻⁴⁰⁰, too small even for float64. Its **logarithm** is an ordinary number. This is why likelihoods are summed in log space.

## Integers overflow too

NumPy integers have fixed sizes and wrap around silently.

```python
a = np.array([2_000_000_000], dtype=np.int32)
print(a + a)
```

```output
[-294967296]
```

In 1996 the first Ariane 5 rocket was lost after a 64-bit number was converted to a 16-bit integer that could not hold it.

## Finding a nan

Check early: after the forward pass, the loss, and the gradients.

```python
def check(name, x):
    if not np.all(np.isfinite(x)):
        print(name, "has inf or nan")

check("logits", np.array([1.0, np.nan]))
```

```output
logits has inf or nan
```

The usual causes are exp of a large number, log or division of zero, and a learning rate so large that weights explode.

## Practise

<details><summary>How do you take log of a product safely?</summary>
Add the logs.
</details>

## Key terms

* **Overflow:** too large to represent.
* **Underflow:** too small, rounded to zero.
