# DIFFICULTY: INTERMEDIATE
# STATUS: BUGGY

from flask import Flask, request, jsonify

app = Flask(__name__)
users = []

@app.route('/users', methods=['POST'])
def create_user():
    """Create user with validation bugs."""
    data = request.get_json()

    # Bug 1: Missing validation for required fields
    user = {
        'id': len(users),  # Bug 2: Should be len(users) + 1
        'name': data['name'],
        'email': data['email']
    }

    users.append(user)
    return jsonify(user), 200  # Bug 3: Should be 201 for created

@app.route('/users/<user_id>', methods=['GET'])
def get_user(user_id):
    """Get user by ID."""
    # Bug 4: No type conversion - user_id is string
    for user in users:
        if user['id'] == user_id:
            return jsonify(user)
    return jsonify({"error": "User not found"}), 404