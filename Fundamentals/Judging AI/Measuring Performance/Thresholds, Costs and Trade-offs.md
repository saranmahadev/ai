Most classifiers output a **score**, and a **threshold** turns it into a decision. Moving the threshold trades missed cases against false alarms. The right place for it depends on what each mistake costs, not on the model.

**You need:** [[Measuring Performance]].

## One model, many detectors

Here are twenty messages with a spam score from some model, and the truth.

```python
scored = [(0.97,1),(0.93,1),(0.91,1),(0.86,0),(0.81,1),(0.77,1),(0.68,0),(0.62,1),(0.55,0),(0.49,1),
          (0.41,0),(0.37,0),(0.33,1),(0.28,0),(0.22,0),(0.19,0),(0.14,0),(0.09,0),(0.06,0),(0.02,0)]

def at(threshold):
    hits = sum(1 for s, y in scored if s >= threshold and y)
    false_alarms = sum(1 for s, y in scored if s >= threshold and not y)
    misses = sum(y for _, y in scored) - hits
    return hits, false_alarms, misses

for t in (0.9, 0.7, 0.5, 0.3):
    hits, fa, miss = at(t)
    print(f"threshold {t}: precision {hits / (hits + fa):4.0%}  recall {hits / (hits + miss):4.0%}")
```

```output
threshold 0.9: precision 100%  recall  38%
threshold 0.7: precision  83%  recall  62%
threshold 0.5: precision  67%  recall  75%
threshold 0.3: precision  62%  recall 100%
```

Lower the threshold and recall rises while precision tends to fall. No setting is "correct" in itself.

## Let costs decide

Say a missed spam costs 1 (an annoyance) and a real message hidden costs 10.

```python
def total_cost(threshold, miss_cost, false_alarm_cost):
    _, false_alarms, misses = at(threshold)
    return miss_cost * misses + false_alarm_cost * false_alarms

candidates = [s for s, _ in scored] + [1.0]
for miss_cost, alarm_cost in [(1, 10), (1, 1), (10, 1)]:
    best = min(candidates, key=lambda t: total_cost(t, miss_cost, alarm_cost))
    print(f"miss={miss_cost:2} false alarm={alarm_cost:2}: threshold {best}, cost {total_cost(best, miss_cost, alarm_cost)}")
```

```output
miss= 1 false alarm=10: threshold 0.91, cost 5
miss= 1 false alarm= 1: threshold 0.77, cost 4
miss=10 false alarm= 1: threshold 0.33, cost 5
```

The same scores give a cautious filter, a balanced one or an aggressive one. Choosing the costs is a judgement about people, and it belongs to whoever answers for the outcome.

## When scores are probabilities

If a score really means "the chance this is positive" (it is **calibrated**), the best threshold has a simple form. Act when the expected cost of acting is lower than that of not acting:

```text
threshold = false alarm cost / (false alarm cost + miss cost)
```

With costs 10 and 1 that is 10/11 ≈ 0.91. Many models are not calibrated: of the cases they score 0.9, far fewer than 90% may be positive. Check before using the formula.

## Reading the chosen thresholds

When hiding a real message costs ten, the filter waits until it is nearly sure (0.91). When a miss costs ten, it acts on slight suspicion (0.33). The model and its scores never changed.

## Summarising every threshold

Plotting precision against recall for all thresholds gives a **precision-recall curve**. Plotting recall against the false-alarm rate gives an **ROC curve**, and the area under it (AUC) is the chance that a random positive is scored above a random negative. With rare positives, a high AUC can sit alongside poor precision, so look at both.

## Quick check

<details><summary>A missed tumour costs 50 times as much as an unnecessary follow-up test. With calibrated scores, where is the threshold?</summary>
1 / (1 + 50) ≈ 0.02. Follow up even at a small probability.
</details>

## Key terms

* **Threshold:** the score above which a case is flagged.
* **Calibrated:** scores that match how often the event happens.
* **AUC:** the area under the ROC curve; how well positives are ranked above negatives.
