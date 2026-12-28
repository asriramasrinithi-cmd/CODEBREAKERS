"""CODEBREAKERS - run this file."""
import random, sys
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (QApplication, QLabel, QLineEdit, QMainWindow,
                               QMessageBox, QPushButton, QVBoxLayout, QWidget)
import database as db
from game import GameEngine
from levels import NAMES, CLUES, SUSPECTS, CULPRIT

STYLE = """QWidget{background:#0b1220;color:#e2e8f0;font-size:15px}
QPushButton{background:#134e4a;border:1px solid #2dd4bf;border-radius:8px;padding:10px}
QPushButton:hover{background:#0f766e}
QPushButton:disabled{color:#64748b;border-color:#334155;background:#111827}
QLineEdit{border:1px solid #2dd4bf;border-radius:6px;padding:8px}"""


class Game(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CODEBREAKERS - CS Mystery Challenge")
        self.resize(720, 640)
        self.show_login()

    # ---------- helpers ----------
    def screen(self, title):
        page = QWidget()
        self.box = QVBoxLayout(page)
        self.box.setContentsMargins(60, 30, 60, 30)
        heading = self.label(title)
        heading.setStyleSheet("color:#2dd4bf;font-size:26px;font-weight:bold")
        self.setCentralWidget(page)

    def label(self, text):
        item = QLabel(text)
        item.setTextFormat(Qt.PlainText)
        item.setWordWrap(True)
        item.setAlignment(Qt.AlignCenter)
        self.box.addWidget(item)
        return item

    def button(self, text, action, enabled=True):
        item = QPushButton(text)
        item.clicked.connect(lambda _=False: action())
        item.setEnabled(enabled)
        self.box.addWidget(item)
        return item

    def info(self, title, text):
        QMessageBox.information(self, title, text)

    # ---------- login ----------
    def show_login(self):
        self.screen("CODEBREAKERS")
        self.label("Detective login (name: 3-30 characters, password: 4 or more)")
        self.name, self.password = QLineEdit(), QLineEdit()
        self.name.setPlaceholderText("Username")
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.Password)
        self.box.addWidget(self.name)
        self.box.addWidget(self.password)
        self.button("Login", self.do_login)
        self.button("Register", self.do_register)
        self.box.addStretch()

    def do_login(self):
        self.pid = db.login(self.name.text().strip(), self.password.text())
        if self.pid:
            self.show_menu()
        else:
            self.info("Login failed", "Wrong username or password.")

    def do_register(self):
        ok = db.register(self.name.text().strip(), self.password.text())
        self.info("Register", "Account created. Now log in." if ok else
                  "Name taken, or name/password length is not allowed.")

    # ---------- menu ----------
    def show_menu(self):
        player = db.get_player(self.pid)
        _, name, score, xp, level = player
        self.screen("COMMAND CENTER")
        self.label(f"Agent {name}   |   Score {score}   |   XP {xp}")
        for number, title in NAMES.items():
            mark = "[Done]" if number < level else "[Play]" if number == level else "[Locked]"
            self.button(f"{mark}  Level {number}: {title}",
                        lambda n=number: self.start(n), number <= level)
        self.button("Clue file", self.show_clues)
        self.button("Profile and achievements", self.show_profile)
        self.button("Leaderboard", self.show_leaderboard)
        self.button("How to play", lambda: self.info("How to play",
            "Clear levels in order. You get 3 lives per level.\nWrong answer: -25. Hint: -50.\n"
            "Progress is saved when you finish a level.\nReplays are practice only."))
        self.button("Logout", self.show_login)

    def clue_text(self):
        level = db.get_player(self.pid)[4]
        found = [f"{n}. {c}" for n, c in CLUES.items() if n < level]
        return "\n".join(found) or "No clues yet."

    def show_clues(self):
        self.info("Clue file", self.clue_text())

    def show_profile(self):
        _, name, score, xp, level = db.get_player(self.pid)
        awards = [a for a, earned in (("First Crack", level > 1), ("Vault Breaker", level > 3),
                  ("Case Closed", level > 6), ("High Scorer (3000+)", score >= 3000)) if earned]
        self.info("Profile", f"{name}\nScore: {score}\nXP: {xp}\nLevels cleared: {level - 1}/6\n"
                  f"Achievements: {', '.join(awards) or 'none yet'}")

    def show_leaderboard(self):
        rows = db.leaderboard()
        self.info("Leaderboard", "\n".join(
            f"{i}. {n}  -  {s} points, {x} XP" for i, (n, s, x) in enumerate(rows, 1)))

    # ---------- play ----------
    def start(self, level):
        player = db.get_player(self.pid)
        self.current, self.practice = level, level < player[4]
        self.engine = GameEngine(player)
        if level == 6:
            names = [line.split()[0] for line in SUSPECTS.splitlines()[1:]]
            self.questions = [("Who tampered with the exam server?", names, CULPRIT, 500, None)]
        else:
            self.questions = [(q, [a, b, c, d], [a, b, c, d]["ABCD".index(key)], points, hint)
                              for q, a, b, c, d, key, points, hint in db.get_questions(level)]
        if not self.questions:
            self.info(NAMES[level], "No questions found in the database for this level.")
            return
        self.index = 0
        self.show_question()

    def status_text(self):
        e = self.engine
        return (f"Question {self.index + 1}/{len(self.questions)}   |   Lives {e.lives}   |   "
                f"Score {e.score}   |   XP {e.xp}" + ("   |   PRACTICE" if self.practice else ""))

    def show_question(self):
        question, options, self.answer, self.points, self.hint = self.questions[self.index]
        self.screen(NAMES[self.current])
        self.status = self.label(self.status_text())
        if self.current == 6:
            self.label(self.clue_text())
            self.label(SUSPECTS).setFont(QFont("Consolas", 11))
        self.label(question)
        for option in random.sample(options, len(options)):
            item = self.button(option, lambda: None)
            item.clicked.connect(lambda _=False, b=item, o=option: self.check(b, o))
        if self.hint:
            self.hint_button = self.button("Hint (-50)", self.show_hint)
        self.feedback = self.label("")
        self.button("Return to menu", self.show_menu)
        self.box.addStretch()

    def show_hint(self):
        self.engine.use_hint()
        self.hint_button.setEnabled(False)
        self.status.setText(self.status_text())
        self.feedback.setText("Hint: " + self.hint)

    def check(self, button, option):
        if option != self.answer:
            self.engine.wrong_answer()
            button.setEnabled(False)
            self.status.setText(self.status_text())
            self.feedback.setText("Wrong. Try again.")
            if self.engine.game_over():
                self.info("Game over", "No lives left. Restart the level to try again.")
                self.show_menu()
            return
        self.engine.correct_answer(self.points)
        self.index += 1
        if self.index < len(self.questions):
            self.show_question()
        else:
            self.finish()

    def finish(self):
        e = self.engine
        e.complete_level()
        if self.practice:
            message = "Practice run complete."
        else:
            db.save_progress(e.player_id, e.score, e.xp, self.current + 1)
            message = ("CASE SOLVED! Meera tampered with the server." if self.current == 6
                       else "Level complete!\nNew clue: " + CLUES[self.current])
        self.info(NAMES[self.current], message)
        self.show_menu()


def show_error(kind, error, trace):
    sys.__excepthook__(kind, error, trace)
    QMessageBox.critical(None, "Error", f"{error}\n\nCheck that MySQL is running and config.py is correct.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(STYLE)
    sys.excepthook = show_error
    try:
        db.setup()
    except Exception as error:
        show_error(type(error), error, error.__traceback__)
        sys.exit(1)
    window = Game()
    window.show()
    sys.exit(app.exec())
