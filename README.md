# Café Calle Ocho — Pickup Ordering Prototype

A Flask and SQLite web application that allows café customers to place pickup orders and kitchen staff to manage orders and menu items.

**EGN 475 — Software Prototyping | Option A: Café order board | Week 8**

- **Live demo:** [maidan04.pythonanywhere.com](https://maidan04.pythonanywhere.com/)
- **Author:** Mohamed Maidan
- **Repository:** [Mohamed-Maidan/egn475-cafe-maidan](https://github.com/Mohamed-Maidan/egn475-cafe-maidan)

## Target users

- **Marta Rodriguez (customer):** a regular Little Havana café customer who wants to browse the menu, place a pickup order and track its status.
- **Carlos Perez (kitchen staff):** a café employee who needs to view orders and manage their preparation, pickup status and menu availability.

## Features

- Browse a seeded Cuban café menu, filter by category and view item details and prices.
- Register and log in as a customer.
- Place pickup orders with quantities and optional kitchen notes, then view confirmations and the customer's own order history.
- Use the staff-only kitchen board to move orders from Received to Preparing, Ready and Picked up.
- Add, edit or remove menu items through staff-only menu administration; items referenced by orders can be marked unavailable.
- Store menu items, users and orders in SQLite; protect passwords with hashing and use role-based access checks.
- Run the web app on PythonAnywhere with Python 3.12, a virtual environment and HTTPS support.

## Screenshots

These screenshots were taken during live deployment testing. Some show the earlier Week 6 footer before it was updated to Week 8.

### 1. Customer menu

![Live customer menu](screenshots/menu.webp)

### 2. Place an order

![Customer ordering form](screenshots/order.webp)

### 3. Kitchen board

![Staff kitchen board with status buttons](screenshots/kitchen.webp)

### 4. Menu administration

![Staff menu administration](screenshots/admin.webp)

### 5. Order confirmation

![Saved test order 1043](screenshots/confirmation.webp)

### 6. Mobile testing (iPhone)

![iPhone order confirmation for order 1044](screenshots/mobile.webp)

The iPhone test successfully saved order #1044 for $19.00. The navigation was subsequently adjusted to wrap on narrow screens.

## Demo accounts

Use these **public, test-only credentials** on the live demo. Do not reuse them for personal accounts, submit real information, or place a real café order.

| Role | Username | Test password |
| --- | --- | --- |
| Customer | `customer_demo` | `CafeCustomerDemo26!` |
| Staff | `staff` | `CafeStaffDemo26!` |

A customer can also create a new test account using Registration. Since this is a shared classroom demo, menu items and orders may change as people test the app.

## Run locally

Python 3.12 is recommended to match the live deployment.

### Windows (PowerShell)

```powershell
git clone https://github.com/Mohamed-Maidan/egn475-cafe-maidan.git
cd egn475-cafe-maidan
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m flask --app app init-db
python -m flask --app app run
```

### macOS / Linux

```bash
git clone https://github.com/Mohamed-Maidan/egn475-cafe-maidan.git
cd egn475-cafe-maidan
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m flask --app app init-db
python -m flask --app app run
```

Open [http://127.0.0.1:5000/](http://127.0.0.1:5000/) in your browser.

**Important:** `init-db` rebuilds the database and erases its existing data. Run it only for a fresh database or intentional reset. It seeds realistic menu items and orders and creates the `staff` account. Save the temporary staff password shown by the command, or set an independent, test-only `STAFF_SEED_PASSWORD` before initializing. Register a local customer account through the application. The live demo credentials are not automatically created on a fresh local database.

## Tests

```bash
python -m pytest -v
```

Week 8 local verification: **22 tests passed**, including customer and staff workflows, authorization checks, invalid order quantities, unavailable items and boundary validation. Live tests verified a desktop order, kitchen status transitions, staff menu access and iPhone ordering.

## Deployment

- Hosting: PythonAnywhere Beginner account with Python 3.12.
- Database: absolute path in Flask's `instance` folder (`instance/cafe.sqlite`).
- The application reads `SECRET_KEY` from its environment. Use a private generated key on the server; never commit it or a real database to GitHub.
- The WSGI configuration and virtual environment are managed on the server.
- Free hosting must be renewed periodically using the PythonAnywhere Web tab.

## AI assistance

During Week 8, ChatGPT assisted with the deployment steps, the WSGI configuration pattern, static file mapping, troubleshooting template reloads, a narrowly scoped mobile navigation adjustment and documentation. I executed the commands, verified the deployment paths, tested the customer and staff workflows on the live site, placed an order on an iPhone, and reran the automated tests. AI suggestions were checked against the actual application and terminal output rather than accepted as evidence on their own.

## Known limitations and next steps

- This is a coursework prototype, not a production point-of-sale system; it does not support real payments, delivery, SMS notifications or loyalty rewards.
- The staff demo account is shared, and any changes made by other testers can affect the public sample menu and order board.
- SQLite is suitable for this small demonstration; a larger deployment would need stronger operational controls, backups and more comprehensive security testing.
- Future improvements include additional mobile and accessibility testing, clearer responsive tables, individual staff accounts and improved production security.
- The free hosting link needs periodic renewal.


## GitHub Copilot Review

GitHub Copilot performed a final deployment review. It confirmed 22 passing tests, the correct SQLite path, role separation, six screenshots, and the v1.0 tag. I retained the working implementation and documented CSRF protection, rate limiting, and additional mobile testing as future improvements. Copilot made no source-code changes.
