from flask import Flask, render_template, jsonify
import requests
import sqlite3

app = Flask(__name__)

DATABASE = "quotes.db"

# Create database
def create_database():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT NOT NULL,
            author TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Generate random quote
@app.route("/api/quote")
def get_quote():
    try:
        response = requests.get(
            "https://dummyjson.com/quotes/random",
            timeout=10
        )
        response.raise_for_status()

        data = response.json()

        quote = data["quote"]
        author = data["author"]

        # Save quote in database
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO quotes (quote, author) VALUES (?, ?)",
            (quote, author)
        )

        conn.commit()
        conn.close()

        return jsonify({
            "quote": quote,
            "author": author
        })

    except requests.RequestException:
        return jsonify({"error": "Unable to fetch quote. Try again."}), 503


# Display quote history
@app.route("/api/history")
def history():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT quote, author FROM quotes ORDER BY id DESC"
    )

    rows = cursor.fetchall()
    conn.close()

    return jsonify([
        {"quote": row[0], "author": row[1]}
        for row in rows
    ])


if __name__ == "__main__":
    create_database()
    app.run(debug=True)
