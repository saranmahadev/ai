Almost all data you handle comes in one of two shapes: **things in order**, or **things you look up by name**. Python has one tool for each, and choosing the right one makes a program both shorter and faster.

**You need:** [[Names and Values]].

## Lists: things in order

```python
scores = [71, 64, 90, 58, 83]
print(scores[0], scores[-1])              # counting starts at 0; -1 is the last
print(scores[1:3], scores[:2])            # from 1 up to, not including, 3
print(len(scores), sum(scores) / len(scores), max(scores))

passed = [s for s in scores if s >= 65]   # build a new list from an old one
print(passed)
```

```output
71 83
[64, 90] [71, 64]
5 73.2 90
[71, 90, 83]
```

Two things to get used to. Counting starts at **0**. And a slice stops **before** its second number, so `scores[1:3]` has two items. It feels odd for a week. Then you notice that `scores[:2]` and `scores[2:]` fit together with nothing missing or doubled, which is exactly how we split data into a part for training and a part for testing.

The last line is a **list comprehension**. Read it aloud: "s, for each s in scores, if s is at least 65".

## Dictionaries: things by name

```python
stock = {"pen": 120, "ruler": 15}
stock["eraser"] = 40                      # add
stock["pen"] -= 5                         # change
print(stock["pen"], stock.get("stapler", 0))
for item, count in stock.items():
    print(f"{item:8} {count}")
```

```output
115 0
pen      115
ruler    15
eraser   40
```

Asking for a name that is not there with `stock["stapler"]` stops the program. `.get(name, default)` gives you the default instead. Choose on purpose: if a missing name means something is wrong, you *want* the program to stop.

The commonest use in this curriculum is counting:

```python
text = "the cat saw the dog and the bird"
counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1
print(sorted(counts.items(), key=lambda pair: -pair[1])[:2])
```

```output
[('the', 3), ('cat', 1)]
```

With a few more lines this is a language model that knows how common each word is, and [[Deep Learning]] builds one much later.

## Why the choice matters

To find a name in a list, Python looks at the first item, then the second, and so on. A dictionary goes straight to it. Measure by counting steps:

```python
names = [f"user{i}" for i in range(100_000)]
steps = 0
for n in names:
    steps += 1
    if n == "user99999":
        break
print(f"in a list: {steps:,} comparisons")
print("in a dictionary or set: about 1, however many there are")
```

```output
in a list: 100,000 comparisons
in a dictionary or set: about 1, however many there are
```

For one look-up you will not notice. Inside a loop over another 100,000 names it is the difference between an instant and several minutes. If a program is strangely slow, look for `if x in some_list` inside a loop, and turn the list into a **set**, which is a dictionary with names only: `some_set = set(some_list)`.

## Loops with a number

`for i, s in enumerate(scores)` gives both the position and the item. `for a, b in zip(first, second)` walks through two lists side by side. With these two you rarely need to write `scores[i]`. Be careful with `zip`: if one list is shorter it stops there **without a word**. `zip(first, second, strict=True)` complains instead.

## Practise

<details><summary>What is scores[2:] for the list above, and how many items has it?</summary>
[90, 58, 83]: three items, from position 2 to the end.
</details>

<details><summary>You have a million emails and a list of 50,000 blocked senders. How do you store the senders?</summary>
As a set. Each email then needs one quick look-up, not up to 50,000 comparisons.
</details>

## Key terms

* **Index:** an item's position, counting from 0.
* **Dictionary:** a collection that finds values by name.
* **Set:** a collection of distinct items with fast membership tests.
