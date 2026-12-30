The four terms are often used as if they meant the same thing. They do not: three of them describe **how** a system gets its behaviour, one inside the next, and the fourth describes **what** it produces.

**You need:** [[What Counts as AI]].

![Machine learning sits inside AI and deep learning inside machine learning. Generative AI cuts across them, because it is defined by producing new content; most of it today is deep learning.](_figures/ai-nesting.svg)

## The three nested terms

**Artificial intelligence** is the whole aim: systems that choose outputs or actions toward a goal. It includes methods with no learning at all, such as [[Search]] and hand-written rules.

**Machine learning** is the part of AI where behaviour is fitted to data. You choose a kind of model and supply examples; a training procedure sets the model's numbers.

**Deep learning** is machine learning with neural networks of many layers. Its distinctive strength is that it learns its own **features**, the intermediate descriptions of the input, instead of relying on a person to design them.

## Recognising a cat, three ways

A rule writer lists what a cat looks like. A machine learning engineer measures ear shape and whisker length and lets training weigh them. A deep network receives raw pixels and works out for itself which shapes matter.

## The fourth term

**Generative AI** produces new content: text, images, sound, code. It is named after the output, not the method. A program from decades ago that strung words together using counts of which word follows which was generative, and neither deep nor impressive. Today's generative systems are nearly all deep learning, which is why the two get confused.

A deep network need not be generative either: one that labels a photograph "cat" produces no new content.

## One problem, four ways

Take "deal with incoming email".

| Approach | How it works | Who decides what matters |
| --- | --- | --- |
| AI without learning | A rule: if the subject says "free prize", bin it | You write the rule |
| Classic machine learning | Count words; learn a weight for each from labelled mail | You choose the features (words, sender, links); training sets the weights |
| Deep learning | Feed the raw text to a network that learns its own representation | Training finds the features and the weights |
| Generative AI | Draft a reply to the message | A model that predicts text produces it, usually a deep network |

Moving down the table, you hand-design less and need more data and computing power. Down is not automatically better. With a few hundred examples in a neat table, classic methods are often the right choice, and a rule that must never be broken is better written than learned.

## Sorting real systems

* **A chess engine that only searches with hand-written scoring:** AI, not machine learning.
* **A decision tree predicting loan repayment:** machine learning, not deep learning.
* **A network recognising faces:** deep learning, not generative.
* **An image generator:** generative, and built with deep learning.
* **A chatbot:** generative and deep, usually wrapped in ordinary software with hand-written rules around it.

The last line is the normal case. Real products mix layers, so ask what each **part** does.

## Questions to test yourself

<details><summary>Is every machine learning system a deep learning system?</summary>
No. Decision trees, linear models and nearest-neighbour methods learn from data without any deep network.
</details>

<details><summary>Why is "generative AI" not simply a smaller circle inside deep learning?</summary>
Because it is defined by producing new content, whatever the method. Most current examples are deep learning, but simple statistical text generators were generative without being deep.
</details>

## Key terms

* **Machine learning:** setting a system's behaviour from data.
* **Deep learning:** machine learning with many-layered neural networks that learn their own features.
* **Feature:** a property of the input that a model uses to decide.
* **Generative AI:** AI that produces new content.
