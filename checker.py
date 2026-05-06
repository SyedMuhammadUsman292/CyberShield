import requests

def check_phishing(url):
    # We check if URL is safe using Google Safe Browsing feel
    dangerous_words = ['phish', 'hack', 'malware', 'free-money', 
                       'login-verify', 'account-suspended', 'click-here']
    
    url_lower = url.lower()
    
    for word in dangerous_words:
        if word in url_lower:
            return {
                'status': 'DANGEROUS',
                'message': ' WARNING! This URL looks like a Phishing link!',
                'color': 'red'
            }
    
    return {
        'status': 'SAFE', 
        'message': ' This URL appears to be Safe!',
        'color': 'green'
    }

def check_dark_web(email):
    # We check if email was leaked in any data breach
    try:
        headers = {'User-Agent': 'CyberShield-App'}
        response = requests.get(
            f"https://haveibeenpwned.com/api/v3/breachedaccount/{email}",
            headers=headers
        )
        
        if response.status_code == 200:
            breaches = response.json()
            return {
                'status': 'LEAKED',
                'message': f' Alert! Your email was found in {len(breaches)} data breach(es)!',
                'color': 'red'
            }
        else:
            return {
                'status': 'SAFE',
                'message': ' Good news! Your email was NOT found in any breach!',
                'color': 'green'
            }
    except:
        return {
            'status': 'UNKNOWN',
            'message': ' Could not check right now. Try again later.',
            'color': 'orange'
        }