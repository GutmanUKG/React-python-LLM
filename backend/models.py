from sqlalchemy import String, Text,BigInteger
from sqlalchemy.orm import Mapped, mapped_column
from db import Base

class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key = True)
    article: Mapped[str] = mapped_column(String(100), unique = True)
    name: Mapped[str] = mapped_column(Text)
    price_minor: Mapped[int] = mapped_column(BigInteger)
    stock: Mapped[int] = mapped_column(default=0)
    currency: Mapped[str] = mapped_column(String(3), default="KZT")

    source: Mapped[str | None] = mapped_column(String(50), index=True)
    vendor_article: Mapped[str | None] = mapped_column(String(100))
    supplier_code: Mapped[str | None] = mapped_column(String(100), index=True)
    brand: Mapped[str | None] = mapped_column(String(200), index=True)
    model: Mapped[str | None] = mapped_column(String(200))
    type: Mapped[str | None] = mapped_column(String(200))
    section: Mapped[str | None] = mapped_column(String(200), index=True)
    section_path: Mapped[str | None] = mapped_column(Text)
    barcode: Mapped[str | None] = mapped_column(String(50))
    short_description: Mapped[str | None] = mapped_column(Text)
    warranty: Mapped[str | None] = mapped_column(String(50))
    xml_id: Mapped[str | None] = mapped_column(String(100))