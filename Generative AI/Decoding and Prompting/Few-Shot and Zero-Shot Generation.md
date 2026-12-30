**Zero-shot:** describe the task. **Few-shot:** also show examples. **Chain-of-thought:** ask for the steps before the answer.

**You need:** [[Prompting and In-Context Learning]].

## The same task, three ways

```text
Zero-shot
  Classify the review as positive or negative.
  Review: The battery died after a week.

Few-shot
  Review: Loved it, works perfectly. → positive
  Review: Arrived broken. → negative
  Review: The battery died after a week. →

Reasoning first
  A shop sells 3 pens for 2 euros. How much are 12 pens?
  Work step by step, then give the answer on the last line.
```

## Reading the three prompts

The first states the task and leaves the answer's form open: the model may reply "Negative.", "The review is negative" or a paragraph. The second shows the exact form, so the next line is almost certainly one word. The third asks for working **before** the answer, which matters: an answer written first cannot be changed by reasoning written after it.

## When examples help

They show the **format** and edge cases better than description. Choose examples that are varied and correct, balance the labels, and remember that the model may copy their length, style or even their answers.

## Reasoning steps

Writing intermediate steps gives the model more computation and somewhere to keep partial results, which improves multi-step problems in capable models ([Wei and others, 2022](https://arxiv.org/abs/2201.11903)). The written reasoning is not guaranteed to be how the answer was reached.

## Practise

<details><summary>Zero-shot keeps returning the wrong format. What next?</summary>
Show one or two examples of exactly the output you want, or constrain the output.
</details>

## Key terms

* **Shot:** one worked example in the prompt.
