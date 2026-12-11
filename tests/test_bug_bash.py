import pytest

from db import get_db
from conftest import login


def test_whitespace_username_rejected(client):
    response = client.post("/register", data={
        "username": "     ",
        "password": "Test12345"
    })
    assert response.status_code == 400


def test_long_username_rejected(client):
    response = client.post("/register", data={
        "username": "a" * 500,
        "password": "Test12345"
    })
    assert response.status_code == 400


def test_whitespace_password_rejected(client):
    response = client.post("/register", data={
        "username": "bugbash_test",
        "password": "        "
    })
    assert response.status_code == 400


def test_long_pickup_name_rejected(client, app):
    login(client, "ana")

    with app.app_context():
        item = get_db().execute(
            "SELECT id FROM menu_items WHERE available = 1 LIMIT 1"
        ).fetchone()

    response = client.post("/order/new", data={
        "pickup": "a" * 500,
        "notes": "",
        f"quantity_{item['id']}": "1"
    })
    assert response.status_code == 400


def test_oversized_order_id_rejected(client):
    login(client, "ana")
    response = client.get(
        "/order/confirmation?order_id=999999999999999999999999"
    )
    assert response.status_code == 404
from db import get_db
from conftest import login
import pytest


@pytest.mark.parametrize(
    ("username", "expected_status"),
    [
        ("u" * 50, 302),
        ("u" * 51, 400),
    ],
)
def test_username_length_boundaries(client, app, username, expected_status):
    with app.app_context():
        count_before = get_db().execute(
            "SELECT COUNT(*) FROM users"
        ).fetchone()[0]

    response = client.post("/register", data={
        "username": username,
        "password": "Test12345",
    })

    assert response.status_code == expected_status

    with app.app_context():
        count_after = get_db().execute(
            "SELECT COUNT(*) FROM users"
        ).fetchone()[0]
        saved_user = get_db().execute(
            "SELECT id FROM users WHERE username = ?",
            (username,),
        ).fetchone()

    if len(username) == 50:
        assert count_after == count_before + 1
        assert saved_user is not None
    else:
        assert count_after == count_before
        assert saved_user is None


@pytest.mark.parametrize(
    ("password", "expected_status"),
    [
        ("p" * 7, 400),
        ("p" * 8, 302),
    ],
)
def test_password_length_boundaries(client, app, password, expected_status):
    username = f"password-boundary-{len(password)}"

    with app.app_context():
        count_before = get_db().execute(
            "SELECT COUNT(*) FROM users"
        ).fetchone()[0]

    response = client.post("/register", data={
        "username": username,
        "password": password,
    })

    assert response.status_code == expected_status

    with app.app_context():
        count_after = get_db().execute(
            "SELECT COUNT(*) FROM users"
        ).fetchone()[0]
        saved_user = get_db().execute(
            "SELECT id FROM users WHERE username = ?",
            (username,),
        ).fetchone()

    if len(password) == 8:
        assert count_after == count_before + 1
        assert saved_user is not None
    else:
        assert count_after == count_before
        assert saved_user is None


@pytest.mark.parametrize(
    ("pickup_name", "expected_status"),
    [
        ("p" * 100, 302),
        ("p" * 101, 400),
    ],
)
def test_pickup_name_length_boundaries(
    client,
    app,
    pickup_name,
    expected_status,
):
    login(client, "ana")

    with app.app_context():
        item = get_db().execute(
            "SELECT id FROM menu_items WHERE available = 1 LIMIT 1"
        ).fetchone()
        count_before = get_db().execute(
            "SELECT COUNT(*) FROM orders"
        ).fetchone()[0]

    response = client.post("/order/new", data={
        "pickup": pickup_name,
        "notes": "",
        f"quantity_{item['id']}": "1",
    })

    assert response.status_code == expected_status

    with app.app_context():
        count_after = get_db().execute(
            "SELECT COUNT(*) FROM orders"
        ).fetchone()[0]
        saved_order = get_db().execute(
            "SELECT id FROM orders WHERE customer_name = ?",
            (pickup_name,),
        ).fetchone()

    if len(pickup_name) == 100:
        assert count_after == count_before + 1
        assert saved_order is not None
    else:
        assert count_after == count_before
        assert saved_order is None