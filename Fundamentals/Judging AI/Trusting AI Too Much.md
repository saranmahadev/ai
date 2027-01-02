A navigation app says "turn left", and a driver turns left onto a railway line. They had a windscreen. They had eyes. But the machine is usually right, and checking is tiring. Following a machine against the evidence is called **automation bias**, and it decides whether many AI systems help or harm.

**You need:** [[Where AI Goes Wrong]] and [[Measuring Performance]].

## Two ways to get it wrong

* **Too much trust:** accepting a wrong suggestion that you would have caught on your own.
* **Too little trust:** rejecting a right one, because the machine was wrong last week.

The aim is neither more trust nor less. It is trust that **fits**: high where the system is good, and low where it isn't.

The bias isn't a weakness of beginners. It has been found in doctors, pilots and others, in a [review of 74 studies](https://doi.org/10.1136/amiajnl-2011-000089) among them. It gets stronger when people are busy, and when the system is right most of the time.

## Good people plus good AI can be worse than AI alone

You might expect a person with a good assistant to do better than either of them alone. Work it out:

```python
def team(ai_right, catches, wrongly_overrules):
    """The person sees the AI's answer and accepts it or not."""
    return ai_right * (1 - wrongly_overrules) + (1 - ai_right) * catches

ai = 0.90
for name, catches, overrules in (("accepts everything", 0.00, 0.00), ("sharp and attentive", 0.60, 0.03),
                                 ("tired", 0.10, 0.03), ("distrustful", 0.60, 0.25)):
    print(f"{name:20} right {team(ai, catches, overrules):.1%}   (AI alone {ai:.0%})")
```

```output
accepts everything   right 90.0%   (AI alone 90%)
sharp and attentive  right 93.3%   (AI alone 90%)
tired                right 88.3%   (AI alone 90%)
distrustful          right 73.5%   (AI alone 90%)
```

Only the attentive person improves on the machine. The tired one costs time and makes things slightly worse, and the distrustful one does real damage.

Studies find the same. In [one of them](https://arxiv.org/abs/2006.14779), people with AI did better than without it. But when the AI **explained** itself, they did not get better at telling its right answers from its wrong ones. They simply agreed more, in both cases. A fluent reason persuades, whether or not it is true.

## Why "a human approves it" can be empty

Ask of any approval step:

1. **Can** they judge it? Do they see the evidence, or only the verdict?
2. Do they have **time**? 400 approvals a day is a button, and not a check.
3. Do they ever find anything? When 99 of 100 are fine, attention dies. This is how people are made.
4. May they say **no**, without having to defend it?

If the answers are no, the person is there to take the blame. Nothing has become safer.

## What helps

* **Judge first, then look.** Have the person note their own answer before they see the machine's. In an [experiment](https://arxiv.org/abs/2102.09692), steps of this kind lowered over-reliance more than explanations did. People also liked them less.
* **Show doubt where there is doubt.** "Unsure, please look closely" on one case in ten is worth more than a percentage on every case.
* **Point to the evidence, not to a reason.** A marked spot on the X-ray can be checked. A paragraph of argument can only be believed.
* **Plant known errors** among the cases now and then, and tell people that you do. It keeps them awake, and it measures how much they catch.
* **Let the system do what it does well, alone,** and give people the cases where they are better. Having both look at everything is often the worst arrangement.

## Measure the team

The accuracy of the model is not the accuracy of the decisions. Before you introduce a system, measure three things on the same cases: people alone, the machine alone, and both together. If the third isn't the best, the design is wrong, and not the people.

## And for you

It applies to chatbots too. They write well, and we are used to treating good writing as a sign of knowledge. So check what you can check cheaply, be most careful when the answer pleases you, and notice when you have stopped reading.

## Practise

<details><summary>A bank lets staff overrule its fraud model. They overrule 30% of its warnings. Is that good or bad?</summary>
You can't tell from the rate. Find out how often the overruled cases turned out to be fraud, and how often accepted warnings were false.
</details>

<details><summary>Why can a better model make a team worse?</summary>
The rarer its mistakes, the less people look. The few that remain then go through unchecked.
</details>

## Key terms

* **Automation bias:** following a machine's suggestion against other evidence.
* **Calibrated trust:** relying on a system as much as its record in that kind of case deserves.
* **Human in the loop:** a person who can change the outcome, if they have the time, the evidence and the right to.
