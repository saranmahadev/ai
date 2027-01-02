Ask an image generator for a diagram of a network with three labelled boxes, and you get something that looks like a diagram, with letters that are not letters. Ask a language model for the same thing as **SVG** or as a few lines of a plotting library, and you get a picture whose text is real text, whose arrows are in exact positions, and which you can edit by changing a number.

**You need:** [[Code Generation and Program Synthesis]] and [[Constrained and Structured Generation]].

## Two quite different jobs

| | Pixels | Code |
| --- | --- | --- |
| Good at | photographs, texture, style | diagrams, charts, icons, layout |
| Text in the picture | unreliable | exact |
| Editing | regenerate and hope | change one line |
| Scaling up | blurs or must be redrawn | perfect at any size |
| Version control | a binary blob | a readable diff |

For anything whose content is **structure** — boxes, arrows, axes, labels — generating a drawing program is the better route. And it is an ordinary code-generation problem, with one advantage: you can render the result and look at it.

## The loop that makes it work

Generating, rendering and checking turns a guess into something reliable:

```python
shapes = [{"box": "encoder", "x": 10, "y": 20, "w": 120, "h": 40},
          {"box": "decoder", "x": 100, "y": 45, "w": 120, "h": 40},
          {"box": "output", "x": 340, "y": 20, "w": 90, "h": 40}]

def overlaps(a, b):
    return (a["x"] < b["x"] + b["w"] and b["x"] < a["x"] + a["w"]
            and a["y"] < b["y"] + b["h"] and b["y"] < a["y"] + a["h"])

def check(shapes, width=400, height=140):
    problems = []
    for i, a in enumerate(shapes):
        if a["x"] < 0 or a["y"] < 0 or a["x"] + a["w"] > width or a["y"] + a["h"] > height:
            problems.append(f"{a['box']} falls outside the canvas")
        for b in shapes[i + 1:]:
            if overlaps(a, b):
                problems.append(f"{a['box']} overlaps {b['box']}")
    return problems or ["looks fine"]

for problem in check(shapes):
    print("before:", problem)
shapes[1]["y"] = 80                                                   # move the decoder down
shapes[2]["x"] = 260                                                  # pull the output box back on to the canvas
print("after: ", check(shapes)[0])
```

```output
before: encoder overlaps decoder
before: output falls outside the canvas
after:  looks fine
```

Nothing here is clever. It is the thing that a picture made of pixels does not allow: **asking questions of the drawing**. Does anything overlap? Is every label inside its box? Is any text wider than the space it has? Each answer goes back to the model as a correction, and two or three rounds fix most of what is wrong.

The figures in this course are made this way. A Python script places boxes and arrows, and it raises an error when a label is wider than its box, so a bad figure fails loudly instead of being published.

## Choose the right language for the job

* **A chart:** generate the plotting code, never the picture. The numbers stay visible and the chart can be regenerated when they change.
* **A diagram:** a text format such as Mermaid or Graphviz, where you describe what connects to what and a layout engine does the placing. Far more reliable than asking a model for coordinates.
* **An icon or a logo:** SVG paths directly. Models are mediocre at long path data, so expect to iterate.
* **A layout:** describe the constraints, not the pixels.

The general rule: let the model produce the **most abstract** description that still determines the picture, and let ordinary software do the rest. Asking for absolute coordinates puts the hardest part of the job on the part of the system that is worst at arithmetic.

## What goes wrong

* **Text that overflows.** The model cannot see how wide a word will be rendered. Measure it in code.
* **Invented syntax.** A plausible-looking attribute that the renderer ignores silently. Validate the output ([[Constrained and Structured Generation]]).
* **It looks right to the model.** If you let a model judge its own drawing from the code, it will describe what it meant. Render it and look, or have a vision model look.
* **Accessibility.** Generated SVG rarely has a title or sensible labels unless you ask.

## Practise

<details><summary>Why is a bar chart better generated as plotting code than as an image?</summary>
The numbers remain in the code, the axes and labels are exact, and regenerating it with new data is free.
</details>

<details><summary>Your model keeps producing overlapping boxes. What would help more than a better prompt?</summary>
Describe the graph and let a layout engine place the boxes. Positioning is arithmetic, and the model should not be doing it.
</details>

## Key terms

* **Vector graphics:** a picture described by shapes and coordinates rather than pixels.
* **Render-and-check loop:** drawing the output and testing properties of it automatically.
