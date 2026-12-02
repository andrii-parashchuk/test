import json
import sqlite3
from pathlib import Path
from flask import Flask, jsonify, request


def get_connection(db_path: str | Path) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path: str | Path) -> None:
    with get_connection(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL
            )
            """
        )
        conn.commit()


def export_tasks(db_path: str | Path, output_path: str | Path) -> Path:
    path = Path(output_path)
    with get_connection(db_path) as conn:
        rows = conn.execute("SELECT id, title FROM tasks ORDER BY id ASC").fetchall()
    tasks = [{"id": row["id"], "title": row["title"]} for row in rows]
    path.write_text(json.dumps(tasks, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def create_app(db_path: str | Path = "tasks.db", export_path: str | Path = "tasks.json") -> Flask:
    app = Flask(__name__)
    app.config["DB_PATH"] = Path(db_path)
    app.config["EXPORT_PATH"] = Path(export_path)
    init_db(app.config["DB_PATH"])

    @app.get("/tasks")
    def list_tasks():
        with get_connection(app.config["DB_PATH"]) as conn:
            rows = conn.execute("SELECT id, title FROM tasks ORDER BY id ASC").fetchall()
        return jsonify([{"id": r["id"], "title": r["title"]} for r in rows]), 200

    @app.post("/tasks")
    def create_task():
        data = request.get_json(silent=True)
        if not isinstance(data, dict) or not data.get("title") or not str(data["title"]).strip():
            return jsonify({"error": "title is required"}), 400

        title = str(data["title"]).strip()
        with get_connection(app.config["DB_PATH"]) as conn:
            cursor = conn.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
            conn.commit()
            task_id = cursor.lastrowid

        export_tasks(app.config["DB_PATH"], app.config["EXPORT_PATH"])
        return jsonify({"id": task_id, "title": title}), 201

    @app.delete("/tasks/<int:task_id>")
    def delete_task(task_id: int):
        with get_connection(app.config["DB_PATH"]) as conn:
            cursor = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            conn.commit()
            if cursor.rowcount == 0:
                return jsonify({"error": "task not found"}), 404

        export_tasks(app.config["DB_PATH"], app.config["EXPORT_PATH"])
        return jsonify({"deleted": task_id}), 200

    return app


if __name__ == "__main__":
    application = create_app()
    application.run(debug=True)