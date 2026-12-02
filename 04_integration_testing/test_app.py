import json
import sqlite3
import pytest
from app import create_app, export_tasks, get_connection, init_db


@pytest.fixture
def client(tmp_path):
    db_file = tmp_path / "test.db"
    json_file = tmp_path / "tasks.json"
    app = create_app(db_path=db_file, export_path=json_file)
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client, db_file, json_file


def test_init_db_creates_table(tmp_path):
    db_file = tmp_path / "init_test.db"
    init_db(db_file)
    with get_connection(db_file) as conn:
        row = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='tasks'"
        ).fetchone()
    assert row is not None
    assert row["name"] == "tasks"


def test_export_tasks_empty_list(tmp_path):
    db_file = tmp_path / "empty.db"
    json_file = tmp_path / "empty.json"
    init_db(db_file)

    export_tasks(db_file, json_file)
    assert json_file.exists()
    assert json.loads(json_file.read_text(encoding="utf-8")) == []


def test_export_tasks_corrupted_json_overwrites_valid(tmp_path):
    db_file = tmp_path / "corrupt.db"
    json_file = tmp_path / "tasks.json"
    init_db(db_file)

    json_file.write_text("{broken json!!!", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        json.loads(json_file.read_text(encoding="utf-8"))

    with get_connection(db_file) as conn:
        conn.execute("INSERT INTO tasks (title) VALUES (?)", ("Перевірка після пошкодження",))
        conn.commit()

    export_tasks(db_file, json_file)
    data = json.loads(json_file.read_text(encoding="utf-8"))
    assert len(data) == 1
    assert data[0]["title"] == "Перевірка після пошкодження"


def test_two_tasks_order_in_db(tmp_path):
    db_file = tmp_path / "order.db"
    init_db(db_file)

    with get_connection(db_file) as conn:
        conn.execute("INSERT INTO tasks (title) VALUES (?)", ("Перше завдання",))
        conn.execute("INSERT INTO tasks (title) VALUES (?)", ("Друге завдання",))
        conn.commit()
        rows = conn.execute("SELECT id, title FROM tasks ORDER BY id ASC").fetchall()

    assert [r["title"] for r in rows] == ["Перше завдання", "Друге завдання"]
    assert rows[0]["id"] < rows[1]["id"]


def test_create_and_get_tasks_integration(client):
    test_client, db_file, json_file = client

    res = test_client.post("/tasks", json={"title": "Вивчити pytest"})
    assert res.status_code == 201
    created = res.get_json()
    assert created["title"] == "Вивчити pytest"
    assert "id" in created

    with get_connection(db_file) as conn:
        db_rows = conn.execute("SELECT id, title FROM tasks").fetchall()
    assert len(db_rows) == 1
    assert db_rows[0]["title"] == "Вивчити pytest"

    exported = json.loads(json_file.read_text(encoding="utf-8"))
    assert exported == [{"id": created["id"], "title": "Вивчити pytest"}]

    get_res = test_client.get("/tasks")
    assert get_res.status_code == 200
    assert get_res.get_json() == [{"id": created["id"], "title": "Вивчити pytest"}]


def test_create_task_missing_title_returns_400(client):
    test_client, db_file, json_file = client

    res = test_client.post("/tasks", json={})
    assert res.status_code == 400
    assert "error" in res.get_json()

    with get_connection(db_file) as conn:
        count = conn.execute("SELECT COUNT(*) AS cnt FROM tasks").fetchone()["cnt"]
    assert count == 0


def test_delete_task_integration_removes_from_db_and_json(client):
    test_client, db_file, json_file = client

    r1 = test_client.post("/tasks", json={"title": "Завдання 1"})
    r2 = test_client.post("/tasks", json={"title": "Завдання 2"})
    id1 = r1.get_json()["id"]
    id2 = r2.get_json()["id"]

    del_res = test_client.delete(f"/tasks/{id1}")
    assert del_res.status_code == 200

    with get_connection(db_file) as conn:
        rows = conn.execute("SELECT id, title FROM tasks ORDER BY id ASC").fetchall()
    assert [(r["id"], r["title"]) for r in rows] == [(id2, "Завдання 2")]

    exported = json.loads(json_file.read_text(encoding="utf-8"))
    assert exported == [{"id": id2, "title": "Завдання 2"}]

    not_found_res = test_client.delete("/tasks/999999")
    assert not_found_res.status_code == 404