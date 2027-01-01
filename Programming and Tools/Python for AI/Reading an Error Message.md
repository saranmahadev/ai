An error message looks like an accusation in a foreign language. It is the most helpful text your computer ever shows you, if you read it from the **bottom up**.

**You need:** [[Writing Functions]].

## One message, taken apart

Here is a small program, `sales.py`. It prints the average for each region, and one region has no sales yet.

```python
def average(values):
    return sum(values) / len(values)

def report(groups):
    for name, values in groups.items():
        print(name, average(values))

try:
    report({"north": [4, 6], "south": []})
except ZeroDivisionError as error:                 # only so that this lesson can go on
    print("stopped:", error)
```

```output
north 5.0
stopped: division by zero
```

Without the `try`, Python stops and prints this:

```text
Traceback (most recent call last):
  File "sales.py", line 8, in <module>
    report({"north": [4, 6], "south": []})
  File "sales.py", line 6, in report
    print(name, average(values))
  File "sales.py", line 2, in average
    return sum(values) / len(values)
ZeroDivisionError: division by zero
```

1. **Last line first:** what went wrong. Something was divided by zero.
2. **The line above:** where it happened. `len(values)` must have been 0.
3. **Further up:** how we got there. `average` was called by `report`, which was called by the program.

So the fault *shows* in `average`. Its **cause** is the empty list for "south", two steps up. That is typical. Where the program stopped is where the trouble became impossible to ignore, not always where it began.

When the message runs through files you did not write, deep inside a library, look for the **last line that is yours**. The library is hardly ever wrong. Something you gave it was.

## The ones you will meet every week

```python
import numpy as np
attempts = {
    "a word for a number": lambda: "3" + 4,
    "a name that is not there": lambda: {"age": 41}["Age"],
    "one past the end": lambda: [10, 20, 30][3],
    "text that is not a number": lambda: float("12,5"),
    "shapes that do not fit": lambda: np.ones((3, 2)) @ np.ones((3, 2)),
    "a method of None": lambda: [3, 1, 2].sort().index(3),
}
for what, attempt in attempts.items():
    try:
        attempt()
    except Exception as error:
        print(f"{what}\n   {type(error).__name__}: {str(error)[:88]}")
```

```output
a word for a number
   TypeError: can only concatenate str (not "int") to str
a name that is not there
   KeyError: 'Age'
one past the end
   IndexError: list index out of range
text that is not a number
   ValueError: could not convert string to float: '12,5'
shapes that do not fit
   ValueError: matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n
a method of None
   AttributeError: 'NoneType' object has no attribute 'index'
```

Each message names the values involved, and that is usually enough. "`'Age'`" tells you the capital letter is the trouble. Two deserve a comment:

* **Shapes that do not fit** is the classic of machine learning. Print `X.shape` for everything in the failing line before you think any further.
* **`NoneType` has no attribute…** means that something you thought was a value is `None`. Here `.sort()` sorts in place and returns nothing. A function without a `return` does the same.

## When you are stuck

1. **Print the values** in the failing line: their type, shape, and first few entries. Most mysteries end here.
2. **Make it smaller.** Cut the data to three rows and remove code until the error disappears. What you removed last is involved.
3. **Search for the last line,** without your own file names.
4. **Explain it to somebody,** or to a rubber duck. Half the time you hear the mistake as you say it.

If you ask a person or a language model, give the **whole** message, the code, and what you expected.

## The errors that say nothing

A program that stops is the lucky case. Much worse is one that runs to the end and gives a wrong number: a column read in the wrong units, a test set mixed into the training set. No message will ever appear.

So make your program complain early. One line will do:

```python
def average(values):
    assert len(values) > 0, "average() of an empty list: is a group missing?"
    return sum(values) / len(values)

try:
    average([])
except AssertionError as error:
    print("AssertionError:", error)
```

```output
AssertionError: average() of an empty list: is a group missing?
```

It stops at the cause and says what to look for. [[Testing Your Code]] takes this further.

Do **not** do the opposite and wrap everything in `try: … except: pass`. That does not fix errors. It hides them until they are expensive.

## Practise

<details><summary>KeyError: 'price ' — what is probably wrong?</summary>
The space at the end of the name. Column names in files often carry stray spaces; strip them when loading.
</details>

<details><summary>The error is raised inside NumPy, twelve levels deep. Where do you look first?</summary>
At the last line in the traceback that belongs to your own code, and at the shapes and types of what it passed on.
</details>

## Key terms

* **Traceback:** the list of calls that led to an error, most recent last.
* **Assertion:** a check that stops the program when something you rely on is not true.
