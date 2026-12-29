"""Local mock operational API using entirely synthetic data."""
import os
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_DB = Path(__file__).with_name("demo.sqlite3")


def init_db(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.executescript("""
            CREATE TABLE IF NOT EXISTS work_requests (
                request_id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                status TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS processed_events (
                event_id TEXT PRIMARY KEY,
                request_id TEXT NOT NULL,
                processed_at TEXT NOT NULL
            );
        """)
        db.executemany("INSERT OR IGNORE INTO work_requests VALUES (?, ?, ?)", [
            ("WR-DEMO-001", "Inspect sample equipment", "Approved"),
            ("WR-DEMO-002", "Prepare maintenance report", "In Progress"),
        ])


def close_approved_request(path, payload):
    """Apply one approval event atomically; return (response, HTTP status)."""
    if not isinstance(payload, dict) or not isinstance(payload.get("data"), dict):
        return {"error": "Invalid event payload"}, 400
    data = payload["data"]
    event_id = payload.get("event_id")
    request_id = data.get("request_id")
    if (not isinstance(event_id, str) or not event_id.strip()
            or not isinstance(request_id, str) or not request_id.strip()
            or payload.get("event_type") != "work_request.status_updated"
            or data.get("previous_status") != "Under Review"
            or data.get("new_status") != "Approved"):
        return {"error": "Invalid approval event"}, 400

    with closing(sqlite3.connect(path)) as db, db:
        # Serialize writers so duplicate checks and updates are atomic.
        db.execute("BEGIN IMMEDIATE")
        previous = db.execute(
            "SELECT request_id FROM processed_events WHERE event_id = ?", (event_id,)
        ).fetchone()
        if previous:
            if previous[0] != request_id:
                return {"error": "Event ID already used for another request"}, 409
            return {"result": "duplicate", "event_id": event_id}, 200

        row = db.execute("SELECT status FROM work_requests WHERE request_id = ?",
                         (request_id,)).fetchone()
        if row is None:
            return {"error": "Work request not found"}, 404
        if row[0] != "Approved":
            return {"error": "Request is not approved", "status": row[0]}, 409

        db.execute("UPDATE work_requests SET status = ? WHERE request_id = ?",
                   ("Closed", request_id))
        db.execute("INSERT INTO processed_events VALUES (?, ?, ?)",
                   (event_id, request_id, datetime.now(timezone.utc).isoformat()))
        return {"result": "processed", "event_id": event_id,
                "request_id": request_id, "status": "Closed"}, 200


def create_app(db_path=None):
    from flask import Flask, jsonify, request

    app = Flask(__name__)
    path = db_path or os.environ.get("DEMO_DB_PATH", str(DEFAULT_DB))
    init_db(path)

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    @app.get("/work-requests")
    def work_requests():
        with closing(sqlite3.connect(path)) as db:
            db.row_factory = sqlite3.Row
            rows = db.execute("SELECT * FROM work_requests ORDER BY request_id").fetchall()
            return jsonify([dict(row) for row in rows])

    @app.post("/events/quality-approved")
    def approval_event():
        result, status = close_approved_request(path, request.get_json(silent=True))
        return jsonify(result), status

    return app


if __name__ == "__main__":
    # Local demonstration only; do not expose publicly.
    create_app().run(host="127.0.0.1", port=5000, debug=False)
