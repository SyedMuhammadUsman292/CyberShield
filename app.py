from flask import Flask, render_template, request, redirect, url_for, session

from checker import check_phishing, check_dark_web

app = Flask(__name__)
app.secret_key = 'cybershield-secret-2024'   # change this in production

# ── Demo users (will move to DB in next step) ──────────────────────────
USERS = {
    'admin@cybershield.com': 'cyber123'
}

# ── Login required decorator ───────────────────────────────────────────
from functools import wraps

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

    # GET — already logged in?
    if 'user' in session:
        return redirect(url_for('home'))

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))


# ══════════════════════════════════════════════════
#  MAIN ROUTES  (protected)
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


if __name__ == '__main__':
    app.run(debug=True)