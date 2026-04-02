"""
score_tracker.py
================
Simple, immutable-style score tracker for the RPS game session.
Keeps track of wins, losses, draws and total rounds played.
"""


class ScoreTracker:
    """
    Tracks game scores across multiple rounds.

    Attributes:
        user_score     (int): Rounds the user won
        computer_score (int): Rounds the computer won
        draws          (int): Rounds that ended in a draw
    """

    def __init__(self):
        self.user_score:     int = 0
        self.computer_score: int = 0
        self.draws:          int = 0

    # ── Public API ─────────────────────────────────────────────────────────────

    @property
    def total_rounds(self) -> int:
        """Total number of rounds played so far."""
        return self.user_score + self.computer_score + self.draws

    def update(self, outcome: str) -> None:
        """
        Update scores based on the round outcome.

        Args:
            outcome: 'win', 'lose', or 'draw' (from the user's perspective)
        """
        if outcome == "win":
            self.user_score += 1
        elif outcome == "lose":
            self.computer_score += 1
        else:
            self.draws += 1

    def summary(self) -> dict:
        """Return scores as a plain dictionary (useful for serialisation)."""
        return {
            "user":     self.user_score,
            "computer": self.computer_score,
            "draws":    self.draws,
            "total":    self.total_rounds,
        }

    def reset(self) -> None:
        """Reset all counters to zero."""
        self.user_score     = 0
        self.computer_score = 0
        self.draws          = 0

    def __str__(self) -> str:
        return (
            f"You {self.user_score} — {self.computer_score} Computer  "
            f"(Draws: {self.draws} | Rounds: {self.total_rounds})"
        )
