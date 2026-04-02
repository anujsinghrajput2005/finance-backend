from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import hash_password
from app.core.deps import get_db, require_role

router = APIRouter()

@router.post("/")
def create_user(name:str,email:str,password:str,role:str,db:Session=Depends(get_db),user=Depends(require_role("admin"))):
    u = User(name=name,email=email,password=hash_password(password),role=role)
    db.add(u); db.commit()
    return {"msg":"created"}

@router.get("/")
def list_users(db:Session=Depends(get_db),user=Depends(require_role("admin"))):
    return db.query(User).all()
