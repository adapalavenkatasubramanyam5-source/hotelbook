"""Local SQLite storage for guest booking history."""

import sqlite3
from pathlib import Path


DATABASE_PATH = Path(__file__).resolve().parents[1] / "instance" / "booking_history.sqlite3"


def _connect():
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def create_booking(booking):
    with _connect() as connection:
        connection.execute(
            """CREATE TABLE IF NOT EXISTS bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                reference TEXT NOT NULL UNIQUE,
                owner_key TEXT NOT NULL,
                room_id TEXT NOT NULL,
                room_name TEXT NOT NULL,
                guest_name TEXT NOT NULL,
                guest_age INTEGER NOT NULL,
                guest_email TEXT NOT NULL DEFAULT '',
                guest_address TEXT NOT NULL DEFAULT '',
                mobile TEXT NOT NULL,
                check_in TEXT NOT NULL,
                check_out TEXT NOT NULL,
                guests INTEGER NOT NULL,
                nights INTEGER NOT NULL,
                total INTEGER NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )"""
        )
        columns = {row['name'] for row in connection.execute("PRAGMA table_info(bookings)")}
        if 'guest_email' not in columns:
            connection.execute("ALTER TABLE bookings ADD COLUMN guest_email TEXT NOT NULL DEFAULT ''")
        if 'guest_address' not in columns:
            connection.execute("ALTER TABLE bookings ADD COLUMN guest_address TEXT NOT NULL DEFAULT ''")
        connection.execute(
            """INSERT INTO bookings
               (reference, owner_key, room_id, room_name, guest_name, guest_age,
                guest_email, guest_address, mobile, check_in, check_out, guests, nights, total)
               VALUES (:reference, :owner_key, :room_id, :room_name, :guest_name,
                       :guest_age, :guest_email, :guest_address, :mobile, :check_in,
                       :check_out, :guests, :nights, :total)""",
            booking,
        )


def get_bookings(owner_key):
    if not DATABASE_PATH.exists():
        return []
    with _connect() as connection:
        rows = connection.execute(
            "SELECT * FROM bookings WHERE owner_key = ? ORDER BY created_at DESC, id DESC",
            (owner_key,),
        ).fetchall()
    return [dict(row) for row in rows]
