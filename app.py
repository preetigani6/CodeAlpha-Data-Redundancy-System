from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    c.execute('''
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE
    )
    ''')

    conn.commit()
    conn.close()

init_db()

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]

        conn = sqlite3.connect('database.db')
        c = conn.cursor()

        try:
            c.execute(
                "INSERT INTO users(name,email) VALUES(?,?)",
                (name,email)
            )
            conn.commit()
            message = "Data Added Successfully"

        except:
            message = "Duplicate Data Found"

        conn.close()

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)