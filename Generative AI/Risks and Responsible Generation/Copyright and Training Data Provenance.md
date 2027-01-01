Models learn from enormous amounts of text and images, much of it protected by copyright. What is allowed is being decided now, and differs by country.

**You need:** [[n-gram Overlap Metrics (BLEU and ROUGE)]].

*Last reviewed January 2027.*

*This lesson describes the position at the end of 2026. It is not legal advice.*

## Why keep them apart

Training might be lawful while a particular output still infringes, and the reverse argument also arises. Users of a model can be responsible for what they publish, whatever the position on training.

## Two separate questions

1. **Training:** may protected works be used to train?
2. **Output:** does a particular output copy a protected work?

## Decisions so far

| Case | Outcome |
| --- | --- |
| Bartz v. Anthropic (US, district court, 2025) | training on books was fair use; keeping pirated copies was not; a $1.5 billion settlement was approved in 2026 |
| Thomson Reuters v. Ross (US appeals court, September 2026) | using legal headnotes to build a competing, **non-generative** search tool was not fair use |
| Getty v. Stability AI (England, High Court, November 2025) | the model was not itself an "infringing copy"; the question of training in the UK was not decided |

Courts have decided particular facts, not a general rule. Many cases are open.

In the EU, text and data mining is allowed unless rights holders opt out, and the AI Act requires general-purpose model providers to respect those opt-outs and publish a summary of training content.

## Check output for copying

```python
def longest_shared(a, b):
    a, b = a.split(), b.split()
    best = 0
    for i in range(len(a)):
        for j in range(len(b)):
            k = 0
            while i + k < len(a) and j + k < len(b) and a[i + k] == b[j + k]:
                k += 1
            best = max(best, k)
    return best

source = "it was the best of times it was the worst of times"
print(longest_shared("she said it was the best of times for trade", source), "words copied in a row")
```

```output
6 words copied in a row
```

## Reading the copying check

The check found six words in a row also present in a source. That is a prompt for a person to look, not a verdict: short common phrases match by chance, and copying with small changes is missed. Images need different comparisons.

## Provenance

Record where data came from, its licence and any opt-out. It cannot be reconstructed afterwards.

## Practise

<details><summary>Does "publicly available" mean free to use?</summary>
No. Being readable on the web does not remove copyright.
</details>

## Key terms

* **Fair use:** a US doctrine permitting some unlicensed uses, decided case by case.
