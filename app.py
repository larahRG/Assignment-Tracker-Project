
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("tasks.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create the database automatically so users
# do not need to set it up manually.
with get_db() as db:
    db.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            subject TEXT NOT NULL,
            due_date TEXT NOT NULL,
            completed INTEGER DEFAULT 0
        )
    """)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        title = request.form.get("title")
        subject = request.form.get("subject")
        due_date = request.form.get("due_date")

        # Require all three fields to prevent
        # incomplete assignments from being saved.
        if title and subject and due_date:
            with get_db() as db:
                db.execute(
                    "INSERT INTO tasks (title, subject, due_date) VALUES (?, ?, ?)",
                    (title, subject, due_date)
                )

        # Prevent duplicate submissions when
        # the user refreshes the page.
        return redirect("/")
        return redirect("/")

    with get_db() as db:
        tasks = db.execute(
            "SELECT * FROM tasks ORDER BY due_date"
        ).fetchall()

    return render_template("index.html", tasks=tasks)

@app.route("/complete/<int:task_id>")
def complete(task_id):
    with get_db() as db:
        db.execute(
            "UPDATE tasks SET completed = 1 WHERE id = ?",
            (task_id,)
        )
    return redirect("/")

@app.route("/delete/<int:task_id>")
def delete(task_id):
    with get_db() as db:
        db.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)

