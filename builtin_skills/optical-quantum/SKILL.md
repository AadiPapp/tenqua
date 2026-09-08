---
name: optical-quantum-kernel
description: SIMULATION. Bounded numeric kernel over vectors. Not a quantum computer.
author: AadiPapp
version: 0.1.0
license: MIT
---

# SIMULATION. optical-quantum-skill

Numeric kernel over two vectors, capped at 8 modes. Not a photonic computer.

Source: https://github.com/AadiPapp/tenqua (`builtin_skills/optical-quantum/SKILL.md`)

This skill simulates a photonic quantum computer that uses optical fibers for storage and linear optics for computation.
It calculates the quantum kernel (similarity) between two data vectors by encoding them into optical phases, passing them through simulated fibers (with loss), and interfering them.

## Security Features
- **Resource Bounding**: Capped at 8 modes to prevent resource exhaustion.
- **Input Validation**: Strict checks on input vector dimensions and limits.
- **Physics-Based Constraints**: Includes attenuation and phase noise for realism.

## Commands

- `simulate`: Run the quantum kernel simulation on two input vectors.
