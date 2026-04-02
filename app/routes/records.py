from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import date
from app.models.record import Record
from app.core.deps import get_db, require_role

router = APIRouter()

@router.post("/")
def create_record(amount:float,type:str,category:str,record_date:date,db:Session=Depends(get_db),user=Depends(require_role("admin"))):
    r = Record(amount=amount,type=type,category=category,record_date=record_date)
    db.add(r); db.commit()
    return {"msg":"created"}

@router.get("/")
def get_records(db:Session=Depends(get_db),user=Depends(require_role("analyst"))):
    return db.query(Record).filter(Record.is_deleted==False).all()
