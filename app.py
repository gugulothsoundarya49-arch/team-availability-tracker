from flask import Flask, render_template, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("team.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        available INTEGER
    )
    """)

    cur.execute("SELECT COUNT(*) FROM users")

    if cur.fetchone()[0] == 0:
        users = [
            ("Alice", 1),
            ("Bob", 0),
            ("Charlie", 1)
        ]

        cur.executemany(
            "INSERT INTO users(name, available) VALUES (?, ?)",
            users
        )

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    conn = sqlite3.connect("team.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM users")
    users = cur.fetchall()

    conn.close()

    return render_template(
        "index.html",
        users=users
    )

@app.route('/toggle/<int:user_id>')
def toggle(user_id):
    conn = sqlite3.connect("team.db")
    cur = conn.cursor()

    cur.execute(
        "SELECT available FROM users WHERE id=?",
        (user_id,)
    )

    current = cur.fetchone()[0]

    new_value = 0 if current == 1 else 1

    cur.execute(
        "UPDATE users SET available=? WHERE id=?",
        (new_value, user_id)
    )

    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)