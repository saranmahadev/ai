Open-weight models can run on your own computer. The first question is whether it **fits in memory**.

**You need:** [[Open-Weight vs. Closed Models]] and [[Quantization]].

*Last reviewed January 2027.*

## Why run it yourself

Data stays on your machine, there is no per-request charge and it works offline. The limits are memory and speed, both of which you can estimate before downloading anything.

## Will it fit?

Weights need parameters × bytes each, plus room for the cache and overhead:

```python
for params in (3e9, 8e9, 70e9):
    sizes = {name: params * bits / 8 / 1e9 for name, bits in (("16-bit", 16), ("8-bit", 8), ("4-bit", 4))}
    print(f"{params / 1e9:3.0f}B: " + "   ".join(f"{k} {v:6.1f} GB" for k, v in sizes.items()))
```

```output
  3B: 16-bit    6.0 GB   8-bit    3.0 GB   4-bit    1.5 GB
  8B: 16-bit   16.0 GB   8-bit    8.0 GB   4-bit    4.0 GB
 70B: 16-bit  140.0 GB   8-bit   70.0 GB   4-bit   35.0 GB
```

A 4-bit 8B model fits on an ordinary laptop with 16 GB of memory.

## Speed

Generating each token reads the whole model once, so speed is roughly memory bandwidth ÷ model size:

```python
model_gb = 4.0
for device, bandwidth in (("laptop CPU", 60), ("unified-memory laptop", 200), ("desktop GPU", 900)):
    print(f"{device:22} about {bandwidth / model_gb:4.0f} tokens/s at most")
```

```output
laptop CPU             about   15 tokens/s at most
unified-memory laptop  about   50 tokens/s at most
desktop GPU            about  225 tokens/s at most
```

## Reading the estimates

An 8-billion-parameter model needs 16 GB in 16-bit and 4 GB in 4-bit, plus the cache, which grows with context length. The speeds are ceilings from memory bandwidth; real ones are lower. Lower precision is faster as well as smaller, at some cost in quality, so check the quantized model on your own tasks.

## Tools

[Ollama](https://ollama.com) and [llama.cpp](https://github.com/ggml-org/llama.cpp) for personal machines; [vLLM](https://github.com/vllm-project/vllm) for serving many users.

```python no-run
from transformers import pipeline                        # downloads several gigabytes on first use
chat = pipeline("text-generation", model="Qwen/Qwen3-0.6B")
print(chat([{"role": "user", "content": "Why is the sky blue?"}], max_new_tokens=200)[0]["generated_text"][-1]["content"])
```

Download from the official publisher and check the licence.

## Practise

<details><summary>What should you check after choosing a smaller quantization?</summary>
Quality: it can drop, so test it on your task.
</details>

## Key terms

* **GGUF:** a file format for quantized models used by llama.cpp.
