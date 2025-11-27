import sqlite3
import pickle
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import SVC
from sentence_transformers import SentenceTransformer

DB = os.path.join(os.path.dirname(__file__), "college_chatbot.db")

# ----------------------------
# INSERT EXTRA TRAINING FAQS
# ----------------------------
extra_faqs = [
    ("what is the college timing", "College timings are from 9:00 AM to 4:00 PM."),
    ("clg timing", "College timings are from 9:00 AM to 4:00 PM."),
    ("when does college start", "College starts at 9 AM every day."),
    
    ("what is the dress code", "The college dress code is formal attire on weekdays."),
    ("is uniform compulsory", "Yes, wearing uniform is compulsory on all working days."),
    
    ("how many attendance required", "You must maintain at least 75% attendance."),
    ("minimum attendance", "The minimum attendance required is 75%."),
    ("attendence rule", "You need 75% attendance to be eligible for exams."),
    
    ("what is the fees for bca", "The BCA course fee is approximately ₹60,000 per year."),
    ("bca fees", "The BCA course fee is approximately ₹60,000 per year."),
    
    ("how to apply for leave", "You can apply for leave through the college portal or submit a written application."),
    ("leave application", "Submit your leave request on the college portal or to the admin office."),
    
    ("where is the office", "The college office is located on the ground floor, near the main entrance."),
    ("office location", "The office is on the ground floor near the main gate."),
    
    ("who is the principal", "Dr. Anita Sharma is the current principal of the college."),
    ("principle name", "The principal of the college is Dr. Anita Sharma."),
    
    ("library timings", "The library is open from 9 AM to 5 PM."),
    ("is library open today", "Yes, the library is open from 9 AM to 5 PM on working days."),
    
    ("exam timetable", "The exam timetable will be announced on the college website."),
    ("when is exam", "Exam dates will be updated on the college notice board and website.")
]

def load_faqs():
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    # Insert extra FAQs if table is empty
    c.execute("SELECT COUNT(*) FROM faqs")
    count = c.fetchone()[0]

    if count == 0:
        print("FAQ table empty. Inserting extra FAQs...")
        c.executemany("INSERT INTO faqs (question, answer) VALUES (?, ?)", extra_faqs)
        conn.commit()

    c.execute("SELECT question, answer FROM faqs")
    data = c.fetchall()
    conn.close()
    return data


def train_model():
    data = load_faqs()
    if not data:
        print("No FAQ data. Insert FAQs first.")
        return

    questions = [q for q, a in data]
    answers = [a for q, a in data]

    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(questions)

    model = SVC(kernel="linear", probability=True)
    model.fit(X, answers)

    embedder = SentenceTransformer('all-MiniLM-L6-v2')
    embeddings = embedder.encode(questions, convert_to_numpy=True)

    with open("chatbot_model.pkl", "wb") as f:
        pickle.dump(model, f)
    with open("vectorizer.pkl", "wb") as f:
        pickle.dump(vectorizer, f)
    with open("embeddings.pkl", "wb") as f:
        pickle.dump({
            "questions": questions,
            "answers": answers,
            "embeddings": embeddings
        }, f)

    print("Training completed successfully!")


if __name__ == "__main__":
    train_model()
