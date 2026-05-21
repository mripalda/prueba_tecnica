from http import HTTPStatus

from flask import Flask, Blueprint, jsonify, request

app = Flask(__name__)
tasks_bp = Blueprint("tasks", __name__, url_prefix="/tasks")
tasks: list[dict] = []
next_id = 0


def get_next_id() -> int:
    global next_id
    next_id += 1
    return next_id


@tasks_bp.route("", methods=["GET"])
def list_tasks():
    return jsonify(tasks)


@tasks_bp.route("", methods=["POST"])
def create_task():
    data = request.get_json(silent=True)

    if not data or not data.get("title"):
        return jsonify(
            {"error": "You must send a JSON with the attribute 'title' in the body"}
        ), HTTPStatus.UNPROCESSABLE_ENTITY

    new_task = {"id": get_next_id(), "title": data.get("title"), "completed": False}

    tasks.append(new_task)

    return jsonify(new_task), HTTPStatus.CREATED


@tasks_bp.route("/<int:task_id>", methods=["DELETE"])
def delete_task(task_id: int):
    for task in tasks:
        if task.get("id") == task_id:
            tasks.remove(task)

            return "", HTTPStatus.NO_CONTENT

    return jsonify(
        {"error": f"Task with id {task_id} not found."}
    ), HTTPStatus.NOT_FOUND


@tasks_bp.route("/<int:task_id>", methods=["PUT"])
def update_task(task_id: int):
    data = request.get_json(silent=True)

    if not data or "completed" not in data:
        return jsonify(
            {"error": "You must send a JSON with the attribute 'completed' in the body"}
        ), HTTPStatus.UNPROCESSABLE_ENTITY

    if not isinstance(data.get("completed"), bool):
        return jsonify(
            {"error": "The attribute 'completed' must be a boolean"}
        ), HTTPStatus.UNPROCESSABLE_ENTITY

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = data.get("completed")

            return jsonify(task), HTTPStatus.OK

    return jsonify(
        {"error": f"Task with id {task_id} not found."}
    ), HTTPStatus.NOT_FOUND


app.register_blueprint(tasks_bp)


if __name__ == "__main__":
    app.run(port=5000)
