[[Attention as Dot Products]] in Math already covers the core mechanism: compare a query with every key, weight by the result, and average the values. This section covers what you still need to turn that one idea into the architecture that replaced recurrence.

Topics in this section:

* [[Encoder-Decoder Architectures with Attention]]: where attention began, letting a decoder look back at its input.
* [[Self-Attention from Scratch]]: a sequence attending to itself, built step by step.
* [[Multi-Head Attention]]: several attention mechanisms side by side.
* [[Positional Encoding]]: telling a position-blind mechanism where each item sits.
* [[Why Attention Replaced Recurrence]]: what recurrent networks cost that attention does not.
* [[Building and Training a Small GPT]]: everything assembled into a language model you can train.