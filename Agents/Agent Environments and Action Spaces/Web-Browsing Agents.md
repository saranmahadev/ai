The agent reads a page and clicks, types and navigates. The page was built for people, and it changes.

**You need:** [[Agents and Environments]] and [[Kinds of Environments]].

## Why the web is hard for agents

People recognise a search box by its look and place. An agent has to work from markup that mixes content with layout and advertising, or from a picture. The page may change after every action, so what was element 3 a moment ago may be something else now.

## What the agent sees

Usually not pixels but a simplified list of elements:

```python
from html.parser import HTMLParser
class Elements(HTMLParser):
    def __init__(self):
        super().__init__(); self.found, self.open = [], None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "input":
            self.found.append(f"input '{a.get('placeholder', '')}'")
        elif tag in ("a", "button"):
            self.open = tag
    def handle_data(self, data):
        if self.open and data.strip():
            self.found.append(f"{self.open} '{data.strip()}'"); self.open = None

page = """<div class="hero"><style>.x{}</style><input placeholder="Search trains">
<button>Search</button><a href="/offers">Offers</a><div>Lots of decoration</div></div>"""
p = Elements(); p.feed(page)
for i, element in enumerate(p.found):
    print(f"[{i}] {element}")
```

```output
[0] input 'Search trains'
[1] button 'Search'
[2] a 'Offers'
```

The model can then say "click [1]", which is far more reliable than guessing coordinates.

```bench
id: web-action-targeting
title: Find the right element
fallback: Step through choosing elements on a page that changes.
```

## Reading the list

A few hundred characters of markup became three elements the model can choose among; the styling and decorative text are gone. This little parser misses a lot, such as icon buttons with no text, menus built from plain `div`s and anything drawn on a canvas. Real agents use the browser's accessibility tree, sometimes with a screenshot, and must **re-read the page** after each action before choosing the next.

## Failures

Pop-ups and banners in the way, content that loads late, two buttons with the same label, logins and CAPTCHAs, and **instructions hidden in the page** ([[Prompt Injection in Agent Contexts]]). [WebArena](https://arxiv.org/abs/2307.13854) is a benchmark of such tasks on realistic sites.

## Practise

<details><summary>Should an agent submit a payment form by itself?</summary>
Not without confirmation: the action is hard to undo.
</details>

## Key terms

* **Accessibility tree:** the browser's structured list of a page's elements.
