"""
Hybrid Database Architecture: PostgreSQL (SQL) + MongoDB (NoSQL)
- PostgreSQL: BCNF-normalized transactional data (audit trail)
- MongoDB: High-velocity time-series data (OHLCV, technical indicators)
"""
from sqlalchemy import create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from motor.motor_asyncio import AsyncIOMotorClient
from pymongo import MongoClient
from typing import AsyncGenerator
from fastapi import HTTPException
import os
import logging
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

# Global flag to track database availability
_database_available = False

# ============================================================================
# PostgreSQL (SQL) - BCNF Normalized for Financial Auditability
# ============================================================================

# Database URL from environment or default
SQLALCHEMY_DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/algotrading"
)

# Create SQLAlchemy engine with connection error handling
try:
    engine = create_engine(
        SQLALCHEMY_DATABASE_URL,
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=20,
        echo=False,  # Set to True for SQL query logging
        connect_args={"connect_timeout": 5}  # 5 second connection timeout
    )
    # Test connection
    with engine.connect() as conn:
        conn.execute("SELECT 1")
    _database_available = True
except Exception as e:
    import logging
    logger = logging.getLogger(__name__)
    logger.warning(f"PostgreSQL not available: {e}")
    logger.warning("Backend will run without database. Some features will be limited.")
    _database_available = False
    # Create a dummy engine to avoid errors
    engine = None

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for SQLAlchemy models
Base = declarative_base()


# Dependency for getting SQL database session
def get_db():
    """
    Dependency injection for SQL database sessions.
    Returns a generator that yields a database session.
    FastAPI will handle the session lifecycle automatically.
    
    Handles database connection errors gracefully.
    """
    if not _database_available or engine is None or SessionLocal is None:
        raise HTTPException(
            status_code=503,
            detail="Database is not available. Please start PostgreSQL on port 5432, or use Docker: docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15"
        )
    
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        import logging
        logger = logging.getLogger(__name__)
        logger.error(f"Database session error: {e}")
        db.rollback()
        raise HTTPException(
            status_code=503,
            detail=f"Database connection error: {str(e)}. Please ensure PostgreSQL is running."
        )
    finally:
        db.close()


# ============================================================================
# MongoDB (NoSQL) - High-Velocity Time-Series Data
# ============================================================================

# MongoDB connection string
MONGODB_URL = os.getenv(
    "MONGODB_URL",
    "mongodb://localhost:27017"
)
MONGODB_DB_NAME = os.getenv("MONGODB_DB_NAME", "algotrading_ts")

# Async MongoDB client (Motor)
motor_client: AsyncIOMotorClient = None


async def get_motor_client() -> AsyncIOMotorClient:
    """Get or create async MongoDB client"""
    global motor_client
    if motor_client is None:
        motor_client = AsyncIOMotorClient(MONGODB_URL)
    return motor_client


async def get_mongodb():
    """Dependency injection for MongoDB database"""
    client = await get_motor_client()
    db = client[MONGODB_DB_NAME]
    return db


# Sync MongoDB client (for migrations/scripts)
sync_mongo_client = MongoClient(MONGODB_URL)
sync_mongodb = sync_mongo_client[MONGODB_DB_NAME]


# ============================================================================
# Database Initialization
# ============================================================================

def init_sql_db():
    """Create all SQL tables"""
    global _database_available
    if not _database_available or engine is None:
        raise Exception("PostgreSQL is not available. Cannot initialize database.")
    try:
        Base.metadata.create_all(bind=engine)
    except Exception as e:
        # Re-raise the exception so caller can handle it
        raise Exception(f"Failed to initialize database: {str(e)}")


async def close_mongodb():
    """Close MongoDB connections"""
    global motor_client
    if motor_client:
        motor_client.close()
        motor_client = None


