An **agent** is anything that **perceives** its surroundings through sensors and **acts** on them through actuators. The surroundings are its **environment**. A thermostat, a chess program, a chatbot and a delivery robot can all be described this way, and describing them this way is the first step in designing any of them.

**You need:** [[What Counts as AI]].

## Why start here

Before models, data or training, you have to say what the system is for: what it can observe, what it can do, and what counts as doing well. Get that wrong and the cleverest model solves the wrong problem.

![The environment sends percepts to the agent through its sensors; the agent sends actions back through its actuators.](_figures/agent-loop.svg)

The words are simple:

* **Sensors** are how information gets in: cameras, microphones, bumpers, or for software, files, messages and clicks.
* **Percept** is what the sensors report at one moment. The **percept sequence** is everything reported so far.
* **Actuators** are how the agent changes things: wheels, speakers, or for software, a reply, a database write, a purchase.
* **Environment** is everything outside the agent, including other people and other agents.

An agent need not have a body. A spam filter is an agent whose sensors are incoming email and whose only actuator moves a message to a folder.

## Describing a task: performance, environment, actuators, sensors

Stuart Russell and Peter Norvig's textbook *Artificial Intelligence: A Modern Approach* suggests writing down four things before designing anything, known by their initials as **PEAS**.

| | Delivery robot | Spam filter | Chess program |
| --- | --- | --- | --- |
| **Performance measure** | parcels delivered, time taken, no collisions | junk caught, real mail never lost | games won |
| **Environment** | an office with rooms, doors and people | a stream of email from strangers | the board and an opponent |
| **Actuators** | wheels, a parcel tray, a beeper | move to spam, or leave | choose a move |
| **Sensors** | position, bumpers, distance sensor | message text, sender, links | board position |

The **performance measure** is the part people skip. It is judged from outside, by what happens in the world, not by whether the agent thinks it did well. "Parcels delivered" alone would reward a robot that knocks people over to get there sooner, so the measure has to say that too.

## Trying PEAS on something new

For a greenhouse controller: performance is crop yield minus water and power used; the environment is the greenhouse and the weather; actuators are vents, pumps and lamps; sensors are temperature, humidity and light. Leave power out of the measure and the best agent runs every lamp all night.

## The agent function

In principle, an agent's whole behaviour is one table: for every possible percept sequence, the action it takes. That mapping is the **agent function**. The **agent program** is the code that actually produces it.

The distinction matters because the table is impossibly large. A robot with just 16 distinct percepts, run for 100 steps, has more possible percept sequences than there are atoms in the observable universe:

```python
percepts, steps = 16, 100
histories = sum(percepts ** t for t in range(1, steps + 1))
print(f"{histories:.1e} rows in the lookup table")
```

```output
2.8e+120 rows in the lookup table
```

So the craft of AI is writing a **small program** that behaves like a good, enormous table. Rules, search, and models learned from data are different ways of doing that. The next lesson, [[Five Agent Designs]], walks through the standard options.

## A first agent in Python

The delivery robot works on a grid. `#` is a wall, `R` is the robot and `D` is the desk that wants the parcel. This agent has one sensor, which tells it the direction of the desk and which neighbouring squares are free, and it takes the free step that brings it closest.

```python
OFFICE = ["#######",
          "#R....#",
          "#.###.#",
          "#....D#",
          "#######"]
MOVES = {"north": (-1, 0), "south": (1, 0), "west": (0, -1), "east": (0, 1)}

def find(symbol):
    return next((r, row.index(symbol)) for r, row in enumerate(OFFICE) if symbol in row)

def percept(at, desk):
    free = {name: (at[0] + dr, at[1] + dc) for name, (dr, dc) in MOVES.items()
            if OFFICE[at[0] + dr][at[1] + dc] != "#"}
    return free, desk

def agent(seen):
    free, desk = seen
    distance = lambda cell: abs(cell[0] - desk[0]) + abs(cell[1] - desk[1])
    return min(free, key=lambda name: distance(free[name]))

at, desk, path = find("R"), find("D"), []
while at != desk and len(path) < 20:
    seen = percept(at, desk)
    free, _ = seen
    move = agent(seen)
    at = free[move]
    path.append(move)
print(" ".join(path))
print("delivered" if at == desk else "gave up")
```

```output
south south east east east east
delivered
```

The loop is the whole pattern: `percept` is the sensors, `agent` is the decision, updating `at` is the actuator. It succeeds here, but it only ever looks one step ahead. Put a dead end between the robot and the desk and it will walk into it and bounce there for ever. Fixing that needs memory or planning, which is where the agent designs come in.

## Common misunderstandings

* **An agent is not necessarily a robot.** Most agents are software.
* **"Agent" now has a narrower meaning too.** In current products it often means a language model that calls tools in a loop. That is one kind of agent; the [[Agents]] course covers it.
* **The agent sees percepts, not the truth.** A faulty sensor gives a confident, wrong picture.

## Quick check

<details><summary>Why is "the robot moved as often as possible" a bad performance measure?</summary>
It scores the agent's own activity instead of the result wanted. A robot circling an empty corridor would score highly while delivering nothing.
</details>

<details><summary>What is the difference between an agent function and an agent program?</summary>
The function is the complete mapping from percept sequences to actions, usually far too large to write down. The program is the compact code that produces that behaviour.
</details>

## Key terms

* **Agent:** something that perceives its environment through sensors and acts on it through actuators.
* **Environment:** everything outside the agent that it senses and affects.
* **Percept:** what the agent's sensors report at one moment.
* **Performance measure:** the outside standard by which the agent's behaviour is judged.
* **Agent function:** the mapping from every percept sequence to an action.
