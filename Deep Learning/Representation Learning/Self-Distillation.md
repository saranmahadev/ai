How can a network learn about pictures if nobody tells it what is in them? One of the strangest answers that works: let it imitate **itself**. Show it a small piece of a picture, and have it predict what its own slower twin says about the whole.

**You need:** [[Contrastive Learning]] and [[Averaging Weights During Training]].

## Student and teacher

Take a picture, and cut two pieces from it, in different places, sizes and colours.

* The **student** sees one piece, often a small one.
* The **teacher** sees another, a large one.
* Each puts out a probability over, say, a few thousand nameless classes.
* The student is trained to match the teacher.

And who is the teacher? No one else. It has the same shape as the student, and its weights are the running average of the student's ([[Averaging Weights During Training]]). It's simply a calmer version of the student from a little while ago.

To guess from an ear what the twin says about the whole dog, the student has to learn what goes with ears. That is **DINO** ([Caron and others, 2021](https://arxiv.org/abs/2104.14294)).

## The lazy way out

There's a catch. The two agree perfectly if both always say "class 5", whatever they see. The loss is zero, and nothing was learned. This is called **collapse**. [[Contrastive Learning]] avoids it by pushing other pictures away. Here there are no others, so something else must hold.

DINO uses two simple tricks on the teacher's output:

* **Centring:** subtract the average of its recent outputs. A class that is always chosen loses its advantage. This alone would push everything towards "all classes alike".
* **Sharpening:** a low temperature, which makes one class stand out. This alone would push towards "always the same class".

The two pull in opposite directions, and together they keep the balance.

```python
import numpy as np
def softmax(z, T):
    e = np.exp((z - z.max(1, keepdims=True)) / T); return e / e.sum(1, keepdims=True)

def learn(centring, sharp, seed=0, K=4, steps=3000):
    r = np.random.default_rng(seed)
    kinds = r.normal(0, 1.5, (4, 10))                                 # four kinds of "pictures", never named
    view = lambda k: kinds[k] + r.normal(0, 0.6, (len(k), 10))         # two looks at a thing differ
    student = r.normal(0, 0.1, (10, K)); bias = r.normal(0, 0.1, K)
    teacher, tbias, centre = student.copy(), bias.copy(), np.zeros(K)
    for _ in range(steps):
        k = r.integers(0, 4, 64); a, b = view(k), view(k)
        raw = b @ teacher + tbias
        target = softmax(raw - (centre if centring else 0), 0.05 if sharp else 1.0)
        d = (softmax(a @ student + bias, 0.2) - target) / 64 / 0.2
        student -= 0.02 * a.T @ d; bias -= 0.02 * d.sum(0)
        teacher = 0.99 * teacher + 0.01 * student; tbias = 0.99 * tbias + 0.01 * bias
        centre = 0.9 * centre + 0.1 * raw.mean(0)
    k = r.integers(0, 4, 2000); out = softmax(view(k) @ teacher + tbias - (centre if centring else 0), 0.05 if sharp else 1.0)
    pick = out.argmax(1)
    table = np.array([np.bincount(pick[k == j], minlength=K) for j in range(4)])
    return len({int(t.argmax()) for t in table}), out.max(1).mean()

for name, c, s in (("neither", False, False), ("only centring", True, False), ("only sharpening", False, True), ("both", True, True)):
    runs = [learn(c, s, seed) for seed in range(6)]
    print(f"{name:16} kinds kept apart: {np.mean([a for a, _ in runs]):.1f} of 4   how decided: {np.mean([b for _, b in runs]):.2f}")
```

```output
neither          kinds kept apart: 2.0 of 4   how decided: 0.25
only centring    kinds kept apart: 2.8 of 4   how decided: 0.25
only sharpening  kinds kept apart: 2.8 of 4   how decided: 1.00
both             kinds kept apart: 3.7 of 4   how decided: 0.99
```

## Reading the rows

Without sharpening, the network stays at 0.25: a quarter for each of four classes, which is to say nothing. With sharpening alone it's decided, and throws different kinds into the same class. With both, most kinds end up in classes of their own, although the network never learned a single name. It only knew that two looks belong together.

## What comes out

With large networks and many pictures, something remarkable appeared. The attention maps outline **objects**, as if the network had been taught to cut them out. And its vectors are so good that the simplest method, "take the nearest known picture", classifies well.

DINOv2 was trained on 142 million pictures ([2023](https://arxiv.org/abs/2304.07193)), and DINOv3 on far more ([2025](https://arxiv.org/abs/2508.10104)). Their vectors serve as a ready-made foundation for segmentation, depth and search, often without any further training.

## Compared with CLIP

[[CLIP and Shared Embedding Spaces|CLIP]] learns from captions. So it knows what people **mention**, and can be searched by words. Self-distillation learns from the pictures alone. So it also sees what nobody writes down: textures, parts and positions. For "find pictures of a wedding" take the first. For "which pixels belong together?" take the second.

## Be careful

* **Your choice of crops decides what it learns.** If colours are always changed, it learns to ignore colour. That's fine for dogs, and bad for ripe fruit.
* **The loss says little.** It can fall while the network collapses. Watch how many classes are in use.
* **It needs scale.** With a few thousand pictures, take a finished network instead.

## Practise

<details><summary>Why isn't the teacher trained directly?</summary>
Then both would run towards each other, and the lazy solution would be reached at once. Following slowly, it's a steady target.
</details>

<details><summary>What happens if both always see the same piece?</summary>
The task is solved by copying. Only the difference between the views forces it to learn what stays the same.
</details>

## Key terms

* **Self-distillation:** a network learning from a slowly moving average of itself.
* **Collapse:** giving the same output for everything, which satisfies the loss and learns nothing.
* **Centring and sharpening:** two adjustments to the teacher's output that together prevent collapse.
