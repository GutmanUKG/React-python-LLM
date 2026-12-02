from sqlalchemy import  BigInteger, DateTime, ForeignKey, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db import Base
from datetime import datetime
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
    movements: Mapped[list["StockMovement"]] = relationship(back_populates="product")

class StockMovement(Base):
    __tablename__ = "stock_movements"

    id: Mapped[int] = mapped_column(primary_key=True)
    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id", ondelete="CASCADE"), index=True
    )
    type: Mapped[str] = mapped_column(String(20))
    quantity: Mapped[int]
    comment: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    product: Mapped["Product"] = relationship(back_populates="movements")
