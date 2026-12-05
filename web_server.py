from flask import Flask, render_template, request, jsonify

from app.observer import execute_command
from app.ai_engine import AIEngine
from app.task_manager import (
    initialize_database,
    save_step,
    get_history
)

app = Flask(__name__)
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "ai-task-guide-agent"
    }), 200

active_goal = None
ai_engine = None

initialize_database()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/start", methods=["POST"])
def start_task():
    global active_goal, ai_engine

    data = request.get_json(silent=True) or {}
    goal = data.get("goal", "").strip()

    if not goal:
        return jsonify({"error": "Please enter a task goal."}), 400

    try:
        ai_engine = AIEngine()
    except Exception as error:
        return jsonify({"error": str(error)}), 500

    active_goal = goal

    return jsonify({
        "message": "Task started successfully.",
        "goal": active_goal
    })


@app.route("/api/execute", methods=["POST"])
def run_command():
    global active_goal, ai_engine

    if not active_goal:
        return jsonify({
            "error": "Start a task before executing commands."
        }), 400

    data = request.get_json(silent=True) or {}
    command = data.get("command", "").strip()

    if not command:
        return jsonify({"error": "Enter a command."}), 400

    exit_code, output = execute_command(command)

    save_step(
        active_goal,
        command,
        exit_code,
        output
    )

    history = get_history(active_goal)

    guidance = ai_engine.analyze_step(
        active_goal,
        command,
        exit_code,
        output,
        history
    )

    return jsonify({
        "command": command,
        "exit_code": exit_code,
        "output": output,
        "guidance": guidance
    })


@app.route("/api/finish", methods=["POST"])
def finish_task():
    global active_goal

    if not active_goal:
        return jsonify({"error": "No active task."}), 400

    completed_goal = active_goal
    history = get_history(completed_goal)

    active_goal = None

    return jsonify({
        "message": "Task session finished.",
        "goal": completed_goal,
        "history": history
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
