# CodeAlpha Hangman Game

## Internship Task Information

| Detail | Description |
|--------|-------------|
| **Organization** | CodeAlpha |
| **Program** | Python Internship |
| **Project** | Hangman Game |
| **Language** | Python 3 |
| **Type** | Console-based word guessing game |

This project was developed as part of the **CodeAlpha Python Internship** to demonstrate core Python programming skills through the implementation of a classic Hangman game with extended features such as categories, difficulty levels, hints, and session score tracking.

---

## Project Overview

**CodeAlpha Hangman Game** is a fully interactive, console-based word guessing game built entirely in Python. The player selects a difficulty level and word category, then attempts to uncover a hidden word by guessing one letter at a time within a limited number of lives.

The game features ASCII art that updates with each wrong guess, a one-time hint system, input validation, duplicate guess detection, and session-wide win/loss tracking. All logic is organized into reusable functions within a single file, making the codebase beginner-friendly and easy to follow.

---

## Features

### Core Features

- **Random word selection** from a curated word list
- **Three categories** — Technology, Animals, and Countries
- **Category display** shown during gameplay
- **Letter-by-letter guessing** with live word progress (e.g. `p _ t h _ n`)
- **Remaining attempts counter** (lives) displayed each turn
- **Win condition** when all letters are correctly guessed
- **Lose condition** when lives reach zero
- **Replay option** to start a new round without restarting the program

### Advanced Features

- **Difficulty levels**
  - Easy — 8 lives
  - Medium — 6 lives
  - Hard — 4 lives
- **Hint system** — one hint per game (a descriptive clue plus one revealed letter)
- **ASCII Hangman drawing** — updates progressively after every wrong guess
- **Input validation** — accepts only a single alphabetic character per guess
- **Duplicate guess detection** — prevents re-guessing the same letter
- **Session score tracking** — records total wins and losses across all rounds

---

## Technologies Used

| Technology | Purpose |
|------------|---------|
| **Python 3** | Core programming language |
| **`random` module** | Random word and hint letter selection (built-in, no installation required) |
| **Console I/O** | User interaction via `input()` and `print()` |

> **Note:** This project uses only Python's standard library. No external packages or third-party libraries are required.

---

## Project Structure

```
CodeAlpha_HangmanGame/
│
├── hangman.py          # Complete game implementation (single-file application)
├── requirements.txt    # Project feature and code requirements reference
├── flow.txt            # Game flow diagram reference
└── README.md           # Project documentation
```

---

## How to Run

### Prerequisites

- - Python 3 installed on your system

### Steps

1. **Clone or download** this repository to your local machine.

2. **Open a terminal** and navigate to the project directory:

   ```bash
   cd CodeAlpha_HangmanGame
   ```

3. **Run the game**:

   ```bash
   python hangman.py
   ```

   On some systems, you may need to use:

   ```bash
   python3 hangman.py
   ```

4. **Follow the on-screen prompts** to choose a difficulty, select a category, and start guessing letters.

### Game Controls

| Input | Action |
|-------|--------|
| `1`, `2`, `3` | Select difficulty or category from the menu |
| Single letter (`a`–`z`) | Submit a guess |
| `hint` | Request a one-time hint (clue + revealed letter) |
| `yes` / `y` | Play another round |
| `no` / `n` | Exit the game |

---

## Example Gameplay

```
==================================================
       WELCOME TO THE HANGMAN GAME!
==================================================
Guess the hidden word one letter at a time.
Choose a difficulty and category to begin.


--- Choose Difficulty ---
  1. Easy (8 lives)
  2. Medium (6 lives)
  3. Hard (4 lives)

Enter your choice (1-3): 1

--- Select Category ---
  1. Technology
  2. Animals
  3. Countries

Enter your choice (1-3): 1

A Easy word from 'Technology' has been chosen. Good luck!

--------------------------------------------------
Category: Technology

  +---+
  |   |
      |
      |
      |
      |
=========

Word:  _ _ _ _ _ _
Lives remaining: 8

Guess a letter (or type 'hint' for a hint): hint

*** HINT ***
Clue: A popular programming language named after a snake.
Revealed letter: 'p'

--------------------------------------------------
Category: Technology

  +---+
  |   |
      |
      |
      |
      |
=========

Word:  p _ _ _ _ _
Lives remaining: 8
Guessed letters: p

Guess a letter (or type 'hint' for a hint): y

Correct! The letter 'y' is in the word.

--------------------------------------------------
Category: Technology

  +---+
  |   |
  O   |
      |
      |
      |
=========

Word:  p _ _ _ _ y
Lives remaining: 7
Guessed letters: p, x, y

Guess a letter (or type 'hint' for a hint): t

Correct! The letter 't' is in the word.

...

==================================================
  YOU WIN! The word was: PYTHON
==================================================

--- Session Score: 1 Win(s) | 0 Loss(es) | 1 Game(s) ---

Would you like to play again? (yes/no): no

Thanks for playing Hangman! See you next time.

--- Session Score: 1 Win(s) | 0 Loss(es) | 1 Game(s) ---
```

---

## Learning Outcomes

Through this project, the following Python concepts and software development practices were applied and reinforced:

- **Functions and modularity** — breaking the game into focused, reusable functions (`choose_difficulty`, `process_guess`, `build_display_word`, etc.)
- **Control flow** — using `while` loops, `if/else` statements, and conditional logic to manage game state
- **Data structures** — working with dictionaries (`WORD_CATEGORIES`, `WORD_HINTS`), lists, and sets (`guessed_letters`)
- **String manipulation** — building masked word displays and validating user input
- **Random selection** — using the `random` module to pick words and hint letters
- **Input validation** — ensuring the player enters valid, non-duplicate guesses
- **User experience design** — clean console output, ASCII art feedback, and clear menu navigation
- **Game logic implementation** — win/lose conditions, life management, and session score tracking
- **Python best practices** — docstrings, section comments, meaningful variable names, and the `if __name__ == "__main__"` entry point pattern

---

## Author

Om Gupta

Created as part of the CodeAlpha Python Programming Internship.
