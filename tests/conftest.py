
import pytest
from werkzeug.security import generate_password_hash
from app import app as flask_app
from db import init_db, get_db


@pytest.fixture
def app(tmp_path, monkeypatch):
    monkeypatch.setitem(flask_app.config, "TESTING", True)
    monkeypatch.setitem(
        flask_app.config,
        "DATABASE",
        str(tmp_path / "test.sqlite")
    )
    monkeypatch.setitem(
        flask_app.config, "SECRET_KEY", "test-secret-key"
    )
    monkeypatch.setenv("STAFF_SEED_PASSWORD", "test-pass")

    with flask_app.app_context():
        init_db()
        connection = get_db()

        connection.execute(
            "INSERT INTO users "
            "(username, password_hash, role) VALUES (?, ?, ?)",
            (
                "ana",
                generate_password_hash("test-pass"),
                "customer",
            ),
        )

        connection.commit()

    yield flask_app


@pytest.fixture
def client(app):
    return app.test_client()


def login(client, username, password="test-pass"):
    return client.post(
        "/login",
        data={
            "username": username,
            "password": password,
        },
    )
