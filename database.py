"""All MySQL work: setup, login and progress."""
import hashlib, os
from pathlib import Path
import mysql.connector
from config import DB, DB_NAME
from levels import QUESTIONS, NAMES


def run(sql, values=(), fetch=False):
    con = mysql.connector.connect(**DB, database=DB_NAME)
    try:
        cur = con.cursor()
        cur.execute(sql, values)
        if fetch:
            return cur.fetchall()
        con.commit()
    finally:
        con.close()


def setup():
    """Create the database and tables, then add questions once."""
    con = mysql.connector.connect(**DB)
    try:
        cur = con.cursor()
        cur.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
        cur.execute(f"USE {DB_NAME}")
        for statement in Path(__file__).with_name("database.sql").read_text().split(";"):
            if statement.strip():
                cur.execute(statement)
        cur.execute("SELECT COUNT(*) FROM questions")
        if cur.fetchone()[0] == 0:
            for level, items in QUESTIONS.items():
                for i, (text, right, w1, w2, w3, hint) in enumerate(items):
                    options = [w1, w2, w3]
                    options.insert(i % 4, right)
                    cur.execute(
                        "INSERT INTO questions(level,category,question,option_a,option_b,"
                        "option_c,option_d,answer,hint) VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                        (level, NAMES[level], text, *options, "ABCD"[i % 4], hint))
        con.commit()
    finally:
        con.close()


def _hash(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000).hex()


def register(username, password):
    if len(username) < 3 or len(username) > 30 or len(password) < 4:
        return False
    salt = os.urandom(16)
    try:
        run("INSERT INTO players(username,password) VALUES(%s,%s)",
            (username, salt.hex() + "$" + _hash(password, salt)))
        return True
    except mysql.connector.IntegrityError:
        return False


def login(username, password):
    rows = run("SELECT player_id,password FROM players WHERE username=%s", (username,), True)
    if rows:
        salt, saved = rows[0][1].split("$")
        if _hash(password, bytes.fromhex(salt)) == saved:
            return rows[0][0]
    return None


def get_player(player_id):
    return run("SELECT player_id,username,score,xp,level FROM players WHERE player_id=%s",
               (player_id,), True)[0]


def save_progress(player_id, score, xp, level):
    run("UPDATE players SET score=%s,xp=%s,level=%s WHERE player_id=%s",
        (score, xp, level, player_id))


def get_questions(level):
    return run("SELECT question,option_a,option_b,option_c,option_d,answer,points,hint "
               "FROM questions WHERE level=%s ORDER BY question_id", (level,), True)


def leaderboard():
    return run("SELECT username,score,xp FROM players ORDER BY score DESC,xp DESC LIMIT 10",
               fetch=True)
