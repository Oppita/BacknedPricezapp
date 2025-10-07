from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db import SessionLocal
from models import ShoppingList
from schemas import ShoppingListCreate

router = APIRouter(prefix="/lists", tags=["lists"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_list(payload: ShoppingListCreate, db: Session = Depends(get_db)):
    new_list = ShoppingList(user_id=1, name=payload.name, items=payload.items)
    db.add(new_list)
    db.commit()
    db.refresh(new_list)
    return new_list
