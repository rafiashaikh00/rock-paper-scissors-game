# rock-paper-scissors-game
A python based rock paper scissors game,this game allows the user to play against computer using random choice and basic python programming concepts
# 🪨📄✂️ Console-Based Rock, Paper, Scissors Game

A lightweight, terminal-driven Rock, Paper, Scissors game built using Python 3. This project demonstrates core foundational programming practices, including randomizing computer decisions, string sanitization, input validation matrices, and nested conditional outcome structures.

---

## 🚀 Key Functional Systems

*   **String Sanitization**: Automatically applies the `.capitalize()` method to user input to handle variations in user typing formats effortlessly.
*   **Input Validation Shield**: Checks user input against an active whitelist array (`items_list`) to reject invalid inputs before running game logic.
*   **Automated AI Selection**: Generates unpredictable computer gameplay responses using Python's pseudo-random number generator module (`random.choice`).
*   **Nested Rules Matrix**: Evaluates identical input choices to instantly declare a match tie, then runs conditional forks to determine whether the user or the computer wins.

---

## 🛠️ Core Concepts Covered

1.  **Module Imports**: Utilizing the built-in `random` library to manage simple AI decision-making.
2.  **Membership Testing**: Using the `not in` keyword to build an input verification filter.
3.  **String Formatting**: Standardizing word text casings to maintain continuous control flow.
4.  **Control Flow**: Mapping game scenarios cleanly using structured `if-elif-else` code branches.

---

## 📊 Gameplay Rules & Evaluation Logic

The game operates strictly on the traditional rules matrix:
*   **Rock** breaks **Scissor** (Rock Wins)
*   **Paper** wraps **Rock** (Paper Wins)
*   **Scissor** cuts **Paper** (Scissor Wins)
*   Identical selections trigger an immediate **Tie Match** confirmation.

---

## 💻 Console Terminal Operational Overview

```text
choose any ,ROCK Paper ,Scissor: rock

Rock||Paper:
Paper won
```

---

## ⚙️ Installation and Setup Guide

1. Ensure that Python 3.x is properly configured on your local operating environment.
2. Download or clone this project file directory script straight to your machine.
3. Open your terminal application, change directories into your working workspace, and execute:
   ```bash
   python rock_paper_scissors.py
   ```
