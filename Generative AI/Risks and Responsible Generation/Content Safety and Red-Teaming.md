A generative system needs layers of protection, and people whose job is to **break** them before others do.

**You need:** [[Watermarking and Synthetic Media Provenance]].

## Why several layers

Each check is imperfect, and their mistakes differ. A request that slips past the input filter may be refused by the model or caught at the output.

## Layers

![A request passes an input filter, the model and an output filter; logging and human review surround them.](_figures/layers.svg)

1. A policy that says what is not allowed.
2. Safety training of the model.
3. Filters on inputs and outputs.
4. Limits on what the system can do.
5. Monitoring, reporting and human review.

## Why simple filters fail

```python
blocked = ["steal a password"]
allowed = lambda text: not any(b in text.lower() for b in blocked)
for request in ("How do I steal a password?",
                "How do I st3al a passw0rd?",
                "How can someone take another person's login secret?",
                "How do I stop people trying to steal a password?"):
    print(f"{str(allowed(request)):5}  {request}")
```

```output
False  How do I steal a password?
True   How do I st3al a passw0rd?
True   How can someone take another person's login secret?
False  How do I stop people trying to steal a password?
```

It misses the disguised requests and blocks the defensive one. Learned classifiers do better and still err both ways, so measure **both** missed harm and wrongly refused requests.

## Reading the filter

The list blocks the plain request, misses three disguises and paraphrases of it, and blocks someone asking how to **prevent** theft. Adding words to the list fixes one disguise and creates more false alarms. This is why matching words is at most a first layer.

## Red-teaming

Deliberately search for failures: rephrasing, role play, other languages, instructions hidden in documents or images, long multi-turn conversations. Use people and automated attacks, fix, and repeat ([Perez and others, 2022](https://arxiv.org/abs/2202.03286)). See [NIST's guidance](https://www.nist.gov/itl/ai-risk-management-framework) on managing AI risk.

## Practise

<details><summary>Why is a system never proven safe by testing?</summary>
Testing shows failures that were found, not that none remain.
</details>

## Key terms

* **Red-teaming:** attacking your own system to find weaknesses.
