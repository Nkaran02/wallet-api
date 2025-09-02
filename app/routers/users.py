from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional

from app.database import get_db
from app.models import User
from app.schemas import UsersListOut, UserOut, UserCreate

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("", response_model=UsersListOut, summary="List all users with wallet balances")
def list_users(
    db: Session = Depends(get_db),
    q: Optional[str] = Query(None, description="Search by name/email/phone"),
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
):
    query = db.query(User)
    if q:
        like = f"%{q}%"
        query = query.filter((User.name.ilike(like)) | (User.email.ilike(like)) | (User.phone.ilike(like)))
    total = query.count()
    users = query.order_by(User.id).offset(offset).limit(limit).all()
    return {"total": total, "users": users}

@router.post("", response_model=UserOut, summary="Create a new user")
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == payload.email).first():
        raise HTTPException(status_code=409, detail="Email already exists")
    user = User(name=payload.name, email=payload.email, phone=payload.phone or None)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
