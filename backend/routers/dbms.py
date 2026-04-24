"""
DBMS Router - Database Management System Interface
Provides SQL query execution and database schema information
"""
from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import get_db
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/dbms", tags=["dbms"])


@router.post("/execute")
async def execute_query(
    query_data: Dict[str, str] = Body(...),
    db: Session = Depends(get_db)
):
    """
    Execute a SQL query (SELECT only for security)
    Returns query results as JSON
    """
    query = query_data.get("query", "").strip()
    
    if not query:
        raise HTTPException(status_code=400, detail="Query is required")
    
    # Security: Only allow SELECT queries
    query_upper = query.upper().strip()
    if not query_upper.startswith("SELECT"):
        raise HTTPException(
            status_code=403,
            detail="Only SELECT queries are allowed for security reasons"
        )
    
    try:
        # Execute query
        result = db.execute(text(query))
        
        # Get column names
        columns = result.keys()
        
        # Fetch all rows
        rows = result.fetchall()
        
        # Convert to list of dictionaries
        data = [dict(zip(columns, row)) for row in rows]
        
        return {
            "success": True,
            "result": data,
            "row_count": len(data),
            "columns": list(columns)
        }
    
    except Exception as e:
        logger.error(f"Query execution error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Query execution failed: {str(e)}"
        )


@router.get("/schema")
async def get_schema():
    """
    Get database schema information
    Returns table and column definitions
    """
    schema = {
        "sector_ref": {
            "description": "Reference table for stock sectors (BCNF normalized)",
            "columns": [
                {"name": "sector_id", "type": "INTEGER", "pk": True, "nullable": False},
                {"name": "sector_name", "type": "VARCHAR(100)", "pk": False, "nullable": False, "unique": True}
            ]
        },
        "stock": {
            "description": "Stock master table with company information",
            "columns": [
                {"name": "stock_id", "type": "INTEGER", "pk": True, "nullable": False},
                {"name": "ticker", "type": "VARCHAR(10)", "pk": False, "nullable": False, "unique": True},
                {"name": "company_name", "type": "VARCHAR(200)", "pk": False, "nullable": False},
                {"name": "sector_id", "type": "INTEGER", "pk": False, "nullable": False, "fk": "sector_ref.sector_id"}
            ]
        },
        "prediction_model": {
            "description": "ML prediction model registry",
            "columns": [
                {"name": "model_id", "type": "INTEGER", "pk": True, "nullable": False},
                {"name": "algorithm_name", "type": "VARCHAR(50)", "pk": False, "nullable": False},
                {"name": "version", "type": "VARCHAR(20)", "pk": False, "nullable": False},
                {"name": "status", "type": "ENUM", "pk": False, "nullable": False},
                {"name": "sharpe_ratio", "type": "NUMERIC(10,4)", "pk": False, "nullable": True},
                {"name": "hyperparameters", "type": "JSONB", "pk": False, "nullable": True},
                {"name": "training_date", "type": "TIMESTAMP", "pk": False, "nullable": True},
                {"name": "total_trades", "type": "INTEGER", "pk": False, "nullable": False},
                {"name": "win_rate", "type": "NUMERIC(5,2)", "pk": False, "nullable": True}
            ]
        },
        "trading_account": {
            "description": "Trading account with balance tracking",
            "columns": [
                {"name": "account_id", "type": "INTEGER", "pk": True, "nullable": False},
                {"name": "account_name", "type": "VARCHAR(100)", "pk": False, "nullable": False, "unique": True},
                {"name": "current_balance", "type": "NUMERIC(15,2)", "pk": False, "nullable": False},
                {"name": "created_at", "type": "TIMESTAMP", "pk": False, "nullable": False},
                {"name": "updated_at", "type": "TIMESTAMP", "pk": False, "nullable": True}
            ]
        },
        "transaction_log": {
            "description": "Immutable transaction audit trail (BCNF normalized)",
            "columns": [
                {"name": "transaction_id", "type": "INTEGER", "pk": True, "nullable": False},
                {"name": "stock_id", "type": "INTEGER", "pk": False, "nullable": False, "fk": "stock.stock_id"},
                {"name": "model_id", "type": "INTEGER", "pk": False, "nullable": True, "fk": "prediction_model.model_id"},
                {"name": "account_id", "type": "INTEGER", "pk": False, "nullable": False, "fk": "trading_account.account_id"},
                {"name": "trade_type", "type": "ENUM", "pk": False, "nullable": False},
                {"name": "price", "type": "NUMERIC(15,4)", "pk": False, "nullable": False},
                {"name": "quantity", "type": "INTEGER", "pk": False, "nullable": False},
                {"name": "total_value", "type": "NUMERIC(15,2)", "pk": False, "nullable": False},
                {"name": "commission", "type": "NUMERIC(10,4)", "pk": False, "nullable": False},
                {"name": "timestamp", "type": "TIMESTAMP", "pk": False, "nullable": False}
            ]
        }
    }
    
    return {"schema": schema}


@router.get("/tables")
async def get_tables(db: Session = Depends(get_db)):
    """
    Get list of all tables in the database
    """
    try:
        query = text("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public' 
            AND table_type = 'BASE TABLE'
            ORDER BY table_name;
        """)
        result = db.execute(query)
        tables = [row[0] for row in result.fetchall()]
        return {"tables": tables}
    except Exception as e:
        logger.error(f"Error getting tables: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to get tables: {str(e)}")


@router.get("/health")
async def dbms_health_check(db: Session = Depends(get_db)):
    """
    Check database connection health
    """
    try:
        db.execute(text("SELECT 1"))
        return {
            "status": "healthy",
            "database": "connected",
            "type": "PostgreSQL"
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e)
        }

