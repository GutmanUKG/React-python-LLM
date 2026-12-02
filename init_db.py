import sqlite3
from contextlib import closing
from pathlib import Path
import json
from decimal import Decimal, ROUND_HALF_UP

db_path = Path(__file__).with_name("catalog.db")
catalog_path = Path(__file__).with_name("catalog.json")

with catalog_path.open(encoding="utf-8") as f:
    catalog = json.load(f, parse_float=Decimal)
products = []

for article, product in catalog.items():
    price_minor = int(
        (product["price"] * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP)
    )
    products.append((
        article.strip().upper(),
        product["name"],
        price_minor,
        product["stock"],
    ))

with closing(sqlite3.connect(db_path)) as connection:
    with connection:
       connection.execute("""
            CREATE TABLE IF NOT EXISTS products (
                article TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                price_minor INTEGER NOT NULL CHECK (price_minor >= 0),
                stock INTEGER NOT NULL CHECK (stock >= 0)
            )
        """)
       connection.executemany(""" 
            INSERT INTO products (article, name, price_minor, stock)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(article) DO NOTHING
        """, products)
    rows = connection.execute("""
        SELECT article, name, price_minor, stock
        FROM products
        ORDER BY article
    """).fetchall()
print(f"База данных: {db_path}")
for row in rows:
    print(row)