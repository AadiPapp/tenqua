---
name: neuralink-decoder
description: SIMULATION. Synthetic cosine-tuning spikes mapped to cursor velocity. No brain, no implant.
author: AadiPapp
version: 0.1.0
license: MIT
---

# SIMULATION. NeuralEntropy / neuralink-decoder

Synthetic 64-neuron cosine-tuning model. Prints a trajectory. Does not decode a brain.

Source: https://github.com/AadiPapp/tenqua (`builtin_skills/neuralink-decoder/SKILL.md`)

This skill simulates a Brain-Computer Interface (BCI).
It generates synthetic neural spiking data based on cosine tuning (motor cortex model) and uses a linear decoder to reconstruct cursor velocity.

## Features
- **Neural Simulator**: Generates realistic spike trains for 64 neurons.
- **Decoder**: Maps spike rates to 2D velocity ($v_x, v_y$).
- **Visualization**: Prints the decoded trajectory.

## Commands

- `decode`: Run the simulation and decoding loop.
