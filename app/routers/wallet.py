from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User, WalletTransaction
from app.schemas import WalletUpdateIn, WalletUpdateOut

router = APIRouter(prefix="/wallet", tags=["Wallet"])

@router.post("/update", response_model=WalletUpdateOut, summary="Add/update amount in user's wallet")
def update_wallet(payload: WalletUpdateIn, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == payload.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.wallet_balance = (user.wallet_balance or 0.0) + payload.amount

    tx = WalletTransaction(user_id=user.id, amount=payload.amount)
    db.add(tx)
    db.add(user)
    db.commit()
    db.refresh(user)

    return {"user_id": user.id, "new_balance": user.wallet_balance, "message": "Wallet updated and transaction recorded"}
