from flask import Flask, render_template, request, jsonify, g
import sqlite3
import difflib
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "college_chatbot.db")

def get_db():
    db = getattr(g, "_database", None)
    if db is None:
        db = g._database = sqlite3.connect(DB_PATH)
        db.row_factory = sqlite3.Row
    return db

def query_faqs():
    db = get_db()
    cur = db.execute("SELECT id, question, answer FROM faqs")
    return cur.fetchall()

def find_best_answer(user_q, cutoff=0.5):
    faqs = query_faqs()
    questions = [row["question"] for row in faqs]
    if not questions:
        return None, None, None
    matches = difflib.get_close_matches(user_q, questions, n=1, cutoff=cutoff)
    if matches:
        matched_q = matches[0]
        for row in faqs:
            if row["question"] == matched_q:
                return row["answer"], row["id"], matched_q
    # fallback: try simple keyword search (LIKE)
    db = get_db()
    kw = "%" + "%".join(user_q.strip().split()) + "%"
    cur = db.execute("SELECT id, question, answer FROM faqs WHERE question LIKE ? OR answer LIKE ? LIMIT 1", (kw, kw))
    row = cur.fetchone()
    if row:
        return row["answer"], row["id"], row["question"]
    return None, None, None

app = Flask(__name__)

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, "_database", None)
    if db is not None:
        db.close()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json() or {}
    q = data.get("question", "").strip()
    if not q:
        return jsonify({"ok": False, "error": "Empty question"}), 400
    answer, faq_id, matched_q = find_best_answer(q)
    if answer:
        return jsonify({"ok": True, "answer": answer, "matched_question": matched_q})
    # store unanswered for admin review
    db = get_db()
    db.execute("INSERT INTO unanswered(question) VALUES(?)", (q,))
    db.commit()
    return jsonify({"ok": True, "answer": "Sorry — I don't know the exact answer yet. Your question has been saved for review."})

@app.route("/admin/faqs", methods=["GET", "POST"])
def admin_faqs():
    db = get_db()
    if request.method == "POST":
        j = request.get_json() or {}
        q = j.get("question", "").strip()
        a = j.get("answer", "").strip()
        if not q or not a:
            return jsonify({"ok": False, "error": "question and answer required"}), 400
        db.execute("INSERT INTO faqs(question, answer) VALUES(?, ?)", (q, a))
        db.commit()
        return jsonify({"ok": True})
    cur = db.execute("SELECT id, question, answer FROM faqs ORDER BY id DESC")
    rows = [dict(r) for r in cur.fetchall()]
    return jsonify({"ok": True, "faqs": rows})

@app.route("/admin/unanswered", methods=["GET"])
def admin_unanswered():
    db = get_db()
    cur = db.execute("SELECT id, question, created_at FROM unanswered ORDER BY created_at DESC")
    rows = [dict(r) for r in cur.fetchall()]
    return jsonify({"ok": True, "unanswered": rows})

if __name__ == "__main__":
    # Use Flask's built-in server for development. Run with: python app.py
    app.run(host="0.0.0.0", port=5000, debug=True)
