import random
import string
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_password():
    data = request.get_json() or {}
    try:
        length = int(data.get('length', 16))
    except ValueError:
        return jsonify({'error': 'Invalid length value'}), 400

    if length < 6 or length > 64:
        return jsonify({'error': 'Length must be between 6 and 64'}), 400

    # Read active checkbox states chosen by the user
    use_upper = data.get('upper', True)
    use_lower = data.get('lower', True)
    use_digits = data.get('digits', True)
    use_special = data.get('special', True)

    char_pool = ""
    password = []
    
    if use_upper:
        char_pool += string.ascii_uppercase
        password.append(random.choice(string.ascii_uppercase))
    if use_lower:
        char_pool += string.ascii_lowercase
        password.append(random.choice(string.ascii_lowercase))
    if use_digits:
        char_pool += string.digits
        password.append(random.choice(string.digits))
    if use_special:
        symbols = "!@#$%^&*()-_=+[]{}|;:,.<>?"
        char_pool += symbols
        password.append(random.choice(symbols))

    # Fallback to avoid empty pool crashes
    if not char_pool:
        char_pool = string.ascii_lowercase
        password.append(random.choice(string.ascii_lowercase))

    # Construct the remainder of the password array
    while len(password) < length:
        password.append(random.choice(char_pool))

    random.shuffle(password)
    return jsonify({'password': "".join(password)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)