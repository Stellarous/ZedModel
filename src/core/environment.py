# core/environment.py

from .agent import BaseAgent

class Environment:
    """The simoulation environment holding all agents and global states."""

    def __init__(self):
        self.agents = {} # Dictionary to store agents by their ID
        self.global_state = {} # Holds global variables like time, market conditions, etc.

    def add_agent(self, agent: BaseAgent):
        """Add an agent to the environment."""
        self.agents[agent.id] = agent

    def step(self):
        """Advance the simulation by one time step."""
        # This is where the main simulation loop logic will go.
        # For each agent, you would call agent.perceive(), agent.decide(), and agent.act().
        pass

    def get_agent_state(self, agent_id):
        """Get the current state of a specific agent."""
        return self.agents[agent_id].state if agent_id in self.agents else None
