A **rate of change** says how much one quantity changes for each unit of another: kilometres per hour, cost per item, error per epoch. Over an interval it is an average; shrink the interval and it becomes the rate at an instant.

**You need:** [[Functions]] and [[Linear Functions]].

## Average rate

(f(b) − f(a)) / (b − a)

This is the slope of the straight line, the **secant**, joining two points on the graph. For a straight line it is the same everywhere; for a curve it depends on which points you pick.

## The car journey

Drive 120 km in two hours and your average speed is 60. The speedometer, though, may have shown anything from 0 to 100. The average over a short enough stretch is what the needle reports.

## Closing in

A dropped ball has fallen about d(t) = 4.9t² metres after t seconds. How fast is it at t = 2? Measure over shorter and shorter intervals.

```python
d = lambda t: 4.9 * t ** 2
for h in (1, 0.1, 0.01, 0.001):
    print(f"over {h:5} s: {(d(2 + h) - d(2)) / h:.4f} m/s")
```

```output
over     1 s: 24.5000 m/s
over   0.1 s: 20.0900 m/s
over  0.01 s: 19.6490 m/s
over 0.001 s: 19.6049 m/s
```

The averages home in on 19.6. The algebra shows why: (4.9(2 + h)² − 19.6)/h = 19.6 + 4.9h, and the second term vanishes with h.

That limiting value is the **instantaneous rate**, and it is what a speedometer approximates.

## Reading signs and units

A positive rate means increasing, negative decreasing. The units are output per input, and saying them aloud catches mistakes: a slope of a loss against a weight is "change in loss per unit of weight".

## Practise

<details><summary>A loss falls from 2.0 to 1.4 over 300 steps. What is the average rate?</summary>
−0.002 per step.
</details>

## Key terms

* **Secant:** a line through two points of a curve.
* **Instantaneous rate:** the limit of average rates over shrinking intervals.
