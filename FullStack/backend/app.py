from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)
CORS(app)

def init_db():
    conn = sqlite3.connect("notes.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS notes
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  title TEXT,
                  content TEXT)''')
    conn.commit()
    conn.close()

init_db()

@app.route('/notes', methods=['POST'])
def add_note():
    data = request.get_json()
    title, content = data['title'], data['content']
    conn = sqlite3.connect("notes.db")
    c = conn.cursor()
    c.execute("INSERT INTO notes (title, content) VALUES (?, ?)", (title, content))
    conn.commit()
    conn.close()
    return jsonify({"message": "Note added successfully"}), 201

@app.route('/notes', methods=['GET'])
def get_notes():
    conn = sqlite3.connect("notes.db")
    c = conn.cursor()
    c.execute("SELECT id, title, content FROM notes")
    notes = [{"id": row[0], "title": row[1], "content": row[2]} for row in c.fetchall()]
    conn.close()
    return jsonify(notes)

@app.route('/search', methods=['POST'])
def search_notes():
    query = request.get_json().get("query", "")
    conn = sqlite3.connect("notes.db")
    c = conn.cursor()
    c.execute("SELECT id, title, content FROM notes")
    notes = c.fetchall()
    conn.close()

    if not notes:
        return jsonify({"message": "No notes found"}), 404

    texts = [n[2] for n in notes] + [query]
    vectorizer = TfidfVectorizer().fit_transform(texts)
    similarity = cosine_similarity(vectorizer[-1], vectorizer[:-1]).flatten()

    best_index = similarity.argmax()
    best_score = similarity[best_index]

    if best_score < 0.1:
        return jsonify({"message": "No close match found"}), 200

    best_note = notes[best_index]
    return jsonify({
        "id": best_note[0],
        "title": best_note[1],
        "content": best_note[2],
        "similarity_score": float(best_score)
    })

if __name__ == '__main__':
    app.run(debug=True)
