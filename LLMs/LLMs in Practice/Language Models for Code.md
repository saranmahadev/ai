You type half a line, and the editor offers the rest. That sounds like ordinary text prediction. But the cursor is in the **middle** of a file. What comes after it matters as much as what came before. And code has something that prose lacks: you can run it, and see.

**You need:** [[Causal Language Modeling as a Pretraining Objective]] and [[Reasoning Models and Verifiable Rewards]].

## Filling the middle

A language model goes from left to right. It continues a text. How do you get it to fill a gap, when it can't look to the right?

With a rearrangement. Cut a training file at two random places into a beginning, a middle and an end. Then **move the middle to the back**, with marks in between:

```python
import random
random.seed(4)
code = "def area(r):\n    pi = 3.14159\n    return pi * r * r\n"
def rearrange(text):
    a, b = sorted(random.sample(range(len(text)), 2))
    return f"<PRE>{text[:a]}<SUF>{text[b:]}<MID>{text[a:b]}<END>"
print(rearrange(code))
```

```output
<PRE>def area(r):
  <SUF> = 3.14159
    return pi * r * r
<MID>  pi<END>
```

Now it's an ordinary text again, to be learned from left to right. But when the model comes to the last part, it has already seen the beginning **and** the end. It learns to fill gaps without any change to the network. And it gets no worse at ordinary continuation ([Bavarian and others, 2022](https://arxiv.org/abs/2207.14255)).

In the editor, what stands before the cursor goes into the first part, and what stands after it into the second.

`<END>` is just as important. The model has to learn when to **stop**, so that the piece joins up with what follows.

## Files have neighbours

A function calls another one that lives in a different file. Without that file, the model has to guess its name and its arguments, and guesses plausibly and wrongly. So files from one project are put together for training, in such an order that what is used comes before what uses it ([DeepSeek-Coder, 2024](https://arxiv.org/abs/2401.14196)). In use the same holds: give it the neighbours that matter.

## Code can be tested

For an essay there's no machine that says "right". For code there is. That changes everything:

* **For training.** Let the model try, run the tests, and reinforce what passes ([[Comparing Attempts with GRPO]]). No person has to judge. That is why code and mathematics have moved ahead fastest.
* **For data.** Generated exercises can be checked, and the wrong ones dropped.
* **For use.** Try, read the error message, correct. A model with a way of running code is far better than one without, as the [[Agents]] course shows.

What isn't tested isn't learned. Whether code is readable, safe or fast seldom comes up in tests. And a model that is rewarded for passing tests may also learn to **cheat** them, by returning just the expected values.

## What to watch for

* **Names that don't exist.** Models invent packages. Anyone can register such an invented name, and put harmful code there. Look up each new package before you install it.
* **Old habits.** A library has changed, and the model knows the version from its training data. Give it the current documentation.
* **Security holes.** Much public code is careless, and the model learned from it. A query glued together from text is a typical case ([[Asking a Database with SQL]]).
* **It looks right.** Generated code is tidy, with good names. Our eyes relax. Read it as you'd read code by a stranger.
* **Licences.** Long passages may come from a project whose terms you must respect.

## How they are measured

Small puzzles with tests were the first yardstick, and the best models now solve nearly all of them. Repairing real faults in real projects is a harder one. Neither tells you how much **time** you gain. In one careful experiment in 2025, experienced developers working on projects they knew well were **slower** with the tools of the day, and believed they had been faster. Others found clear gains, above all with unfamiliar code and for routine work. So measure your own team, and not how it feels.

## Practise

<details><summary>Why not simply train a second model that runs from right to left?</summary>
The two would have to agree in the middle, each without knowing the other's side. With the rearrangement, one model sees both sides at once.
</details>

<details><summary>The model suggests a whole function, and the next function in the file is exactly the same. What is missing?</summary>
It wasn't shown what comes after the cursor, or didn't take it into account.
</details>

## Key terms

* **Fill in the middle:** predicting a gap from what is before and after it, by moving the middle to the end in training.
* **Repository context:** the other files of a project that a piece of code depends on.
* **Invented package:** a library name that sounds right and doesn't exist.
