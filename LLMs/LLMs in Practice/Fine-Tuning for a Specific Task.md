Fine-tuning changes the model's weights to do your task. It is one option among several, and often not the first.

**You need:** [[Supervised Fine-Tuning (SFT)|Supervised Fine-Tuning (SFT)]] and [[Direct Preference Optimization (DPO)]].

## Why the order

The options higher in the table are cheaper to try and to undo. A prompt changes in a minute. A fine-tuned model needs data, training, evaluation and hosting, and has to be redone when the base model is replaced.

Fine-tuning changes **behaviour and style** more reliably than it adds facts, which is why changing facts belong to retrieval.

## Try in this order

| Need | Try first |
| --- | --- |
| clearer behaviour | a better prompt with examples |
| facts that change or are private | retrieval ([[RAG]]) |
| exact output shape | [[Structured Output and Tool-Calling APIs]] |
| a consistent style or narrow skill at volume | fine-tuning |
| a cheaper, smaller model doing one job | fine-tuning |

## If you do

Write the eval first ([[Building Your Own Eval Set]]), start with [[LoRA and QLoRA|LoRA]], and compare against the best prompted baseline.

```python no-run
from trl import SFTTrainer, SFTConfig                 # Hugging Face TRL
from peft import LoraConfig
trainer = SFTTrainer(
    model="Qwen/Qwen3-8B",                            # any chat model you are licensed to use
    train_dataset=dataset,                            # records with a "messages" field
    args=SFTConfig(output_dir="out", num_train_epochs=2, learning_rate=2e-4),
    peft_config=LoraConfig(r=16, lora_alpha=32),
)
trainer.train()
```

```bench
id: lora-vs-full-finetune
title: Adapter or everything
fallback: Compare the number of trainable parameters for LoRA and full fine-tuning.
```

## Practise

<details><summary>Your facts change weekly. Fine-tune?</summary>
No. Retrieve them; retraining for every change is slow and unreliable.
</details>

## Key terms

* **Baseline:** what you already get without the change.
