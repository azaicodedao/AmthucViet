from flask import Flask, render_template, request, redirect
import sqlite3
import os


app = Flask(__name__)


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "food.db")


def init_db():

    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute(
        """CREATE TABLE IF NOT EXISTS foods
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  title TEXT,
                  description TEXT)"""
    )
    conn.commit()
    conn.close()


init_db()


@app.route("/")
def home():
    q = request.args.get("q", "")
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    if q:
        c.execute("SELECT * FROM foods WHERE title LIKE ?", ("%" + q + "%",))
    else:
        c.execute("SELECT * FROM foods")
    foods = c.fetchall()
    conn.close()
    return render_template("home.html", foods=foods, q=q)


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        title = request.form["title"]
        desc = request.form["desc"]
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute("INSERT INTO foods (title, description) VALUES (?, ?)", (title, desc))
        conn.commit()
        conn.close()
        return redirect("/")
    return render_template("add.html")


@app.route("/food/<int:food_id>")
def detail(food_id):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT * FROM foods WHERE id=?", (food_id,))
    food = c.fetchone()
    conn.close()
    return render_template("detail.html", food=food)


if __name__ == "__main__":
    app.run(debug=True)
