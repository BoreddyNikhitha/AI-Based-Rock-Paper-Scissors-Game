"""
ai_opponent.py
==============
AI opponent for Rock, Paper, Scissors.

Two difficulty levels:
  • Easy  → pure random choice (no learning)
  • Hard  → frequency-based prediction: observe the user's move history,
            predict the most likely next move, then pick the counter.

The AIOpponent class is stateful — it remembers all moves the user has
made across the entire session so its predictions improve over time.
"""

import random
from collections import Counter
from game_logic import MOVES, BEATS


class AIOpponent:
    """
    Stateful AI opponent that learns from the user's move history.

    Attributes:
        difficulty (str)       : 'easy' or 'hard'
        user_history (list)    : All moves the user has played so far
    """

    def __init__(self, difficulty: str = "hard"):
        """
        Initialise the AI.

        Args:
            difficulty: 'easy' for random, 'hard' for predictive AI
        """
        if difficulty not in ("easy", "hard"):
            raise ValueError("difficulty must be 'easy' or 'hard'")

        self.difficulty = difficulty
        self.user_history: list[str] = []          # grows each round
        self._last_prediction: str | None = None   # stored for debug/display

    # ── Public API ─────────────────────────────────────────────────────────────

    def get_move(self) -> str:
        """
        Choose the AI's move for this round.

        Returns:
            One of 'rock', 'paper', 'scissors'
        """
        if self.difficulty == "easy" or not self.user_history:
            # No history yet (or easy mode) → fall back to random
            self._last_prediction = None
            return random.choice(MOVES)

        # ── Hard mode: predict & counter ──────────────────────────────────────
        predicted = self._predict_user_move()
        self._last_prediction = predicted
        counter   = self._counter_move(predicted)
        return counter

    def record_user_move(self, move: str) -> None:
        """
        Store the user's move AFTER the round so the AI can learn.

        Args:
            move: The move the user played this round
        """
        self.user_history.append(move)

    def get_prediction_info(self) -> str | None:
        """
        Return a human-readable string describing what the AI predicted,
        or None if it used random choice.
        """
        if self._last_prediction is None:
            return None
        return self._last_prediction

    def reset(self) -> None:
        """Clear move history (start of a new game session)."""
        self.user_history.clear()
        self._last_prediction = None

    # ── Private helpers ────────────────────────────────────────────────────────

    def _predict_user_move(self) -> str:
        """
        Frequency-based prediction:
          1. Count how often the user has played each move.
          2. Return the most frequent move as the predicted next move.

        Ties are broken randomly so the AI doesn't become trivially
        predictable when moves are equally distributed.
        """
        counts = Counter(self.user_history)          # e.g. {'rock': 5, 'paper': 3, ...}
        max_count = max(counts.values())

        # Collect all moves tied for the most frequent
        most_common = [m for m, c in counts.items() if c == max_count]

        # Break ties randomly
        return random.choice(most_common)

    def _counter_move(self, predicted_user_move: str) -> str:
        """
        Given what we expect the user to play, return the move that beats it.

        Args:
            predicted_user_move: The move we predict the user will play

        Returns:
            The move that beats the prediction
        """
        # BEATS maps move → what it beats.
        # We need the REVERSE: what beats `predicted_user_move`?
        for move, beaten_by in BEATS.items():
            if beaten_by == predicted_user_move:
                return move
        # Fallback (should never reach here)
        return random.choice(MOVES)
