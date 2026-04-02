"""
cli.py
======
Command-line interface for the Rock, Paper, Scissors game.

Handles all user I/O:
  • Prompting for difficulty level
  • Accepting and validating move input
  • Displaying round results and scores in a readable format
"""

from game_logic import MOVES, MOVE_EMOJI, WIN, LOSE, DRAW


# ── ANSI colour helpers (gracefully degrade on terminals without colour) ───────

RESET  = "\033[0m"
BOLD   = "\033[1m"
GREEN  = "\033[92m"
RED    = "\033[91m"
YELLOW = "\033[93m"
CYAN   = "\033[96m"
WHITE  = "\033[97m"


def _c(text: str, colour: str) -> str:
    """Wrap text in an ANSI colour code."""
    return f"{colour}{text}{RESET}"


# ── Input helpers ──────────────────────────────────────────────────────────────

def get_difficulty() -> str:
    """
    Ask the user to select a difficulty level.

    Returns:
        'easy' or 'hard'
    """
    print()
    print(_c("  Select difficulty:", BOLD))
    print("  [1] Easy  — Random AI moves")
    print("  [2] Hard  — AI learns your patterns 🤖")
    print()

    while True:
        choice = input("  Enter 1 or 2: ").strip()
        if choice == "1":
            return "easy"
        if choice == "2":
            return "hard"
        print(_c("  ⚠️  Please enter 1 or 2.", YELLOW))


def get_user_move() -> str | None:
    """
    Prompt the user for their move.

    Returns:
        One of 'rock', 'paper', 'scissors', or None if the user wants to quit.
    """
    prompt = (
        f"\n  Your move  "
        f"[{MOVE_EMOJI['rock']} rock / "
        f"{MOVE_EMOJI['paper']} paper / "
        f"{MOVE_EMOJI['scissors']} scissors / "
        f"q to quit]: "
    )

    while True:
        raw = input(prompt).strip().lower()

        # Allow 'q' or 'quit' to exit
        if raw in ("q", "quit", "exit"):
            return None

        # Accept full word or first letter (r/p/s)
        aliases = {"r": "rock", "p": "paper", "s": "scissors"}
        move = aliases.get(raw, raw)

        if move in MOVES:
            return move

        # Invalid input — show a friendly error and re-prompt
        print(_c(f"  ⚠️  '{raw}' is not valid. Try: rock, paper, scissors (or r/p/s).", YELLOW))


def ask_play_again() -> bool:
    """
    Ask the user if they want to play another round.

    Returns:
        True  → continue playing
        False → exit
    """
    while True:
        ans = input("\n  Play again? [y / n]: ").strip().lower()
        if ans in ("y", "yes"):
            return True
        if ans in ("n", "no", "q", "quit"):
            return False
        print(_c("  ⚠️  Please enter y or n.", YELLOW))


# ── Display helpers ────────────────────────────────────────────────────────────

def print_banner() -> None:
    """Print the game title banner."""
    banner = r"""
  ╔══════════════════════════════════════════════════════╗
  ║   🪨  Rock  ✂️  Scissors  📄  Paper                  ║
  ║         AI-Powered Edition  🤖                        ║
  ╚══════════════════════════════════════════════════════╝
    """
    print(_c(banner, CYAN))


def print_round_header(round_num: int) -> None:
    """Print a divider with the current round number."""
    print()
    print(_c(f"  ─────────────  Round {round_num}  ─────────────", WHITE))


def print_round_result(
    user_move:     str,
    computer_move: str,
    outcome:       str,
    prediction:    str | None = None,
) -> None:
    """
    Display the choices made this round and the outcome.

    Args:
        user_move     : User's move
        computer_move : Computer's move
        outcome       : 'win', 'lose', or 'draw'
        prediction    : What the AI predicted (None if random)
    """
    print()
    print(f"  You played   : {MOVE_EMOJI[user_move]}  {user_move.capitalize()}")
    print(f"  AI played    : {MOVE_EMOJI[computer_move]}  {computer_move.capitalize()}")

    # Show AI's prediction only in hard mode (adds flavour)
    if prediction:
        print(f"  AI predicted : {MOVE_EMOJI[prediction]}  {prediction.capitalize()}")

    print()

    if outcome == WIN:
        print(_c("  🎉  You WIN this round!", GREEN))
    elif outcome == LOSE:
        print(_c("  💻  Computer wins this round.", RED))
    else:
        print(_c("  🤝  It's a DRAW!", YELLOW))


def print_score(user_score: int, computer_score: int, draws: int, total: int) -> None:
    """Display the current score board."""
    print()
    print(_c("  ── Score ───────────────────────────────", WHITE))
    print(f"  👤 You       : {_c(str(user_score), GREEN)}")
    print(f"  🤖 Computer  : {_c(str(computer_score), RED)}")
    print(f"  🤝 Draws     : {draws}   |   Rounds played: {total}")
    print(_c("  ────────────────────────────────────────", WHITE))


def print_final_summary(user_score: int, computer_score: int, draws: int, total: int) -> None:
    """Print the end-of-game summary."""
    print()
    print(_c("  ══════════════  GAME OVER  ══════════════", CYAN))
    print_score(user_score, computer_score, draws, total)

    if total == 0:
        print("\n  No rounds played. See you next time! 👋")
        return

    if user_score > computer_score:
        print(_c("\n  🏆  Congratulations — YOU WIN the session!", GREEN))
    elif computer_score > user_score:
        print(_c("\n  🤖  The AI wins the session. Better luck next time!", RED))
    else:
        print(_c("\n  🤝  The session ends in a TIE!", YELLOW))

    print()
