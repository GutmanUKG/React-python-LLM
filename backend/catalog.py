from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from models import Product




# Дополнительные поля, которые отдаём вместе с карточкой, если они заполнены
DETAIL_FIELDS  = (
    "source", "vendor_article", "supplier_code", "model", "type",
    "section_path", "barcode", "short_description", "warranty",

)



def product_to_dict(product : Product) -> dict:
    return {
        "article": product.article,
        "name": product.name,
        "price": product.price_minor / 100,
        "stock": product.stock,
        "currency": product.currency,
        "brand": product.brand,
        "section": product.section,
    }

def find_product(session: Session, article : str) -> dict | None:
    normalized_article = article.strip().upper()
    product = session.scalar (select(Product).where(Product.article == normalized_article))
    if product is None:
        return None
    data = product_to_dict(product)
    for field in DETAIL_FIELDS:
        value = getattr(product, field)
        if value is not None:
            data[field] = value
    return data

def search_products(session: Session, 
                    query : str,
                    limit = 20,
                    offset:int = 0) -> dict:
    pattern = f"%{query.strip()}%"
    condition = or_(
        Product.name.ilike(pattern),
        Product.brand.ilike(pattern),
        Product.vendor_article.ilike(pattern),
        Product.section.ilike(pattern),
    )
    total = session.scalar(select(func.count()).select_from(Product).where(condition))
    products = session.scalars(
        select(Product).where(condition).order_by(Product.name).limit(limit).offset(offset)
    ).all()
    return {
        "items": [product_to_dict(product) for product in products],
        "total": total,
        "limit": limit,
        "offset": offset,
    }

