From the mid-1980s the field's centre moved from writing knowledge to estimating it from data, using statistics and clearer ways of measuring success.

**You need:** [[Expert Systems and AI Winters]].

## Neural networks return

In 1986 David Rumelhart, Geoffrey Hinton and Ronald Williams [showed that **backpropagation**](https://doi.org/10.1038/323533a0) could train networks with hidden layers that learn useful internal features. Related versions of the idea existed earlier; this paper made it widely known. It removed the obstacle that had stopped the perceptron. By the late 1990s Yann LeCun's convolutional networks were reading handwritten digits on bank cheques.

## Statistics takes the lead

Networks were still hard to train and data was modest, so other methods often did better:

* **Probabilistic models**, such as Bayesian networks, gave a disciplined way to reason under uncertainty.
* **Support vector machines** (1990s) found well-placed boundaries between classes and came with solid theory.
* **Ensembles**, such as random forests and boosting, combined many simple models into strong ones.

Just as important was a change of habit: shared datasets, a held-out test set and reported numbers, so that methods could be compared honestly. You saw the reason in [[Learning a Spam Filter in Python]].

## What a held-out test changed

Before shared tests, each team could show the examples its system handled well. With one dataset and a hidden test portion, a claim became a number anyone could check, and weak ideas were dropped sooner.

## Milestones

* **1997:** IBM's **Deep Blue** defeated world chess champion Garry Kasparov in a match, using massive search and hand-tuned evaluation. It was a triumph of the older approach and specialised hardware.
* **2006:** Hinton and colleagues showed that deep networks could be trained well by setting them up one layer at a time, renewing interest in depth.
* **2009:** **ImageNet** began providing millions of labelled photographs.
* **2011:** IBM's **Watson** beat champion players at the quiz show Jeopardy!.

By 2011 the pieces for the next step were in place: large datasets from the web, graphics processors that could do the arithmetic quickly, and training methods that worked better than before.

## Questions to test yourself

<details><summary>Why did a shared test set change the field?</summary>
Methods could be compared on the same unseen data, so claims could be checked and real progress told apart from fitting one's own examples.
</details>
