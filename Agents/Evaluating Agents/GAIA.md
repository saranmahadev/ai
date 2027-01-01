**GAIA** is a set of questions that an ordinary person finds easy and tedious, and that an AI can only answer by **doing** things: opening a file, searching, looking at a picture, adding up. It tests an assistant's whole chain of work with one short answer.

**You need:** [[Agent Benchmarks and Task Suites]].

*Last reviewed January 2027.*

## Turning the usual idea around

Most tests of AI go looking for harder and harder knowledge: graduate physics, olympiad mathematics. In 2023 a team from Meta, Hugging Face and AutoGPT went the other way ([Mialon and others](https://arxiv.org/abs/2311.12983)). Their questions need no special knowledge. They need **many small steps without a slip**, in the style of:

> In the attached spreadsheet, which shop sold the most in March, and how many kilometres is it from that city's main railway station?

You could do it in ten minutes. An assistant has to open the file, read the right column, search for the shop, find the station, and work out a distance.

When it was published, people answered 92% correctly and GPT-4 with plugins 15%. The same models were passing professional exams at the time. That gap was the point: knowing a lot and getting things done are different abilities.

## Why one short answer is clever

Judging a long piece of agent work is hard and expensive ([[Trajectory-Level Evaluation]]). GAIA avoids it. Each question has a single, brief, factual answer, so grading is a comparison of strings:

```python
def normal(s):
    s = s.strip().lower().replace(",", "").rstrip(".")
    for prefix in ("the ", "a ", "an "):
        s = s.removeprefix(prefix)
    return s

truth = "1,240"
for answer in ("1240", "1,240.", "about 1200", "The answer is 1240 units"):
    print(f"{answer!r:28} {'correct' if normal(answer) == normal(truth) else 'wrong'}")
```

```output
'1240'                       correct
'1,240.'                     correct
'about 1200'                 wrong
'The answer is 1240 units'   wrong
```

(A toy grader, in the spirit of the real one.) A lucky guess is nearly impossible, because the answer is a specific number or name at the end of a long path. The last line shows the price: a right answer in the wrong form scores zero, so agents must be told exactly how to reply.

## Three levels

| Level | Roughly |
| --- | --- |
| 1 | few steps, at most one tool |
| 2 | more steps, several tools combined |
| 3 | long sequences, any number of tools |

Look at the levels separately. Small error rates compound: an agent that gets each step right 95% of the time finishes a 5-step task 77% of the time and a 30-step task 21% of the time. A single average hides whether an agent fails at a **skill** or at **length**.

## What a score does not tell you

* **Nothing about side effects.** The questions are about finding out, not changing things. A careful agent and a reckless one can score the same.
* **Nothing about how.** A right answer by a strange route counts in full.
* **Less, as time passes.** The 466 questions are fixed, and 166 were released with answers for development. Those answers are on the internet, where an agent with a browser may find them. Results on the 300 held-back answers are worth more.

## When to look at it

For a **general research assistant**, one that searches, reads files and combines facts, it is close to the real job. For a coding agent or one that acts on a company's systems, other benchmarks fit better. In either case use it to shorten a list, then test on your own tasks ([[Build a Task Suite]]).

## Practise

<details><summary>Why are easy questions a good test for an AI that passes hard exams?</summary>
They separate knowledge from execution. The exam can be answered from memory; these need a sequence of correct actions.
</details>

<details><summary>An agent does well at level 1 and collapses at level 3. What would you look at?</summary>
Errors that add up over many steps: losing track of the goal, unchecked results, or a context that fills up. Its individual skills seem fine.
</details>

## Key terms

* **GAIA:** a benchmark of everyday, multi-step questions with short, checkable answers.
