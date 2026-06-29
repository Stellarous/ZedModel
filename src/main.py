# Main ABM program

from core.agent import BaseAgent
from core.environment import Environment
from cognition.clarion_wrapper import create_clarion_agent
from scenarios.ultimatum_game import UltimatumGame

def run_simulation():
    # 1. Create the environment
    env = Environment()

    # 2. Create two agents with thier cognitive artitectures
    clarion_proposer = create_clarion_agent("Proposer")
    clarion_responder = create_clarion_agent("Responder")

    proposer = BaseAgent("proposer_1", clarion_proposer)
    proposer.state['wealth'] = 100
    responder = BaseAgent("responder_1", clarion_responder)
    responder.state['wealth'] = 100

    # 3. Add agents to the environment
    env.add_agent(proposer)
    env.add_agent(responder)

    # 4. Run the Ultimatum Game scenario
    game = UltimatumGame(proposer, responder, total_amount=10)
    result, offer = game.run_round()

    print(f"Result: {result}, Offer: {offer}")
    print(f"Proposer wealth: {proposer.state['wealth']}")
    print(f"Responder wealth: {responder.state['wealth']}")

if __name__ == "__main__":
    run_simulation()
