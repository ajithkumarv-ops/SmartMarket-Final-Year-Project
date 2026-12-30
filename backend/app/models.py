# Database tables. The shops table comes first; other tables follow later.
from sqlalchemy import Column, Integer, String, Numeric, DateTime, func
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