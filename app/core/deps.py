from fastapi import Depends, HTTPException
from jose import jwt
from app.db.session import SessionLocal
from app.models.user import User

SECRET = "secret"

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

def get_current_user(token: str, db=Depends(get_db)):
    try:
        payload = jwt.decode(token, SECRET, algorithms=["HS256"])
        user = db.query(User).filter(User.id == payload["id"]).first()
        if not user or user.status != "active":
            raise HTTPException(status_code=403)
        return user
    except:
        raise HTTPException(status_code=401)

def require_role(role):
    def checker(user=Depends(get_current_user)):
        if user.role != role:
            raise HTTPException(status_code=403, detail="Forbidden")
        return user
    return checker
