"""
Account Management Router - Balance, Deposit, Withdraw
Handles account balance operations
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field
from database import get_db
from models.sql_models import TradingAccount
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/account", tags=["account"])


class DepositRequest(BaseModel):
    """Deposit request"""
    account_id: int = Field(..., gt=0, description="Trading account ID")
    amount: float = Field(..., gt=0, le=1000000, description="Deposit amount (max $1,000,000)")


class WithdrawRequest(BaseModel):
    """Withdraw request"""
    account_id: int = Field(..., gt=0, description="Trading account ID")
    amount: float = Field(..., gt=0, le=1000000, description="Withdraw amount (max $1,000,000)")


@router.get("/balance/{account_id}")
async def get_account_balance(
    account_id: int,
    db: Session = Depends(get_db)
):
    """Get current account balance"""
    try:
        account = db.query(TradingAccount).filter(
            TradingAccount.account_id == account_id
        ).first()
        
        if not account:
            raise HTTPException(status_code=404, detail="Account not found")
        
        return {
            "account_id": account.account_id,
            "account_name": account.account_name,
            "current_balance": float(account.current_balance),
            "updated_at": account.updated_at.isoformat() if account.updated_at else None
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching account balance: {str(e)}")
        raise HTTPException(status_code=500, detail="Error fetching account balance")


@router.post("/deposit")
async def deposit_funds(
    request: DepositRequest,
    db: Session = Depends(get_db)
):
    """Deposit funds to account"""
    try:
        account = db.query(TradingAccount).filter(
            TradingAccount.account_id == request.account_id
        ).first()
        
        if not account:
            raise HTTPException(status_code=404, detail="Account not found")
        
        # Update balance
        account.current_balance += request.amount
        account.updated_at = datetime.utcnow()
        
        db.commit()
        db.refresh(account)
        
        logger.info(f"Deposited ${request.amount} to account {request.account_id}")
        
        return {
            "success": True,
            "message": f"Deposited ${request.amount:.2f} successfully",
            "new_balance": float(account.current_balance)
        }
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        logger.error(f"Error depositing funds: {str(e)}")
        raise HTTPException(status_code=500, detail="Error depositing funds")


@router.post("/withdraw")
async def withdraw_funds(
    request: WithdrawRequest,
    db: Session = Depends(get_db)
):
    """Withdraw funds from account"""
    try:
        account = db.query(TradingAccount).filter(
            TradingAccount.account_id == request.account_id
        ).first()
        
        if not account:
            raise HTTPException(status_code=404, detail="Account not found")
        
        # Check sufficient balance
        if account.current_balance < request.amount:
            raise HTTPException(
                status_code=400,
                detail=f"Insufficient balance. Available: ${account.current_balance:.2f}, Requested: ${request.amount:.2f}"
            )
        
        # Update balance
        account.current_balance -= request.amount
        account.updated_at = datetime.utcnow()
        
        db.commit()
        db.refresh(account)
        
        logger.info(f"Withdrew ${request.amount} from account {request.account_id}")
        
        return {
            "success": True,
            "message": f"Withdrew ${request.amount:.2f} successfully",
            "new_balance": float(account.current_balance)
        }
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        logger.error(f"Error withdrawing funds: {str(e)}")
        raise HTTPException(status_code=500, detail="Error withdrawing funds")

