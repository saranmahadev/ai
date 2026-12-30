The window is shared: instructions, history, passages and the **answer** all need room.

**You need:** [[Multi-Turn Conversation State and Memory]] and [[Cost and Latency of LLM APIs]].

## Why budget in advance

The window limit is hard: exceed it and the request fails or something is cut, often the end, which may be the question itself. Planning each part means your code decides what to drop, not chance.

## Count before you send

```python
window, instructions, question, answer_room = 16_000, 400, 100, 1_500
chunk_tokens = 500
for history in (0, 4_000, 12_000):
    free = window - instructions - question - answer_room - history
    print(f"history {history:6}: room for {max(0, free // chunk_tokens):2} chunks")
```

```output
history      0: room for 28 chunks
history   4000: room for 20 chunks
history  12000: room for  4 chunks
```

Long conversations quietly crowd out evidence. Summarise history before it does.

## Reading the figures

With no history there is room for 28 passages of 500 tokens. After 12,000 tokens of conversation there is room for 4, with the same question and the same documents, so the answer quality can fall simply because the chat got long. Count tokens with the model's own tokeniser; estimates from word counts are often off, especially for code and non-English text.

## More is not free

```python
price = 3.0 / 1e6                                  # per input token, illustrative
for k in (3, 10, 40):
    print(f"{k:2} chunks: ${k * 500 * price * 100_000:7,.0f} per 100,000 questions")
```

```output
 3 chunks: $    450 per 100,000 questions
10 chunks: $  1,500 per 100,000 questions
40 chunks: $  6,000 per 100,000 questions
```

Extra passages raise recall and also add distraction, delay and cost. Choose **k** by measuring answer quality, not by filling the window.

```bench
id: context-budget-tradeoff
title: Spend the window
fallback: Change history length and chunk size and see how many passages fit.
```

## Practise

<details><summary>What happens if no room is left for the answer?</summary>
The reply is cut off, or the request fails.
</details>

## Key terms

* **Token budget:** the planned share of the window for each part.
