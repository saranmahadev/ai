You change a setting and the score goes from 140 to 180. Improvement, or luck? In reinforcement learning the two look alike, more than anywhere else in machine learning. This lesson is about telling them apart.

**You need:** [[Proximal Policy Optimisation]] and [[Bootstrap and Resampling]].

## Same program, other luck

In supervised learning, a run with a different random seed gives nearly the same result. Here chance decides what the agent meets early on, that decides how it behaves, and that decides what it meets next. Small differences at the start grow.

Imagine a method whose runs succeed (around 190) two times in three, and otherwise get stuck (around 60). That is not unusual. Two teams compare "method A" with "method B". In truth A and B are **the same method**.

```python
import numpy as np
r = np.random.default_rng(0)

def runs(n):
    good = r.random(n) < 2 / 3
    return np.where(good, r.normal(190, 8, n), r.normal(60, 15, n))

print("runs each   a gap of 30 points or more between two identical methods")
for n in (1, 3, 5, 10, 30):
    gaps = np.array([abs(runs(n).mean() - runs(n).mean()) for _ in range(5000)])
    print(f"{n:9} {np.mean(gaps >= 30):12.0%}")

best_of = np.mean([runs(5).max() for _ in range(5000)])
print(f"\naverage of all runs {np.mean(runs(100000)):.0f}, but 'the best of 5 runs' averages {best_of:.0f}")
```

```output
runs each   a gap of 30 points or more between two identical methods
        1          48%
        3          64%
        5          42%
       10          27%
       30           6%

average of all runs 147, but 'the best of 5 runs' averages 197
```

With three runs each, two **identical** methods differ by 30 points or more over half the time. You could write two papers, one for each direction.

And "the best of five" always looks splendid. It describes luck, and not the method.

This is not a made-up worry. In 2017 [Henderson and others](https://arxiv.org/abs/1709.06560) took one algorithm with one set of settings, made ten runs, and split them into two groups of five. The two average curves looked like two different algorithms.

## How to compare honestly

* **At least ten runs** of each, better more. If that is too expensive, take a smaller problem. Ten runs on an easy task tell you more than two on a hard one.
* **Show every run,** not only the mean. The mean of 190 and 60 is 125, a score that **no** run had.
* **Give a range.** Bootstrap the runs ([[Bootstrap and Resampling]]) and show the interval for the mean or, better here, for the middle half of the runs.
* **Same effort for both.** If you tuned your method for a week and the other not at all, you have measured the week.
* **Decide beforehand** how long to train and what to report.

## The quantities to watch

A falling loss means little here, since the target moves. Watch instead:

| Watch | What it tells you |
| --- | --- |
| reward per episode, smoothed, and its spread | is it learning, and how steadily? |
| predicted value against what was really earned | are the estimates running away? |
| how undecided the policy still is | has it stopped exploring too early? |
| length of episodes | is it ending them early, or dragging them out, to collect reward? |
| a **film** of the behaviour | is it doing the job at all? |

The last finds more mistakes than all the others.

## When nothing is learned

Work from simple to hard, and do not start by changing the algorithm.

1. Does a **random** policy score as you would expect? Does a simple rule written by hand score better? If not, the problem or the reward is at fault.
2. Does your program solve a **tiny** version: a short corridor, two actions?
3. Does a **tested library** solve your problem? If yes, the mistake is in your code. If no, it is in the problem.
4. Is the information needed for a good decision in what the agent can **see**? The speed cannot be read from a single picture.
5. Only then look at the settings, the learning rate first.

## Do you need it at all?

It is worth saying at the end of a course about it. Reinforcement learning is expensive, unsteady and hard to check. If each decision stands alone, a [[Bandits and Exploration|bandit]] will do. If you have examples of good decisions, imitate them. If the rules are known, plan. Keep it for problems in which **early decisions shape later ones**, trying is possible, and nobody can show how it is done. There, nothing else will do.

## Practise

<details><summary>A paper reports the average of the top 3 of 10 runs. What is wrong with that?</summary>
It measures the lucky end. Whoever uses the method gets a typical run, not one of the best three.
</details>

<details><summary>The reward doubles overnight, and episodes have become ten times longer. What do you do first?</summary>
Watch a recording. The agent may have found a way to collect reward without finishing the task.
</details>

## Key terms

* **Seed:** the number that fixes all the chance in a run.
* **Variance between runs:** how much results differ when only the seed changes.
