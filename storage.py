import sqlite3

DB_FILE = "glow_guide.db"


def get_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                brand TEXT NOT NULL,
                expiration_date TEXT NOT NULL
            )
        """)
        conn.commit()


def get_products():
    init_db()
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT id, name, brand, expiration_date FROM products ORDER BY id DESC"
        ).fetchall()
        return [dict(row) for row in rows]


def add_product(name, brand, expiration_date):
    init_db()
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO products (name, brand, expiration_date)
            VALUES (?, ?, ?)
            """,
            (name.strip(), brand.strip(), expiration_date.strip()),
        )
        conn.commit()


def delete_product(product_id):
    init_db()
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM products WHERE id = ?",
            (int(product_id),),
        )
        conn.commit()