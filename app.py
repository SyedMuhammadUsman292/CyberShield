from flask import Flask, render_template, request, redirect, url_for, session, jsonify

app = Flask(__name__)
app.secret_key = 'cybershield2024'

# Users database
users = {
    "admin@cybershield.com": "cyber123",
    "user@gmail.com": "pass123"
}

@app.route('/')
def home():
    if 'user' in session:
        return redirect(url_for('dashboard'))
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    email = request.form.get('email')
    password = request.form.get('password')
    if email in users and users[email] == password:
        session['user'] = email
        return redirect(url_for('dashboard'))
    else:
        return render_template('login.html', error="❌ Invalid email or password!")

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('home'))
    return render_template('index.html', user=session['user'])

@app.route('/check', methods=['POST'])
def check():
    if 'user' not in session:
        return redirect(url_for('home'))
    from checker import check_phishing, check_dark_web
    url = request.form.get('url')
    email = request.form.get('email')
    url_result = check_phishing(url) if url else None
    email_result = check_dark_web(email) if email else None
    return render_template('index.html',
                         url_result=url_result,
                         email_result=email_result,
                         url=url,
                         email=email,
                         user=session['user'])

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)