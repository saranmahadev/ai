In Python, `a = 5` does not put 5 into a box called `a`. It sticks the **label** `a` on the value 5. The difference seems pedantic, until two labels end up on the same thing.

**You need:** nothing beyond a computer. [[Learning a Spam Filter in Python]] shows what the language looks like in use.

## Running Python

Install it from [python.org](https://www.python.org/downloads/), open a terminal and type `python3`. You get a prompt at which each line runs at once. To keep a program, save it in a file such as `try.py` and run `python3 try.py`.

Every code block in this curriculum can be pasted into such a file. Under it you see what it prints.

## Values have types

```python
price = 499.0
count = 3
name = "notebook"
in_stock = True

print(type(price).__name__, type(count).__name__, type(name).__name__, type(in_stock).__name__)
print(price * count)
print(name * count)
print(f"{count} x {name} = {price * count:.2f}")
```

```output
float int str bool
1497.0
notebooknotebooknotebook
3 x notebook = 1497.00
```

`*` multiplied a number and repeated a text: what an operation does depends on the types. The last line is an **f-string**. Whatever stands in braces is worked out and placed in the text, and `:.2f` asks for two decimals. You will see it in nearly every lesson.

Numbers read from a file or typed by a person arrive as **text**. `"3" + "4"` is `"34"`. Convert them first with `int("3")` or `float("3.5")`.

## Two labels, one list

Now the part that surprises everyone:

```python
monday = [3, 5, 8]
tuesday = monday                      # a second label on the SAME list
tuesday.append(13)
print("monday: ", monday)

wednesday = monday.copy()             # a new list with the same contents
wednesday.append(99)
print("monday: ", monday)
print("wednesday:", wednesday)
```

```output
monday:  [3, 5, 8, 13]
monday:  [3, 5, 8, 13]
wednesday: [3, 5, 8, 13, 99]
```

Nobody touched `monday`, and it changed. `tuesday = monday` did not copy anything. It put a second label on one list. To get a separate one you must ask for a copy.

With numbers and text you never notice, because those cannot be changed in place. `x = x + 1` makes a new number and moves the label. Lists, dictionaries and arrays **can** be changed in place, so for them it matters.

## Where this bites in AI

* You keep "the best model so far" with `best = weights`, go on training, and find that the best model changed along with everything else. You needed `best = weights.copy()`.
* You clean a data set inside a function, and the original outside has been altered as well.

When a value changes and you cannot see who changed it, look for a second label.

## Names that help

`x1` and `tmp2` cost nothing to type and a great deal to read. `learning_rate` tells you what it is. Short names are fine where mathematics uses them (`X` for the data, `y` for the answers, `n` for how many), because readers know them.

## Practise

<details><summary>After a = [1, 2]; b = a; b = b + [3], what is a?</summary>
Still [1, 2]. `b + [3]` builds a new list and moves the label b to it. Only changing in place, such as `b.append(3)`, would have affected a.
</details>

<details><summary>A form sends the age "42". Why does age + 1 fail?</summary>
It is text. Python refuses to add a number to text. Write int(age) + 1.
</details>

## Key terms

* **Variable:** a name attached to a value.
* **Mutable:** able to be changed in place, like a list.
