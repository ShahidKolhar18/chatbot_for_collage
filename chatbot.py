import sqlite3
import pickle
import os
import numpy as np
from sentence_transformers import SentenceTransformer
from spellchecker import SpellChecker
import language_tool_python

DB = os.path.join(os.path.dirname(__file__), "college_chatbot.db")

spell = SpellChecker()
grammar_tool = language_tool_python.LanguageTool('en-US')

def correct_spelling(text):
    return " ".join([spell.correction(w) for w in text.split()])

def correct_grammar(text):
    matches = grammar_tool.check(text)
    return language_tool_python.utils.correct(text, matches)

def preprocess(text):
    text = text.lower()
    text = correct_spelling(text)
    text = correct_grammar(text)
    return text

def save_unanswered(q):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("INSERT INTO unanswered(question) VALUES (?)", (q,))
    conn.commit()
    conn.close()

def load_resources():
    with open("chatbot_model.pkl", "rb") as f:
        model = pickle.load(f)
    with open("vectorizer.pkl", "rb") as f:
        vectorizer = pickle.load(f)
    with open("embeddings.pkl", "rb") as f:
        emb = pickle.load(f)
    embedder = SentenceTransformer('all-MiniLM-L6-v2')
    return model, vectorizer, emb, embedder

model, vectorizer, emb_data, embedder = load_resources()

def semantic_search(query):
    q_emb = embedder.encode([query])[0]
    faq_emb = emb_data["embeddings"]

    sims = np.dot(faq_emb, q_emb) / (np.linalg.norm(faq_emb, axis=1) * np.linalg.norm(q_emb))
    idx = np.argmax(sims)
    if sims[idx] < 0.55:
        return None, None
    return emb_data["questions"][idx], emb_data["answers"][idx]

def get_answer(user_text):
    original = user_text
    query = preprocess(user_text)
    q, a = semantic_search(query)
    if a:
        return a
    save_unanswered(original)
    return "I'm not sure about that. I saved your question."

if __name__ == "__main__":
    while True:
        msg = input("You: ")
        print("Bot:", get_answer(msg))
