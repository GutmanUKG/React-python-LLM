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