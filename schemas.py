
from pydantic import BaseModel
from datetime import datetime

class UserBase(BaseModel):
    name: str
    email: str
    phone: str

class UserResponse(UserBase):
    id: int
    wallet_balance: float
    class Config:
        orm_mode = True

class WalletUpdate(BaseModel):
    user_id: int
    amount: float

class TransactionResponse(BaseModel):
    transaction_id: int
    amount: float
    type: str
    timestamp: datetime
    class Config:
        orm_mode = True
