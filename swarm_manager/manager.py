from __future__ import annotations

import docker


class SwarmManager:
    def __init__(self):
        try:
            self.client = docker.from_env()
        except Exception as e:  # noqa: BLE001
            raise RuntimeError(f"Could not connect to Docker daemon: {e}")

    def spawn_agent(self, image: str, name: str, command: str | None = None) -> str:
        """Spawn a new agent container."""
        try:
            container = self.client.containers.run(
                image,
                command=command,
                name=name,
                detach=True,
                labels={"type": "ai-agent-swarm"}
            )
            return container.id
        except docker.errors.APIError as e:
            raise RuntimeError(f"Failed to spawn agent {name}: {e}")

    def list_agents(self) -> list[dict[str, str]]:
        """List all running agents."""
        containers = self.client.containers.list(filters={"label": "type=ai-agent-swarm"}, all=True)
        return [
            {
                "id": c.short_id,
                "name": c.name,
                "status": c.status,
                "image": c.image.tags[0] if c.image.tags else "unknown"
            }
            for c in containers
        ]

    def kill_agent(self, name: str) -> bool:
        """Stop and remove an agent container."""
        try:
            container = self.client.containers.get(name)
            container.stop()
            container.remove()
            return True
        except docker.errors.NotFound:
            return False
        except Exception as e:  # noqa: BLE001
            raise RuntimeError(f"Failed to kill agent {name}: {e}")

    def nuke(self):
        """Kill all agents in the swarm."""
        agents = self.list_agents()
        for agent in agents:
            self.kill_agent(agent["name"])
