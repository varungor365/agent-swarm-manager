import argparse
import sys

from rich.console import Console
from rich.table import Table

from swarm_manager.manager import SwarmManager

console = Console()

def main():
    parser = argparse.ArgumentParser(description="🐝 Agent Swarm Manager")
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # Spawn command
    spawn_parser = subparsers.add_parser("spawn", help="Spawn a new agent")
    spawn_parser.add_argument("image", help="Docker image for the agent")
    spawn_parser.add_argument("name", help="Name of the agent container")
    spawn_parser.add_argument("--cmd", help="Command to run", default=None)
    
    # List command
    subparsers.add_parser("list", help="List all running agents")
    
    # Kill command
    kill_parser = subparsers.add_parser("kill", help="Kill an agent")
    kill_parser.add_argument("name", help="Name of the agent container")
    
    # Nuke command
    subparsers.add_parser("nuke", help="Kill ALL agents in the swarm")
    
    args = parser.parse_args()
    
    try:
        manager = SwarmManager()
    except RuntimeError as e:
        console.print(f"[bold red]Error:[/bold red] {e}")
        sys.exit(1)
        
    if args.command == "spawn":
        console.print(f"Spawning agent [bold cyan]{args.name}[/bold cyan] from image [bold yellow]{args.image}[/bold yellow]...")
        manager.spawn_agent(args.image, args.name, args.cmd)
        console.print("[bold green]Success![/bold green]")
        
    elif args.command == "list":
        agents = manager.list_agents()
        table = Table(title="🐝 Agent Swarm")
        table.add_column("ID", style="cyan")
        table.add_column("Name", style="magenta")
        table.add_column("Image", style="yellow")
        table.add_column("Status", style="green")
        
        for agent in agents:
            table.add_row(agent["id"], agent["name"], agent["image"], agent["status"])
            
        console.print(table)
        
    elif args.command == "kill":
        console.print(f"Killing agent [bold red]{args.name}[/bold red]...")
        if manager.kill_agent(args.name):
            console.print("[bold green]Agent terminated.[/bold green]")
        else:
            console.print(f"[bold red]Agent {args.name} not found.[/bold red]")
            
    elif args.command == "nuke":
        console.print("[bold red]Nuking the entire swarm...[/bold red]")
        manager.nuke()
        console.print("[bold green]Swarm eliminated.[/bold green]")
        
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
