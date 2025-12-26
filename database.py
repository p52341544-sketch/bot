import sqlite3

DB_NAME = "orders.db"


# =========================
# INIT
# =========================

def init_db():
    with sqlite3.connect(DB_NAME) as con:
        con.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id TEXT PRIMARY KEY,
            user_id INTEGER,
            buyer_username TEXT,
            target_username TEXT,
            product TEXT,
            amount INTEGER,
            price REAL,
            status TEXT,
            main_msg_id INTEGER
        )
        """)
        con.commit()


# =========================
# ADD ORDER
# =========================

def add_order(
    order_id,
    user_id,
    buyer_username,
    target_username,
    product,
    amount,
    price,
    status,
    main_msg_id
):
    with sqlite3.connect(DB_NAME) as con:
        con.execute(
            """
            INSERT INTO orders (
                order_id,
                user_id,
                buyer_username,
                target_username,
                product,
                amount,
                price,
                status,
                main_msg_id
            )
            VALUES (?,?,?,?,?,?,?,?,?)
            """,
            (
                order_id,
                user_id,
                buyer_username,
                target_username,
                product,
                amount,
                price,
                status,
                main_msg_id
            )
        )
        con.commit()


# =========================
# GET ORDER BY USER
# =========================

def get_order_by_user(user_id):
    with sqlite3.connect(DB_NAME) as con:
        cur = con.cursor()
        cur.execute(
            """
            SELECT *
            FROM orders
            WHERE user_id = ?
            ORDER BY rowid DESC
            LIMIT 1
            """,
            (user_id,)
        )
        return cur.fetchone()


# =========================
# GET ORDER BY ID
# =========================

def get_order(order_id):
    with sqlite3.connect(DB_NAME) as con:
        cur = con.cursor()
        cur.execute(
            "SELECT * FROM orders WHERE order_id = ?",
            (order_id,)
        )
        return cur.fetchone()


# =========================
# UPDATE STATUS
# =========================

def update_status(order_id, status):
    with sqlite3.connect(DB_NAME) as con:
        con.execute(
            "UPDATE orders SET status = ? WHERE order_id = ?",
            (status, order_id)
        )
        con.commit()
