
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

# EDGE CASE (mine): Whitespace-only pickup names must be rejected.
def test_blank_pickup_name_rejected(client):
    assert login(client, "ana").status_code == 302

    response = client.post(
        "/order/new",
        data={
            "pickup": "   ",
            "quantity_1": "1",
        },
    )

    assert response.status_code == 400

    # EDGE CASE (mine): An order must contain at least one item.
def test_zero_quantity_rejected(client):
    assert login(client, "ana").status_code == 302

    response = client.post(
        "/order/new",
        data={
            "pickup": "Ana Martinez",
            "quantity_1": "0",
        },
    )

    assert response.status_code == 400

    # EDGE CASE (mine): Customers must not order sold-out items.
def test_unavailable_item_rejected(client):
    assert login(client, "ana").status_code == 302

    response = client.post(
        "/order/new",
        data={
            "pickup": "Ana Martinez",
            "quantity_4": "1",
        },
    )

    assert response.status_code == 400

    # EDGE CASE (mine): Customers must not access staff-only pages.
def test_customer_cannot_open_kitchen(client):
    assert login(client, "ana").status_code == 302

    response = client.get("/kitchen")

    assert response.status_code == 403

    # EDGE CASE (mine): An order cannot move backward in the workflow.
def test_invalid_status_change_rejected(client, app):
    assert login(client, "staff").status_code == 302

    response = client.post(
        "/orders/1040/status",
        data={"status": "Received"},
    )

    assert response.status_code == 302

    with app.app_context():
        order = get_db().execute(
            "SELECT status FROM orders WHERE id = ?",
            (1040,),
        ).fetchone()

    assert order["status"] == "Ready"

    # EDGE CASE (mine): Guests must log in before placing orders.
def test_logged_out_order_rejected(client):
    response = client.post(
        "/order/new",
        data={
            "pickup": "Ana Martinez",
            "quantity_1": "1",
        },
    )

    assert response.status_code == 302
    assert response.headers["Location"] == "/login?next=order"

def test_menu_hides_unavailable_items(client):
    for url in ("/menu", "/menu?category=snacks"):
        response = client.get(url)
        assert response.status_code == 200
        assert b"Ham croqueta" not in response.data
        assert b"Mariquitas" in response.data
