# 🪨✂️📄 AI Rock, Paper, Scissors

A complete Python project featuring an **AI opponent that learns your move patterns** and adapts its strategy to beat you.

---

## 📁 Project Structure

```
rps_game/
├── main.py          # CLI entry point — run this to play in the terminal
├── app.py           # Streamlit web UI — run this for the browser version
├── game_logic.py    # Core rules: determine_winner, move constants
├── ai_opponent.py   # Stateful AI with frequency-based prediction
├── score_tracker.py # Score & statistics tracker
├── cli.py           # All terminal I/O helpers
└── README.md        # This file
```

---

## 🚀 Quick Start

### Option 1 — Command Line (no extra dependencies)

```bash
# Navigate into the project folder
cd rps_game

# Run the game
python main.py
```

### Option 2 — Streamlit Web UI

```bash
# Install Streamlit (one-time)
pip install streamlit

# Launch the web app
streamlit run app.py
```

Then open **http://localhost:8501** in your browser.

---

## 🎮 How to Play (CLI)

1. **Choose difficulty** when prompted:
   - `1` → Easy (AI plays randomly)
   - `2` → Hard (AI learns your patterns)

2. **Enter your move** each round:
   - Type `rock`, `paper`, or `scissors`
   - Shorthand also works: `r`, `p`, `s`
   - Type `q` or `quit` to exit at any time

3. **View the result** — your choice, the AI's choice, and the outcome are shown after every round.

4. **Scores update** automatically and are displayed after each round.

---

## 🤖 How the AI Works

### Easy Mode
The AI picks a move completely at random each round. No learning occurs.

### Hard Mode (AI Prediction Algorithm)

```
Round 1–N (no history yet) → falls back to random
Round N+1 onwards:
  1. Count how many times the user played rock / paper / scissors
  2. Identify the most frequently used move
  3. Predict the user will play that move again
  4. Select the counter-move that beats the prediction
```

**Example:**
```
User history: [rock, rock, scissors, rock, paper, rock]
Counts:        rock=4, scissors=1, paper=1
Prediction:    rock (most common)
AI counter:    paper (beats rock)
```

The algorithm is intentionally simple and transparent — it's designed to illustrate the concept of adaptive game AI for learning purposes.

---

## 📺 Example Terminal Output

```
  ╔══════════════════════════════════════════════════════╗
  ║   🪨  Rock  ✂️  Scissors  📄  Paper                  ║
  ║         AI-Powered Edition  🤖                        ║
  ╚══════════════════════════════════════════════════════╝

  Select difficulty:
  [1] Easy  — Random AI moves
  [2] Hard  — AI learns your patterns 🤖

  Enter 1 or 2: 2

  Starting game on HARD difficulty. Type 'q' at any time to quit.

  ─────────────  Round 1  ─────────────

  Your move  [🪨 rock / 📄 paper / ✂️ scissors / q to quit]: rock

  You played   : 🪨  Rock
  AI played    : ✂️  Scissors

  🎉  You WIN this round!

  ── Score ───────────────────────────────
  👤 You       : 1
  🤖 Computer  : 0
  🤝 Draws     : 0   |   Rounds played: 1
  ────────────────────────────────────────

  ─────────────  Round 2  ─────────────

  Your move  [🪨 rock / 📄 paper / ✂️ scissors / q to quit]: rock

  You played   : 🪨  Rock
  AI played    : 📄  Paper
  AI predicted : 🪨  Rock

  💻  Computer wins this round.

  ── Score ───────────────────────────────
  👤 You       : 1
  🤖 Computer  : 1
  🤝 Draws     : 0   |   Rounds played: 2
  ────────────────────────────────────────
```

---

## 🧩 Key Design Decisions

| Concern | Decision |
|---|---|
| **AI prediction** | Frequency-based (most common past move) — beginner-friendly yet genuinely adaptive |
| **AI memory** | Persists across rounds until session ends or `Reset` is pressed |
| **Modularity** | Logic, AI, scoring, and UI are in separate files with no cross-dependencies |
| **Input validation** | Accepts full words or single letters; rejects and re-prompts on invalid input |
| **Graceful exit** | `q`, `quit`, `Ctrl+C` all exit cleanly with a final summary |

---

## 🔧 Requirements

- Python 3.10+
- Streamlit 1.x (only for `app.py`)

```bash
pip install streamlit   # for the web UI only
```

---

## 📄 License
MIT — free to use, modify, and learn from.
