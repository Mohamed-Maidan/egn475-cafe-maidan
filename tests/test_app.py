
from db import get_db
from conftest import login


def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200


# Copilot-drafted test, reviewed and improved
def test_menu_page_loads(client):
    response = client.get("/menu")
    assert response.status_code == 200
    assert b"Cortadito" in response.data


# Copilot-drafted test, reviewed and corrected
def test_logged_in_customer_can_create_order(client, app):
    assert login(client, "ana").status_code == 302

    response = client.post(
        "/order/new",
        data={
            "pickup": "Ana Martinez",
            "notes": "No sugar",
            "quantity_1": "2",
        },
    )

    assert response.status_code == 302

    with app.app_context():
        connection = get_db()

        customer = connection.execute(
            "SELECT id FROM users WHERE username = ?",
            ("ana",),
        ).fetchone()

        order = connection.execute(
            "SELECT id, user_id, customer_name, status, notes "
            "FROM orders WHERE customer_name = ?",
            ("Ana Martinez",),
        ).fetchone()

        assert customer is not None
        assert order is not None

        order_item = connection.execute(
            "SELECT menu_item_id, quantity "
            "FROM order_items WHERE order_id = ?",
            (order["id"],),
        ).fetchone()

    assert order_item is not None
    assert order["user_id"] == customer["id"]
    assert order["customer_name"] == "Ana Martinez"
    assert order["status"] == "Received"
    assert order["notes"] == "No sugar"
    assert order_item["menu_item_id"] == 1
    assert order_item["quantity"] == 2


# Copilot-drafted test, reviewed and corrected
def test_create_order_redirects_to_confirmation(client, app):
    assert login(client, "ana").status_code == 302

    response = client.post(
        "/order/new",
        data={
            "pickup": "Ana Martinez",
            "quantity_3": "1",
        },
    )

    assert response.status_code == 302

    with app.app_context():
        order = get_db().execute(
            "SELECT id FROM orders WHERE customer_name = ?",
            ("Ana Martinez",),
        ).fetchone()

    assert order is not None
    assert response.headers["Location"] == (
        f"/order/confirmation?order_id={order['id']}"
    )


# Copilot-drafted test, reviewed
def test_logged_in_staff_can_open_kitchen_board(client):
    assert login(client, "staff").status_code == 302
    response = client.get("/kitchen")
    assert response.status_code == 200
