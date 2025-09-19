# DIFFICULTY: BEGINNER
# STATUS: CLEAN

from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def hello():
    """Simple GET endpoint."""
    return jsonify({"message": "Hello, World!"})

@app.route('/greet', methods=['POST'])
def greet():
    """Simple POST endpoint."""
    data = request.get_json()
    name = data.get('name', 'Guest')
    return jsonify({"greeting": f"Hello, {name}!"})

if __name__ == '__main__':
    app.run(debug=True)