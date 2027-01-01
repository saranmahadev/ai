Today's models come from a few lines of work. Knowing them explains why they differ.

**You need:** [[Choosing an Architecture Family for a Task]] and [[Compute-Optimal Scaling (Chinchilla)]].

*Last reviewed January 2027.*

## The thread to follow

Each step answered a question left by the one before: can attention replace recurrence, can one pretrained model serve many tasks, what happens with far more scale, how to make a model follow requests, and how to make it reason. Read the table as that chain, not as a list of names.

## The main line

| When | Model | What it showed |
| --- | --- | --- |
| 2017 | [Transformer](https://arxiv.org/abs/1706.03762) | attention alone can replace recurrence |
| 2018 | GPT-1, [BERT](https://arxiv.org/abs/1810.04805) | pretrain once, adapt to many tasks |
| 2019 | GPT-2, [T5](https://arxiv.org/abs/1910.10683) | longer, useful free text; every task as text-to-text |
| 2020 | [GPT-3](https://arxiv.org/abs/2005.14165) | in-context learning from a few examples |
| 2022 | [Chinchilla](https://arxiv.org/abs/2203.15556), ChatGPT | train on more data; instruction tuning reaches the public |
| 2023 | [LLaMA](https://arxiv.org/abs/2302.13971), Llama 2 | strong models with downloadable weights |
| 2024 | reasoning models (OpenAI o1) | long reasoning trained with reinforcement learning |
| 2025 | [DeepSeek-R1](https://arxiv.org/abs/2501.12948), gpt-oss | open reasoning models |
| 2026 | many, open and closed | hybrid attention, contexts of a million tokens, and models that work for hours with tools |

## Three shapes

* **Encoder-only** (BERT): reads both directions; classification and search.
* **Encoder-decoder** (T5): input to output, such as translation.
* **Decoder-only** (GPT, Llama): predicts the next token; now dominant for assistants.

## Why decoder-only won for assistants

BERT sees both sides of a word, which helps it understand a sentence, but it was not trained to write one. A decoder-only model trained to continue text can generate, and with enough scale the same ability covers tasks that used to need separate models, stated as instructions. Encoder models remain widely used where the job is classifying or searching.

## What 2026 added

No single model stands for the year. Several lines moved at once, as [one careful review of it](https://magazine.sebastianraschka.com/p/the-state-of-llms-2026) describes:

* **Cheaper memory.** Nearly every new design attacks the cost of long texts: [[Multi-Head Latent Attention]], [[Hybrid Attention]], and, late in the year, [[Looped Transformers]].
* **Longer context.** Of the open models released in the second half of the year, more than half accept over a million tokens. Accepting is not the same as using well ([[Context Rot and Lost-in-the-Middle Effects]]).
* **More training by reward.** Two models with the *same* pretrained base differed widely after one had more reinforcement learning on more kinds of task ([[Reinforcement Fine-Tuning for Reasoning]]).
* **The program around the model.** Most technical work moved from chat windows to agents that read files and run commands. The same model scored very differently in different ones.

If you understand GPT-2, you still understand most of what is inside these models. The changes are about doing the same thing with less memory and less computing.

## Size is not a ranking

```python
models = [("BERT-base", 2018, 110e6), ("GPT-2", 2019, 1.5e9), ("T5-11B", 2019, 11e9), ("GPT-3", 2020, 175e9), ("Llama 2 70B", 2023, 70e9)]
for name, year, n in models:
    print(f"{year}  {name:12} {n / 1e9:7.2f}B parameters")
```

```output
2018  BERT-base       0.11B parameters
2019  GPT-2           1.50B parameters
2019  T5-11B         11.00B parameters
2020  GPT-3         175.00B parameters
2023  Llama 2 70B    70.00B parameters
```

Llama 2 70B is smaller than GPT-3 and generally more capable, thanks to more and better data and later training methods. Many large models are now mixtures of experts, where only part of the parameters is used per token.

```bench
id: llm-family-timeline
title: From millions to hundreds of billions
fallback: Step through major model families and watch size and shape change.
```

## Practise

<details><summary>Why did decoder-only models become the default for assistants?</summary>
One objective, next-token prediction, serves generation and, with prompting, most other tasks.
</details>

## Key terms

* **Model family:** releases sharing a design and training approach.
