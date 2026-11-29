"""Intentionally vulnerable Flask app. DO NOT deploy. Lab use only."""
import hashlib
import os
import pickle
import sqlite3
import subprocess

from flask import Flask, request

app = Flask(__name__)

# --- hardcoded secrets (all FAKE) -> gitleaks / trufflehog / semgrep ---
AWS_ACCESS_KEY_ID = "AKIAZ7XQ3MNP4RTV6KLB"
AWS_SECRET_ACCESS_KEY = "q7Lp2VxN9aTr4KmZ8bWc1YdHf5GjS3eU6oXiQ0Ev"
STRIPE_KEY = "sk_live_9fKzQ2mXvB7nTr4LwYp8HcJd3S"
INTERNAL_TOKEN = "ACME-7QK2M9XTR4LWYP8H"  # matches the custom gitleaks rule

db = sqlite3.connect(":memory:", check_same_thread=False)
db.execute("CREATE TABLE users (id INTEGER, name TEXT, role TEXT)")
db.execute("INSERT INTO users VALUES (1, 'alice', 'admin'), (2, 'bob', 'user')")


@app.route("/user")
def user():
    name = request.args.get("name", "")
    # SQL injection: user input in an f-string query
    rows = db.execute(f"SELECT * FROM users WHERE name = '{name}'").fetchall()
    return {"rows": rows}


@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    # Command injection: shell=True with user input
    out = subprocess.run(f"ping -c 1 {host}", shell=True, capture_output=True, text=True)
    return out.stdout


@app.route("/calc")
def calc():
    # Code injection: eval on user input
    return str(eval(request.args.get("expr", "1+1")))


@app.route("/hash")
def weak_hash():
    # Weak hash for passwords
    return hashlib.md5(request.args.get("pw", "").encode()).hexdigest()


@app.route("/load", methods=["POST"])
def load():
    # Insecure deserialization
    return str(pickle.loads(request.data))


if __name__ == "__main__":
    # debug=True + bind to all interfaces
    app.run(host="0.0.0.0", port=5000, debug=True)
