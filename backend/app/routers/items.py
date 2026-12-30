# Item routes: a shop adds its own items
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Item
from ..schemas import ItemCreate, ItemOut
from ..security import decode_token

router = APIRouter(prefix="/api/items", tags=["items"])
bearer = HTTPBearer()


def current_shop_id(creds: HTTPAuthorizationCredentials = Depends(bearer)) -> int:
    # Reads the shop id from the login token
    shop_id = decode_token(creds.credentials)
    if shop_id is None:
        raise HTTPException(status_code=401, detail="Invalid or expired login")
    return shop_id


@router.post("", response_model=ItemOut, status_code=201)
def add_item(
    data: ItemCreate,
    shop_id: int = Depends(current_shop_id),
    db: Session = Depends(get_db),
):
    item = Item(
        shop_id=shop_id,
        item_name=data.item_name,
        category=data.category,
        food_type=data.food_type,
        expiry_or_made_at=data.expiry_or_made_at,
        original_price_paise=data.original_price_paise,
        quantity_total=data.quantity_total,
        quantity_left=data.quantity_total,
        pickup_from=data.pickup_from,
        pickup_to=data.pickup_to,
        is_cold=data.is_cold,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item