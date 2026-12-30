[[Generative vs Discriminative Models]] in Machine Learning draws the line; this section walks the deep architectures that learn to generate rather than only recognise, from a bottleneck that reconstructs to one that denoises.

Topics in this section:

* [[Variational Autoencoders]]: an autoencoder whose bottleneck is a distribution you can sample from.
* [[Generative Adversarial Networks]]: two networks trained against each other, one generating and one judging.
* [[Training Instabilities in GANs]]: why that contest is hard to referee, and what helps.
* [[Normalizing Flows]]: building a generator out of operations you can exactly invert and measure.
* [[Diffusion Models]]: what a model is trained to predict so that it can remove noise.
* [[Diffusion Sampling]]: turning noise into data, in many steps or few.
* [[Latent Diffusion]]: running diffusion in a compressed space, as image generators do.
* [[Flow Matching]]: learning a velocity that carries noise to data.
