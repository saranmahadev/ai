Most tests ask what a model **knows**. ARC-AGI asks whether it can work out something **new**: small coloured puzzles, each with its own rule, that a person solves from a few examples and that no amount of reading prepares you for.

**You need:** [[Benchmark Suites (MMLU, HELM, BIG-bench)]] and [[Benchmark Contamination and Leakage]].

*Last reviewed January 2027.*

## Skill is not intelligence

In 2019 François Chollet [made an argument](https://arxiv.org/abs/1911.01547) about how we measure AI. A chess program beats every human and can do nothing else. It was *given* its skill, by its makers' effort or by endless practice. Scores like that can be **bought** with more data.

Intelligence, he argued, is rather how **efficiently** you gain a new skill, from little experience. To measure that, each question must be unlike the others, and must need only what every child knows: objects, counting, shapes, inside and outside.

## Try one

Here are two examples of a rule, and then a question.

```python
def show(*grids):
    for rows in zip(*grids):
        print("     ".join(" ".join(".#o"[c] for c in row) for row in rows))
    print()

examples = [([[1, 0, 0], [0, 0, 0], [0, 0, 0]], [[1, 0, 1], [0, 0, 0], [0, 0, 0]]),
            ([[0, 0, 0], [2, 1, 0], [0, 0, 0]], [[0, 0, 0], [2, 1, 2], [0, 0, 0]])]
question = [[2, 0, 0], [0, 0, 0], [1, 1, 0]]

for before, after in examples:
    show(before, after)
print("and this one?"); show(question)

rules = {"copy left half to the right": lambda g: [[r[0], r[1], r[0]] for r in g],
         "flip upside down": lambda g: g[::-1],
         "turn a quarter": lambda g: [list(r) for r in zip(*g[::-1])]}
for name, rule in rules.items():
    print(f"{name:28} fits {sum(rule(a) == b for a, b in examples)} of {len(examples)} examples")
```

```output
# . .     # . #
. . .     . . .
. . .     . . .

. . .     . . .
o # .     o # o
. . .     . . .

and this one?
o . .
. . .
# # .

copy left half to the right  fits 2 of 2 examples
flip upside down             fits 0 of 2 examples
turn a quarter               fits 0 of 2 examples
```

You saw it at once: the left side is mirrored on the right. The program could check that rule only because we had put it in the list. The difficulty is not in testing a rule. It is in **thinking of it**, when the number of possible rules has no end.

## Three rounds

| Version | What is new | What happened |
| --- | --- | --- |
| ARC-AGI-1 (2019) | puzzles as above | resisted language models for five years, then fell to reasoning models from late 2024, at first at great expense per puzzle |
| [ARC-AGI-2](https://arxiv.org/abs/2505.11831) (2025) | harder puzzles, tested on people, with the **cost** reported beside the score | scores rose quickly within a year |
| [ARC-AGI-3](https://arxiv.org/abs/2603.24621) (March 2026) | small games without instructions; you must find out the goal by playing | people solve all of them; leading models began below 1% |

The last changes what is being asked. Nobody tells you the rules or even what winning is. You have to explore, form a guess, test it, and plan. The score counts how **few** actions you need compared with people.

## Read the latest result with care

Later in 2026 ARC Prize [reported](https://arcprize.org/blog/astra) GPT-6 Astra at 62.7% with its standard setup, and at 99.9% with one that used the provider's own surrounding software. Same model, same games. The program **around** the model made 37 points of difference, and the organisers said they would list the two separately.

So "which model is best at this?" is no longer a complete question. Ask: with what around it, and at what cost?

## What it does and does not tell you

* A high score shows that a system can work out unfamiliar rules in **this kind of world**. That is a real ability, and a narrow window on it.
* It does not mean general intelligence has arrived. The name is a hope, not a certificate. Its makers say so, and plan the next version each time one falls.
* A low score does not make a model useless. Few jobs consist of coloured grids.

There is a pattern worth noticing. Each version held out until people aimed at it, and then fell within a year or two. That says something about progress, and also something about **targets**: once a test matters, effort flows to passing it ([[Leaderboards and Their Limits]]).

## Practise

<details><summary>Why are the puzzles kept so simple that a child can do them?</summary>
So that failing cannot be put down to missing knowledge. Only the ability to find a new rule is tested.
</details>

<details><summary>A system solves 90% by trying a million programs per puzzle. Has it met the aim of the test?</summary>
Only partly. The aim is to learn a new skill efficiently. This is why cost and the number of actions are now reported too.
</details>

## Key terms

* **Fluid intelligence:** solving new problems without relying on stored knowledge.
* **Skill-acquisition efficiency:** how much experience is needed to become good at something new.
