**Training** adjusts a model's parameters using examples. **Inference** uses the finished model on new inputs. They have different costs, and a deployed model does not learn from being used unless someone trains it again.

**You need:** [[A Model Is a Function]].

## The training loop

1. **Predict** on the training examples with the current parameters.
2. **Measure the loss**: how wrong were the predictions?
3. **Adjust** each parameter a little in the direction that lowers the loss.
4. **Repeat.**

## One step by hand

Take the simplest possible case: one house, size 1 (in hundreds of m²), price 2 (in $100k), and a model `price = w × size` starting at `w = 0`.

* Prediction: 0 × 1 = 0. The error is 0 − 2 = −2, and the squared loss is 4.
* Try nudging `w`. The loss at `w` is (w − 2)², whose slope at 0 is 2 × (0 − 2) = **−4**. A negative slope means increasing `w` lowers the loss.
* Move against the slope, scaled by a small **learning rate** of 0.25: `w` = 0 − 0.25 × (−4) = **1**.
* New loss: (1 − 2)² = **1**. One step cut it from 4 to 1.

That is **gradient descent**. The slope comes from the derivative (see [[Derivatives]] and [[Optimization]]).

The learning rate matters. Too small and training crawls; too large and each step overshoots further than the last:

```python
def train(rate, steps=5):
    w, losses = 0.0, []
    for _ in range(steps):
        slope = 2 * (w - 2)
        w -= rate * slope
        losses.append(round((w - 2) ** 2, 3))
    return losses

for rate in (0.05, 0.25, 1.1):
    print(f"rate {rate:4}: {train(rate)}")
```

```output
rate 0.05: [3.24, 2.624, 2.126, 1.722, 1.395]
rate 0.25: [1.0, 0.25, 0.062, 0.016, 0.004]
rate  1.1: [5.76, 8.294, 11.944, 17.199, 24.767]
```

## Reading the three rates

At 0.05 the loss falls slowly, at 0.25 it quarters at each step, and at 1.1 it grows. The last overshoots: it jumps past the best value to a point farther away than where it started.

## Watch it happen

```bench
id: train-then-freeze
title: Training, then inference
fallback: A house-price line that starts untrained. Each step nudges its two numbers to reduce the average miss, and a chart shows the error falling. Freezing the model lets you click a new house size and see its prediction.
```

**Try this**

1. Press **Train 1 step** a few times, then **Play**. Watch the line and the error curve.
2. When does the error stop falling much?
3. Press **Freeze the model** and click different sizes. Does the line move?
4. **Reset** and freeze after one step. How good are the answers?

**What you should notice:** most of the improvement comes early, and learning happens only during training.

## The two phases side by side

|  | Training | Inference |
| --- | --- | --- |
| Purpose | set the parameters | use them |
| Needs | many examples, usually labelled | one new input |
| Parameters | change | frozen |
| Cost | heavy, done occasionally | light per use, but repeated endlessly |

A cheap step repeated millions of times can end up costing more than training did.

## Why a chatbot seems to remember

Within a conversation, earlier messages are sent in again as part of the input, so the model can use them. Its parameters have not changed. Some products also save notes and add them to later inputs. That is memory built around the model, not learning inside it.

## Now build one

[[Your First Model in Python]] puts the whole cycle together: data, a split, training, testing, saving and inference.

## Quick check

<details><summary>In the hand example, what is w after a second step?</summary>
Slope = 2 × (1 − 2) = −2, so w = 1 − 0.25 × (−2) = 1.5. The loss falls to 0.25.
</details>

<details><summary>A model trained last year is asked about an event from last week. What happens?</summary>
Its parameters hold nothing about it. Unless the information is supplied in the input, it can only guess.
</details>

## Key terms

* **Training:** adjusting parameters to lower the loss on examples.
* **Inference:** using a trained model on new inputs.
* **Gradient descent:** repeatedly moving parameters against the slope of the loss.
* **Learning rate:** how big a step each update takes.
