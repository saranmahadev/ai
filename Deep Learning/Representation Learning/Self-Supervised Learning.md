**Self-supervised learning** makes the labels out of the data itself: hide something and predict it. It turns huge unlabelled collections into training material.

**You need:** [[Autoencoders]] and [[What Deep Networks Learn]].

## Pretext tasks

| Data | Task | Example |
| --- | --- | --- |
| text | predict the next token | GPT |
| text | fill in masked words | [BERT](https://arxiv.org/abs/1810.04805) |
| images | rebuild hidden patches | [masked autoencoders](https://arxiv.org/abs/2111.06377) |
| images, audio | match two views of one thing | contrastive methods |

The task is a pretext. What is wanted is the representation learned on the way.

## The trick

Every sentence already contains thousands of exercises: cover a word, and the word under your thumb is the answer. No person has to label anything, so the amount of training data is limited only by the amount of data.

## How training data appears for free

```python
sentence = "the cat sat on the mat".split()
print("next-token pairs:")
for i in range(1, 4):
    print("  ", " ".join(sentence[:i]), "→", sentence[i])
print("masked example:  ", " ".join("[MASK]" if i == 2 else w for i, w in enumerate(sentence)), "→", sentence[2])
```

```output
next-token pairs:
   the → cat
   the cat → sat
   the cat sat → on
masked example:   the cat [MASK] on the mat → sat
```

## Why it works

To predict well a model must pick up grammar, facts and structure. The usual recipe is to pretrain once on a vast unlabelled set, then [[Transfer Learning and Fine-Tuning|fine-tune]] on a small labelled one. It underlies today's large [[LLMs]].

## Choosing the task

The pretext decides what is learned. A task solvable by a shortcut (matching colours between two crops, say) teaches the shortcut.

## Practise

<details><summary>Who writes the labels in next-token prediction?</summary>
Nobody: the text itself supplies them.
</details>

## Key terms

* **Pretraining:** learning general representations before the target task.
