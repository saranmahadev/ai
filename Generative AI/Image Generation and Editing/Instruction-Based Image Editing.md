"Make it night." An **instruction editor** takes an image and a sentence and returns the edited image.

**You need:** [[Cross-Attention Conditioning for Generation]].

## Training data had to be made

Pairs of before, instruction and after are rare. **InstructPix2Pix** generated them: a language model wrote instructions, and an image generator produced matching pairs ([Brooks and others, 2022](https://arxiv.org/abs/2211.09800)).

## Why two

"Stay like this picture" and "obey this sentence" pull in different directions, and users want to set them separately.

## Two guidance knobs

With two conditions, image I and text T:

$$\tilde{s} = s_{\varnothing} + g_I\,(s_I - s_{\varnothing}) + g_T\,(s_{I,T} - s_I)$$

```python
import numpy as np
nothing, image, both = np.array([0.0, 0.0]), np.array([1.0, 0.0]), np.array([1.0, 1.0])
# first axis: resemblance to the input; second: following the instruction
for g_image, g_text in ((1, 1), (1.5, 7.5), (3, 7.5), (1.5, 12)):
    s = nothing + g_image * (image - nothing) + g_text * (both - image)
    print(f"g_image {g_image:4}, g_text {g_text:4}: pull {s.tolist()}")
```

```output
g_image    1, g_text    1: pull [1.0, 1.0]
g_image  1.5, g_text  7.5: pull [1.5, 7.5]
g_image    3, g_text  7.5: pull [3.0, 7.5]
g_image  1.5, g_text   12: pull [1.5, 12.0]
```

Raise g_I to stay closer to the original; raise g_T to follow the instruction harder.

## Reading the settings

Each row shows how hard each condition pulls. Raising the image scale from 1.5 to 3 with text fixed keeps more of the original. Raising text from 7.5 to 12 pushes the instruction, at the risk of changing things nobody asked for. When an edit fails, try moving one knob at a time.

## Common failures

Changing more than asked, altering identity, and failing at spatial instructions. Edits to images of real people raise consent and authenticity issues ([[Watermarking and Synthetic Media Provenance]]).

## Practise

<details><summary>The edit changes the whole scene. Which knob?</summary>
Increase image guidance or lower text guidance.
</details>

## Key terms

* **Image guidance:** how strongly the output is held to the input image.
