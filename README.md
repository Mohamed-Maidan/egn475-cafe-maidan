# Café Calle Ocho — Ordering App Prototype

## Project description

Café Calle Ocho is a pickup-ordering prototype for a café in Little Havana. The project explores how online menu browsing and a kitchen order board could reduce counter lines, ordering mistakes, and confusion between customers and staff.

The customer persona is Marta Rodriguez, a regular café customer who wants coffee and breakfast ready for pickup. The staff persona is Carlos Perez, a kitchen employee who needs clear order details and status tracking.

## Project goals

The broader project scope includes viewing menu items and prices, choosing products and quantities, placing pickup orders, receiving an order confirmation and number, managing kitchen order statuses, viewing order history, and managing menu items.

Out of scope are online payments, delivery, SMS notifications, loyalty rewards, and a native mobile application.

## Setup

From the project directory, create and activate a virtual environment in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run locally

Initialize the SQLite database once before starting the app. This command resets
the local database, seeds the menu and sample orders, and creates a staff account.

```powershell
flask --app app init-db
```

The command prints a temporary staff password. Save it for the staff login. You
can set `STAFF_SEED_PASSWORD` in your local environment before initialization if
you want to choose the password yourself. Do not commit a real password or key.

```powershell
flask --app app run --debug
```

Open the local address printed by Flask, typically `http://127.0.0.1:5000/`.

## Routes

| Route | Page |
| --- | --- |
| `/` | Home |
| `/menu` | Café menu |
| `/menu/<int:item_id>` | Menu item details; unknown IDs return a custom 404 |
| `/register` | Create a customer account |
| `/login` and `/logout` | Sign in and sign out |
| `/admin/menu` | Staff-only menu administration |
| `/admin/menu/new` | Staff-only add a menu item |
| `/items/<int:item_id>/edit` | Staff-only edit a menu item |
| `/items/<int:item_id>/delete` | Staff-only delete an unreferenced item or mark it unavailable (POST only) |
| `/orders/<int:order_id>/status` | Staff-only update an order (POST only) |
| `/order/new` | Logged-in user places an order |
| `/order/confirmation?order_id=<id>` | Order owner or staff sees order confirmation |
| `/kitchen` | Staff-only Kitchen Board |
| `/orders` | Customer sees their own orders; staff can review all orders |
| `/about` | About text |

## Preview limitations

Menu items, placed orders, and Kitchen Board order statuses are stored in SQLite. Order quantities must be whole numbers from 1 to 20 for selected items; zero leaves an item unselected. Registration creates customer accounts; the database initialization command creates the staff account. The default `SECRET_KEY` is `dev` for local coursework only. Set a private environment value before deploying the app.
