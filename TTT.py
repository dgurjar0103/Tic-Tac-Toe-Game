import numpy as np
import streamlit as st

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(page_title="Tic Tac Toe", page_icon="⭕", layout="centered")

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@700;900&family=Rajdhani:wght@400;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Rajdhani', sans-serif;
    background-color: #0d0d0d;
    color: #f0f0f0;
}

.stApp {
    background: radial-gradient(ellipse at top, #1a1a2e 0%, #0d0d0d 70%);
    min-height: 100vh;
}

h1 {
    font-family: 'Orbitron', monospace !important;
    font-weight: 900 !important;
    font-size: 2.6rem !important;
    text-align: center;
    background: linear-gradient(135deg, #00f5ff, #ff006e);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: 4px;
    margin-bottom: 0.2rem !important;
}

.turn-badge {
    text-align: center;
    font-family: 'Orbitron', monospace;
    font-size: 1rem;
    letter-spacing: 2px;
    margin: 0.5rem 0 1.2rem 0;
    padding: 0.4rem 1.2rem;
    border-radius: 30px;
    display: inline-block;
    width: 100%;
}
.turn-X {
    color: #00f5ff;
    border: 1.5px solid #00f5ff44;
    background: #00f5ff11;
    text-shadow: 0 0 12px #00f5ff88;
}
.turn-O {
    color: #ff006e;
    border: 1.5px solid #ff006e44;
    background: #ff006e11;
    text-shadow: 0 0 12px #ff006e88;
}

.result-banner {
    font-family: 'Orbitron', monospace;
    font-size: 1.6rem;
    font-weight: 900;
    text-align: center;
    padding: 1rem;
    border-radius: 12px;
    margin: 1rem 0;
    letter-spacing: 3px;
    animation: pulse 1.2s infinite alternate;
}
.win-X  { color: #00f5ff; border: 2px solid #00f5ff66; background: #00f5ff0d; text-shadow: 0 0 20px #00f5ff; }
.win-O  { color: #ff006e; border: 2px solid #ff006e66; background: #ff006e0d; text-shadow: 0 0 20px #ff006e; }
.draw   { color: #ffd700; border: 2px solid #ffd70066; background: #ffd7000d; text-shadow: 0 0 20px #ffd700; }

@keyframes pulse {
    from { opacity: 0.8; transform: scale(1); }
    to   { opacity: 1;   transform: scale(1.02); }
}

/* Board cell buttons */
div[data-testid="stButton"] > button {
    font-family: 'Orbitron', monospace !important;
    font-size: 2.2rem !important;
    font-weight: 900 !important;
    width: 100% !important;
    height: 100px !important;
    border-radius: 12px !important;
    border: 1.5px solid #2a2a3e !important;
    background: #12121f !important;
    color: #444 !important;
    transition: all 0.18s ease !important;
    cursor: pointer !important;
    position: relative;
}
div[data-testid="stButton"] > button:hover {
    border-color: #00f5ff44 !important;
    background: #1a1a2e !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px #00f5ff22 !important;
}

.x-cell > div[data-testid="stButton"] > button {
    color: #00f5ff !important;
    border-color: #00f5ff55 !important;
    background: #00f5ff08 !important;
    text-shadow: 0 0 16px #00f5ffbb;
    box-shadow: 0 0 20px #00f5ff18 inset !important;
}
.o-cell > div[data-testid="stButton"] > button {
    color: #ff006e !important;
    border-color: #ff006e55 !important;
    background: #ff006e08 !important;
    text-shadow: 0 0 16px #ff006ebb;
    box-shadow: 0 0 20px #ff006e18 inset !important;
}

/* Score cards */
.score-card {
    border-radius: 12px;
    padding: 0.8rem 1rem;
    text-align: center;
    font-family: 'Orbitron', monospace;
}
.score-X { background: #00f5ff0d; border: 1.5px solid #00f5ff33; }
.score-O { background: #ff006e0d; border: 1.5px solid #ff006e33; }
.score-D { background: #ffd7000d; border: 1.5px solid #ffd70033; }
.score-label { font-size: 0.65rem; letter-spacing: 2px; opacity: 0.7; margin-bottom: 2px; }
.score-num   { font-size: 2rem;   font-weight: 900; }
.score-X .score-num { color: #00f5ff; text-shadow: 0 0 10px #00f5ff88; }
.score-O .score-num { color: #ff006e; text-shadow: 0 0 10px #ff006e88; }
.score-D .score-num { color: #ffd700; text-shadow: 0 0 10px #ffd70088; }

/* Reset button — target by key attribute */
div[data-testid="stButton"]:has(button[kind="secondary"]#reset) > button,
button[data-testid="baseButton-secondary"] {
    all: unset;
}

/* Broad override: last stButton on page = reset */
div[data-testid="stVerticalBlock"] div[data-testid="stButton"]:last-of-type > button,
div[data-testid="stColumns"] ~ div div[data-testid="stButton"] > button,
div[data-testid="stButton"] > button[kind="secondary"] {
    font-family: 'Orbitron', monospace !important;
    background: linear-gradient(135deg, #00f5ff, #ff006e) !important;
    border: none !important;
    color: #ffffff !important;
    font-size: 0.9rem !important;
    font-weight: 700 !important;
    letter-spacing: 3px !important;
    height: 52px !important;
    border-radius: 30px !important;
    width: 100% !important;
    box-shadow: 0 0 24px #00f5ff66, 0 0 48px #ff006e44 !important;
    text-shadow: 0 0 10px rgba(255,255,255,0.6) !important;
    transition: all 0.2s ease !important;
}

/* Simpler catch-all: style the reset button via key */
[data-testid="stButton"] button {
    transition: all 0.2s ease !important;
}

/* The reset button specifically */
div[data-testid="column"] div[data-testid="stButton"] > button {
    font-family: 'Orbitron', monospace !important;
    background: linear-gradient(135deg, #00f5ff, #ff006e) !important;
    border: none !important;
    color: #fff !important;
    font-size: 0.9rem !important;
    font-weight: 700 !important;
    letter-spacing: 3px !important;
    height: 52px !important;
    border-radius: 30px !important;
    width: 100% !important;
    box-shadow: 0 0 28px #00f5ff77, 0 0 52px #ff006e55 !important;
    text-shadow: 0 0 10px rgba(255,255,255,0.7) !important;
}
div[data-testid="column"] div[data-testid="stButton"] > button:hover {
    box-shadow: 0 0 40px #00f5ffaa, 0 0 70px #ff006e88 !important;
    transform: translateY(-2px) scale(1.02) !important;
    filter: brightness(1.15) !important;
}

hr { border-color: #2a2a3e !important; margin: 1rem 0 !important; }

/* Hide Streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ── Session state init ────────────────────────────────────────────────────────
def init_state():
    if "board" not in st.session_state:
        st.session_state.board = np.zeros((3, 3), dtype=int)
    if "current_player" not in st.session_state:
        st.session_state.current_player = 1        # 1 = X, -1 = O
    if "game_over" not in st.session_state:
        st.session_state.game_over = False
    if "result" not in st.session_state:
        st.session_state.result = None
    if "scores" not in st.session_state:
        st.session_state.scores = {"X": 0, "O": 0, "Draw": 0}

init_state()

# ── Game logic ────────────────────────────────────────────────────────────────
def check_winner(b):
    row_sums = np.sum(b, axis=1)
    col_sums = np.sum(b, axis=0)
    diag1    = np.trace(b)
    diag2    = np.trace(np.fliplr(b))

    if 3  in row_sums or 3  in col_sums or diag1 == 3  or diag2 == 3:
        return "X"
    if -3 in row_sums or -3 in col_sums or diag1 == -3 or diag2 == -3:
        return "O"
    if not np.any(b == 0):
        return "Draw"
    return None

def make_move(row, col):
    if st.session_state.game_over:
        return
    if st.session_state.board[row][col] != 0:
        return

    st.session_state.board[row][col] = st.session_state.current_player
    winner = check_winner(st.session_state.board)

    if winner:
        st.session_state.game_over = True
        st.session_state.result    = winner
        st.session_state.scores[winner] += 1
    else:
        st.session_state.current_player *= -1   # swap turn

def reset_game():
    st.session_state.board          = np.zeros((3, 3), dtype=int)
    st.session_state.current_player = 1
    st.session_state.game_over      = False
    st.session_state.result         = None

# ── UI ────────────────────────────────────────────────────────────────────────
st.markdown("<h1>TIC TAC TOE</h1>", unsafe_allow_html=True)

# Score row
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(f"""
    <div class="score-card score-X">
        <div class="score-label">PLAYER X</div>
        <div class="score-num">{st.session_state.scores['X']}</div>
    </div>""", unsafe_allow_html=True)
with c2:
    st.markdown(f"""
    <div class="score-card score-D">
        <div class="score-label">DRAWS</div>
        <div class="score-num">{st.session_state.scores['Draw']}</div>
    </div>""", unsafe_allow_html=True)
with c3:
    st.markdown(f"""
    <div class="score-card score-O">
        <div class="score-label">PLAYER O</div>
        <div class="score-num">{st.session_state.scores['O']}</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# Result banner or turn indicator
if st.session_state.game_over:
    r = st.session_state.result
    if r == "Draw":
        st.markdown('<div class="result-banner draw">✦ IT\'S A DRAW ✦</div>', unsafe_allow_html=True)
    else:
        cls = "win-X" if r == "X" else "win-O"
        st.markdown(f'<div class="result-banner {cls}">🏆 PLAYER {r} WINS!</div>', unsafe_allow_html=True)
else:
    p   = "X" if st.session_state.current_player == 1 else "O"
    sym = "✕" if p == "X" else "○"
    st.markdown(f'<div class="turn-badge turn-{p}">PLAYER {p} &nbsp;{sym}&nbsp; YOUR TURN</div>',
                unsafe_allow_html=True)

# Board
SYMBOLS = {0: " ", 1: "✕", -1: "○"}
board   = st.session_state.board

for r in range(3):
    cols = st.columns(3, gap="small")
    for c in range(3):
        val = board[r][c]
        with cols[c]:
            label = SYMBOLS[val]
            # Apply coloured wrapper via CSS class trick using a container key
            if val == 1:
                st.markdown('<div class="x-cell">', unsafe_allow_html=True)
            elif val == -1:
                st.markdown('<div class="o-cell">', unsafe_allow_html=True)

            disabled = (val != 0) or st.session_state.game_over
            if st.button(label, key=f"cell_{r}_{c}", disabled=disabled, use_container_width=True):
                make_move(r, c)
                st.rerun()

            if val != 0:
                st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# Reset button
col_left, col_mid, col_right = st.columns([1, 2, 1])
with col_mid:
    if st.button("⟳  NEW GAME", key="reset", use_container_width=True):
        reset_game()
        st.rerun()