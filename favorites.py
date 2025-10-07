from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from db import SessionLocal
from models import Favorite

router = APIRouter(prefix="/favorites", tags=["favorites"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/toggle")
def toggle_favorite(user_id: int, product_id: int, db: Session = Depends(get_db)):
    fav = db.query(Favorite).filter(Favorite.user_id == user_id, Favorite.product_id == product_id).first()
    if fav:
        db.delete(fav); db.commit()
        return {"status": "removed"}
    new = Favorite(user_id=user_id, product_id=product_id)
    db.add(new); db.commit()
    return {"status": "added"}
