You change a word in the prompt. It seems better. You change another. After two weeks you have a prompt with fourteen "IMPORTANT" in it, and nobody dares to touch it. Trying out wordings and measuring them is work for a machine, **if** you can tell it what good means.

**You need:** [[Learning from Feedback Without Weight Updates]] and [[Evaluating Prompts]].

## Three things, then a loop

You need a **task** with a prompt, 50 to 200 **examples**, and a **score** that a program can compute. Then:

1. Run the prompt on some examples. Collect the mistakes.
2. Show a model the prompt **and the mistakes**, and ask: what rule is missing here? Write a better version.
3. Test old and new on other examples. Keep the better one.
4. Again.

The second step is the heart of it. A mere score says "62%". A mistake with a reason says "it gives the date as month/day, and we want day/month". From this you can learn something. Methods that work with such written feedback get far with a few hundred runs, where reinforcement learning needs many thousands ([GEPA, 2025](https://arxiv.org/abs/2507.19457)).

Besides the wording, the **examples** in the prompt can be chosen as well. That often brings more. Try out which three of your hundred solved cases help most as models. Tools such as DSPy ([2023](https://arxiv.org/abs/2310.03714)) do both, for a whole chain of prompts at once.

## The trap: winning by luck

Try fifty versions on twenty examples, and take the best. Its score is superb. And it's largely luck:

```python
import numpy as np
rng = np.random.default_rng(0)
def search(versions, examples, trials=3000):
    true = np.clip(rng.normal(0.70, 0.03, (trials, versions)), 0, 1)        # the versions really differ by little
    seen = rng.binomial(examples, true) / examples
    best = seen.argmax(1); row = np.arange(trials)
    return seen[row, best].mean(), true[row, best].mean()
print("versions  examples   score in the search   score on new cases")
for v, e in ((5, 20), (50, 20), (50, 200), (50, 1000)):
    s, t = search(v, e)
    print(f"{v:6} {e:9} {s:17.0%} {t:20.0%}")
```

```output
versions  examples   score in the search   score on new cases
     5        20               82%                  71%
    50        20               92%                  72%
    50       200               80%                  75%
    50      1000               77%                  76%
```

The more you try, and the fewer examples you have, the further the two drift apart. So keep a part of the examples **locked away**, and look at the winner's score there only once, at the end. It's the same rule as for any learning ([[Train, Validation and Test Sets]]). A prompt is a model with very few weights.

## What the machine does to your prompt

* **It gets long.** A special rule for each mistake. After ten rounds it has two pages, and every call costs more. Count the length against the score.
* **It learns your test by heart.** "If the text mentions Hamburg, answer 3." Read the winner. If it contains details from single examples, throw it out.
* **It exploits the score.** If answers get points for politeness, they'll become gushing ([[Reward Hacking and Sycophancy]]).
* **It fits one model only.** With a new version of the model, run the search again. That's an advantage over writing by hand: you can.

## For agents

For a chain of steps, you first have to know **which** prompt was to blame ([[Error Attribution Across a Trajectory]]). Then you improve this one and leave the others alone. The descriptions of the **tools** are prompts too. Often that's where most is to be gained: an agent uses the wrong tool because two descriptions sound the same.

## When is it worth it?

| Situation | |
| --- | --- |
| clear right or wrong, many runs a day | yes |
| you've no examples yet | collect those first, which helps more than any search |
| "it should sound nice" | no. Without a reliable score, the search goes anywhere |
| the prompt lacks knowledge | no wording can replace it. Give it the documents |

And first write a clear prompt yourself. A search improves what is there. If the task was described wrongly, you get a brilliant answer to the wrong task.

## Practise

<details><summary>The search ends with 91% on 30 examples, and the locked-away part gives 78%. Which one do you report?</summary>
78%. The 91% contains the luck of the selection.
</details>

<details><summary>Why is "wrong, because the amount lacks the currency" worth more than "wrong"?</summary>
It says what must change. From a bare score, the machine can only guess.
</details>

## Key terms

* **Prompt optimisation:** automatic search for better instructions and examples, guided by a score.
* **Selection luck:** the best of many looks better than it is.
