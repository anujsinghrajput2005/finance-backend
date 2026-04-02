from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.record import Record
from app.core.deps import get_db

router = APIRouter()

@router.get("/summary")
def summary(db:Session=Depends(get_db)):
    income = db.query(func.sum(Record.amount)).filter(Record.type=="income").scalar() or 0
    expense = db.query(func.sum(Record.amount)).filter(Record.type=="expense").scalar() or 0
    return {"income":income,"expense":expense,"net":income-expense}
