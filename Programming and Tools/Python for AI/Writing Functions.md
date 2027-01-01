A function gives a piece of work a **name**. After that you can use it without thinking about how it works, check it once, and fix it in one place.

**You need:** [[Lists and Dictionaries]].

## From copied lines to a name

You want each column of a table on the same scale, from 0 to 1. You could write the same three lines for each column. By the fourth copy, one of them will contain the wrong column name, and it will take you an afternoon to find.

```python
def rescale(values):
    """Return the values moved and stretched to run from 0 to 1."""
    low, high = min(values), max(values)
    return [(v - low) / (high - low) for v in values]

print(rescale([150, 160, 200]))
print(rescale([2, 4, 3]))
```

```output
[0.0, 0.2, 1.0]
[0.0, 1.0, 0.5]
```

`values` is the function's own label for whatever you hand it. `return` gives the answer back. The line in triple quotes says what it is for, and `help(rescale)` will show it.

## Return, do not print

A very common early mistake:

```python
def average_wrong(values):
    print(sum(values) / len(values))

def average(values):
    return sum(values) / len(values)

result = average_wrong([1, 2, 6])
print("what you got back:", result)
print("twice the average:", 2 * average([1, 2, 6]))
```

```output
3.0
what you got back: None
twice the average: 6.0
```

The first shows the number to a person and hands nothing to the program: you get `None`. Nothing else can be built on it. Let functions return, and print only at the very end.

## Settings with defaults

```python
def train(steps=100, learning_rate=0.1):
    w = 0.0
    for _ in range(steps):
        w -= learning_rate * 2 * (w - 3)       # walk towards 3
    return round(w, 3)

print(train(), train(steps=5), train(learning_rate=0.01))
```

```output
3.0 2.017 2.602
```

Defaults let you write only what differs. Using the **names** when you call (`steps=5`) makes the call readable, and protects you when someone reorders the settings.

One trap: never use a list or dictionary as a default, as in `def add(x, seen=[])`. It is created once and shared by all calls, so it remembers things from last time. It is the two-labels problem from [[Names and Values]]. Write `seen=None` and make a new list inside.

## Keep what happens visible

A function is easiest to trust if its answer depends **only on what you pass in**, and if it changes nothing else. `rescale` is like that: same input, same output, always. One that reads a setting from somewhere else, or quietly alters your data, can surprise you from a distance.

You cannot always manage it, since a program must read files and draw random numbers. But keep such things at the edges, and the middle simple.

## How big should it be?

If you need the word "and" to say what it does ("loads the file and cleans it and trains"), it wants to be several functions. Aim for something that fits on the screen. And do not write one for a line that you use once: a name for everything is as tiring as a name for nothing.

## Practise

<details><summary>What does rescale([5, 5, 5]) do?</summary>
It stops with a division by zero, because the highest and lowest values are equal. Decide what you want in that case, such as returning zeros, and say so in the description.
</details>

<details><summary>Why is a function that returns a value easier to test than one that prints it?</summary>
A test can compare the returned value with the expected one. A printed value is gone by then.
</details>

## Key terms

* **Parameter:** a name for something a function is given.
* **Return value:** what a function hands back to its caller.
