A plot is an answer. If you do not know the question, you will make ten and learn nothing. Decide what you want to know, and the kind of picture follows.

**You need:** [[Tables with pandas]].

## Why look at all?

Here are four small sets of points, made up by the statistician Francis Anscombe in [1973](https://doi.org/10.1080/00031305.1973.10478966). By every usual number, they are the same:

```python
import numpy as np
x = np.array([10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5.0])
sets = {"A": (x, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
        "B": (x, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
        "C": (x, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
        "D": (np.r_[[8.0] * 7, 19, [8.0] * 3], [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89])}
for name, (a, b) in sets.items():
    print(f"{name}: mean {np.mean(b):.2f}   spread {np.std(b, ddof=1):.2f}   correlation {np.corrcoef(a, b)[0, 1]:.2f}   slope {np.polyfit(a, b, 1)[0]:.2f}")
```

```output
A: mean 7.50   spread 2.03   correlation 0.82   slope 0.50
B: mean 7.50   spread 2.03   correlation 0.82   slope 0.50
C: mean 7.50   spread 2.03   correlation 0.82   slope 0.50
D: mean 7.50   spread 2.03   correlation 0.82   slope 0.50
```

![Four scatter plots: a loose line, a smooth curve, a perfect line with one point far off, and a column of points with one far to the right.](_figures/anscombe.svg)

One is an ordinary cloud, one a curve, one a perfect line spoiled by a single point, and in the last the whole "trend" hangs on one value. Four different stories, and no summary number tells them apart.

## The question picks the picture

| You want to know | Draw |
| --- | --- |
| how one quantity is spread | a histogram |
| how two quantities go together | a scatter plot |
| how something changes over time | a line |
| how groups compare | bars for totals; dots or boxes to show the spread as well |

When in doubt, draw the **points** before you draw any summary of them.

## The code

```python no-run
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.scatter(heights, weights, s=10, alpha=0.4)        # small and see-through, so that crowds show
ax.set_xlabel("height (cm)")
ax.set_ylabel("weight (kg)")
ax.set_title("Weight rises with height, with a wide spread")
fig.savefig("height-weight.png", dpi=150)
```

Five lines, and three of them are words. Label both axes with their **units**. Let the title say what the reader should see, and not only what is plotted.

## Ways to fool yourself

* **A cut-off axis.** Bars must start at zero, because we compare their lengths. 98 against 99 on an axis from 97 to 100 looks like a landslide.
* **A histogram with the wrong bins.** Try three widths. If a hump appears in only one of them, it is not there.
* **Too many points.** Ten thousand dots make a solid blob, and the densest part looks like the rest. Make them transparent.
* **An average line alone.** It hides how many examples stand behind each part of it. Show the spread, or the points.
* **Two vertical axes.** By choosing the scales you can make any two lines seem to move together.

## Plots worth making every time

Before training: a histogram of each feature, and a scatter of each feature against the thing you want to predict. During training: the loss over time, for training and validation data together. After: predicted against true values, and the twenty examples the model got most wrong, **as they are**, not as numbers.

That last one is hardly a plot. It is the most useful picture of all.

## Practise

<details><summary>Average delivery time is 2 days. Why would you still draw the histogram?</summary>
Perhaps most parcels take 1 day and some take 10. The average fits nobody, and the long tail is what customers complain about.
</details>

<details><summary>Which plot shows whether sales fall on Sundays?</summary>
A line over a few weeks to see the rhythm, or one box per weekday to compare them with their spread.
</details>

## Key terms

* **Histogram:** bars showing how many values fall in each range.
* **Scatter plot:** one dot per example, placed by two quantities.
