# College Chatbot (Python / Flask)

This is a simple college FAQ chatbot built with Python (Flask). It uses fuzzy matching (difflib) and an SQLite database for FAQs.
The project is compatible with Python 3.13.7 (standard library used + Flask).

## What's included
- `app.py` - main Flask application (web UI + API)
- `db_init.py` - initialize `college_chatbot.db` with sample FAQs
- `college_chatbot.db` - created when you run `db_init.py`
- `templates/index.html` - web chat UI
- `static/styles.css` - basic styles
- `requirements.txt` - Python dependencies
- `README.md` - this file

## Setup (local)
1. Ensure Python 3.13.7 is installed.
2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # macOS / Linux
   venv\Scripts\activate    # Windows (PowerShell)
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Initialize database (creates `college_chatbot.db` with sample FAQs):
   ```bash
   python db_init.py
   ```
5. Run the app:
   ```bash
   python app.py
   ```
   Then open `http://127.0.0.1:5000/` in your browser.

## Admin endpoints (simple JSON API)
- `GET /admin/faqs` - list FAQs
- `POST /admin/faqs` - add an FAQ (JSON: `{"question":"...", "answer":"..."}`)
- `GET /admin/unanswered` - list user questions that the bot couldn't answer

## Notes & Next steps
- This is a minimal demo with no authentication. For production, add authentication, rate-limiting, and consider integrating a real NLP model or vector search for better answers.
- You can expand the UI, add file-based import of FAQs, or connect to an existing college portal.

