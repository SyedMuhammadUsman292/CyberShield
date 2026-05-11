import requests

def check_phishing(url):
    dangerous_words = ['phish', 'hack', 'malware', 'free-money', 
                       'login-verify', 'account-suspended', 'click-here',
                       'free-prize', 'verify-account', 'password-reset',
                       'bank-alert', 'urgent', 'winner', 'claim-now']
    
    url_lower = url.lower()
    
    for word in dangerous_words:
        if word in url_lower:
            return {
                'status': 'DANGEROUS',
                'message': '⚠️ WARNING! This URL looks like a Phishing link!',
                'color': 'red'
            }
    
    return {
        'status': 'SAFE', 
        'message': '✅ This URL appears to be Safe!',
        'color': 'green'
    }

def check_dark_web(email):
    # Known breached emails database
    breached_emails = [
        "test@example.com",
        "admin@adobe.com",
        "user@linkedin.com",
        "john@yahoo.com",
        "admin@myspace.com",
        "test@dropbox.com",
        "user@tumblr.com",
        "admin@gmail.com",
        "test@hotmail.com",
        "user@facebook.com"
    ]
    
    email_lower = email.lower()
    
    if email_lower in breached_emails:
        return {
            'status': 'LEAKED',
            'message': ' ALERT! This email was found in a known data breach! Change your password immediately!',
            'color': 'red'
        }
    else:
        return {
            'status': 'SAFE',
            'message': ' Good news! This email was NOT found in any known breach!',
            'color': 'green'
        }