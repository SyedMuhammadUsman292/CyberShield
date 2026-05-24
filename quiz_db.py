"""
quiz_db.py  –  SQLite database + 10 cybersecurity quiz questions
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'cybershield.db')

# ──────────────────────────────────────────────────
#  10 Cybersecurity Questions
# ──────────────────────────────────────────────────
QUESTIONS = [
    {
        "question": "What is phishing?",
        "options": [
            "A type of fishing sport",
            "A cyber attack that tricks users into giving personal info via fake emails/sites",
            "A way to speed up your internet",
            "A programming language"
        ],
        "correct": 1,
        "category": "phishing"
    },
    {
        "question": "Which of these URLs looks most suspicious (likely phishing)?",
        "options": [
            "https://www.google.com",
            "https://paypal.com/login",
            "https://paypa1-secure-login.xyz/verify",
            "https://amazon.com/orders"
        ],
        "correct": 2,
        "category": "phishing"
    },
    {
        "question": "What is the Dark Web?",
        "options": [
            "A part of the internet for watching dark movies",
            "The internet at night time",
            "A hidden part of the internet not indexed by regular search engines",
            "A slow internet connection"
        ],
        "correct": 2,
        "category": "darkweb"
    },
    {
        "question": "Which is the strongest password?",
        "options": [
            "password123",
            "MyName2000",
            "P@$$w0rd!#2024Secure",
            "abc123"
        ],
        "correct": 2,
        "category": "general"
    },
    {
        "question": "What does HTTPS stand for?",
        "options": [
            "Hyper Text Transfer Protocol Secure",
            "High Transfer Text Protocol System",
            "Hyper Transfer Text Processing Service",
            "Home Text Transfer Protocol Standard"
        ],
        "correct": 0,
        "category": "general"
    },
    {
        "question": "If you receive an email asking for your bank password urgently, what should you do?",
        "options": [
            "Reply immediately with your password",
            "Click the link in the email to verify",
            "Delete the email – banks never ask for passwords via email",
            "Forward it to your friends"
        ],
        "correct": 2,
        "category": "phishing"
    },
    {
        "question": "What is a data breach?",
        "options": [
            "When you forget your password",
            "When unauthorized people access and steal private data",
            "When a website loads slowly",
            "When you delete your account"
        ],
        "correct": 1,
        "category": "darkweb"
    },
    {
        "question": "What does two-factor authentication (2FA) do?",
        "options": [
            "Makes your password twice as long",
            "Logs you in twice",
            "Adds an extra verification step beyond just a password",
            "Deletes your account after two failed logins"
        ],
        "correct": 2,
        "category": "general"
    },
    {
        "question": "Which of these is a sign of a phishing website?",
        "options": [
            "It has a green padlock (HTTPS)",
            "The URL looks slightly misspelled (e.g. 'arnazon.com')",
            "It loads quickly",
            "It has a contact page"
        ],
        "correct": 1,
        "category": "phishing"
    },
    {
        "question": "What should you do if your email appears in a data breach?",
        "options": [
            "Do nothing, it will fix itself",
            "Immediately change your password on that site and any site using the same password",
            "Create a new email and forget about it",
            "Call the hackers to remove it"
        ],
        "correct": 1,
        "category": "darkweb"
    }
]


# ──────────────────────────────────────────────────
#  Database Setup
# ──────────────────────────────────────────────────

def init_db():
    """Create the scores table if it doesn't exist."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS scores (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            player_name TEXT    NOT NULL,
            score       INTEGER NOT NULL,
            total       INTEGER NOT NULL,
            date_played TEXT    DEFAULT (DATE('now'))
        )
    ''')
    conn.commit()
    conn.close()


def save_score(player_name, score, total):
    """Save a player's score to the database."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute(
        'INSERT INTO scores (player_name, score, total) VALUES (?, ?, ?)',
        (player_name.strip(), score, total)
    )
    conn.commit()
    conn.close()


def get_top3():
    """Return the top 3 scores (highest score wins)."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute('''
        SELECT player_name, score, total, date_played
        FROM scores
        ORDER BY score DESC, date_played ASC
        LIMIT 3
    ''')
    rows = [dict(r) for r in c.fetchall()]
    conn.close()
    return rows


def get_all_scores():
    """Return all scores sorted by highest first."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute('''
        SELECT player_name, score, total, date_played
        FROM scores
        ORDER BY score DESC, date_played ASC
    ''')
    rows = [dict(r) for r in c.fetchall()]
    conn.close()
    return rows