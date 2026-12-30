There are two ways to make a computer do something. You can write down the steps, or you can give it examples and let it find the steps. Most of modern AI comes from choosing the second, and it helps to know exactly what you gain and lose.

**You need:** [[AI, ML, DL and Generative AI]].

![With rules, a person writes the program. With learning, examples and a training procedure produce it; the result is then used on new inputs.](_figures/rules-vs-learning.svg)

## Where rules work

A rule is the right tool when you can state the behaviour completely: adding tax, checking that a date is valid, refusing a withdrawal larger than the balance. Rules are exact, explainable and need no data.

## Where rules break

Now try to write rules that recognise a handwritten "7". Some have a crossbar, some a hook, some lean. Each rule you add catches one style and misfires on another. The problem is not effort. You recognise a seven without being able to say how, so you cannot write it down.

The same happens with spam, speech and faces. Spam adds a second difficulty: its authors change it to get past your rules.

## What learning changes

In **machine learning** you write two other things instead:

1. a **model**: a family of possible programs, controlled by numbers called parameters;
2. a **training procedure**: a way to adjust those numbers until the program agrees with your examples.

The examples now carry the knowledge. New kinds of spam are handled by adding examples and training again.

## Who writes the behaviour

With rules, your knowledge goes into the program line by line. With learning, it goes into the choice of examples. If every example of a "7" was written by one person, the model learns that person's handwriting, and no line of code will say so.

## What you give up

| | Rules | Learning |
| --- | --- | --- |
| Needs examples | No | Yes, often many |
| Why did it decide that? | Read the rule | Can be very hard to say |
| Behaviour on unfamiliar input | Whatever you wrote | Unpredictable unless tested |
| Adapts to change | Someone edits it | Retrain on new data |
| Mistakes | Gaps in your reasoning | Gaps and biases in your data |

Choose by the problem. If the rule is known and must hold, write it. If you can collect examples of the right behaviour but cannot describe it, learn it. Many systems do both: a learned model suggests, and hand-written rules limit what it may do.

The next lesson builds both kinds of spam filter and runs them: [[Learning a Spam Filter in Python]].

## Questions to test yourself

<details><summary>A bank must block any payment to a sanctioned account. Rules or learning?</summary>
Rules. The requirement is exact and must always hold. A learned model might additionally flag suspicious payments that no rule describes.
</details>

<details><summary>Why can you recognise a friend's face but not write a program for it by hand?</summary>
You can do it without being able to state how. Learning from examples does not require anyone to state the rule.
</details>

## Key terms

* **Rule-based system:** behaviour written out by a person.
* **Model:** a family of programs controlled by adjustable parameters.
* **Training:** adjusting the parameters so the model agrees with examples.
