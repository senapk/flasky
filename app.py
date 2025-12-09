from flask import Flask, request, jsonify
from models import TaskManager
from flask import Flask, request, jsonify, render_template
app = Flask(__name__)
manager = TaskManager()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/tasks", methods=["GET"])
def list_tasks():
    tasks = [{
        "id": t.id,
        "description": t.description,
        "done": t.done
    } for t in manager.list_tasks()]
    return jsonify(tasks)

@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.get_json()
    task = manager.add_task(data.get("description", ""))
    return jsonify({"id": task.id}), 201

@app.route("/tasks/<int:id>/done", methods=["POST"])
def mark_done(id):
    task = manager.get_task(id)
    if not task:
        return jsonify({"error": "not found"}), 404
    task.mark_done()
    return jsonify({"status": "ok"})

@app.route("/tasks/<int:id>", methods=["DELETE"])
def delete(id):
    manager.delete_task(id)
    return jsonify({"status": "deleted"})
