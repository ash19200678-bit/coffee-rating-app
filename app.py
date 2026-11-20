
from flask import Flask, render_template, redirect
import sqlite3

app = Flask(__name__)

def connect_db():
    return sqlite3.connect("coffee.db")

def create_table():
    conn = connect_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS coffee (
            name TEXT PRIMARY KEY,
            votes INTEGER DEFAULT 0
        )
    """)
    for name in ["Cappuccino", "Latte", "Espresso"]:
        conn.execute(
            "INSERT OR IGNORE INTO coffee (name) VALUES (?)",
            (name,)
        )
    conn.commit()
    conn.close()

@app.route("/")
def home():
    conn = connect_db()
    coffees = conn.execute(
        "SELECT name, votes FROM coffee"
    ).fetchall()
    conn.close()
    return render_template("index.html", coffees=coffees)

@app.route("/vote/<name>")
def vote(name):
    conn = connect_db()
    conn.execute(
        "UPDATE coffee SET votes = votes + 1 WHERE name = ?",
        (name,)
    )
    conn.commit()
    conn.close()
    return redirect("/")

create_table()

if __name__ == "__main__":
    app.run()
