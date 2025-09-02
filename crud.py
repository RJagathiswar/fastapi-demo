
from sqlalchemy.orm import Session
from models import User, Wallet, Transaction

def get_users(db: Session):
    users = db.query(User).all()
    result = []
    for user in users:
        wallet_balance = user.wallet.balance if user.wallet else 0
        result.append({
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "phone": user.phone,
            "wallet_balance": wallet_balance
        })
    return result

def update_wallet(db: Session, user_id: int, amount: float):
    wallet = db.query(Wallet).filter(Wallet.user_id == user_id).first()
    if not wallet:
        wallet = Wallet(user_id=user_id, balance=0)
        db.add(wallet)
        db.commit()
        db.refresh(wallet)
    wallet.balance += amount
    db.add(wallet)
    db.commit()
    transaction_type = "credit" if amount > 0 else "debit"
    transaction = Transaction(wallet_id=wallet.id, amount=amount, type=transaction_type)
    db.add(transaction)
    db.commit()
    db.refresh(wallet)
    return wallet

def get_transactions(db: Session, user_id: int):
    wallet = db.query(Wallet).filter(Wallet.user_id == user_id).first()
    if not wallet:
        return []
    transactions = db.query(Transaction).filter(Transaction.wallet_id == wallet.id).all()
    return [{"transaction_id": t.id, "amount": t.amount, "type": t.type, "timestamp": t.timestamp} for t in transactions]
