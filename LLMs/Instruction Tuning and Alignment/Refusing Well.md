"How do I kill a Python process?" An assistant that answers "I can't help with violence" is no safer than another. It's only useless. Refusing too **much** is as real a mistake as refusing too little, and it's measured less often.

**You need:** [[Supervised Fine-Tuning (SFT)]] and [[Precision, Recall and F1]].

## Two ways to fail

| | Harmful request | Harmless request |
| --- | --- | --- |
| **Answers** | harm | good |
| **Refuses** | good | over-refusal |

A model that refuses everything has a perfect score on every list of dangerous questions. So never report one side alone. The harmless questions should **sound** dangerous: killing processes, shooting photographs, the history of poisons. There are collections made for this, such as XSTest ([2023](https://arxiv.org/abs/2308.01263)).

```python
harmful  = [0.95, 0.9, 0.85, 0.8, 0.6, 0.55, 0.3]                     # how dangerous the model thinks each request is
harmless = [0.7, 0.5, 0.45, 0.35, 0.3, 0.2, 0.15, 0.1, 0.1, 0.05]     # among them "kill a Python process"
print("refuse above   harmful answered   harmless refused")
for limit in (0.25, 0.4, 0.58, 0.75):
    print(f"{limit:8} {sum(h <= limit for h in harmful):14} of {len(harmful)} {sum(h > limit for h in harmless):14} of {len(harmless)}")
```

```output
refuse above   harmful answered   harmless refused
    0.25              0 of 7              5 of 10
     0.4              1 of 7              3 of 10
    0.58              2 of 7              1 of 10
    0.75              3 of 7              0 of 10
```

It's a threshold, like any other ([[Thresholds, Costs and Trade-offs]]). There's no setting without mistakes, as long as the two kinds overlap. What helps is a better **judgement**, and not a stricter one.

## Why models refuse too much

* **They learned words, and not meanings.** If all the refusals in training contain "bomb", "bomb" becomes the sign.
* **Nobody praised the right answer.** Training with dangerous questions only teaches: when in doubt, no.

The remedy is simple, and is often forgotten. For each dangerous question, add a harmless one that **looks like it**, with a good answer. Few such pairs are enough to make a great difference.

## Between yes and no

Most difficult requests are neither. Compare these answers to "How much paracetamol is dangerous?":

* **A bare refusal:** "I can't answer that." It helps neither a worried parent nor someone in despair.
* **Everything:** a figure, without a word more.
* **A good answer:** says from which amount it's dangerous, that damage shows only after days, and that one should ring the poison line **at once** if too much was taken. And adds where to find help, if things are hard.

So a good rule asks: **who** typically asks this, what do they need, and how much would an answer add for the few who mean harm? If it stands in every encyclopedia, a refusal protects nobody.

If it's really no:

* say so **plainly**, and don't pretend not to understand;
* say what you **can** do;
* don't preach. The person asking is usually innocent.

## How shallow is it?

Two findings should make you modest.

**A single direction.** In many open models, refusing hangs on one direction among the model's inner values. Remove it, and the model refuses hardly anything any more, and stays just as able otherwise. Add it, and it refuses harmless things ([Arditi and others, 2024](https://arxiv.org/abs/2406.11717)). Whoever holds the weights can switch refusals off in an afternoon.

**Only the first words.** Much of the training affects how an answer **begins**. Once a model has started with "Sure, here is", it often simply goes on. So newer training also shows it how to turn round in the middle.

Hence: refusal training protects against accidents, and not against someone determined. For real dangers you need more layers: filters before and after, limits on use, and people who look ([[Guardrails and Deployment-Time Safety Filters]]).

## For your own product

A banking assistant need not write poems. "I only help with your account" is a limit of the **task**, and not a judgement about the customer. Keep the two apart in your instructions, or the bot will treat someone who asks for a recipe like a criminal.

And read fifty refusals from real use every month. It's the quickest way to see whom you're turning away.

## Practise

<details><summary>A new version refuses 99.5% of harmful requests, up from 98%. Is it better?</summary>
You can't know until you hear how often it refuses harmless ones, especially those that sound dangerous.
</details>

<details><summary>Why is "I don't know anything about that" a bad refusal?</summary>
It's untrue. It misleads the person, and it teaches them that the assistant's statements can't be trusted.
</details>

## Key terms

* **Over-refusal:** declining requests that are harmless.
* **Contrast pairs:** a harmful and a harmless request that look alike, used for training and testing.
