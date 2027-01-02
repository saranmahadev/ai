The last part of this subject: adapting a model to a specific task, prompting and serving it as part of a real product, the practical failure modes of each, and a capstone that traces the whole subject from raw pretraining to an aligned, usable assistant.

Topics in this section:

* [[Fine-Tuning for a Specific Task]]: adapting a pretrained, aligned model to one narrow job.
* [[Catastrophic Forgetting in Fine-Tuning]]: when teaching a model something new makes it worse at what it already knew.
* [[Unlearning]]: forgetting on purpose, and why it is usually only silence.
* [[Editing a Fact]]: changing one thing a model believes, without retraining.
* [[System Prompts and Prompt Templates]]: the hidden instructions that shape every response before a user's own words arrive.
* [[The Instruction Hierarchy]]: whose word counts when two instructions disagree?
* [[Context Engineering]]: deciding what goes into the window, and in what order.
* [[Structured Output and Tool-Calling APIs]]: getting a model's output into a shape your code can rely on.
* [[Language Models for Code]]: why code is special, and how models learn to fill a gap.
* [[Decision Models]]: a choice and a probability instead of an essay.
* [[Model Merging and Weight Averaging]]: combining several fine-tuned models into one, without training a new one from scratch.
* [[Running a Model Locally]]: memory, speed and tools for open-weight models.
* [[Cost and Latency of LLM APIs]]: what actually determines how much a request costs and how long it takes.
* [[Model Theft]]: how answers leak the model behind them.
* [[Choosing a Model for a Task]]: matching a model's size, cost and capabilities to what a task actually needs.
* [[Guardrails and Deployment-Time Safety Filters]]: the checks that run around a model in production, not inside it.
* [[Capstone: Pretraining to Aligned Assistant, Traced End to End]]: following one model through every stage this subject covered, in order.
