From 2012, large neural networks trained on large datasets overtook hand-designed methods in one field after another, and then began generating text and images that the public could use directly.

**You need:** [[The Rise of Machine Learning]].

## The turning point

In the 2012 ImageNet competition a deep convolutional network by Alex Krizhevsky, Ilya Sutskever and Geoffrey Hinton, now called **AlexNet**, reached a top-5 error of 15.3%. The next best entry had 26.2%. It was trained on graphics processors. Within a few years nearly every competitive entry was a deep network.

## Spreading outward

* **2013:** [word2vec](https://arxiv.org/abs/1301.3781) learned vectors for words in which related words lie close together.
* **2014:** [generative adversarial networks](https://arxiv.org/abs/1406.2661) produced new images by setting two networks against each other.
* **2016:** DeepMind's [**AlphaGo**](https://doi.org/10.1038/nature16961) beat Lee Sedol at Go, combining deep networks with search and reinforcement learning. Both old traditions were inside it.
* **2017:** the [**Transformer**](https://arxiv.org/abs/1706.03762) replaced step-by-step processing of text with **attention**, which relates all positions at once and runs well in parallel.
* **2020:** [GPT-3](https://arxiv.org/abs/2005.14165), with 175 billion parameters, performed new tasks from a few examples written into the prompt. In the same year **AlphaFold 2** reached accuracy far beyond earlier methods at predicting protein structures.

## Why 2012 and not earlier

Backpropagation and convolutional networks already existed. What was new was the combination: over a million labelled images, graphics processors that could train a large network in days, and several practical tricks. Older ideas met enough resources.

## AI in public hands

Image generators built on **diffusion models** became widely available in 2022, and on 30 November 2022 OpenAI released **ChatGPT**. Instruction tuning and human feedback had turned a text predictor into an assistant people could talk to.

In 2024 the Nobel Prize in Physics honoured John Hopfield and Geoffrey Hinton for foundational work on neural networks, and half of the Chemistry prize went to Demis Hassabis and John Jumper for protein structure prediction.

Since late 2024, a visible direction has been **reasoning models**, which are trained to work through many intermediate steps before answering, often using reinforcement learning on problems whose answers can be checked (see [DeepSeek-R1](https://arxiv.org/abs/2501.12948), 2025). Another is **agents** that use tools and act over many steps; during 2026 much of the work with language models, programming above all, moved from chat windows to such agents.

This is recent history, and which of it will matter most is not yet clear. The questions that ended earlier booms are still worth asking: does it hold up outside the demonstration, what does it cost, and who is checking the results?

## Questions to test yourself

<details><summary>Which earlier ideas reappear inside AlphaGo?</summary>
Search from the symbolic tradition and learned neural networks from the connectionist one, together with learning from reward.
</details>

<details><summary>Name three things that made 2012's result possible.</summary>
A large labelled dataset (ImageNet), graphics processors for the computation, and improved methods for training deep networks.
</details>

## Sources

* A. Krizhevsky, I. Sutskever and G. Hinton, *ImageNet classification with deep convolutional neural networks*, 2012.
* A. Vaswani and colleagues, [Attention is all you need](https://arxiv.org/abs/1706.03762), 2017.
