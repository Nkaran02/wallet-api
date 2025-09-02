from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional, List
from datetime import datetime

class TransactionOut(BaseModel):
    id: int
    user_id: int
    amount: float
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: Optional[str]
    wallet_balance: float
    model_config = ConfigDict(from_attributes=True)

class UsersListOut(BaseModel):
    total: int
    users: List[UserOut]
    model_config = ConfigDict(from_attributes=True)

class UserCreate(BaseModel):
    name: str = Field(..., example="Karan")
    email: EmailStr = Field(..., example="karan@example.com")
    phone: Optional[str] = Field(None, example="9876543210")

class WalletUpdateIn(BaseModel):
    user_id: int = Field(..., example=1)
    amount: float = Field(..., example=250.0)

class WalletUpdateOut(BaseModel):
    user_id: int
    new_balance: float
    message: str
    model_config = ConfigDict(from_attributes=True)
