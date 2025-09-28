from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # allow frontend to connect

# In-memory storage
posts = []
logged_in_users = set()

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if email == "test@test.com" and password == "1234":
        logged_in_users.add(email)
        return jsonify({"message": "Login successful", "email": email}), 200
    return jsonify({"message": "Invalid credentials"}), 401


@app.route('/api/logout', methods=['POST'])
def logout():
    data = request.get_json()
    email = data.get('email')
    if email in logged_in_users:
        logged_in_users.remove(email)
        return jsonify({"message": "Logout successful"}), 200
    return jsonify({"message": "User not logged in"}), 400


@app.route('/api/posts', methods=['POST'])
def add_post():
    data = request.get_json()
    content = data.get('content')
    if not content:
        return jsonify({"message": "Content required"}), 400

    post = {"id": len(posts) + 1, "content": content}
    posts.append(post)
    return jsonify(post), 201


@app.route('/api/posts', methods=['GET'])
def get_posts():
    return jsonify(posts), 200


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
