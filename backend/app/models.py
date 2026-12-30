# Database tables: shops and items
from sqlalchemy import Column, Integer, String, Numeric, DateTime, Boolean, ForeignKey, func
from .database import Base


class Shop(Base):
    __tablename__ = "shops"

    id = Column(Integer, primary_key=True, index=True)
    shop_name = Column(String, nullable=False)
    location_text = Column(String, nullable=False)
    latitude = Column(Numeric(9, 6))
    longitude = Column(Numeric(9, 6))
    shop_type = Column(String)            # low_cost, medium, or premium
    mobile = Column(String, unique=True, nullable=False, index=True)
    password_hash = Column(String, nullable=False)  # Argon2 hash, never plain text
    fssai_no = Column(String)             # stored only, not verified
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    shop_id = Column(Integer, ForeignKey("shops.id"), nullable=False, index=True)
    item_name = Column(String, nullable=False)
    category = Column(String, nullable=False)        # grocery, dairy, bakery, sweets, cooked
    food_type = Column(String, nullable=False)       # packaged, cooked, bakery, dairy
    expiry_or_made_at = Column(DateTime(timezone=True))
    original_price_paise = Column(Integer, nullable=False)  # Rs 40 = 4000
    quantity_total = Column(Integer, nullable=False)
    quantity_left = Column(Integer, nullable=False)
    pickup_from = Column(DateTime(timezone=True))
    pickup_to = Column(DateTime(timezone=True))
    is_cold = Column(Boolean, default=False)
    status = Column(String, default="listed")        # listed, reserved, sold, donated, wasted, expired
    is_deleted = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())