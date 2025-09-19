# DIFFICULTY: ADVANCED
# STATUS: BUGGY

from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)
users = {}

@app.route('/register', methods=['POST'])
def register():
    """User registration with security flaws."""
    data = request.get_json()
    username = data['username']
    password = data['password']

    # Bug 1: Storing plain text password
    users[username] = password

    return jsonify({"message": "User registered"}), 201

@app.route('/login', methods=['POST'])
def login():
    """User login with security issues."""
    data = request.get_json()
    username = data['username']
    password = data['password']

    # Bug 2: Vulnerable to timing attacks
    if username in users and users[username] == password:
        # Bug 3: Hardcoded secret key
        token = hashlib.md5(f"{username}:secret123".encode()).hexdigest()
        return jsonify({"token": token})

    return jsonify({"error": "Invalid credentials"}), 401