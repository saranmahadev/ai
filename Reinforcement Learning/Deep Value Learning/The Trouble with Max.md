Ask ten people to guess a length, and take the **highest** guess. It will be too high, though no single person was biased. Q-learning takes a maximum at every step, and for that reason thinks too well of the world.

**You need:** [[Deep Q-Networks]] and [[Expectation]].

## The best of many guesses

Suppose all the actions are worth exactly 0. Our estimates are off by a random amount, sometimes up and sometimes down. What is the largest of them?

```python
import numpy as np
r = np.random.default_rng(0)
print("actions   the highest estimate   a second opinion on that action")
for actions in (2, 10, 50):
    first = r.normal(0, 1, (20000, actions))              # honest estimates of a true value of 0
    second = r.normal(0, 1, (20000, actions))             # independent estimates of the same things
    chosen = first.argmax(1)
    print(f"{actions:7} {first.max(1).mean():22.2f} {second[np.arange(20000), chosen].mean():33.2f}")
```

```output
actions   the highest estimate   a second opinion on that action
      2                   0.57                             -0.00
     10                   1.54                             -0.01
     50                   2.25                             -0.01
```

The more actions there are, the worse it gets. Nobody lied. Choosing the highest means choosing the one whose error happened to be **upwards**.

You know this from life. The winning bid at an auction is often too high, and the best of forty experiments looks better than it is ([[Comparing Models Honestly]]).

## Why it matters so much here

In ordinary statistics this is a small embarrassment. In Q-learning the highest estimate becomes the **target** for the situation before, whose highest estimate becomes the target for the one before that. The error is passed back and grows along the way.

If all actions were overrated equally, no harm would be done: the best would still be the best. But errors are largest where the agent has been least. So it is drawn to actions it knows **little** about and believes them to be excellent.

## Ask someone else

The last column holds the remedy. Let one set of estimates **choose** the action, and another, independent one say **how good** it is. The second has no reason to be high just there, and the average is right.

Deep Q-networks already have a second network: the frozen copy. So:

* before: the copy chooses the best action *and* values it;
* **double** version: the current network chooses, the copy values.

$$\text{target} = r + \gamma\, Q_{\text{copy}}\big(s',\ \arg\max_a Q_{\text{now}}(s', a)\big)$$

The two are not fully independent, as one is an older version of the other, so the bias shrinks without vanishing. It changes one line of code and costs nothing. [Van Hasselt and others](https://arxiv.org/abs/1509.06461) (2015) measured real overestimation in Atari games and showed that removing it improved play.

Another remedy is to train two networks and use the **smaller** of their two opinions. That errs on the low side, which is the safer side: an underrated action is simply not chosen, while an overrated one is sought out. Most methods for [[Continuous Actions]] do this.

## How to see it

Plot two curves during training: the value the network **predicts** at the start of an episode, and the discounted reward **actually collected**. If the first runs far above the second, you have this problem, or the more serious one of [[From Tables to Networks|divergence]].

## Practise

<details><summary>You test 100 advertisements on few people each and pick the one with the best result. What will happen when you run it widely?</summary>
It will most likely do worse than in the test. Part of its lead was luck. Test the winner again on new people before you believe the number.
</details>

<details><summary>Why is underestimating an action less harmful than overestimating it?</summary>
An overrated action is chosen again and again. An underrated one is left alone, at the cost of missing something at times.
</details>

## Key terms

* **Maximisation bias:** the maximum of noisy estimates being too high on average.
* **Double Q-learning:** choosing an action with one estimate and valuing it with another.
