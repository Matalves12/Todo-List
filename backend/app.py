from flask import Flask, jsonify, request
from bson.objectid import ObjectId
from flask_cors import CORS
import database

app = Flask(__name__)
CORS(app)

db = database.get_db()
todos_col = db.todos

def todo_serializer(todo):
    return {
        "id": str(todo["_id"]),
        "title": todo["title"],
        "completed": todo.get("completed", False),
        "created_at": todo.get("created_at")
    }

@app.route("/api/todos", methods=["GET"])
def list_todos():
    todos = [todo_serializer(t) for t in todos_col.find().sort("created_at", -1)]
    return jsonify(todos), 200

@app.route("/api/todos", methods=["POST"])
def create_todo():
    data = request.get_json()
    if not data or "title" not in data:
        return jsonify({"error": "title is required"}), 400
    todo = {
        "title": data["title"],
        "completed": False,
        "created_at": data.get("created_at")
    }
    res = todos_col.insert_one(todo)
    todo["_id"] = res.inserted_id
    return jsonify(todo_serializer(todo)), 201

@app.route("/api/todos/<id>", methods=["PUT"])
def update_todo(id):
    data = request.get_json()
    update = {}
    if "title" in data:
        update["title"] = data["title"]
    if "completed" in data:
        update["completed"] = bool(data["completed"])
    if not update:
        return jsonify({"error": "nothing to update"}), 400
    res = todos_col.find_one_and_update({"_id": ObjectId(id)}, {"$set": update}, return_document=True)
    if not res:
        return jsonify({"error": "not found"}), 404
    return jsonify(todo_serializer(res)), 200

@app.route("/api/todos/<id>", methods=["DELETE"])
def delete_todo(id):
    res = todos_col.delete_one({"_id": ObjectId(id)})
    if res.deleted_count == 0:
        return jsonify({"error": "not found"}), 404
    return jsonify({"deleted": True}), 200

if __name__ == "__main__":
    app.run(debug=True)
