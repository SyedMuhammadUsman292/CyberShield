from flask import Flask, render_template, request
from checker import check_phishing, check_dark_web

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check():
    url = request.form.get('url')
    email = request.form.get('email')
    url_result = check_phishing(url) if url else None
    email_result = check_dark_web(email) if email else None
    return render_template('index.html',
                         url_result=url_result,
                         email_result=email_result,
                         url=url,
                         email=email)

if __name__ == '__main__':
    app.run(debug=True)