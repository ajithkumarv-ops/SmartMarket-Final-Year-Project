from ..schemas import ShopLogin, TokenOut
from ..security import verify_password, create_token
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Shop
from ..schemas import ShopSignup, ShopOut
from ..security import hash_password

router = APIRouter(prefix="/api/shops", tags=["shops"])

@router.post("/signup", response_model=ShopOut, status_code=201)
def shop_signup(data: ShopSignup, db: Session = Depends(get_db)):
    # Reject a mobile number that is already registered
    if db.query(Shop).filter(Shop.mobile == data.mobile).first():
        raise HTTPException(status_code=400, detail="This mobile number is already registered")

    shop = Shop(
        shop_name=data.shop_name,
        location_text=data.location_text,
        latitude=data.latitude,
        longitude=data.longitude,
        shop_type=data.shop_type,
        mobile=data.mobile,
        password_hash=hash_password(data.password),  # never store plain text
        fssai_no=data.fssai_no,
    )
    db.add(shop)
    db.commit()
    db.refresh(shop)
    return shop
@router.post("/login", response_model=TokenOut)
def shop_login(data: ShopLogin, db: Session = Depends(get_db)):
    shop = db.query(Shop).filter(Shop.mobile == data.mobile).first()
    # Same message for wrong mobile or wrong password, so attackers learn nothing
    if not shop or not verify_password(data.password, shop.password_hash):
        raise HTTPException(status_code=401, detail="Wrong mobile number or password")
    return TokenOut(access_token=create_token(shop.id))