Your phone's GPS is wrong by several metres, and a different several metres each second. Yet the dot on the map glides along the road. A **Kalman filter** blends two unreliable sources, a prediction and a measurement, into something better than either.

**You need:** [[Hidden Markov Models]], [[Multivariate Gaussian]] and [[Variance and Standard Deviation]].

## Two witnesses

Someone walks at about one metre per second. Two things tell you where they are now:

* **A prediction.** A second ago they were at 20 m, so now they are at about 21 m. Good, but small errors pile up if this is all you use.
* **A measurement.** GPS says 26 m. It never drifts away, but each reading is off by around 4 m.

How should you combine 21 and 26? By trust. If the prediction is the surer one, stay near 21. If you have little idea where they were, go with the GPS.

## Averaging by certainty

Describe each witness by a value and a **variance**, its uncertainty. Let P be the variance of the prediction and R that of the measurement z. Then

$$K = \frac{P}{P+R}, \qquad \text{new estimate} = \text{prediction} + K\,(z - \text{prediction})$$

K, the **Kalman gain**, lies between 0 and 1. It says how far to move from the prediction towards the measurement. If you are sure of the prediction (small P), K is near 0 and the measurement is nearly ignored.

The new variance is (1 − K)P, which is **smaller** than both. Two uncertain witnesses who roughly agree leave you surer than either would alone.

For bell-curve errors this is not a rule of thumb. It is exactly what [[Bayes Theorem]] gives when a bell curve is updated by another.

## Follow a walker

```python
import numpy as np
r = np.random.default_rng(1)
true = np.cumsum(r.normal(1, 0.3, 40))                  # steps of about 1 m, not perfectly even
gps = true + r.normal(0, 4, 40)                         # each reading off by about 4 m

x, P = gps[0], 16.0                                     # start from the first reading
track, gains = [x], []
for z in gps[1:]:
    x, P = x + 1, P + 0.3 ** 2                          # predict: one step on, a little less sure
    K = P / (P + 16)                                    # how much to trust the reading
    x, P = x + K * (z - x), (1 - K) * P                 # correct, and be surer
    track.append(x); gains.append(K)

print("gain at the first readings:", np.round(gains[:4], 2), " later:", round(gains[-1], 2))
late = slice(10, None)
print(f"typical error, GPS alone: {np.abs(gps - true)[late].mean():.1f} m")
print(f"typical error, filtered:  {np.abs(np.array(track) - true)[late].mean():.1f} m")
```

```output
gain at the first readings: [0.5  0.34 0.25 0.21]  later: 0.07
typical error, GPS alone: 2.6 m
typical error, filtered:  0.4 m
```

At first the filter knows little and takes half of each reading. As it grows surer it takes less, and it settles at 7%. It does not ignore the GPS even then. Each prediction step adds a little doubt, each reading removes a little, and the two reach a balance.

Nothing was stored except the last estimate and its variance. That is why this ran on the Apollo guidance computer, with a few kilobytes of memory, soon after Rudolf Kálmán [published it in 1960](https://doi.org/10.1115/1.3662552).

## The same two steps again

Predict, then correct. That is the [[Hidden Markov Models|hidden Markov model]] again. There the hidden state was one of a few categories and the belief a short list of probabilities. Here the state is a number on a line and the belief a bell curve, which needs only a centre and a width.

With several numbers, such as position **and** speed in three dimensions, the variances become covariance matrices and the formulas keep their shape. Then something lovely happens: the filter works out the speed from positions alone, because it knows how the two are linked.

## Where it goes wrong

* **Overconfidence.** Tell it the walker's steps are perfectly even (add no doubt when predicting), and P shrinks towards zero, K follows, and the filter stops listening. When the person turns a corner, the estimate marches straight on, sure of itself. This is the commonest fault. The cure is to admit more doubt in the prediction.
* **Wild readings.** A GPS reflection off a building can be wrong by 200 m. Bell curves say that is practically impossible, so the filter takes it seriously. Real systems discard a reading that is too far from the prediction.
* **Curved motion and lopsided errors.** The formulas assume straight-line rules and bell curves. Variants exist for gentle curves. For truly odd shapes, a **particle filter** follows a crowd of guesses instead.

## Practise

<details><summary>The prediction has variance 9 and the measurement variance 1. What is the gain?</summary>
9 / (9 + 1) = 0.9: go nine tenths of the way to the measurement, since it is much more reliable.
</details>

<details><summary>The GPS drops out in a tunnel. What does the filter do?</summary>
It keeps predicting without correcting. The estimate moves on and its variance grows, so the first reading after the tunnel gets a large gain.
</details>

## Key terms

* **Kalman gain:** the share of the gap between prediction and measurement that is corrected.
* **Process noise:** the doubt added at each prediction step.
