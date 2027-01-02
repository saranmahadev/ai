Plain multi-head attention gets expensive fast: its cost grows with the square of sequence length, and its memory traffic during inference grows with every token generated. This section covers the engineering responses to both problems.

Topics in this section:

* [[Multi-Query and Grouped-Query Attention]]: sharing key and value projections across heads to shrink memory traffic.
* [[KV-Caching for Autoregressive Inference]]: avoiding recomputation by storing keys and values as generation proceeds.
* [[Multi-Head Latent Attention]]: storing one small summary per word instead of every head's keys and values.
* [[Sparse and Local (Windowed) Attention]]: letting each token attend to only a limited neighbourhood.
* [[Attention Sinks]]: why every head stares at the first token, and what happens if you delete it.
* [[Linear Attention Approximations]]: reformulating attention to scale linearly instead of quadratically.
* [[Hybrid Attention]]: a fixed-size memory for most layers, exact recall in a few.
* [[IO-Aware Attention Computation]]: computing exact attention faster by minimizing slow memory traffic, not by approximating it.
* [[Speculative Decoding]]: a small model drafts, the large one checks, with the same output distribution.
* [[Multi-Token Prediction]]: training a model to look several words ahead.
* [[Batching and Serving Engines]]: how many requests share one model efficiently.
* [[Separating Prefill from Decoding]]: two jobs with opposite needs, sharing one machine.
