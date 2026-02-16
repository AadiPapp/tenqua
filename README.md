# Tenqua: The Open AI Agent Framework

Tenqua is the open-source alternative to OpenClaw. It is designed to be **Local-First**, **Modular**, and **Secure**.

> "The best claw is the one you own." - Tenqua Manifesto

## Features
- **Local-First**: No cloud dependency. Your skills run on your machine.
- **Secure Sandbox**: Skills are isolated (v0.1 implements process isolation).
- **Compatible**: Supports standard `SKILL.md` metadata format.

## Built-in Skills
Tenqua comes with powerful skills out of the box:
1.  **Mac Cleanup**: `tenqua run cleanup`
2.  **Secure Android Transfer**: `tenqua run android`
3.  **Optical Quantum Kernel**: `tenqua run optical`
4.  **Space Autonomy**: `tenqua run autonomy`

## Quick Start

### 1. Installation
Clone the repository:
```bash
git clone https://github.com/tempguest/Tenqua.git
cd Tenqua
```

### 2. Usage
List available skills:
```bash
./bin/tenqua list
```

Run a specific skill:
```bash
# Run the Space Autonomy agent
./bin/tenqua run autonomy "0.1,0.1,0.1"

# Run the Mac Cleanup (dry-run)
./bin/tenqua run cleanup
```

## Contributing
We welcome contributions!
1.  Fork the repo.
2.  Create a new skill in `builtin_skills/` or `src/skills/`.
3.  Submit a Pull Request.

## License
MIT License
