from flask import Flask, request, redirect, send_file
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)

DATABASE = "database.db"


def init_db():
    if not os.path.exists(DATABASE):
        with sqlite3.connect(DATABASE) as conn:
            with open("schema.sql") as f:
                conn.executescript(f.read())


init_db()


@app.route("/")
def home():
    return "Backend is running."


@app.route("/submit", methods=["POST"])
def submit():
    full_name = request.form["full_name"]
    department = request.form["department"]
    faculty = request.form["faculty"]
    matric_number = request.form["matric_number"]

    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO student_information
            (full_name, department, faculty, matric_number)
            VALUES (?, ?, ?, ?)
        """, (full_name, department, faculty, matric_number))
        conn.commit()

    return "Data submitted successfully!"


@app.route("/download")
def download_db():
    return send_file(DATABASE, as_attachment=True)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)