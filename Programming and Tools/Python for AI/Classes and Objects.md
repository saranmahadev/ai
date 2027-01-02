A function forgets everything when it returns. Sometimes you need something that **remembers**: a counter, a shopping basket, a model with its weights. A **class** is a recipe for making such things, and every thing made from it is an **object**.

**You need:** [[Writing Functions]].

## The trouble with loose pieces

Suppose you keep a running average of readings. You need two numbers, the total and the count, and a function that updates them.

With loose variables, every new sensor needs two more of them, and every call must be given the right pair. Mix up two pairs and nothing complains.

## One thing that looks after itself

```python
class RunningAverage:
    """Keeps an average without storing the readings."""

    def __init__(self):
        self.total = 0.0
        self.count = 0

    def add(self, value):
        self.total += value
        self.count += 1

    def value(self):
        return self.total / self.count

kitchen = RunningAverage()
garden = RunningAverage()
for t in (20, 22, 21):
    kitchen.add(t)
garden.add(5)
print("kitchen", kitchen.value(), "  garden", garden.value())
```

```output
kitchen 21.0   garden 5.0
```

Read it from the bottom. `RunningAverage()` makes a new object. `kitchen.add(20)` tells that one object to do something. The garden has its own total and its own count, and knows nothing of the kitchen.

## What is `self`?

A function inside a class is called a **method**. Its first argument, `self`, is the object it was called on. `kitchen.add(20)` is really this:

```python
RunningAverage.add(kitchen, 20)
print(kitchen.count)
```

```output
4
```

So `self.total` means "the total belonging to **this** object". `__init__` runs once, when the object is made, and sets up what it remembers.

## Why you meet this in AI

Every model in scikit-learn is an object. `fit` stores what was learned on the object, and `predict` uses it. Here is a whole model in that style:

```python
class AlwaysTheMean:
    def fit(self, X, y):
        self.mean_ = sum(y) / len(y)
        return self

    def predict(self, X):
        return [self.mean_ for _ in X]

model = AlwaysTheMean().fit([[1], [2], [3]], [10, 20, 60])
print(model.predict([[7], [8]]))
```

```output
[30.0, 30.0]
```

It is a poor model, and a useful one: anything you build must beat it.

Networks in PyTorch look the same. You write a class that sets up its layers in `__init__`, and says in `forward` how the input passes through them.

## Building on another class

You will see lines such as `class Net(nn.Module):`. The name in brackets is a class to **start from**. The new one gets all its abilities, and adds or replaces some.

```python
class RoundedAverage(RunningAverage):
    def value(self):
        return round(super().value())       # super() is the version we started from

r = RoundedAverage()
for v in (1, 2, 2):
    r.add(v)                                # add was never written here: it is inherited
print(r.value())
```

```output
2
```

That is why every PyTorch network can list its weights and be saved, although you never wrote code for either.

## A trap

Values written directly under `class` are shared by **all** objects:

```python
class Basket:
    items = []                 # one list for every basket
    def add(self, x):
        self.items.append(x)

a, b = Basket(), Basket()
a.add("bread")
print("b contains", b.items)
```

```output
b contains ['bread']
```

Put anything that belongs to one object into `__init__`, as `self.items = []`. It is the same surprise as in [[Names and Values]]: two labels, one list.

## When not to use one

If there is nothing to remember between calls, write a function. A class with an `__init__` and one other method is usually a function in disguise. And when you only want to group a few values, a dictionary will do.

## Practise

<details><summary>Why does <code>fit</code> end with <code>return self</code>?</summary>
So that you can write <code>model = Model().fit(X, y)</code> on one line. Without it, <code>model</code> would be <code>None</code>.
</details>

<details><summary>You make two models from the same class and fit them on different data. Does the second overwrite the first?</summary>
No. Each object keeps its own <code>self.mean_</code>.
</details>

## Key terms

* **Class:** a recipe for objects: what they remember and what they can do.
* **Object:** one thing made from a class, with its own values.
* **Method:** a function that belongs to a class and works on one object.
* **Inheritance:** making a class by starting from another.
