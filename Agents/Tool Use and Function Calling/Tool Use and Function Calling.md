Calling one tool correctly is a solved problem, already covered in LLMs. An agent calling from a toolbox of fifty tools, across dozens of steps, with some of those calls failing or returning something unexpected, is a different and harder problem — this section is about keeping that reliable at scale.

Topics in this section:

* [[Tool Selection Among Many Candidates]]: picking the right tool out of a large toolbox, not just the right arguments for one.
* [[Parallel vs. Sequential Tool Calls]]: when an agent can fire off several tool calls at once, and when one call has to wait for another's result.
* [[Handling Tool Errors and Retries]]: what an agent does when a tool call fails, times out, or returns garbage.
* [[Tool Result Verification]]: checking a tool's output before trusting it, instead of feeding it straight into the next step.
* [[Designing Tools for Agent Reliability]]: what makes a tool's interface easy for an agent to use correctly, versus one it keeps misusing.
* [[Undo, Dry Runs and Reversible Actions]]: designing actions so that the inevitable mistake is cheap.
* [[Code as a Tool-Calling Interface]]: writing and running a snippet of code as the action itself, instead of calling one fixed tool at a time.
* [[Model Context Protocol and the Tool Ecosystem]]: the open standard for plugging tools into AI applications, and what to trust.
* [[Agent Skills]]: folders of know-how an agent opens only when a task needs them.
