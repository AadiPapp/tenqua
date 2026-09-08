---
name: fsd-secure
description: SIMULATION. Fake camera scores that almost always emergency-stop. Does not drive a car.
author: AadiPapp
version: 0.1.0
license: MIT
---

# SIMULATION. PolaBea / fsd-secure

Random scores and an emergency stop. Does not drive.

Source: https://github.com/AadiPapp/tenqua (`builtin_skills/fsd-secure/SKILL.md`)

This skill implements a **Camera-Only Full Self-Driving** agent designed for maximum safety.
It runs in a simulated environment and uses **Dual-Pass Analysis** to verify clear paths.

## Safety Features
- **Dual-Pass Verification**: Two independent algorithms must agree the path is clear.
- **Temporal Consistency**: Requires 3 consecutive safe frames before acceleration.
- **Fail-Safe**: Any uncertainty triggers an immediate Emergency Stop.

## Commands

- `drive`: Start the autonomous driving simulation.
