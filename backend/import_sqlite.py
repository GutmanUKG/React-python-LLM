import html
import sqlite3
from contextlib import closing
from pathlib import Path

from sqlalchemy import delete,func,select
from sqlalchemy.orm import Session

from db import engine
from models import Product

SQLITE_PATH = Path(__file__).with_name("catalog.db")
FIELDS = (
    "article", "name", "price_minor", "stock", "currency", "source",
    "vendor_article", "supplier_code", "brand", "model", "type", "section",
    "section_path", "barcode", "short_description", "warranty", "xml_id",
)

def clean_text(value:str | None) -> str | None:
    if value is None:
        return None
    return html.unescape(value).replace("\xa0", " ").strip()

def main() -> None:
    with closing(sqlite3.connect(SQLITE_PATH)) as sqlite_conn:
        sqlite_conn.row_factory = sqlite3.Row
        rows = sqlite_conn.execute(f"SELECT {', '.join(FIELDS)} FROM products").fetchall()
        with Session(engine) as session:
            session.execute(delete(Product))
            for row in rows:
                data = dict(row)
                data["name"] = clean_text(data["name"])
                data["short_description"] = clean_text(data["short_description"])
                session.add(Product(**data))
            session.commit()

            total = session.scalar(select(func.count()).select_from(Product))

    print(f"Прочитано из SQLite: {len(rows)} , в PostgreSQL: {total}")

if __name__ == "__main__":
    main()