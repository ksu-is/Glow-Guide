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

#adding journal functions
def delete_product(product_id):
    init_db()
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM products WHERE id = ?",
            (int(product_id),),
        )
        conn.commit()

def init_journal_table():
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS journal_entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                entry_date TEXT NOT NULL,
                skin_concerns TEXT NOT NULL,
                observations TEXT NOT NULL
            )
        """)


def add_journal_entry(entry_date, skin_concerns, observations):
    init_journal_table()
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute(
            """
            INSERT INTO journal_entries (entry_date, skin_concerns, observations)
            VALUES (?, ?, ?)
            """,
            (entry_date, skin_concerns, observations),
        )


def get_journal_entries():
    init_journal_table()
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        """
        SELECT id, entry_date, skin_concerns, observations
        FROM journal_entries
        ORDER BY entry_date DESC, id DESC
        """
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]