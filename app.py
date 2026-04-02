"""
app.py  —  Streamlit Web UI for AI Rock, Paper, Scissors
=========================================================
Run with:
    streamlit run app.py

Requirements:
    pip install streamlit
"""

import random
import streamlit as st
from collections import Counter

# ── Inline copies of core logic (no extra imports needed for Streamlit cloud) ──

MOVES = ["rock", "paper", "scissors"]
MOVE_EMOJI = {"rock": "🪨", "paper": "📄", "scissors": "✂️"}
BEATS = {"rock": "scissors", "scissors": "paper", "paper": "rock"}


def determine_winner(user_move, computer_move):
    if user_move == computer_move:
        return "draw"
    return "win" if BEATS[user_move] == computer_move else "lose"


def ai_get_move(history, difficulty):
    """Return AI move + optional prediction string."""
    if difficulty == "Easy 🎲" or not history:
        return random.choice(MOVES), None

    # Frequency prediction
    counts = Counter(history)
    max_count = max(counts.values())
    candidates = [m for m, c in counts.items() if c == max_count]
    predicted = random.choice(candidates)

    # Counter move: what beats the predicted move?
    counter = next(m for m, beaten in BEATS.items() if beaten == predicted)
    return counter, predicted


# ── Page config ────────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="AI Rock Paper Scissors",
    page_icon="🪨",
    layout="centered",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@700;900&family=Space+Mono:wght@400;700&display=swap');

/* Global */
html, body, [class*="css"] {
    font-family: 'Space Mono', monospace;
    background-color: #0a0a0f;
    color: #e0e0ff;
}

/* Title */
h1 { font-family: 'Orbitron', sans-serif !important; }

/* Move buttons */
div[data-testid="column"] button {
    width: 100%;
    padding: 1.5rem 0.5rem !important;
    font-size: 2rem !important;
    border-radius: 16px !important;
    border: 2px solid #333 !important;
    background: #12121f !important;
    color: #e0e0ff !important;
    transition: all 0.2s ease !important;
}
div[data-testid="column"] button:hover {
    border-color: #7c6cff !important;
    background: #1e1e38 !important;
    transform: translateY(-3px);
    box-shadow: 0 0 20px #7c6cff66;
}

