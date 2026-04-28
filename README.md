# 🎮 Connect 4 AI (Minimax + Alpha-Beta Pruning)

An AI-powered implementation of the classic Connect 4 game, featuring an intelligent opponent built using the Minimax algorithm with alpha-beta pruning. The project combines algorithmic problem-solving with an interactive graphical interface.

---

## 🚀 Features

* 🤖 AI opponent using **Minimax with Alpha-Beta Pruning**
* ⚡ Optimized decision-making by reducing unnecessary search space
* 🧠 Heuristic-based board evaluation for smarter move selection
* 🎯 Depth-aware scoring to prioritize faster wins and delay losses
* 🎨 Interactive GUI built with **Pygame**
* 🎥 Smooth animations for piece drops
* 🏆 Winning move highlighting
* 🔄 Real-time game state updates and turn indicators

---

## 🧠 AI Approach

The AI uses the **Minimax algorithm** to simulate future game states and select the optimal move.

### Key Enhancements:

* **Alpha-Beta Pruning**
  Eliminates branches that do not affect the final decision, significantly improving performance.

* **Heuristic Evaluation Function**
  Scores board positions based on:

  * Number of connected pieces
  * Potential winning opportunities
  * Blocking opponent moves

* **Depth-Based Scoring**
  Encourages faster wins and delays inevitable losses.

---

## 🏗️ Project Structure

```
Connect4-AI/
│── connect4.py        # Main game file
│── README.md          # Project documentation
```

### Core Components:

* **Game Logic** → Board creation, move validation, win detection
* **AI Engine** → Minimax + Alpha-Beta Pruning
* **GUI Layer** → Rendering, animations, user interaction

---

## 🛠️ Tech Stack

* **Language:** Python
* **Libraries:**

  * NumPy
  * Pygame

---

## ▶️ How to Run

1. Clone the repository:

```bash
git clone https://github.com/your-username/connect4-ai.git
cd connect4-ai
```

2. Install dependencies:

```bash
pip install pygame numpy
```

3. Run the game:

```bash
python connect4.py
```

---

## 🎮 Gameplay

* Player vs AI
* Player makes moves using mouse input
* AI responds with optimal moves based on search algorithm

---

## 📈 Key Learnings

* Implementation of **adversarial search algorithms**
* Optimization using **alpha-beta pruning**
* Designing **heuristic evaluation functions**
* Structuring modular systems (logic, AI, UI separation)
* Integrating algorithms with real-time graphical interfaces

---

## 🔮 Future Improvements

* Adjustable AI difficulty (dynamic depth)
* Multiplayer mode
* Web-based version
* Performance profiling and optimization

---

## 📌 Author

**Aditya Bose**
B.Tech ECE (AIML)
MIT World Peace University

---
