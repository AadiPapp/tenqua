---
name: mac-cleanup
description: SIMULATION / dry-run helper. Local cleanup script. Not a trillion-agent swarm, not CoreML.
author: AadiPapp
version: 0.1.0
license: MIT
---

# SIMULATION. MacPowerTools / mac-cleanup

Local cache/trash script. The ClawHub name MacPowerTools is this script, not a swarm and not CoreML.

Source: https://github.com/AadiPapp/tenqua (`builtin_skills/mac-cleanup/SKILL.md`)

This skill helps you reclaim disk space on your MacBook Pro by cleaning up:
- **System Caches**: Clears the user cache directory (`~/Library/Caches`).
- **Trash**: Empties the Trash (`~/.Trash`).
- **Old Downloads**: Deletes files in `~/Downloads` that are older than 30 days.

## Commands

- `cleanup`: standardized command to run the cleanup script.