/* Score card */
.score-card {
    background: linear-gradient(135deg, #12121f, #1a1a2e);
    border: 1px solid #2a2a4a;
    border-radius: 16px;
    padding: 1.2rem 1.5rem;
    text-align: center;
    font-family: 'Orbitron', sans-serif;
}
.score-val { font-size: 2.5rem; font-weight: 900; }
.score-label { font-size: 0.75rem; letter-spacing: 2px; opacity: 0.6; }

/* Result banner */
.result-win  { color: #4eff91; font-family:'Orbitron',sans-serif; font-size:1.6rem; text-align:center; }
.result-lose { color: #ff4e6a; font-family:'Orbitron',sans-serif; font-size:1.6rem; text-align:center; }
.result-draw { color: #ffe44e; font-family:'Orbitron',sans-serif; font-size:1.6rem; text-align:center; }

/* History table */
.history-row { border-bottom: 1px solid #1e1e2e; padding: 0.4rem 0; }
</style>
""", unsafe_allow_html=True)


# ── Session state initialisation ───────────────────────────────────────────────

def init_state():
    defaults = {
        "user_score":     0,
        "computer_score": 0,
        "draws":          0,
        "history":        [],   # list of user moves (for AI)
        "round_log":      [],   # list of dicts for display
        "last_result":    None, # dict: user_move, comp_move, outcome, prediction
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()


# ── Header ─────────────────────────────────────────────────────────────────────

st.markdown("# 🪨✂️📄")
st.markdown("## <span style='font-family:Orbitron,sans-serif'>AI Rock Paper Scissors</span>", unsafe_allow_html=True)
st.caption("The AI learns your patterns and tries to beat you. Can you outsmart it?")

st.divider()

# ── Sidebar settings ───────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("### ⚙️ Settings")
    difficulty = st.radio(
        "Difficulty",
        ["Easy 🎲", "Hard 🤖"],
        index=1,
        help="Easy = random AI. Hard = AI tracks your move patterns.",
    )
    st.markdown("---")
    st.markdown("**How it works (Hard mode)**")
    st.markdown(
        "The AI counts how often you pick each move. "
        "It predicts you'll repeat your most common move, "
        "then selects the move that beats it."
    )
    st.markdown("---")
    if st.button("🔄 Reset Game"):
        for k in ["user_score", "computer_score", "draws", "history", "round_log", "last_result"]:
            st.session_state[k] = 0 if isinstance(st.session_state[k], int) else ([] if isinstance(st.session_state[k], list) else None)
        st.rerun()


# ── Score board ────────────────────────────────────────────────────────────────

total = st.session_state.user_score + st.session_state.computer_score + st.session_state.draws

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f"""<div class="score-card">
        <div class="score-val" style="color:#4eff91">{st.session_state.user_score}</div>
        <div class="score-label">YOU</div>
    </div>""", unsafe_allow_html=True)
with col2:
    st.markdown(f"""<div class="score-card">
        <div class="score-val" style="color:#ff4e6a">{st.session_state.computer_score}</div>
        <div class="score-label">AI</div>
    </div>""", unsafe_allow_html=True)
with col3:
    st.markdown(f"""<div class="score-card">
        <div class="score-val" style="color:#ffe44e">{st.session_state.draws}</div>
        <div class="score-label">DRAWS</div>
    </div>""", unsafe_allow_html=True)
with col4:
    st.markdown(f"""<div class="score-card">
        <div class="score-val">{total}</div>
        <div class="score-label">ROUNDS</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Move picker ────────────────────────────────────────────────────────────────

st.markdown("#### Choose your move:")
c1, c2, c3 = st.columns(3)

user_move = None
with c1:
    if st.button("🪨\nRock"):
        user_move = "rock"
with c2:
    if st.button("📄\nPaper"):
        user_move = "paper"
with c3:
    if st.button("✂️\nScissors"):
        user_move = "scissors"

# ── Round logic ────────────────────────────────────────────────────────────────

if user_move:
    computer_move, prediction = ai_get_move(st.session_state.history, difficulty)
    outcome = determine_winner(user_move, computer_move)

    # Update state
    st.session_state.history.append(user_move)
    if outcome == "win":
        st.session_state.user_score += 1
    elif outcome == "lose":
        st.session_state.computer_score += 1
    else:
        st.session_state.draws += 1

    st.session_state.last_result = {
        "user_move":     user_move,
        "computer_move": computer_move,
        "outcome":       outcome,
        "prediction":    prediction,
    }
    st.session_state.round_log.append(st.session_state.last_result)
    st.rerun()

# ── Last round result ──────────────────────────────────────────────────────────

if st.session_state.last_result:
    r = st.session_state.last_result
    st.divider()
    st.markdown("#### Last round")

    rc1, rc2 = st.columns(2)
    with rc1:
        st.metric("Your move",    f"{MOVE_EMOJI[r['user_move']]}  {r['user_move'].capitalize()}")
    with rc2:
        st.metric("AI played",    f"{MOVE_EMOJI[r['computer_move']]}  {r['computer_move'].capitalize()}")

    if r["prediction"] and difficulty == "Hard 🤖":
        st.caption(f"🔮 AI predicted you'd play **{r['prediction']}** → countered with **{r['computer_move']}**")

    result_map = {
        "win":  ('<div class="result-win">🎉 YOU WIN!</div>',  "green"),
        "lose": ('<div class="result-lose">💻 AI WINS</div>',  "red"),
        "draw": ('<div class="result-draw">🤝 DRAW</div>',     "orange"),
    }
    st.markdown(result_map[r["outcome"]][0], unsafe_allow_html=True)

# ── Round history ──────────────────────────────────────────────────────────────

if st.session_state.round_log:
    st.divider()
    with st.expander(f"📋 Round history ({len(st.session_state.round_log)} rounds)"):
        cols = st.columns([1, 3, 3, 3])
        cols[0].markdown("**#**")
        cols[1].markdown("**You**")
        cols[2].markdown("**AI**")
        cols[3].markdown("**Result**")

        result_icon = {"win": "✅ Win", "lose": "❌ Lose", "draw": "🤝 Draw"}

        for i, row in enumerate(reversed(st.session_state.round_log), 1):
            c0, c1, c2, c3 = st.columns([1, 3, 3, 3])
            c0.write(len(st.session_state.round_log) - i + 1)
            c1.write(f"{MOVE_EMOJI[row['user_move']]} {row['user_move']}")
            c2.write(f"{MOVE_EMOJI[row['computer_move']]} {row['computer_move']}")
            c3.write(result_icon[row["outcome"]])

# ── Move frequency chart ───────────────────────────────────────────────────────

if len(st.session_state.history) >= 3:
    st.divider()
    st.markdown("#### 📊 Your move distribution")
    counts = Counter(st.session_state.history)
    chart_data = {MOVE_EMOJI[m] + " " + m.capitalize(): counts.get(m, 0) for m in MOVES}
    st.bar_chart(chart_data, use_container_width=True, height=200)
    st.caption("The AI analyses this distribution to predict your next move in Hard mode.")
