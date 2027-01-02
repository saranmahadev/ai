Optimization is the art of finding the best values: the parameters that make a model's error as small as possible. Training a model is an optimization problem, and everything before this section, functions, derivatives, gradients and vectors, was preparation for it. This section explains the loss you minimise, the landscape you walk over, the step you take, and the tricks that make the walk faster and safer.

Topics in this section:

* [[Loss Functions]]: how wrong, as one number.
* [[Minima, Maxima and Saddle Points]]: the flat spots.
* [[Gradient Descent]]: walking downhill, and why it works.
* [[Learning Rate]]: the size of each step.
* [[Convex vs Non-Convex]]: one valley or many.
* [[Stochastic Gradient Descent]]: cheap noisy steps.
* [[Momentum and Adam]]: using past gradients.
* [[Second-Order and Adaptive Methods]]: using curvature, and choosing a method.
* [[Constraints and Lagrange Multipliers]]: optimising within limits.
* [[Linear Programming]]: when both the goal and the limits are straight lines.
* [[Duality]]: the same problem seen from the other side.
* [[Regularization as a Constraint]]: keeping models simple.
* [[Trading Off Several Goals]]: when better in one way means worse in another.

Several lessons train the same small model, so that their loss curves can be compared directly.
