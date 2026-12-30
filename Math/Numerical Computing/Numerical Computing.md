Computers do not do real-number maths exactly. They store numbers with a fixed number of digits, so results are rounded, very big or very small values fall off the ends, and nearly-equal quantities can cancel into garbage. Everything earlier in this subject assumed perfect arithmetic; this section shows where that breaks and the standard fixes that every machine-learning library uses.

Topics in this section:

* [[Floating Point]]: how real numbers are stored, and what is lost.
* [[Overflow and Underflow]]: numbers too large or too small.
* [[Numerical Stability]]: rewriting formulas so that rounding does no harm.
* [[Number Formats for Machine Learning]]: float32, float16, bfloat16 and 8-bit formats.
* [[Conditioning]]: problems that magnify errors however you compute.
* [[Random Numbers and Seeds]]: pseudo-randomness and reproducibility.
