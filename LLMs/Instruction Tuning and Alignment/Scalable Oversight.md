Feedback training needs someone who can tell a good answer from a bad one. **Scalable oversight** asks what to do when the model's work is too long, too specialised or too good for that person to judge directly.

**You need:** [[Reinforcement Learning from Human Feedback (RLHF)]].

## The idea underneath

**Checking can be much easier than doing.** Nearly every method tries to turn "judge this whole thing" into "check this one small thing".

## Debate: make the other side find the flaw

A solver claims the total of a million numbers. You cannot add them up. A second system disputes it, and each must then say what the two **halves** add to. Whoever is wrong about the total must be wrong about at least one half, so you follow that half down until a single number remains, which you can read.

```python
import numpy as np
rng = np.random.default_rng(0)
numbers = rng.integers(0, 100, 1_000_000)

def judge(claimed_total, hidden_change):
    """A liar has secretly altered one number and reports sums consistent with that."""
    theirs = numbers.copy()
    theirs[123456] += hidden_change
    assert theirs.sum() == claimed_total
    lo, hi, checks = 0, len(numbers), 0
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if theirs[lo:mid].sum() != numbers[lo:mid].sum():     # the challenger disputes this half
            hi = mid
        else:
            lo = mid
        checks += 1
    ok = theirs[lo] == numbers[lo]                            # the judge reads ONE number
    return ("accept" if ok else "reject"), checks

print(judge(numbers.sum(), 0))
print(judge(numbers.sum() + 7, 7))
```

```output
('accept', 20)
('reject', 20)
```

Twenty exchanges and one reading catch a single altered number among a million. [Debate](https://arxiv.org/abs/1805.00899) proposes the same shape for arguments in words. Sums split cleanly and have a ground truth; many questions do not, and a judge can be persuaded by the more skilful arguer. That part is still an open research question.

## Spot checks

If you can fully check only some items, check a random sample. When a share p of the work is wrong and you check k random items, the chance of seeing at least one error is 1 − (1 − p)^k.

```python
for p in (0.10, 0.01, 0.001):
    need = next(k for k in range(1, 100000) if 1 - (1 - p)**k >= 0.95)
    print(f"{p:.1%} of items wrong: check {need:4} to have a 95% chance of catching one")
```

```output
10.0% of items wrong: check   29 to have a 95% chance of catching one
1.0% of items wrong: check  299 to have a 95% chance of catching one
0.1% of items wrong: check 2995 to have a 95% chance of catching one
```

Sampling handles frequent mistakes cheaply and **rare ones badly**. It also assumes the worker cannot tell which items will be checked.

## A weak supervisor and a strong student

What if the only labels come from someone less capable than the model? Here the "weak supervisor" labels wrongly in two different ways.

```python
def fit(X, y, steps=1500):
    w = np.zeros(X.shape[1])
    for _ in range(steps):
        w -= 0.3 * X.T @ (1 / (1 + np.exp(-X @ w)) - y) / len(y)
    return w

def make(n):
    a, b = rng.normal(size=(2, n))
    return np.stack([a, b, np.ones(n)], 1), (a + b > 0).astype(float)

X, truth = make(5000)
Xt, truth_t = make(20000)
random_mistakes = np.where(rng.random(5000) < 0.25, 1 - truth, truth)
biased_mistakes = (X[:, 0] + 0.2 * X[:, 1] > 0).astype(float)          # mostly ignores b

for name, labels in (("random mistakes", random_mistakes), ("systematic mistakes", biased_mistakes)):
    w = fit(X, labels)
    print(f"{name:20} supervisor {np.mean(labels == truth):.0%} right -> student {np.mean((Xt @ w > 0) == truth_t):.0%} right")
```

```output
random mistakes      supervisor 75% right -> student 98% right
systematic mistakes  supervisor 82% right -> student 82% right
```

## Reading the difference

With random mistakes the student **beats its teacher**: the errors cancel and the pattern survives. With a systematic blind spot the student learns the blind spot. This is why [weak-to-strong generalization](https://arxiv.org/abs/2312.09390) is encouraging but not a solution: it found strong models doing better than weak supervisors while remaining well short of their own potential.

## Other approaches

* **Assist the human:** in a [2022 study](https://arxiv.org/abs/2211.03540), people chatting with an unreliable model answered better than the model or the person alone.
* **Split the task** into pieces that can each be judged.
* **Automated checks** where they exist: tests, proofs, simulators.
* **Model critics** that point at suspected errors for a person to confirm ([[Constitutional AI and RLAIF]]).

## Practise

<details><summary>Why does the judge need to read only one number?</summary>
Each dispute halves where the disagreement can be, until one item is left.
</details>

<details><summary>Your reviewers all share the same misconception. Will adding more reviewers help?</summary>
No. That is a systematic error, which averaging does not remove.
</details>

## Key terms

* **Scalable oversight:** supervising work that the supervisor cannot fully judge directly.
* **Weak-to-strong generalization:** a strong model doing better than the weak labels it was trained on.
