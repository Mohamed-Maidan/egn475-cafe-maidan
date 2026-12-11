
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
