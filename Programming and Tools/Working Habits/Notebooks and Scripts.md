A **notebook** lets you run a few lines, look at the result, and go on. It is the best place to explore data, and a treacherous place to keep results. The reason is that it remembers things you can no longer see.

**You need:** [[Writing Functions]] and [[Names and Values]].

## What a notebook is

A page made of **cells**. Each holds some code; you run it, and its output, tables and plots appear below. Jupyter is the common one (`pip install jupyterlab`, then `jupyter lab`), and there are versions that run in the browser with nothing to install.

Behind the page one Python program keeps running and **remembers every name you have created**. That is what makes it pleasant. You load a large file once, and then try twenty things with it.

## The trap

You run cells in any order you like. Here we imitate a notebook: three cells, and a program that remembers.

```python
cells = {1: "rate = 0.1", 2: "rate = rate * 2", 3: "print('training with rate', rate)"}

def run(order):
    memory = {}
    for n in order:
        exec(cells[n], memory)

print("top to bottom:");               run([1, 2, 3])
print("cell 2 run again by accident:"); run([1, 2, 2, 3])

print("cell 1 was deleted after running it:")
try:
    run([2, 3])                          # what a colleague gets on opening the file
except NameError as error:
    print("NameError:", error)
```

```output
top to bottom:
training with rate 0.2
cell 2 run again by accident:
training with rate 0.4
cell 1 was deleted after running it:
NameError: name 'rate' is not defined
```

The page looks **identical** in the first two cases and trains with different settings. In the third, everything still works for *you*, because your program remembers the deleted cell, and it fails for everybody else.

These are not rare. They are the normal condition of a notebook after an afternoon's work.

## One rule that fixes most of it

Before you believe a result, or share it: **restart and run all**. It is a single menu item. It throws away the memory and runs every cell from top to bottom. If the result survives, it is real.

Three more that help:

* Do not change a name in one cell that was made in another. `doubled = rate * 2` can be run ten times without harm.
* Put imports and settings in the first cell.
* If you have scrolled past the same cell a hundred times, turn it into a function.

## When to move out

Code that you trust belongs in a file:

```text
project/
├── explore.ipynb        looking around, plots, notes
├── prepare.py           functions that clean and split the data
├── train.py             run from the terminal: python train.py --rate 0.1
└── test_prepare.py      checks for prepare.py
```

The notebook then says `from prepare import clean`, and stays short. Move a piece when you **use it a second time**, when a result depends on it, or when it has to run without you, at night or on another machine.

| | Notebook | Script |
| --- | --- | --- |
| Looking at data, trying ideas | best | clumsy |
| Running the same way every time | only after a restart | yes |
| Reviewing changes, testing | poor | good |
| Running for hours on a server | awkward | natural |

## Files that grow

A notebook stores its outputs too. So a page with plots can be many megabytes, may contain customer data you displayed, and shows up in version control as a wall of noise. Clear the outputs before you share it.

## Practise

<details><summary>Your notebook gives 91% accuracy, and after a restart 84%. Which is right?</summary>
84%. The first depended on something left in memory, such as an old version of the data or a cell run twice.
</details>

<details><summary>Why is `x = x / 255` in a cell risky, and what is safer?</summary>
Running it twice divides twice. Write scaled = x / 255, which gives the same result however often it runs.
</details>

## Key terms

* **Cell:** a block of code in a notebook that runs on its own.
* **Kernel:** the running program that remembers a notebook's names.
