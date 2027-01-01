**Automatic differentiation** computes exact derivatives of a program by applying the chain rule to each operation it performs. Deep learning frameworks do it for you; here you build a small one.

**You need:** [[Computational Graphs]] and [[Derivative Rules]].

## Three ways to differentiate

| Method | Idea | Trouble |
| --- | --- | --- |
| symbolic | manipulate the formula | expressions swell |
| numerical | difference of nearby values | rounding error; one pass per variable |
| automatic | chain rule on each operation as run | needs the operations recorded |

## A tiny engine

Each value remembers its inputs and the local derivative for each.

```python
class Value:
    def __init__(self, data, parents=()):
        self.data, self.parents, self.grad = data, parents, 0.0

    def __add__(self, other):
        return Value(self.data + other.data, ((self, 1.0), (other, 1.0)))

    def __mul__(self, other):
        return Value(self.data * other.data, ((self, other.data), (other, self.data)))

    def backward(self):
        order, seen = [], set()
        def visit(v):
            if v not in seen:
                seen.add(v)
                for parent, _ in v.parents:
                    visit(parent)
                order.append(v)
        visit(self)
        self.grad = 1.0
        for v in reversed(order):
            for parent, local in v.parents:
                parent.grad += local * v.grad

x, y = Value(3.0), Value(4.0)
z = x * y + x * x
z.backward()
print(z.data, x.grad, y.grad)
```

```output
21.0 10.0 3.0
```

∂z/∂x = y + 2x = 10 and ∂z/∂y = x = 3, both exact. The `+=` handles the fork, and the ordering ensures a node is finished before it passes anything back.

## Train with it

```python
data = [(0.0, 1.0), (1.0, 3.0), (2.0, 5.0)]     # y = 2x + 1
w, b = Value(0.0), Value(0.0)
for step in range(200):
    loss = Value(0.0)
    for x, y in data:
        error = w * Value(x) + b + Value(-y)
        loss = loss + error * error
    w.grad = b.grad = 0.0                       # gradients accumulate: reset
    loss.backward()
    w.data -= 0.05 * w.grad
    b.data -= 0.05 * b.grad
print(round(w.data, 3), round(b.data, 3))
```

```output
2.0 1.0
```

That is a complete learning loop: forward, backward, update.

## Reading the engine

z = x·y + x² with x = 3 and y = 4 gives 21. The two gradients, 10 and 3, come from one backward walk. No formula for the derivative was ever written; each operation only recorded its local slopes.

## Forward mode and reverse mode

**Forward mode** carries derivatives along with values, one input at a time: cheap when there are few inputs. **Reverse mode** goes backwards from one output and gets every input's derivative in one pass: ideal for a loss with millions of parameters. Backpropagation is reverse mode.

The price is memory for the recorded values. **Checkpointing** stores some and recomputes the rest, as the [[Deep Learning]] course shows.

## Sources

* Atılım Güneş Baydin and others, [Automatic differentiation in machine learning: a survey](https://arxiv.org/abs/1502.05767), 2018.
* David Rumelhart, Geoffrey Hinton and Ronald Williams, "Learning representations by back-propagating errors", *Nature*, 1986.

## Practise

<details><summary>Why must gradients be reset between steps here?</summary>
Because backward adds to whatever is already there.
</details>

## Key terms

* **Reverse mode:** one backward pass giving all input derivatives of one output.
* **Autodiff:** exact derivatives by the chain rule on executed operations.
