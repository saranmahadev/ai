Several developers publish rules of the form: **if** a model can do this dangerous thing, **then** these protections must be in place first.

**You need:** [[Model Cards and Responsible Release]] and [[Licensing and Model Governance]].

*Last reviewed December 2026. These documents are revised often.*

## The problem they address

Some harms are too serious to discover after release. These policies try to decide **in advance** what evidence would require stronger protection, so that the decision is not made under commercial pressure on launch day. Whether they succeed depends on the tests and on who enforces the rule.

## The published frameworks

| Developer | Framework | First published |
| --- | --- | --- |
| Anthropic | [Responsible Scaling Policy](https://www.anthropic.com/responsible-scaling-policy) | 2023; rewritten as version 3 in 2026 |
| OpenAI | [Preparedness Framework](https://openai.com/index/updating-our-preparedness-framework/) | 2023; version 2 in 2025 |
| Google DeepMind | [Frontier Safety Framework](https://deepmind.google/discover/blog/introducing-the-frontier-safety-framework/) | 2024 |

[METR keeps a list](https://metr.org/fsp) of others.

## The common shape

1. Name severe risks, such as help with biological or chemical weapons, serious cyber attacks, or AI that can speed up AI research.
2. Set capability thresholds and evaluate against them.
3. Say which safeguards and security are required at each level.
4. Publish results and review the policy.

## A gate, as code

```python
thresholds = {"cyber": 0.5, "bio": 0.3, "autonomy": 0.6}           # illustrative scores and limits
safeguards = {"cyber"}
scores = {"cyber": 0.62, "bio": 0.35, "autonomy": 0.20}

blocked = [k for k, limit in thresholds.items() if scores[k] >= limit and k not in safeguards]
print("deploy" if not blocked else f"hold: safeguards missing for {blocked}")
```

```output
hold: safeguards missing for ['bio']
```

Real assessments are not single numbers: they combine tests, expert judgement and uncertainty about what a test missed.

## Reading the gate

The code holds the release because a threshold was crossed in one area and the required safeguards are not in place. The hard parts are outside the code: choosing tests that predict the real danger, eliciting the model's full ability, and setting the threshold while knowledge is uncertain.

## Open questions

The developers write and largely judge these rules themselves; evaluations can understate capability; commitments can be changed. Laws such as the EU AI Act and California's SB 53 (2025) have begun to require some of this from outside.

## Practise

<details><summary>Why set the threshold before testing?</summary>
So the line cannot quietly move to wherever the result landed.
</details>

## Key terms

* **Capability threshold:** a level of ability that triggers extra safeguards.
