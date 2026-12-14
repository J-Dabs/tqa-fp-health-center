"""Barangay San Isidro Health Center Information System - app skeleton (Milestone 2).
Fake data only. No secrets are stored in this file."""
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("home.html", title="Home")


@app.route("/health")
def health():
    """Simple check used later by Postman API tests."""
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(debug=True)
