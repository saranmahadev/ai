Everything in this subject so far has covered one piece of an agent at a time. This last section is about running the whole thing: seeing what an agent actually did across a long run, what it costs to keep it running, and a capstone that traces one goal through every stage this subject covered.

Topics in this section:

* [[Observability and Tracing for Agent Runs]]: recording every step, tool call and decision an agent made, so a run can actually be debugged after the fact.
* [[Production Agent Architecture]]: how the pieces in this subject fit into one running system.
* [[Long-Running Agents]]: keeping work going across context windows, restarts and retries.
* [[Scheduled and Event-Driven Agents]]: agents that begin without being asked.
* [[Cost and Latency of Agent Loops]]: why an agent's total cost and time can run far past a single LLM call's, and where that actually accumulates.
* [[Capstone: A Goal, Decomposed, Executed and Verified End to End]]: one goal, through planning, tool use, memory, reflection and verification, end to end.
