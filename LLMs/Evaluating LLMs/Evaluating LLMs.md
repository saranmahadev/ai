Knowing whether an LLM is actually good — not just at one cherry-picked example, but systematically — means building and trusting the right measurement tools. This section covers how the field evaluates these models, and the specific ways those measurements can mislead if taken at face value.

Topics in this section:

* [[Benchmark Suites (MMLU, HELM, BIG-bench)]]: the standardized tests the field uses to compare models.
* [[Benchmark Contamination and Leakage]]: when a model has already seen the test, invalidating the score.
* [[ARC-AGI]]: puzzles that reading cannot prepare you for.
* [[Humanity's Last Exam]]: the hardest questions experts could write, and their errors.
* [[LLM-as-Judge Evaluation]]: using one model to grade another's output, and where that breaks down.
* [[Whether the Model Knows What It Knows]]: when "I'm sure" deserves belief.
* [[Capability Evaluation vs. Safety Evaluation]]: two different questions — can it, and should it — that need different tests.
* [[Leaderboards and Their Limits]]: what a ranked list of model scores does and doesn't tell you.
* [[Adversarial and Jailbreak Evaluation]]: testing a model against inputs specifically designed to break its guardrails.
* [[Building Your Own Eval Set]]: turning your task into cases you can rerun after every change.
* [[Interpreting Language Models]]: looking inside at the features a model uses.
* [[Tracing an Answer to Its Training Data]]: which of a trillion words made it say that?
* [[Steering Vectors]]: pushing a model along a direction while it runs.
