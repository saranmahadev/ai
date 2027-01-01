A neural network is many simple units arranged in layers, each one a tiny scoring function like the ones in the Math and Machine Learning subjects. This section builds that picture up from a single unit to a stack of them, and asks why stacking helps at all.

Topics in this section:

* [[From Linear Models to Neural Networks]]: what changes when you stack linear units instead of using just one.
* [[The Artificial Neuron and Activation Functions]]: the unit itself, and why it needs a non-linear kink.
* [[The Multilayer Feedforward Network]]: wiring neurons into layers and reading the forward pass.
* [[Backpropagation in General]]: gradients for any network, built from scratch.
* [[Your First Network in PyTorch]]: the same network with a framework.
* [[Datasets and Data Loaders]]: fetching one example, and serving them in shuffled batches.
* [[Saving and Loading Models]]: keeping the numbers, and the step everybody forgets.
* [[Universal Approximation]]: how wide or deep a network needs to be to approximate (almost) any function.
* [[Why Depth Helps]]: why stacking layers beats making one layer wider.
