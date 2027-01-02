Here you write a spam filter by hand, then let a program learn one from twelve messages, and compare them on messages neither has seen. It is small enough to read every number, and it shows both why learning works and how it fails.

**You need:** [[Rules vs Learning]]. You should be able to read simple Python; run each block in order, in one file.

## The data and the rule

Each message is paired with a label: 1 for spam, 0 for normal. We keep six messages aside as a **test set** that nothing learns from.

```python
train = [
    ("win a free prize now", 1), ("free money claim your prize", 1),
    ("cheap loans apply now", 1), ("you win cash click now", 1),
    ("claim your free holiday", 1), ("cheap pills online now", 1),
    ("are you free for lunch", 0), ("meeting moved to monday", 0),
    ("your report is ready", 0), ("lunch on monday then", 0),
    ("can you review my report", 0), ("notes from the meeting", 0),
]
test = [
    ("claim cash now", 1), ("cheap holiday click here", 1), ("apply for money online", 1),
    ("free on monday for a meeting", 0), ("your lunch notes", 0), ("review the report now please", 0),
]

def rules(text):
    return 1 if "free" in text.split() or "prize" in text.split() else 0

def accuracy(predict, data):
    return sum(predict(t) == y for t, y in data) / len(data)

print(f"rules    train {accuracy(rules, train):.2f}   test {accuracy(rules, test):.2f}")
```

```output
rules    train 0.67   test 0.33
```

Our rule, "free or prize means spam", is wrong for a third of the training messages and two thirds of the test ones. "Are you free for lunch" is caught; "claim cash now" gets through.

## Learning the weights instead

Now give every word a **weight**. A message's score is the sum of its words' weights plus a constant called the **bias**, and a positive score means spam. We start with every weight at zero and go through the examples. Each time the program is wrong, it nudges the weights of that message's words towards the right answer.

```python
weights, bias = {}, 0.0

def score(text):
    return bias + sum(weights.get(w, 0.0) for w in text.split())

def learned(text):
    return 1 if score(text) > 0 else 0

for epoch in range(1, 21):
    mistakes = 0
    for text, label in train:
        if learned(text) != label:
            step = 1 if label == 1 else -1      # push the score towards the right answer
            for w in text.split():
                weights[w] = weights.get(w, 0.0) + step
            bias += step
            mistakes += 1
    print(f"pass {epoch}: {mistakes} mistakes")
    if mistakes == 0:
        break

print(f"learned  train {accuracy(learned, train):.2f}   test {accuracy(learned, test):.2f}")
```

```output
pass 1: 2 mistakes
pass 2: 3 mistakes
pass 3: 1 mistakes
pass 4: 0 mistakes
learned  train 1.00   test 0.67
```

Nobody said which words matter. After four passes the filter makes no mistakes on the training messages, and it does twice as well as the rule on unseen ones. This update method is called the **perceptron**, one of the oldest learning algorithms, and the [[Machine Learning]] course returns to it.

## Why nudging works

Suppose a spam message scores below zero. Adding a little to each of its words raises that message's score, so next time it is more likely to be caught. A wrongly flagged message gets the opposite push. Words that appear on both sides are pulled both ways and end near zero.

## Reading what it learned

```python
ranked = sorted(weights, key=lambda w: (-weights[w], w))
print("most spam-like:", [(w, weights[w]) for w in ranked[:4]])
print("most normal:   ", [(w, weights[w]) for w in ranked[-4:]])
print("bias:", bias)
for text, label in test:
    if learned(text) != label:
        print("wrong:", repr(text), "score", score(text))
```

```output
most spam-like: [('now', 2.0), ('a', 1.0), ('apply', 1.0), ('cheap', 1.0)]
most normal:    [('ready', -1.0), ('report', -1.0), ('to', -1.0), ('you', -1.0)]
bias: 0.0
wrong: 'apply for money online' score 0.0
wrong: 'review the report now please' score 1.0
```

Three lessons sit in this small output, and they return in every course.

* **It learned an accident.** The word "a" counts towards spam. That is a fact about these twelve messages, not about spam.
* **Words it never used to correct itself stay at zero,** and words it never saw contribute nothing. "Apply for money online" scores exactly 0.0.
* **100% on training data and 67% on new data are different claims.** Only the second tells you how the filter will behave. This gap is the subject of [[Generalization]].

## Try it yourself

<details><summary>Add three normal messages containing "now" to the training set. What do you expect to happen to the weight of "now", and why?</summary>
It should fall. Messages containing "now" that are not spam cause corrections that subtract from its weight, so it stops being strong evidence.
</details>

<details><summary>Why would testing on the training messages give a misleading picture?</summary>
The weights were adjusted until those messages came out right, so scoring well on them shows the filter has fitted them, not that it will handle new ones.
</details>
