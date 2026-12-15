
import os
import sqlite3
from flask import Flask, request

app = Flask(__name__)


def init_db():
    conn = sqlite3.connect("lab.db")
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users "
        "(id INTEGER PRIMARY KEY, name TEXT)"
    )

    count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]

    if count == 0:
        conn.execute(
            "INSERT INTO users (name) VALUES (?), (?)",
            ("ali", "ayse")
        )

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return "DevSecOps Lab calisiyor"


@app.route("/user")
def user():
    name = request.args.get("name", "")

    conn = sqlite3.connect("lab.db")
    rows = conn.execute(
        "SELECT * FROM users WHERE name = ?",
        (name,)
    ).fetchall()
    conn.close()

    return str(rows)


if __name__ == "__main__":
    init_db()

    host = os.environ.get("HOST", "127.0.0.1")
    app.run(host=host, port=5000, debug=False)

