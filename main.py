"""
main.py
=======
Entry point for the AI-Based Rock, Paper, Scissors game (CLI version).

Run with:
    python main.py

Flow:
  1. Show banner + choose difficulty
  2. Loop:
       a. Get user move (or quit)
       b. AI picks its move (random or predictive)
       c. Determine & display round result
       d. Update scores
       e. Ask to play again
  3. Show final summary on exit
"""

from game_logic    import determine_winner
from ai_opponent   import AIOpponent
from score_tracker import ScoreTracker
from cli           import (
    print_banner,
    print_round_header,
    print_round_result,
    print_score,
    print_final_summary,
    get_difficulty,
    get_user_move,
)


def play_game() -> None:
    """Main game loop."""

    # ── Intro ──────────────────────────────────────────────────────────────────
    print_banner()
    difficulty = get_difficulty()

    ai    = AIOpponent(difficulty=difficulty)
    score = ScoreTracker()
    round_num = 0

    print(f"\n  Starting game on {difficulty.upper()} difficulty. Type 'q' at any time to quit.\n")

    # ── Main loop ──────────────────────────────────────────────────────────────
    while True:
        round_num += 1
        print_round_header(round_num)

        # 1. Get user's move (returns None if they want to quit)
        user_move = get_user_move()
        if user_move is None:
            break                          # User chose to quit

        # 2. AI picks its move BEFORE we record the user's move
        #    (so the prediction is based only on past rounds, not this one)
        computer_move = ai.get_move()
        prediction    = ai.get_prediction_info()   # What did AI expect? (hard mode)

        # 3. Determine winner
        outcome = determine_winner(user_move, computer_move)

        # 4. Update AI's memory with what the user just played
        ai.record_user_move(user_move)

        # 5. Update score
        score.update(outcome)

        # 6. Display round result
        print_round_result(user_move, computer_move, outcome, prediction)

        # 7. Show updated score board
        s = score.summary()
        print_score(s["user"], s["computer"], s["draws"], s["total"])

    # ── Session over ───────────────────────────────────────────────────────────
    s = score.summary()
    print_final_summary(s["user"], s["computer"], s["draws"], s["total"])


# ── Script entry ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    try:
        play_game()
    except KeyboardInterrupt:
        # Gracefully handle Ctrl+C
        print("\n\n  Game interrupted. Goodbye! 👋\n")
