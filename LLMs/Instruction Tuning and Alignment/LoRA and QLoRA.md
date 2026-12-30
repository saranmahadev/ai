Fine-tuning a large model normally means storing and updating every weight. **LoRA** trains two thin matrices instead; **QLoRA** also keeps the frozen weights in 4 bits.

**You need:** [[Supervised Fine-Tuning (SFT)]] and [[Parameter-Efficient Adaptation for Generation]].

![A large frozen matrix plus the product of a tall thin matrix and a short wide one.](_figures/lora.svg)

## Why two thin matrices are enough

The change to a weight matrix W is written as BA, where A has r rows and B has r columns, with r small, such as 8 or 16. This can only express changes of **rank r**, a restriction that works because adapting to a task usually needs a much simpler change than the original training did. B starts at zero, so training begins from the unchanged model.

## The arithmetic

```python
d, layers, matrices, rank = 4096, 32, 4, 16
full = d * d * matrices * layers
lora = 2 * d * rank * matrices * layers
print(f"attention weights {full / 1e9:.1f}B, LoRA parameters {lora / 1e6:.1f}M ({lora / full:.1%})")
```

```output
attention weights 2.1B, LoRA parameters 16.8M (0.8%)
```

## Memory

```python
params = 7e9
for name, weight_bytes, training_extra in (("full fine-tune, 16-bit", 2, 10), ("LoRA on 16-bit", 2, 0), ("QLoRA on 4-bit", 0.5, 0)):
    gb = params * (weight_bytes + training_extra) / 1e9
    print(f"{name:24} at least {gb:5.0f} GB")
```

```output
full fine-tune, 16-bit   at least    84 GB
LoRA on 16-bit           at least    14 GB
QLoRA on 4-bit           at least     4 GB
```

The full figure counts gradients and optimiser states for every weight; adapters need them only for the few trained numbers. Activations come on top. [QLoRA](https://arxiv.org/abs/2305.14314) made it possible to tune large models on one GPU.

## Reading the figures

The adapter is under 1% of the attention weights. That removes most of the memory for optimiser states, taking the minimum from 84 GB to 14 GB; storing the frozen weights in 4 bits takes it to 4 GB. The cost is some accuracy on tasks that need large changes, and slower training steps with quantized weights. One base model can serve many adapters, one per task or customer.

## Using it

```python no-run
from peft import LoraConfig, get_peft_model       # the Hugging Face PEFT library
config = LoraConfig(r=16, lora_alpha=32, target_modules=["q_proj", "v_proj"], lora_dropout=0.05)
model = get_peft_model(model, config)             # `model` is a loaded transformers model
model.print_trainable_parameters()
```

After training, the adapter can be kept separate and swapped, or merged into the weights.

## Practise

<details><summary>What does the rank control?</summary>
How complex a change the adapter can express, and its size.
</details>

## Key terms

* **Adapter:** the small trained matrices.
