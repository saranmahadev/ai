You have three measurements of a cooling cup of coffee. Three! No network can learn a curve from that. But you have something else: you **know the law** of cooling. Put the law into the loss, and three points are enough.

**You need:** [[Neural ODEs]] and [[Differential Equations]].

## Two kinds of mistakes

Ask for two things at once.

* **Fit the data:** the curve passes through the measured points.
* **Obey the law:** at **every** moment, the slope of the curve is what the equation says.

The second needs no measurements. Choose any moment you like, take the curve's slope there, and see by how much the law is broken. You can test at a thousand moments, for free.

$$\text{loss} = \underbrace{\sum (\hat T(t_i) - T_i)^2}_{\text{data}} + \lambda \underbrace{\sum \Big(\frac{d\hat T}{dt} + k\hat T\Big)^2}_{\text{law}}$$

The curve is a network that takes in the time and gives the temperature. Its slope comes from automatic differentiation, the same machinery that is used for training. This is a **physics-informed neural network** ([Raissi and others, 2019](https://doi.org/10.1016/j.jcp.2018.10.045)).

```python
import numpy as np
rng = np.random.default_rng(0)
k = 0.3
true = lambda t: 70 * np.exp(-k * t)                              # degrees above the room
t_data = np.array([0.0, 1.0, 2.0]); T_data = true(t_data) + np.array([0.5, -0.6, 0.4])

a, b = rng.normal(0, 1.0, 40), rng.uniform(-10, 10, 40)            # one hidden layer of 40 units, with fixed inner weights
phi = lambda t: np.tanh(a * t[:, None] + b)
slope = lambda t: a * (1 - np.tanh(a * t[:, None] + b) ** 2)

def train(law):
    rows, goal = [phi(t_data)], [T_data]
    if law:
        tt = np.linspace(0, 12, 100)
        rows.append(0.3 * (slope(tt) + k * phi(tt))); goal.append(np.zeros(100))     # slope + k·T should be 0 everywhere
    A, y = np.vstack(rows), np.concatenate(goal)
    return np.linalg.solve(A.T @ A + 1e-6 * np.eye(40), A.T @ y)

test = np.array([1.5, 4.0, 8.0, 12.0])
print("time            ", "".join(f"{t:8.1f}" for t in test))
print("truth           ", "".join(f"{v:8.1f}" for v in true(test)))
for name, law in (("three points", False), ("points and law", True)):
    print(f"{name:16} ", "".join(f"{v:8.1f}" for v in phi(test) @ train(law)))
```

```output
time                  1.5     4.0     8.0    12.0
truth                44.6    21.1     6.4     1.9
three points          44.7     6.2   -15.5   -23.7
points and law        44.7    21.2     6.4     1.9
```

Between its points, the first is fine. Beyond them it knows nothing. The second follows the truth far past the last measurement, because the law holds there too.

## The other way round

Often you know the **form** of the law, and not its numbers. How fast does **this** cup cool? Then make k a weight like any other, and let the training find it. From a handful of measurements you get the curve **and** the constant. Uses of this sort are probably the most valuable: finding the flow around a ship from a few sensors, or the stiffness of tissue from a scan.

## Against the usual way of computing

Engineers have solved such equations for a century with grids and careful steps ([[Differential Equations]]). How does a network compare?

| | Classical solver | Network |
| --- | --- | --- |
| A well-posed problem | fast, and known accuracy | slower, often by far, and less exact |
| Missing edges, messy measurements | difficult | natural |
| Unknown constants | many runs | one training |
| Many dimensions | hopeless | possible |

So for a plain forward calculation, take the solver. Papers sometimes report large speed-ups for networks. Ask what they were compared with.

## Why training is difficult

* **Two goals that pull.** With too little weight on the law, it is ignored. With too much, the network finds the boring answer T = 0, which obeys the law perfectly. The weight λ has to be tried out.
* **Sharp edges.** Networks learn smooth shapes first. Shock waves and thin layers come late or never.
* **Long times.** An error at the start travels on. Train a short stretch first, and then extend it.
* **If the law is wrong,** the network believes it anyway. With real coffee some water evaporates, and the simple law isn't quite right.

## Other ways of putting knowledge in

Ask the network only for the **correction** to a simple model you trust. Or build the law into the architecture, so that it can't be broken, such as a design in which energy is always conserved ([[Equivariance]] is the same spirit). And if you need the same equation solved thousands of times with different inputs, a network can learn the map from input to solution ("neural operator"). Some of the networks that forecast the weather are built like that.

## Practise

<details><summary>Why can the law be checked at moments for which there is no measurement?</summary>
It compares the curve with its own slope, and never with data.
</details>

<details><summary>The network obeys the law perfectly, and misses all the data. What do you change?</summary>
Give the data more weight. An equation has many solutions, and only the data picks the right one.
</details>

## Key terms

* **Physics-informed neural network (PINN):** a network trained to obey an equation as well as to fit data.
* **Residual:** by how much the equation is broken at a point.
* **Inverse problem:** finding the unknown numbers in a law from what it produces.
