from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db import SessionLocal
from models import Alert
from schemas import AlertCreate

router = APIRouter(prefix="/alerts", tags=["alerts"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_alert(payload: AlertCreate, db: Session = Depends(get_db)):
    alert = Alert(user_id=1, product_id=payload.product_id, target_price=payload.target_price)
    db.add(alert)
    db.commit()
    db.refresh(alert)
    return alert
