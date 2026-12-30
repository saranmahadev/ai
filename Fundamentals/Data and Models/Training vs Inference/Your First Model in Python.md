This lesson builds a complete, if tiny, machine learning project in plain Python: make data, set some aside, train, compare with a simple baseline, save the result and use it. Every larger project has these same steps.

**You need:** [[Training vs Inference]] and [[Features and Labels]].

Run each block in order. You can paste them into one file.

## 1. The data

Real data comes from somewhere messy. To check that learning works, start with data whose rule you know: price is about 2.2 × size + 40, plus noise.

```python
import random
random.seed(7)

houses = []
for _ in range(40):
    size = random.uniform(40, 150)
    price = 2.2 * size + 40 + random.gauss(0, 15)
    houses.append((size, price))

print(len(houses), "houses; first:", tuple(round(v) for v in houses[0]))
```

```output
40 houses; first: (76, 219)
```

## 2. Hold some back

The question is never "how well does it fit what it saw?" but "how well does it do on something new?" So set aside a **test set** and do not look at it while training.

```python
train_set, test_set = houses[:30], houses[30:]
print(len(train_set), "to learn from,", len(test_set), "to test on")
```

```output
30 to learn from, 10 to test on
```

## 3. A baseline

Before training anything, ask what a model that ignores the input would score: always guess the average training price.

```python
def average_miss(predict, data):
    return sum(abs(predict(size) - price) for size, price in data) / len(data)

mean_price = sum(p for _, p in train_set) / len(train_set)
print(f"baseline misses by {average_miss(lambda size: mean_price, test_set):.1f} thousand")
```

```output
baseline misses by 50.6 thousand
```

Any model worth keeping must beat this.

## 4. Train

Gradient descent behaves best when inputs are small numbers centred on zero, so first **standardise** size: subtract the mean and divide by the spread. The mean and spread come from the training data only.

```python
sizes = [s for s, _ in train_set]
mean = sum(sizes) / len(sizes)
spread = (sum((s - mean) ** 2 for s in sizes) / len(sizes)) ** 0.5

w, b, rate = 0.0, 0.0, 0.1
for step in range(1, 101):
    grad_w = grad_b = 0.0
    for size, price in train_set:
        x = (size - mean) / spread
        error = w * x + b - price
        grad_w += 2 * error * x / len(train_set)
        grad_b += 2 * error / len(train_set)
    w -= rate * grad_w
    b -= rate * grad_b
    if step in (1, 10, 30, 100):
        loss = sum((w * (s - mean) / spread + b - p) ** 2 for s, p in train_set) / len(train_set)
        print(f"step {step:3}: mean squared error {loss:9.1f}")
```

```output
step   1: mean squared error   37092.0
step  10: mean squared error     868.2
step  30: mean squared error     203.8
step 100: mean squared error     203.7
```

The error falls fast and then levels off. It does not reach zero, because the noise in the prices cannot be predicted from size.

## 5. Test

```python
def model(size):
    return w * (size - mean) / spread + b

print(f"training miss: {average_miss(model, train_set):.1f}")
print(f"test miss:     {average_miss(model, test_set):.1f}")
print(f"learned rule:  price = {w / spread:.2f} x size + {b - w * mean / spread:.1f}")
```

```output
training miss: 11.3
test miss:     11.2
learned rule:  price = 2.24 x size + 37.9
```

It beats the baseline by a wide margin, the training and test misses are of similar size, and the learned rule is close to the one that made the data.

## What each comparison tells you

Three numbers answer three questions. The baseline says whether size carries any information. Training error says how well the line fits. The gap between training and test error says whether that fit carries over.

## 6. Save it, then use it

A trained model is just its numbers, including the ones used to prepare the input.

```python
import json
saved = json.dumps({"w": w, "b": b, "mean": mean, "spread": spread})

def load(text):
    p = json.loads(text)
    return lambda size: p["w"] * (size - p["mean"]) / p["spread"] + p["b"]

served = load(saved)
for size in (90, 500):
    note = "" if min(sizes) <= size <= max(sizes) else "  <- outside anything it has seen"
    print(f"{size} m2: {served(size):.0f} thousand{note}")
```

```output
90 m2: 240 thousand
500 m2: 1159 thousand  <- outside anything it has seen
```

The model answers for 500 m² as readily as for 90 m². Nothing in it says "I have never seen a house that big". Checking inputs is your job.

## Try it yourself

1. Set the noise in step 1 to 60. What happens to the test miss, and can training fix it?
2. Change `rate` to 1.5. What happens to the error, and why?
3. Train on only 3 houses. Compare the training and test misses.

<details><summary>What should the third experiment show?</summary>
With very few examples the line can fit them closely while missing new houses by much more, and the result depends heavily on which three you picked. A big gap between training and test error is the usual sign of too little data for the model.
</details>

## Key terms

* **Test set:** examples kept aside to judge the model on data it never learned from.
* **Baseline:** a deliberately simple method that a model has to beat.
* **Standardise:** rescale a feature to have mean 0 and spread 1.
