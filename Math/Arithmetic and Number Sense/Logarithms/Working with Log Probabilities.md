A model often needs the product of thousands of probabilities, a number far too small for a computer to hold. Adding **logarithms** of probabilities carries the same information without ever becoming tiny.

**You need:** [[Logarithms]].

## The problem

The chance of a sentence is, roughly, the chance of each word given the ones before, all multiplied together.

```python
import math
probs = [0.01] * 200                    # 200 words, each with probability 0.01

product = 1.0
for p in probs:
    product *= p
log_total = sum(math.log(p) for p in probs)

print("product:", product)
print("sum of logs:", round(log_total, 1), "= 10 **", round(log_total / math.log(10)))
```

```output
product: 0.0
sum of logs: -921.0 = 10 ** -400
```

The product **underflowed** to zero. The sum of logs is an ordinary number.

Because log is increasing, comparing sums of logs gives the same winner as comparing products. So a model can rank sentences without ever forming the products.

## Negative log-likelihood

The logs of probabilities are negative or zero, so people flip the sign: **negative log-likelihood**. Lower is better, and a perfect prediction (probability 1) costs 0.

```python
for p in (0.99, 0.5, 0.1, 0.001):
    print(f"probability {p:5} given to the right answer -> loss {-math.log(p):.3f}")
```

```output
probability  0.99 given to the right answer -> loss 0.010
probability   0.5 given to the right answer -> loss 0.693
probability   0.1 given to the right answer -> loss 2.303
probability 0.001 given to the right answer -> loss 6.908
```

Being confidently wrong is punished far more than being unsure. This is the heart of the cross-entropy loss that trains classifiers and language models. Averaging it over words and applying exp gives **perplexity**, a standard score for language models.

## Reading the losses

Giving the right answer 0.99 costs 0.010; giving it 0.001 costs 6.9, several hundred times more. A model trained on this learns to avoid being sure and wrong.

## Adding probabilities that are stored as logs

Sometimes you need log(a + b) knowing only log a and log b. Converting back would underflow. Factor out the larger one first; this is the **log-sum-exp** trick.

```python
def logsumexp(values):
    top = max(values)
    return top + math.log(sum(math.exp(v - top) for v in values))

logs = [-1000.0, -1001.0, -1002.0]
print("direct:", sum(math.exp(v) for v in logs))
print("log-sum-exp:", round(logsumexp(logs), 4))
```

```output
direct: 0.0
log-sum-exp: -999.5924
```

The same trick keeps [[Softmax and Cross-Entropy in Practice|softmax]] stable.

## Quick check

<details><summary>Two sentences have total log probabilities −42 and −45. Which does the model prefer, and by what factor?</summary>
The first. The difference is 3, so it is e³ ≈ 20 times as probable.
</details>

## Key terms

* **Underflow:** a number too small to store, rounded to zero.
* **Negative log-likelihood:** minus the log of the probability given to what happened.
* **Log-sum-exp:** computing the log of a sum of exponentials without leaving log scale.
