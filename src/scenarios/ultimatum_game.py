# scenarios/ultimatum_game.py

import random

class UltimatumGame:
    """A simple implimentation of the Ultimatum Game."""

    def __init__(self, proposer, responder, total_amount=10):
        self.proposer = proposer
        self.responder = responder
        self.total_amount = total_amount
        self.offer = None

    def run_round(self):
        """Execute one round of the game."""
        # 1. Proposer makes an offer
        self.offer = self.proposer.make_offer(self.total_amount)

        # 2. Responder decides to accept or rekect
        decision = self.responder.decide_on_offer(self.offer, self.total_amount)

        # 3. Update states based on the outcome
        if decision == "accept":
            self.proposer.state['wealth'] += self.total_amount - self.offer
            self.responder,state['wealth'] += self.offer
            return "accepted", self.offer
        else: #reject
            # Both get nothing
            return "rejected", 0
