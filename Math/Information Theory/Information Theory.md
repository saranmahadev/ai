Information theory measures uncertainty and surprise in numbers. It began as the mathematics of sending messages efficiently, and it turned out to supply the loss functions of modern machine learning: cross-entropy trains classifiers and language models, and KL divergence measures how far one distribution is from another. This section builds them up from a single idea: rare events carry more information.

Topics in this section:

* [[Surprise and Information]]: how unexpected an event is, in bits.
* [[Entropy]]: the average surprise.
* [[Joint and Conditional Entropy]]: uncertainty about several variables.
* [[Cross-Entropy]]: the cost of believing the wrong distribution.
* [[KL Divergence]]: the extra cost, and why direction matters.
* [[Optimal Transport]]: the cheapest way of turning one pile into another.
* [[Mutual Information]]: what one variable says about another.
* [[Source Coding and Compression]]: why these quantities are lengths of messages.
* [[Evidence Lower Bound]]: the objective behind variational autoencoders.
* [[Variational Inference]]: fitting a simple belief to one that cannot be computed.
