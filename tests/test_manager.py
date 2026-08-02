import pytest
from unittest.mock import patch, MagicMock
from swarm_manager.manager import SwarmManager

@patch("swarm_manager.manager.docker.from_env")
def test_swarm_manager_list(mock_docker):
    mock_client = MagicMock()
    mock_docker.return_value = mock_client
    
    mock_container = MagicMock()
    mock_container.short_id = "123"
    mock_container.name = "agent-1"
    mock_container.status = "running"
    mock_container.image.tags = ["alpine:latest"]
    
    mock_client.containers.list.return_value = [mock_container]
    
    manager = SwarmManager()
    agents = manager.list_agents()
    
    assert len(agents) == 1
    assert agents[0]["name"] == "agent-1"
    assert agents[0]["id"] == "123"

@patch("swarm_manager.manager.docker.from_env")
def test_swarm_manager_spawn(mock_docker):
    mock_client = MagicMock()
    mock_docker.return_value = mock_client
    
    mock_container = MagicMock()
    mock_container.id = "12345"
    mock_client.containers.run.return_value = mock_container
    
    manager = SwarmManager()
    cid = manager.spawn_agent("alpine:latest", "agent-2")
    
    assert cid == "12345"
    mock_client.containers.run.assert_called_once()
