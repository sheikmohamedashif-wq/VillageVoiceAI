from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = "change-this-demo-secret"
DB_PATH = Path(__file__).with_name("villagevoice.db")

CATEGORIES = ["Water", "Roads", "Waste Management", "Sanitation", "Streetlights", "Other"]

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                village TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT NOT NULL,
                priority TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Pending',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

def classify_complaint(category, description):
    """Transparent demo classifier: keyword rules, not a trained AI model."""
    text = (category + " " + description).lower()
    urgent_words = ["emergency", "urgent", "danger", "accident", "contaminated",
                    "overflow", "broken pipe", "electric shock", "fire"]
    if any(word in text for word in urgent_words):
        return "High"
    if category in ("Water", "Sanitation", "Roads"):
        return "Medium"
    return "Normal"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/report", methods=["GET", "POST"])
def report():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        village = request.form.get("village", "").strip()
        category = request.form.get("category", "").strip()
        description = request.form.get("description", "").strip()

        if not all([name, village, category, description]) or category not in CATEGORIES:
            flash("Please complete all fields correctly.", "error")
            return render_template("report.html", categories=CATEGORIES)

        priority = classify_complaint(category, description)
        with get_db() as db:
            cur = db.execute(
                """INSERT INTO complaints (name, village, category, description, priority)
                   VALUES (?, ?, ?, ?, ?)""",
                (name, village, category, description, priority)
            )
            complaint_id = cur.lastrowid
        return render_template("submitted.html", complaint_id=complaint_id, priority=priority)

    return render_template("report.html", categories=CATEGORIES)

@app.route("/track", methods=["GET", "POST"])
def track():
    complaint = None
    searched = False
    if request.method == "POST":
        searched = True
        raw_id = request.form.get("complaint_id", "").strip()
        if raw_id.isdigit():
            with get_db() as db:
                complaint = db.execute(
                    "SELECT id, category, village, priority, status, created_at FROM complaints WHERE id=?",
                    (int(raw_id),)
                ).fetchone()
    return render_template("track.html", complaint=complaint, searched=searched)

@app.route("/admin")
def admin():
    with get_db() as db:
        complaints = db.execute("SELECT * FROM complaints ORDER BY id DESC").fetchall()
        total = db.execute("SELECT COUNT(*) FROM complaints").fetchone()[0]
        pending = db.execute("SELECT COUNT(*) FROM complaints WHERE status='Pending'").fetchone()[0]
        resolved = db.execute("SELECT COUNT(*) FROM complaints WHERE status='Resolved'").fetchone()[0]
    return render_template("admin.html", complaints=complaints, total=total,
                           pending=pending, resolved=resolved)

@app.route("/admin/update/<int:complaint_id>", methods=["POST"])
def update_status(complaint_id):
    status = request.form.get("status")
    if status in ("Pending", "In Progress", "Resolved"):
        with get_db() as db:
            db.execute("UPDATE complaints SET status=? WHERE id=?", (status, complaint_id))
    return redirect(url_for("admin"))

if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=True)
