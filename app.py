import sqlite3
from flask import Flask, request

app = Flask(__name__)

API_KEY = "9f8e7d6c5b4a39281716f5e4d3c2b1a0"


def init_db():
    conn = sqlite3.connect("lab.db")
    conn.execute("DROP TABLE IF EXISTS users")
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
    conn.execute("INSERT INTO users (name) VALUES ('ali'), ('ayse')")
    conn.commit()
    conn.close()


@app.route("/")
def home():
    return "DevSecOps Lab calisiyor"


@app.route("/user")
def user():
    name = request.args.get("name", "")
    conn = sqlite3.connect("lab.db")
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    rows = conn.execute(query).fetchall()
    conn.close()
    return str(rows)


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
