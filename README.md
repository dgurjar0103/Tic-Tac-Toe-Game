# ⭕ Tic Tac Toe — Neon Edition

> A two-player Tic Tac Toe game built with **Python + NumPy**, featuring a sleek **dark neon UI** powered by **Streamlit**.

---

## 🎮 Preview

```
  ✕  |     |  ○
-----+-----+-----
     |  ✕  |
-----+-----+-----
  ○  |     |  ✕
```

The game runs in your browser with a fully interactive neon-themed board, live score tracking, and win/draw detection.

---

## 🚀 Features

- **Two-player local gameplay** — Player X vs Player O, taking turns on the same machine
- **NumPy-powered logic** — board state, win detection, and draw checking all handled via NumPy arrays
- **Neon dark UI** — built with Streamlit and custom CSS (Orbitron font, cyan/pink color scheme, glowing effects)
- **Live scoreboard** — tracks wins and draws across multiple rounds without resetting
- **Instant win/draw detection** — checks rows, columns, and both diagonals after every move
- **Cell validation** — prevents overwriting occupied cells and handles invalid input gracefully
- **New Game button** — reset the board anytime while keeping the score

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Language | Python 3.x |
| Game Logic | NumPy |
| UI Framework | Streamlit |
| Styling | Custom CSS (injected via `st.markdown`) |
| Font | [Orbitron](https://fonts.google.com/specimen/Orbitron) (Google Fonts) |

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/tic-tac-toe.git
cd tic-tac-toe
```

### 2. Create and activate a virtual environment (recommended)

```bash
# Windows
python -m venv myenv
myenv\Scripts\activate

# macOS / Linux
python -m venv myenv
source myenv/bin/activate
```

### 3. Install dependencies

```bash
pip install numpy streamlit
```

---

## ▶️ Running the Game

```bash
streamlit run TTT_streamlit.py
```

Your browser will automatically open at `http://localhost:8501`.

---

## 📁 Project Structure

```
tic-tac-toe/
│
├── TTT_streamlit.py     # Main app — UI + game logic (Streamlit)
├── TTT.py               # Original CLI version (NumPy only)
└── README.md            # Project documentation
```

---

## 🎯 How to Play

1. Run the app with `streamlit run TTT_streamlit.py`
2. Player **X** always goes first
3. Click any empty cell on the board to place your mark
4. First player to get **3 in a row** (horizontally, vertically, or diagonally) wins
5. If all 9 cells are filled with no winner, it's a **Draw**
6. Click **⟳ NEW GAME** to reset the board and play again

---

## 🧠 Game Logic (NumPy)

The board is represented as a **3×3 NumPy array**:

| Value | Meaning |
|-------|---------|
| `0`   | Empty cell |
| `1`   | Player X |
| `-1`  | Player O |

Win detection sums rows, columns, and diagonals — a sum of `3` means X wins, `-3` means O wins.

```python
board = np.zeros((3, 3), dtype=int)

# Win check
if 3 in np.sum(board, axis=0):   # column win for X
    ...
if np.trace(board) == -3:        # diagonal win for O
    ...
```

---

## 📋 Requirements

```
python >= 3.8
numpy >= 1.21
streamlit >= 1.20
```

---

## 🙌 Acknowledgements

- [NumPy](https://numpy.org/) — for fast array-based game state management
- [Streamlit](https://streamlit.io/) — for making Python web apps effortless
- [Google Fonts — Orbitron](https://fonts.google.com/specimen/Orbitron) — for the futuristic UI typography