In a table, learning about one situation changes nothing else. In a network, it changes **everything a little**. That is why networks can handle situations they have never seen, and why learning with them can blow up.

**You need:** [[Q-Learning]] and [[SARSA and the Cliff]].

## The gain

Suppose a robot learns that it is bad to be 20 cm from a wall at high speed. With a table, it must learn the same for 19 cm separately, and for 18. With a function such as

$$V(s) = w_1 \cdot \text{distance} + w_2 \cdot \text{speed} + \dots$$

one experience moves the weights, and **all similar situations** change with it. That is generalisation, and without it nothing larger than a board game would be possible.

## The price

Now the target for one situation is computed from the estimate for another, and both depend on the same weights. Move one, and the other moves as well. The learner is chasing its own tail.

Here is the smallest example there is. Two situations. The first is described by the number 1 and the second by the number 2, and there is a single weight w, so the estimates are w and 2w. From the first you always go to the second, and **no reward** is ever paid. The true values are 0.

```python
gamma, alpha = 0.95, 0.1

def train(visit_second, steps=60):
    w = 1.0
    history = []
    for t in range(steps):
        w += alpha * 1 * (0 + gamma * 2 * w - 1 * w)          # first situation: target is the estimate of the second
        if visit_second:
            w += alpha * 2 * (0 - 2 * w)                      # second situation: the episode ends there, worth 0
        if t + 1 in (1, 10, 30, 60):
            history.append(f"{t + 1}: {w:.2f}")
    return "   ".join(history)

print("learning only about the first:  ", train(False))
print("learning about both, in turn:   ", train(True))
```

```output
learning only about the first:   1: 1.09   10: 2.37   30: 13.27   60: 176.03
learning about both, in turn:    1: 0.65   10: 0.01   30: 0.00   60: 0.00
```

In the first line, w should go to 0 and instead **grows without limit**. Follow one step. The first situation is estimated at 1 and its target is 0.95 × 2 = 1.9. So raise w. That raises the second estimate too, and twice as fast. The target has run away again, and will always run faster than we follow.

In the second line we also learn about the second situation, where the truth (0) is seen directly, and everything settles.

## Three things that must not meet

Trouble needs all three of these together. Sutton and Barto call them the **deadly triad**:

1. **a function instead of a table,** so that estimates are tied together;
2. **bootstrapping,** targets made from estimates;
3. **off-policy data:** situations visited in other proportions than the behaviour we are learning about would visit them.

In the example, the third was our choice to look only at the first situation, although anyone who passes through it goes on to the second.

Take away any one and it is safe. But we want all three. Functions, because the world is large. Bootstrapping, because waiting for the end is slow and noisy. Off-policy data, because reusing old experience is so much cheaper than gathering new.

Much of deep reinforcement learning is the art of keeping the three together **without** an explosion. The next lesson shows the two devices that first did it.

## What it looks like in practice

* Estimated values climb far above anything that could be earned. This is the clearest sign. If rewards are at most 1 per step and γ = 0.99, no value can exceed 100. **Plot the average estimate,** and be suspicious long before that.
* Performance rises nicely and then collapses.
* One run in three fails, and the others look fine.

## Practise

<details><summary>In the example, why does a smaller step size not help?</summary>
It only makes the growth slower. Each step still raises the target by more than it closes the gap.
</details>

<details><summary>Rewards lie between 0 and 1, and γ = 0.9. A network reports a value of 37. What do you know?</summary>
It is wrong. The most that could be earned is 1 / (1 − 0.9) = 10. Learning is diverging.
</details>

## Key terms

* **Function approximation:** estimating values with a formula or network instead of a table.
* **Deadly triad:** function approximation, bootstrapping and off-policy learning together, which can diverge.
