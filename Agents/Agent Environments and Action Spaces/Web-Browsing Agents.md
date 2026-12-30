The agent reads a page and clicks, types and navigates. The page was built for people, and it changes.

**You need:** [[Agents and Environments]] and [[Kinds of Environments]].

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

## Failures

Pop-ups and banners in the way, content that loads late, two buttons with the same label, logins and CAPTCHAs, and **instructions hidden in the page** ([[Prompt Injection in Agent Contexts]]). [WebArena](https://arxiv.org/abs/2307.13854) is a benchmark of such tasks on realistic sites.

## Practise

<details><summary>Should an agent submit a payment form by itself?</summary>
Not without confirmation: the action is hard to undo.
</details>

## Key terms

* **Accessibility tree:** the browser's structured list of a page's elements.
