# core/agent.py

class BaseAgent:
    """A base agent with an ID, cognitive artitecture, and state."""

    def __init__(self, agent_id, clarion_agent):
        self.id = agent_id
        self.clarion_agent = clarion_agent # The pyClarion agent instance
        self.state = {} # Holds dynamic states like wealth, reputation, etc.

    def perceive(self, stimulus):
        """Feed a stimulus to the agent's cognitive artitecture."""
        # This will interface with the pyClarion agent's input mechanisms
        pass

    def decide(self, context):
        """Have the agent make a decision based on its internal state and context."""
        # This will trigger the pyClarion agent's decision-making process
        pass

    def act(self, action):
        """Perform and action in the environment."""
        # This will trigger the pyClarion agent's learning mechanisms.
        pass


