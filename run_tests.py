import json, sys
from PySide6.QtWidgets import QApplication, QMessageBox, QPushButton
import database as db, main
from game import GameEngine
app = QApplication([]); app.setStyleSheet(main.STYLE + "QWidget{font-family:'Liberation Serif'}")
db.setup()
msgs = []
main.Game.info = lambda self, t, x: msgs.append((t, x))
white, black, data = [], [], []
def T(lst, case, expected, actual):
    lst.append([case, str(expected), str(actual), "Pass" if expected == actual else "Fail"])
E = lambda s=0: GameEngine((1, "u", s, 0, 1))
e = E(); e.correct_answer(100); T(white, "correct_answer(), streak below 3", (100,100,1), (e.score,e.xp,e.streak))
e.correct_answer(); e.correct_answer(); T(white, "correct_answer(), streak equals 3 (bonus branch)", (300,350), (e.score,e.xp))
e.correct_answer(); T(white, "correct_answer(), streak above 3 (no second bonus)", (400,450), (e.score,e.xp))
e = E(100); e.wrong_answer(); T(white, "wrong_answer(), score above 25", (75,2,0), (e.score,e.lives,e.streak))
e = E(10); e.wrong_answer(); T(white, "wrong_answer(), score floor", 0, e.score)
e = E(30); e.use_hint(); T(white, "use_hint(), score floor", 0, e.score)
e = E(); T(white, "game_over(), lives left", False, e.game_over())
for _ in range(3): e.wrong_answer()
T(white, "game_over(), no lives", True, e.game_over())
e = E(); e.complete_level(); T(white, "complete_level()", (250,250,2), (e.score,e.xp,e.level))
T(white, "register(), name shorter than 3", False, db.register("ab", "pass1"))
T(white, "register(), valid data", True, db.register("tester", "pass1"))
T(white, "register(), duplicate name (exception branch)", False, db.register("tester", "pass1"))
T(white, "login(), unknown user", None, db.login("nobody", "pass1"))
T(white, "login(), wrong password", None, db.login("tester", "bad"))
def grab(name, h=640):
    w.resize(720, h); w.show(); app.processEvents(); app.processEvents(); w.grab().save(f"{name}.png")
def btn(text):
    for b in w.centralWidget().findChildren(QPushButton):
        if b.text() == text: return b
w = main.Game(); grab("login")
w.name.setText("tester"); w.password.setText("bad"); btn("Login").click()
T(black, "Login with wrong password", "Login failed", msgs[-1][0])
w.name.setText("ab"); w.password.setText("12"); btn("Register").click()
T(black, "Register with too short name and password", True, "not allowed" in msgs[-1][1])
w.name.setText("tester"); w.password.setText("pass1"); btn("Login").click()
T(black, "Login with correct details", True, btn("[Play]  Level 1: Binary Hunt") is not None)
grab("menu")
T(black, "Level 2 locked for a new player", False, btn("[Locked]  Level 2: Python Logic").isEnabled())
w.start(1); grab("l1")
wrong = next(b for b in w.centralWidget().findChildren(QPushButton) if b.text() not in (w.answer, "Hint (-50)", "Return to menu"))
wrong.click(); T(black, "Choose a wrong option", (2, False), (w.engine.lives, wrong.isEnabled()))
w.hint_button.click(); T(black, "Press the hint button", True, w.feedback.text().startswith("Hint:"))
grab("hint")
btn(w.answer).click(); T(black, "Choose the correct option", 1, w.index)
w.show_menu(); T(black, "Return to menu in middle of a level", 1, db.get_player(w.pid)[4])
w.start(1); n = len(msgs)
for _ in range(3):
    next(b for b in w.centralWidget().findChildren(QPushButton) if b.isEnabled() and b.text() not in (w.answer, "Hint (-50)", "Return to menu")).click()
T(black, "Three wrong answers", "Game over", msgs[-1][0])
for level in range(1, 7):
    w.start(level); grab(f"l{level}", 820 if level == 6 else 640)
    total = len(w.questions)
    for _ in range(total): btn(w.answer).click()
    T(black, f"Answer all questions of level {level}", level + 1, db.get_player(w.pid)[4])
grab("done")
before = db.get_player(w.pid)[2]
w.start(1)
for _ in range(5): btn(w.answer).click()
T(black, "Replay a cleared level", before, db.get_player(w.pid)[2])
w2 = main.Game(); w2.name.setText("tester"); w2.password.setText("pass1"); w2.do_login()
T(black, "Close and reopen: saved progress", 7, db.get_player(w2.pid)[4])
for name, fn in (("clues", w.show_clues), ("profile", w.show_profile), ("board", w.show_leaderboard)):
    fn(); box = QMessageBox(QMessageBox.Information, *msgs[-1]); box.show(); app.processEvents(); box.grab().save(f"{name}.png")
from levels import QUESTIONS, NAMES
for lvl, q, a, b, c, d, key in db.run("SELECT level,question,option_a,option_b,option_c,option_d,answer FROM questions ORDER BY question_id", fetch=True):
    right = [x for x in QUESTIONS[lvl] if x[0] == q][0][1]
    stored = dict(zip("ABCD", (a, b, c, d)))[key]
    data.append([NAMES[lvl], q, key, stored, "Pass" if stored == right else "Fail"])
json.dump({"white": white, "black": black, "data": data}, open("results.json", "w"))
print(len(white), len(black), len(data), [r for r in white + black + data if r[-1] != "Pass"])
