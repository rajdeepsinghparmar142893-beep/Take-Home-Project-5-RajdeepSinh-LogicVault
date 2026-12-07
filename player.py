"""Player data used by the LogicVault game."""


class Player:
    """Store a player's name, time penalties, and final escape time."""

    def __init__(self, name):
        self.name = name
        self.penalties = 0
        self.escape_time = 0.0

    def add_penalty(self):
        """Add the standard 10-second penalty for a wrong answer."""
        self.penalties += 10

    def calculate_escape_time(self, actual_time):
        """Calculate and return actual time plus accumulated penalties."""
        self.escape_time = actual_time + self.penalties
        return self.escape_time
