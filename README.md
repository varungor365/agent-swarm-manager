<div align="center">

# 🐝 agent-swarm-manager

**Lightweight CLI for spawning and managing fleets of Dockerized AI coding agents.**

[![PyPI version](https://badge.fury.io/py/agent-swarm-manager.svg)](https://badge.fury.io/py/agent-swarm-manager)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

<br/>

</div>

---

## ✨ Why this exists

As Autonomous AI software engineers become more prevalent, managing them locally gets tricky. `agent-swarm-manager` gives you a dead-simple CLI to spawn sandboxed docker containers for your agents, monitor them, and nuke them when things go wrong.

### Features
- 🚀 **Fast Spawning:** Launch Dockerized agents in milliseconds.
- 📊 **Beautiful Dashboard:** Built-in `rich` table for real-time monitoring.
- 💣 **Nuke Command:** Instantly kill all agents if they start hallucinating or eating up RAM.

---

## 🚀 Quickstart

### Install
```bash
pip install agent-swarm-manager
```

*Note: Requires Docker daemon to be running.*

### Commands

**Spawn an Agent**
```bash
swarm spawn "ubuntu:latest" "agent-007" --cmd "sleep infinity"
```

**List Swarm**
```bash
swarm list
```

**Kill an Agent**
```bash
swarm kill "agent-007"
```

**Nuke the Swarm (Kill All)**
```bash
swarm nuke
```

---

## 🤖 AI Agent Context

See [CLAUDE.md](CLAUDE.md) for contribution guidelines.

---

## 📄 License

MIT © Varun Ruhella. See [LICENSE](LICENSE) for details.

## Who this is for

Agent Swarm Manager is for developers experimenting with multiple Dockerized AI coding agents and repeatable orchestration workflows. Treat agent-generated changes as untrusted until reviewed, and isolate execution environments appropriately.

## Why star this repository

Star this project if multi-agent coding workflows, Docker orchestration, or AI developer infrastructure is part of your research.
