"""Request-scoped SQLite connection and explicit, destructive seed command."""
import sqlite3
import os
import secrets
import click
from flask import current_app, g
from flask.cli import with_appcontext
from werkzeug.security import generate_password_hash


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(error=None):
    connection = g.pop("db", None)
    if connection is not None:
        connection.close()


def init_db():
    connection = get_db()
    with current_app.open_resource("schema.sql") as source:
        connection.executescript(source.read().decode("utf-8"))
    staff_password = os.environ.get("STAFF_SEED_PASSWORD") or secrets.token_urlsafe(12)
    connection.execute(
        "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
        (
            "staff",
            generate_password_hash(staff_password, method="scrypt"),
            "staff",
        ),
    )
    connection.commit()
    return staff_password


@click.command("init-db")
@with_appcontext
def init_db_command():
    """Erase existing data and rebuild tables and seed records."""
    staff_password = init_db()
    click.echo("Initialized the database.")
    click.echo("Seeded staff username: staff")
    if os.environ.get("STAFF_SEED_PASSWORD"):
        click.echo("Staff password came from STAFF_SEED_PASSWORD.")
    else:
        click.echo("Temporary staff password (save it now): " + staff_password)


def init_app(app):
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command)
