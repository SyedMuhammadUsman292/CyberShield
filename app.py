from flask import Flask, render_template, request, redirect, url_for, session, flash
from functools import wraps

from checker import check_phishing, check_dark_web
from quiz_db import init_db, save_score, get_top3, get_all_scores, QUESTIONS
from cipher  import caesar_encrypt, caesar_decrypt

import random

app = Flask(__name__)
app.secret_key = 'cybershield-secret-2024'

# ── Demo users ──────────────────────────────────────────────────────────
USERS = {
    'admin@cybershield.com': 'cyber123'
}

# ── Init DB on startup ──────────────────────────────────────────────────
init_db()

# ── Login required decorator ────────────────────────────────────────────
def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated


# ══════════════════════════════════════════════════
#  AUTH ROUTES
# ══════════════════════════════════════════════════

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email    = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        if email in USERS and USERS[email] == password:
            session['user'] = email
            return redirect(url_for('home'))
        else:
            return render_template('login.html', error='Invalid email or password.')

    if 'user' in session:
        return redirect(url_for('home'))

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.pop('user', None)
    session.pop('quiz_questions', None)
    session.pop('quiz_score', None)
    session.pop('quiz_index', None)
    return redirect(url_for('login'))


# ══════════════════════════════════════════════════
#  MAIN ROUTES
# ══════════════════════════════════════════════════

@app.route('/')
@login_required
def home():
    return render_template('index.html')


@app.route('/check', methods=['POST'])
@login_required
def check():
    url   = request.form.get('url', '').strip()
    email = request.form.get('email', '').strip()

    url_result   = check_phishing(url)   if url   else None
    email_result = check_dark_web(email) if email else None

    return render_template('index.html',
                           url_result=url_result,
                           email_result=email_result,
                           url=url,
                           email=email)


@app.route('/password')
@login_required
def password():
    return render_template('index.html')


# ══════════════════════════════════════════════════
#  QUIZ ROUTES
# ══════════════════════════════════════════════════

@app.route('/quiz')
@login_required
def quiz():
    return render_template('quiz.html', mode='start')


@app.route('/quiz/start', methods=['POST'])
@login_required
def quiz_start():
    questions = random.sample(QUESTIONS, len(QUESTIONS))
    session['quiz_questions'] = questions
    session['quiz_score']     = 0
    session['quiz_index']     = 0
    return redirect(url_for('quiz_question'))


@app.route('/quiz/question')
@login_required
def quiz_question():
    questions = session.get('quiz_questions', [])
    q_index   = session.get('quiz_index', 0)

    if not questions or q_index >= len(questions):
        return redirect(url_for('quiz_result'))

    question = questions[q_index]

    return render_template('quiz.html',
                           mode='quiz',
                           question=question,
                           q_index=q_index,
                           total_q=len(questions))


@app.route('/quiz/answer', methods=['POST'])
@login_required
def quiz_answer():
    questions  = session.get('quiz_questions', [])
    q_index    = session.get('quiz_index', 0)
    chosen_str = request.form.get('answer', '-1')

    try:
        chosen = int(chosen_str)
    except ValueError:
        chosen = -1

    if questions and q_index < len(questions):
        correct = questions[q_index].get('correct', -99)
        if chosen == correct:
            session['quiz_score'] = session.get('quiz_score', 0) + 1

    session['quiz_index'] = q_index + 1

    if session['quiz_index'] >= len(questions):
        return redirect(url_for('quiz_result'))

    return redirect(url_for('quiz_question'))


@app.route('/quiz/result')
@login_required
def quiz_result():
    score = session.get('quiz_score', 0)
    total = len(session.get('quiz_questions', QUESTIONS))

    return render_template('quiz.html',
                           mode='result',
                           score=score,
                           total=total)


@app.route('/quiz/save', methods=['POST'])
@login_required
def quiz_save():
    player_name = request.form.get('player_name', '').strip()
    score       = int(request.form.get('score', 0))
    total       = int(request.form.get('total', 10))

    if player_name:
        save_score(player_name, score, total)
        flash('Score saved! Check the leaderboard.', 'success')
    else:
        flash('Please enter your name.', 'danger')
        return redirect(url_for('quiz_result'))

    session.pop('quiz_questions', None)
    session.pop('quiz_score', None)
    session.pop('quiz_index', None)

    return redirect(url_for('leaderboard'))


# ══════════════════════════════════════════════════
#  LEADERBOARD ROUTE
# ══════════════════════════════════════════════════

@app.route('/leaderboard')
@login_required
def leaderboard():
    top3       = get_top3()
    all_scores = get_all_scores()
    return render_template('leaderboard.html', top3=top3, all_scores=all_scores)


# ══════════════════════════════════════════════════
#  CAESAR CIPHER ROUTE
# ══════════════════════════════════════════════════

@app.route('/cipher', methods=['GET', 'POST'])
@login_required
def cipher():
    result = None
    text   = ''
    shift  = 3
    action = None

    if request.method == 'POST':
        text   = request.form.get('text', '').strip()
        shift  = int(request.form.get('shift', 3))
        action = request.form.get('action')

        if text:
            if action == 'encrypt':
                result = caesar_encrypt(text, shift)
            else:
                result = caesar_decrypt(text, shift)

    return render_template('cipher.html',
                           result=result,
                           text=text,
                           shift=shift,
                           action=action)


# ══════════════════════════════════════════════════
if __name__ == '__main__':
    app.run(debug=True)