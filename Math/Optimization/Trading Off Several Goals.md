You want a model that is accurate **and** fast. The most accurate is slow, and the fastest makes mistakes. There is no single best one. But many candidates are plainly foolish, and the rest form a line on which you have to choose.

**You need:** [[Loss Functions]] and [[Regularization as a Constraint]].

## Throw out the foolish ones

Model A is slower **and** less accurate than model B. Then nobody should want A, whatever they care about. B **dominates** it. Remove every candidate that is dominated by another. The ones that remain are the **Pareto front**: on it, you can only get better in one way by getting worse in another.

```python
models = {"tiny": (5, 81.0), "small": (12, 88.5), "old": (30, 86.0), "medium": (35, 92.0),
          "wide": (60, 91.5), "large": (90, 94.0), "huge": (400, 94.3)}      # milliseconds, accuracy

def dominated(name):
    t, a = models[name]
    return [o for o, (t2, a2) in models.items() if t2 <= t and a2 >= a and (t2, a2) != (t, a)]

for m in models:
    d = dominated(m)
    print(f"{m:7} {models[m][0]:4} ms  {models[m][1]:.1f}%   {'beaten by ' + ', '.join(d) if d else 'on the front'}")
```

```output
tiny       5 ms  81.0%   on the front
small     12 ms  88.5%   on the front
old       30 ms  86.0%   beaten by small
medium    35 ms  92.0%   on the front
wide      60 ms  91.5%   beaten by medium
large     90 ms  94.0%   on the front
huge     400 ms  94.3%   on the front
```

Two of seven are gone, without anyone having to say what matters more. That step is free, and always comes first.

## Then someone must choose

Which point on the front is right? Mathematics can't tell you. It depends on what a millisecond is worth to you. There are three honest ways of saying so.

**1. A limit.** "At most 50 ms, and as accurate as possible." Easy to explain, and easy to check. Here it picks *medium*.

**2. An exchange rate.** Add the goals up with weights: accuracy − w × time. The weight says how much accuracy one millisecond is worth.

**3. Look at the front, and then decide.** Often there is a bend. Up to it you gain a lot for little, and beyond it you pay much for almost nothing. From *large* to *huge*, 0.3 points cost 310 ms.

```python
for w in (0.5, 0.1, 0.02, 0.0005):
    best = max(models, key=lambda m: models[m][1] - w * models[m][0])
    print(f"1 ms is worth {w} points → {best}")
```

```output
1 ms is worth 0.5 points → small
1 ms is worth 0.1 points → medium
1 ms is worth 0.02 points → large
1 ms is worth 0.0005 points → huge
```

## You have done this all along

"Error + λ × size of the weights" is an exchange rate between fitting and simplicity. Every λ picks one point on a front ([[Regularization as a Constraint]]). The best λ is not found by calculation, but by testing what you really want: errors on new data.

## The trap of adding up

A weighted sum has a blind spot. If the front bulges **inwards**, some points on it will never be chosen, whatever the weight:

```python
front = {"A": (0, 10), "B": (4, 4), "C": (10, 0)}          # two kinds of benefit, more is better
chosen = {max(front, key=lambda p: w / 100 * front[p][0] + (1 - w / 100) * front[p][1]) for w in range(101)}
print("chosen by some weight:", sorted(chosen))
print("best if the weaker of the two counts:", max(front, key=lambda p: min(front[p])))
```

```output
chosen by some weight: ['A', 'C']
best if the weaker of the two counts: B
```

B is the balanced choice, and nobody dominates it. Yet no weight picks it, because a mixture of A and C looks better on paper. If balance matters, use a limit, or judge by the **worse** of the two.

Scales are the second trap. Add seconds and percentages, and whichever has the larger numbers wins. Bring them to comparable sizes first.

## When the goals pull at the same weights

A network that learns two tasks has two losses. One step may help the first and harm the second. Their gradients then point in opposing directions. It helps to weigh the losses, to let the tasks share only some of the layers, or to remove from each gradient the part that works against the other.

## Who decides?

Some weights are choices about people. How many innocent people may be stopped for every criminal caught? That is such a front too ([[Thresholds, Costs and Trade-offs]]). Don't let such a number disappear in a line of code. Show the front to those who have to answer for it, and write down who chose, and why.

## Practise

<details><summary>A model is on the Pareto front. Does that make it a good choice?</summary>
Not necessarily. <em>huge</em> is on the front too. It only means that nothing beats it in everything.
</details>

<details><summary>You add a third goal, cost. What happens to the front?</summary>
It can only grow. A model that was dominated may turn out to be the cheapest.
</details>

## Key terms

* **Dominated:** worse or equal in every way than another candidate, and worse in at least one.
* **Pareto front:** the candidates that nothing dominates.
* **Exchange rate (weight):** how much of one goal you would give up for a unit of another.
