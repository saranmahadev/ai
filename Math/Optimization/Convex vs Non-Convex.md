A **convex** function has one valley: any local minimum is the global one. A **non-convex** one can have many, and where you start decides where you finish.

**You need:** [[Minima, Maxima and Saddle Points]], [[Higher Derivatives and Curvature]] and [[Gradient Descent]].

## Definition

$$f\big(t a + (1-t) b\big) \le t f(a) + (1-t) f(b), \qquad 0 \le t \le 1$$

The chord between two points never dips below the graph.

![On the left a bowl with the chord above it; on the right a curve with two valleys and a chord that cuts below it.](_figures/convex.svg)

## Why local is global

Suppose w is a local minimum and some v is lower. Along the segment from w to v, the inequality puts f below f(w) for every small t > 0, contradicting that w was locally lowest.

## Recognising it

Second derivative never negative; in many variables, a positive semi-definite Hessian. Sums of convex functions are convex, and so is a convex function of a linear one. So least squares, logistic regression and support vector machines are convex.

```python
import numpy as np
f = lambda w: (w ** 2 - 1) ** 2 + 0.3 * w        # not convex
def descend(w, rate=0.05):
    for _ in range(500):
        w -= rate * (4 * w * (w ** 2 - 1) + 0.3)
    return w

for start in (-2.0, -0.2, 0.2, 2.0):
    end = descend(start)
    print(f"start {start:4}  end {end:6.3f}  value {f(end):6.3f}")
```

```output
start -2.0  end -1.036  value -0.305
start -0.2  end -1.036  value -0.305
start  0.2  end  0.960  value  0.294
start  2.0  end  0.960  value  0.294
```

## Reading the four starts

Starts at −2 and −0.2 end at −1.036, the deeper valley; 0.2 and 2 end at 0.960, a shallower one. The method and rate were identical. Which answer you get was decided before the first step.

## Neural networks

Their losses are non-convex: swapping two hidden units gives a different set of weights with the same loss, so there are many equal minima. In practice large networks reach good solutions from many starting points; why is still partly open.

## Practise

<details><summary>Is |x| convex?</summary>
Yes, despite the corner.
</details>

## Key terms

* **Convex:** chords lie on or above the graph.
