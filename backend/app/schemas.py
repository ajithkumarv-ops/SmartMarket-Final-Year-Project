# Shapes of the data sent to and from the API
from datetime import datetime
from pydantic import BaseModel


class ShopSignup(BaseModel):
    shop_name: str
    location_text: str
    latitude: float | None = None
    longitude: float | None = None
    shop_type: str = "low_cost"   # low_cost, medium, or premium
    mobile: str
    password: str
    fssai_no: str | None = None


class ShopOut(BaseModel):
    id: int
    shop_name: str
    location_text: str
    mobile: str
    shop_type: str

    class Config:
        from_attributes = True


class ShopLogin(BaseModel):
    mobile: str
    password: str


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"


class ItemCreate(BaseModel):
    item_name: str
    category: str
    food_type: str
    expiry_or_made_at: datetime | None = None
    original_price_paise: int
    quantity_total: int
    pickup_from: datetime | None = None
    pickup_to: datetime | None = None
    is_cold: bool = False


class ItemOut(BaseModel):
    id: int
    shop_id: int
    item_name: str
    category: str
    food_type: str
    original_price_paise: int
    quantity_total: int
    quantity_left: int
    status: str

    class Config:
        from_attributes = True