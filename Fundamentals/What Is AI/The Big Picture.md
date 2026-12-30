Today's AI systems learn patterns from data and then use those patterns to predict, decide, generate or act. This page is the view from above: the loop they share, and how machine learning, deep learning and generative AI differ. Everything after it fills in the detail.

**You need:** nothing. Start here.

## The loop behind most of AI today

![Data goes into learning, which produces a model holding patterns. New input goes through the model to give an output or action.](_figures/learning-loop.svg)

Suppose a phone company wants to know which customers are about to leave.

1. **Data:** past customers, with their age, usage, complaints and whether they cancelled.
2. **Learning:** a training procedure looks for what separates those who left from those who stayed.
3. **Model:** the result, a set of numbers that stores those patterns.
4. **Inference:** you give the model a current customer it has never seen.
5. **Output or action:** it estimates, say, an 82% chance of cancelling, and someone decides to call them.

The first three steps build the model. The last two use it. The same loop describes a photo app that recognises faces and a chatbot that writes replies; what changes is the data, the kind of model and the output.

Not all AI works this way. Route finding and rule-based systems involve no learning, and you will meet them in [[Classic AI]].

## What learning leaves behind

After training, the past customers can be set aside. What remains is the model: numbers that say, for instance, how strongly three complaints in a month point towards leaving. That is why it can judge a customer it has never met, and why it can be wrong about one unlike any it learned from.

## Machine learning, deep learning, generative AI

| | Machine learning | Deep learning | Generative AI |
| --- | --- | --- | --- |
| What it is | Learning behaviour from data | Machine learning with many-layered neural networks | AI that produces new content |
| Typical question | "Will this payment be fraudulent?" | "What is in this image?" | "Write a reply to this email." |
| Typical input | Tables of chosen features | Images, audio, text | A prompt: text, images or audio |
| Who designs the features | Often a person | Mostly learned | Mostly learned |
| Common models | Linear models, trees, support vector machines | Convolutional networks, Transformers | Transformers, diffusion models |
| Data and computing | Often modest | Usually large | Usually very large |

These are tendencies, not rules. The columns also overlap: most generative AI today is deep learning, and deep learning is a kind of machine learning. The next topic, [[AI, ML, DL and Generative AI]], draws the boundaries properly.

## The order of this site

The courses go from ideas, to the mathematics, to learning from data, to neural networks, and then to the systems built from them: language models, retrieval and agents. [[A Map of Modern AI]], at the end of this chapter, shows where each one fits.
