One agent can only hold one line of thought at a time. Splitting a task across several agents — each specialized, each potentially working in parallel — can get more done, but only if they're coordinated well enough that the pieces actually fit back together. This section is about the concrete patterns for wiring several agents together, and the specific ways that wiring can fail.

Topics in this section:

* [[Supervisor-Orchestrator Patterns|Supervisor/Orchestrator Patterns]]: one agent that routes work to specialists and never lets them talk to each other directly.
* [[Agent-to-Agent Protocols]]: how agents from different owners describe themselves and hand over work.
* [[Pipeline and Sequential Handoff]]: a fixed chain of agents, each one handing its output to the next.
* [[Swarm and Peer-to-Peer Coordination]]: agents that coordinate directly through shared state, with no central router.
* [[Debate and Adversarial Multi-Agent Setups]]: agents arguing opposite sides of a question to surface a better answer than either alone.
* [[Role Specialization in Agent Teams]]: giving each agent in a team a distinct job, instead of running identical copies of the same prompt.
* [[Coordination Failures and Deadlock]]: the specific ways a multi-agent system gets stuck, talks past itself, or duplicates work.
* [[When One Agent Is Better Than Many]]: the measured costs and gains, and how to decide.
