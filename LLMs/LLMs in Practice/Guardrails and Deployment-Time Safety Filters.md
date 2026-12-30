**Guardrails** are checks around the model: on what goes in, what comes out and what it is allowed to do.

**You need:** [[Adversarial and Jailbreak Evaluation]].

## Why training is not enough

A model trained to refuse can still be argued out of it, and it cannot enforce a rule about your system, such as which records a user may see. Checks outside the model do not depend on it being persuaded or not.

## A filter is a classifier

Its threshold trades missed harm against blocked good requests:

```python
harmful = [0.95, 0.90, 0.80, 0.62, 0.40]                  # filter scores
harmless = [0.70, 0.45, 0.30, 0.22, 0.20, 0.12, 0.10, 0.08, 0.05, 0.02]
for t in (0.3, 0.6, 0.85):
    caught = sum(s >= t for s in harmful) / len(harmful)
    blocked = sum(s >= t for s in harmless) / len(harmless)
    print(f"threshold {t:.2f}: catches {caught:4.0%} of harmful, blocks {blocked:4.0%} of harmless")
```

```output
threshold 0.30: catches 100% of harmful, blocks  30% of harmless
threshold 0.60: catches  80% of harmful, blocks  10% of harmless
threshold 0.85: catches  40% of harmful, blocks   0% of harmless
```

```bench
id: guardrail-threshold
title: Set the threshold
fallback: Move the threshold and watch both kinds of error.
```

## Reading the thresholds

At 0.30 the filter catches everything and blocks 30% of harmless requests, which users will notice daily. At 0.85 it blocks none and misses 60% of harm. No threshold is right for all: a children's service and a security research tool should choose differently. To improve both numbers at once you need a better classifier, not a different threshold.

## Layers

1. Input checks: abuse, injection, personal data.
2. Model training.
3. Output checks: harmful content, secrets, format.
4. **Limits in code:** least privilege for tools, confirmation for irreversible actions.
5. Logging, rate limits, monitoring and a person to escalate to.

Each layer misses things, so none should be the only one. Rules enforced by code hold even when the model is fooled.

## Practise

<details><summary>Why is "tell the model not to delete files" not a guardrail?</summary>
It is a request. Removing the delete permission is a guardrail.
</details>

## Key terms

* **Least privilege:** giving only the access a task needs.
