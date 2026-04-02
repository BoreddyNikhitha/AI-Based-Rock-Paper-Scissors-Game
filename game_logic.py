"""
game_logic.py
=============
Core game rules and outcome determination for Rock, Paper, Scissors.
Completely decoupled from UI or input handling — pure logic only.
"""

# ── Constants ──────────────────────────────────────────────────────────────────

MOVES = ["rock", "paper", "scissors"]

MOVE_EMOJI = {
    "rock": "🪨",
    "paper": "📄",
    "scissors": "✂️",
}

# Maps each move to the move it BEATS
BEATS = {
    "rock":     "scissors",   # Rock crushes Scissors
    "scissors": "paper",      # Scissors cuts Paper
    "paper":    "rock",       # Paper covers Rock
}

# Outcome constants
WIN  = "win"
LOSE = "lose"
DRAW = "draw"


# ── Core Logic ─────────────────────────────────────────────────────────────────

def determine_winner(user_move: str, computer_move: str) -> str:
    """
    Compare user and computer moves and return the round outcome
    from the USER's perspective.

    Args:
        user_move     : One of 'rock', 'paper', 'scissors'
        computer_move : One of 'rock', 'paper', 'scissors'

    Returns:
        'win', 'lose', or 'draw'
    """
    if user_move == computer_move:
        return DRAW
    if BEATS[user_move] == computer_move:
        return WIN
    return LOSE


def format_move(move: str) -> str:
    """Return a pretty-printed move string, e.g. 'Rock 🪨'."""
    return f"{move.capitalize()} {MOVE_EMOJI[move]}"
