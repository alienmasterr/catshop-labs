import hashlib
import os

import psycopg
from flask import Flask, jsonify

app = Flask(__name__)

APP_ENV = os.environ.get("APP_ENV", "local")
DB_HOST = os.environ.get("DB_HOST", "db")
DB_PORT = os.environ.get("DB_PORT", "5432")
DB_NAME = os.environ.get("DB_NAME", "catshop")
DB_USER = os.environ.get("DB_USER", "catshop")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "")
APP_SECRET = os.environ.get("APP_SECRET", "")


def config_hash():
    parts = [APP_ENV, DB_HOST, DB_PORT, DB_NAME, DB_USER, APP_SECRET]
    return hashlib.sha256("|".join(parts).encode()).hexdigest()[:12]


def _db():
    return psycopg.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        connect_timeout=3,
    )


@app.get("/health")
def health():
    """Liveness only: says nothing about the database."""
    return "ok\n"


@app.get("/ready")
def ready():
    """Readiness: can this copy reach its own database?"""
    try:
        with _db() as conn:
            conn.execute("SELECT 1")
        return jsonify(ready=True, env=APP_ENV, db=DB_NAME, config_hash=config_hash())
    except Exception as exc:  # noqa: BLE001
        return jsonify(ready=False, env=APP_ENV, config_hash=config_hash(), error=str(exc)), 503


@app.get("/cats")
def cats():
    try:
        with _db() as conn:
            rows = conn.execute("SELECT name FROM cats ORDER BY id").fetchall()
        return jsonify(env=APP_ENV, cats=[r[0] for r in rows])
    except Exception as exc:  # noqa: BLE001
        return jsonify(env=APP_ENV, error=str(exc)), 503


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    print(f"catshop up on {port} env={APP_ENV} db={DB_NAME}", flush=True)
    app.run(host="0.0.0.0", port=port)