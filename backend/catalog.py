import sqlite3
from contextlib import closing
from pathlib import Path
DB_PATH = Path(__file__).with_name("catalog.db")




# Дополнительные поля, которые отдаём вместе с карточкой, если они заполнены
EXTRA_FIELDS = (
    "article", "currency", "source", "vendor_article", "supplier_code", "brand", "model",
    "type", "section", "section_path", "barcode", "kaspi_code", "short_description", "warranty",
)


def find_product(article: str) -> dict | None:
    normalized_article = article.strip().upper()
    with closing(sqlite3.connect(DB_PATH)) as connection:
        connection.row_factory = sqlite3.Row
        row = connection.execute(
            """
            SELECT *
            FROM products
            WHERE article = ?
            """,
            (normalized_article,),
        ).fetchone()
    if row is None:
        return None
    product = {
        "name": row["name"],
        "price": row["price_minor"] / 100,
        "stock" : row["stock"]
    }
    columns = row.keys()
    for field in EXTRA_FIELDS:
        if field in columns and row[field] is not None:
            product[field] = row[field]
    return product

#Поиск
def search_products(query: str, limit:int = 20, offset: int = 0) -> dict:
    pattern = f"%{query.strip().upper()}%"
    with closing(sqlite3.connect(DB_PATH)) as connection:
        connection.row_factory = sqlite3.Row
        where = """WHERE name LIKE ? OR brand LIKE ? OR vendor_article LIKE ? OR section LIKE ?  """
        params = (pattern, pattern, pattern, pattern)
        total = connection.execute (
            f"SELECT COUNT(*) FROM products {where}", params
        ).fetchone()[0]
        rows = connection.execute(
            f""" 
            SELECT article, name, price_minor, stock, currency, brand, section FROM products 
            {where}
            ORDER BY name
            LIMIT ? OFFSET ?
            """,
            (*params, limit, offset),
        ).fetchall()
        items = [
            {
                "article" : row['article'],
                "name": row['name'],
                "price": row['price_minor'] / 100,
                "stock": row['stock'],
                "currency": row['currency'],
                "brand": row['brand'],
                "section": row['section'],

            }
            for row in rows
        ]
        return {
            "items": items,
            "total": total,
            "limit": limit,
            "offset": offset,
        }
def main():
    article = input ("Enter the article code (e.g., FAN-120): ").strip().upper()
    product = find_product(article)

    if product is None:
        print("Article not found in the catalog.")
    elif product['stock'] <= 0:
        print(f"{product['name']} . Out of stock")
    else:
        print(f"{product['name']} . Stock {product['stock']} . шт")
if __name__ == "__main__":
    main()