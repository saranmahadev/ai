A **model card** is the label on the tin: what a model is for, how it was tested and where it fails.

**You need:** [[Open-Weight vs. Closed Models]].

*Last reviewed December 2026.*

## Who reads it

Someone deciding whether to use the model for a purpose its makers never saw. They need to know what it was tested on, so that they can tell what was **not** tested.

## What a useful card states

Proposed by [Mitchell and others (2019)](https://arxiv.org/abs/1810.03993):

* intended and unintended uses;
* training data, at least in summary;
* evaluation results, broken down by group and language;
* known limitations, biases and safety testing;
* licence, version and contact.

Large releases often publish a longer **system card**.

## Read one critically

```python
card = {
    "intended use": "general assistant",
    "evaluation": "scores 87% on a knowledge benchmark",
    "limitations": "may make mistakes",
}
needed = ["intended use", "training data", "evaluation", "limitations", "languages", "safety testing", "licence"]
print("missing:", [k for k in needed if k not in card])
vague = [k for k, v in card.items() if len(v.split()) < 5]
print("too thin to act on:", vague)
```

```output
missing: ['training data', 'languages', 'safety testing', 'licence']
too thin to act on: ['intended use', 'limitations']
```

A filled section is not an informative one. "May make mistakes" tells a user nothing.

## Reading the audit

Four sections are absent and two present ones are too thin to act on. Compare "may make mistakes" with "accuracy falls on questions in Hindi; not tested for medical advice". The second changes what a reader does. A card also goes stale: after further training, the old evaluation no longer describes the model.

## Releasing well

Test before release, stage access for riskier models, say how to report problems, and keep the card up to date. Published weights cannot be taken back.

## Practise

<details><summary>What would make the limitations line useful?</summary>
Specific failures with examples or numbers, such as weak arithmetic or poor results in named languages.
</details>

## Key terms

* **System card:** documentation of a deployed system and its safeguards.
