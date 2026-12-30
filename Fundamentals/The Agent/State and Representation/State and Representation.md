The **state** is what the agent needs to know about the situation in order to choose well: every fact that could change the right action, and ideally nothing else. How that state is **represented**, as numbers, a grid, a graph or something learned, decides what the agent can notice and how hard its problem becomes.

**You need:** [[Agents and Environments]] and [[PDA Loop]].

## What belongs in the state

Imagine handing a half-finished delivery to a colleague with a short note. What must it say? Where you are, where the parcel goes, that the battery is nearly flat. It need not list every corridor you passed.

A useful test: **if two situations call for different actions, the state must tell them apart.** If two situations always call for the same action, the state may treat them as one.

| System | In the state | Safely left out |
| --- | --- | --- |
| Delivery robot | position, destination, battery, whether it holds the parcel | the colour of the walls |
| Chess program | piece positions, whose turn, castling rights, en passant | most of the move history |

Chess shows that "left out" needs care. Two identical boards can differ in whether castling is still allowed, so that fact must be stored even though you cannot see it on the board. And draws by repetition depend on earlier positions, so a complete chess state keeps track of those too.

When the state holds everything from the past that affects the future, so that knowing the full history adds nothing, it is said to have the **Markov property**. Much of planning and reinforcement learning assumes it.

## Testing a fact

Ask whether changing it could change the best action. A low battery can turn "take the long route" into "go and charge", so it belongs. Wall colour changes nothing, so including it only splits identical situations into many that must each be learned.

## Every extra fact multiplies the problem

```python
facts = {"position": 100, "destination": 100, "battery level": 4,
         "obstacle ahead": 2, "carrying parcel": 2}
total = 1
for name, values in facts.items():
    total *= values
    print(f"+ {name:16} x{values:<4}-> {total:>8,} states")
print(f"20 more yes/no facts  -> {total * 2 ** 20:,} states")
```

```output
+ position         x100 ->      100 states
+ destination      x100 ->   10,000 states
+ battery level    x4   ->   40,000 states
+ obstacle ahead   x2   ->   80,000 states
+ carrying parcel  x2   ->  160,000 states
20 more yes/no facts  -> 167,772,160,000 states
```

This is the **state explosion** problem, also called the curse of dimensionality. Two remedies run through AI: **leave things out** that do not affect the decision, and **generalise**, so that what is learned in one state carries over to similar ones instead of treating each of billions separately.

## The same situation, written four ways

| Representation | The robot's situation | Makes easy | Makes hard |
| --- | --- | --- | --- |
| List of numbers | `[3, 7, 0.4, 1]` | feeding a learned model | saying what connects to what |
| Grid | a map with the robot marked | checking neighbours | very large or continuous spaces |
| Graph | rooms joined by doors | finding routes (see [[Search]]) | precise positions |
| Logical facts | `In(robot, lab)`, `Holding(parcel)` | reasoning and explaining (see [[Logic and Knowledge Representation]]) | noisy, uncertain input |

Modern systems often use a fifth, a **learned vector** (an embedding): a list of numbers that a model works out for itself, so that similar situations get similar numbers. It is powerful and hard to inspect.

The choice is not cosmetic. A route that takes one line of code to find on a graph is buried in a list of coordinates.

## When the agent cannot see the state

So far the agent has known its state exactly. Usually it does not: it has a noisy sensor and a door it cannot see round. [[Partial Observability and Belief States]] shows what to keep instead.

## Quick check

<details><summary>A robot's state is just its position. It picks up and drops off parcels. What goes wrong?</summary>
At the same position the right action differs depending on whether it is carrying a parcel, so the state cannot tell apart two situations that need different actions.
</details>

<details><summary>A robot has 50 positions and 3 battery levels. How many states is that, and how many if you add a yes/no fact?</summary>
150, and 300.
</details>

## Key terms

* **State:** the facts about a situation that are relevant to choosing an action.
* **Markov property:** the current state holds everything from the past that matters for the future.
* **State explosion:** the number of states multiplying with every fact added.
* **Representation:** the form in which the state is written down.
