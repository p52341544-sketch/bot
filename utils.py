import uuid
from datetime import datetime


def generate_order_id() -> str:
    return uuid.uuid4().hex[:10].upper()


def log_order(text: str):
    with open("orders.log", "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now()}] {text}\n")
