from flask import Flask, request, jsonify

app = Flask(__name__)

users = [
    {"id": 1, "name": "Sravyanjali", "role": "Developer"},
    {"id": 2, "name": "Priya", "role": "Designer"},
    {"id": 3, "name": "Anjali", "role": "Tester"}
]

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Welcome to DecodeLabs REST API!"}), 200

@app.route("/users", methods=["GET"])
def get_all_users():
    return jsonify({"status": "success", "total": len(users), "data": users}), 200

@app.route("/users/<int:user_id>", methods=["GET"])
def get_one_user(user_id):
    user = next((u for u in users if u["id"] == user_id), None)
    if user is None:
        return jsonify({"status": "error", "message": "User not found"}), 404
    return jsonify({"status": "success", "data": user}), 200

@app.route("/users", methods=["POST"])
def create_user():
    body = request.get_json()
    if not body or "name" not in body or "role" not in body:
        return jsonify({"status": "error", "message": "name and role required"}), 400
    new_user = {"id": len(users) + 1, "name": body["name"], "role": body["role"]}
    users.append(new_user)
    return jsonify({"status": "success", "message": "User created!", "data": new_user}), 201

if __name__ == "__main__":
    app.run(debug=True, port=5000)