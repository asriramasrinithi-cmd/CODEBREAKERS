# CODEBREAKERS

An interactive educational game that teaches computer science concepts through
detective-style levels. Players register, log in, and clear levels in order,
earning score and XP while solving questions on binary, Python, SQL, and more.

## Features

- User registration and login, with passwords stored as salted PBKDF2 hashes
- 6 levels cleared in order, starting with Binary Hunt, Python Logic, and SQL Vault
- Game engine with score, XP, 3 lives per level, streaks, and hints
  (wrong answer: -25 points, hint: -50 points)
- Progress saving: close the game and resume where you left off
- Clues and suspects that unlock as you advance
- Profile with achievements, plus a leaderboard of top players
- Questions stored in MySQL and seeded automatically on first run

## Tech stack

- Python
- PySide6 (Qt) for the desktop GUI
- MySQL (via mysql-connector-python) for players, progress, and questions

## Setup

You need Python and a running MySQL server.

1. Open `config.py` and enter your own MySQL password
   (the file ships with the placeholder `YOUR_PASSWORD`).
2. Install dependencies:

   ```
   py -m pip install -r requirements.txt
   ```

## How to run

```
py main.py
```

The database `codebreakers_final`, its tables, and the questions are created
automatically on first run.

Questions are copied into MySQL only when the table is empty. After editing
them in `levels.py`, run `DELETE FROM questions;` in MySQL and start the game
again. Clues and achievements are worked out from the player's level and score.

## Project files

| File | Purpose |
| --- | --- |
| `main.py` | GUI screens (login, menu, game, profile, leaderboard) |
| `database.py` | MySQL access, registration/login, progress, questions |
| `database.sql` | Database schema |
| `game.py` | Scoring, lives, hints, and level completion logic |
| `levels.py` | Question bank, clues, and suspects |
| `config.py` | Local MySQL connection settings |
| `run_tests.py` | Test script |
| `requirements.txt` | Python dependencies |

## Test checklist

Register and log in; finish each level; try a wrong answer and a hint; lose
all lives; close and reopen to check saved progress; open the leaderboard.

## History

Built as a school Computer Science project. Exact development dates before
December 2026 are unavailable in the supplied records and are not stated here.
