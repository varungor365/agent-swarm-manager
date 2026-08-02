# agent-swarm-manager - AI Agent Guidelines

## Agent Context
If a user asks you to add new features to this manager:
1. Rely purely on the standard Python `docker` SDK. Avoid shelling out to the `docker` CLI.
2. Keep the CLI UI beautiful and readable using the `rich` library.
3. Make sure all containers spawned have the label `type=ai-agent-swarm` so the manager can track them.
