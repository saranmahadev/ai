A modern AI assistant is not one invention. It is a stack of ideas, and each course on this site explains a layer. This map shows how the layers connect, so you always know why you are learning something.

**You need:** [[Rules vs Learning]] and [[Narrow, General and Super AI]].

## How a modern assistant is put together

![Building a model runs from data through pretraining and tuning to a model. Using it adds your request, retrieved documents and tools around that model.](_figures/assistant-stack.svg)

Follow one question, "what changed in our refund policy?", through the right-hand side:

1. Your words are split into tokens and fed to the model.
2. A **retrieval** step finds the relevant policy documents, because the model was never trained on them.
3. The model reads the question and the documents together and predicts a reply, one token at a time.
4. If it needs to do something, such as look up an order, it calls a **tool**. When it chooses its own steps in a loop, we call it an **agent**.

Everything on the left happened earlier, once, at great cost. Everything on the right happens for each request.

## A kitchen analogy

Pretraining is years of general cooking school, tuning is learning this restaurant's way of working, and each request is one order. Retrieval hands the cook today's menu, and tools let them use the oven.

## Which course explains which part

| Question | Course |
| --- | --- |
| What is an intelligent system at all? | AI Fundamentals (this course) |
| How do I read and run the examples? | [[Programming and Tools]] |
| What language are models written in? | [[Math]] |
| How does anything learn from data? | [[Machine Learning]] |
| How do many-layered networks learn? | [[Deep Learning]] |
| How does anything learn from trial and error? | [[Reinforcement Learning]] |
| What other kinds of neural computing are there? | [[Neural Networks]] |
| What is the architecture inside language models? | [[Transformers]] |
| How are text, images and sound generated? | [[Generative AI]] |
| How is a language model trained and aligned? | [[LLMs]] |
| How does a model use your documents? | [[RAG]] |
| How does a model take actions? | [[Agents]] |

## Choosing a route

* **To understand AI without building it:** this course, then the opening chapters of Machine Learning, LLMs and Agents.
* **To build applications on existing models:** this course and Programming and Tools, then LLMs, RAG and Agents, dipping into Math as needed.
* **To understand how models work inside:** every course in order. Do not skip linear algebra, calculus and probability.

## Questions to test yourself

<details><summary>Why does the assistant need retrieval for a company's refund policy?</summary>
The model's parameters only reflect the data it was trained on. A private or recently changed document has to be supplied at the time of the request.
</details>

<details><summary>Which parts happen once, and which for every request?</summary>
Collecting data, pretraining and tuning happen in advance. Reading the request, retrieving documents, generating tokens and calling tools happen every time.
</details>
