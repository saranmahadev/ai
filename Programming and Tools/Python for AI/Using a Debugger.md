The error message tells you where the program fell over. It does not tell you how it got there. A **debugger** stops the program at a line you choose, and lets you look at every value while it is still standing.

**You need:** [[Reading an Error Message]].

## First, print with a purpose

Most mistakes give way to one well-placed `print`. Python has a form made for it: an equals sign inside the braces shows the expression **and** its value.

```python
prices = ["12", "7", "30"]
total = 0
for p in prices:
    total = total + int(p[0])
    print(f"{p=}  {int(p[0])=}  {total=}")
```

```output
p='12'  int(p[0])=1  total=1
p='7'  int(p[0])=7  total=8
p='30'  int(p[0])=3  total=11
```

One look at the first row is enough. The price is "12" and the number added is 1, because `p[0]` takes the first **character**.

## Stop and look around

When you don't know what to print, stop the program instead. Put `breakpoint()` on the line where things start to smell, and run the file:

```python no-run
def average(rows):
    total = sum(r["score"] for r in rows)
    breakpoint()
    return total / len(rows)
```

The program halts there and shows a prompt, `(Pdb)`. Type any expression and it is worked out with the values of that moment.

| Type | To |
| --- | --- |
| `p rows[:2]` | print a value |
| `n` | run the next line |
| `s` | step **into** the function being called |
| `c` | continue until the next stop |
| `u`, `d` | go up to the caller, or back down |
| `q` | quit |

Editors such as VS Code and Jupyter do the same with a click beside the line, and show all the variables in a panel.

## After the crash

You need not know in advance where it will fail. Start the program like this, and it stops at the scene of the crash with everything in place:

```bash
python -m pdb -c continue train.py
```

In a notebook, run the cell, and then type `%debug` in the next one.

This is precious when the failure comes after an hour of training. You can look at the one bad batch, and need not run the hour again.

## Halve the search

A long chain of steps gives a wrong result, without any error. Don't start at the top. Look at the value in the **middle**.

Is it still right? Then the fault is in the second half. Is it already wrong? Then it is in the first. Look at the middle of that half next.

```python
def steps():
    yield "load", 1000
    yield "remove duplicates", 940
    yield "join customers", 2110
    yield "filter dates", 1650
    yield "average", 1650

history = list(steps())
low, high, looks = 0, len(history) - 1, 0
while low < high:
    mid = (low + high) // 2
    looks += 1
    fine = history[mid][1] <= 1000          # rows can only get fewer, so more than 1000 is already wrong
    low, high = (mid + 1, high) if fine else (low, mid)
print(f"first wrong step: {history[low][0]} (found in {looks} looks)")
```

```output
first wrong step: join customers (found in 2 looks)
```

Two looks for five steps, and ten for a thousand. The same idea finds the change that broke a project: `git bisect` walks through your [[Version Control with Git|history]] by halving.

## Make it small

The best tool comes before the debugger. Cut the input down until the fault only just remains: three rows in place of a million. Often the cause is plain to see before you have finished. If it isn't, you have something you can step through in a minute, and can show to someone else.

## What goes wrong

* **Changing three things at once.** If it then works, you don't know why. Change one, and look.
* **Left-behind stops.** A forgotten `breakpoint()` makes a program on a server wait for ever for someone to type.
* **Code that runs in parallel.** Several workers stopping at the same prompt is chaos. Set the number of workers to 0 or 1 first.

## Practise

<details><summary>A program prints nothing and never ends. How can a debugger help?</summary>
Press Ctrl+C while it runs under <code>pdb</code>. It stops where it is, which is usually inside the endless loop, and you can look at why the condition never becomes false.
</details>

## Key terms

* **Breakpoint:** a place where the program stops so that you can look at it.
* **Stepping:** running a program one line at a time.
* **Bisection:** finding the first wrong step by checking the middle again and again.
