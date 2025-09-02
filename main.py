
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
import models, crud, schemas

Base.metadata.create_all(bind=engine)
app = FastAPI(title="User Wallet API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/users", response_model=list[schemas.UserResponse])
def list_users(db: Session = Depends(get_db)):
    return crud.get_users(db)

@app.post("/wallet/update", response_model=schemas.UserResponse)
def update_wallet(wallet_data: schemas.WalletUpdate, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == wallet_data.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    wallet = crud.update_wallet(db, wallet_data.user_id, wallet_data.amount)
    return {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "phone": user.phone,
        "wallet_balance": wallet.balance
    }

@app.get("/transactions/{user_id}", response_model=list[schemas.TransactionResponse])
def fetch_transactions(user_id: int, db: Session = Depends(get_db)):
    return crud.get_transactions(db, user_id)
app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to my FastAPI app 🚀"}
