"""
FastAPI Main Application
Production-grade backend for AI-Driven Stock Forecasting System
Hybrid Architecture: PostgreSQL (BCNF SQL) + MongoDB (NoSQL Time-Series)
"""
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import logging
import os

from database import init_sql_db, close_mongodb
from routers import trades, positions, models, analytics, lstm, dbms, signals

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan: startup and shutdown"""
    # Startup
    logger.info("Initializing database connections...")
    try:
        init_sql_db()
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.warning(f"Database initialization failed (server will continue): {str(e)}")
        logger.warning("Note: API documentation is still available at /docs")
        logger.warning("To enable database features, start PostgreSQL on port 5432")
    
    # Initialize price service
    try:
        from services.price_service import PriceService
        PriceService.initialize_prices()
        logger.info("✓ Price service initialized successfully")
    except Exception as e:
        logger.warning(f"⚠ Price service initialization failed: {str(e)}")
    
    logger.info("=" * 70)
    logger.info("Backend server is ready!")
    logger.info(f"API Documentation: http://localhost:8000/docs")
    logger.info(f"Health Check: http://localhost:8000/health")
    logger.info("=" * 70)
    
    yield
    
    # Shutdown
    logger.info("Closing database connections...")
    try:
        await close_mongodb()
        logger.info("Shutdown complete")
    except Exception as e:
        logger.warning(f"Error during shutdown: {str(e)}")


# Create FastAPI app
app = FastAPI(
    title="AI-Driven Stock Forecasting API",
    description="Production-grade backend with hybrid database architecture (PostgreSQL + MongoDB)",
    version="1.0.0",
    lifespan=lifespan
)

# ============================================================================
# CORS Configuration (Frontend Integration)
# ============================================================================

# Get frontend origin from environment or default
FRONTEND_ORIGIN = os.getenv(
    "FRONTEND_ORIGIN",
    "http://localhost:3000"  # Next.js default
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        FRONTEND_ORIGIN, 
        "http://localhost:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3001",
        "*"  # Allow all origins for development
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================================
# API Routers
# ============================================================================

app.include_router(trades.router)
app.include_router(positions.router)
app.include_router(models.router)
app.include_router(analytics.router)
app.include_router(lstm.router)
app.include_router(dbms.router)
app.include_router(signals.router)

# Import and include new routers
from routers import market, account
app.include_router(market.router)
app.include_router(account.router)

# ============================================================================
# Health Check & Root
# ============================================================================

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "AI-Driven Stock Forecasting API",
        "version": "1.0.0",
        "architecture": "Hybrid (PostgreSQL + MongoDB)",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """
    Health check endpoint
    Returns API status and database connection status
    """
    from sqlalchemy import text
    from database import engine
    
    db_status = "disconnected"
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
            db_status = "connected"
    except Exception:
        db_status = "disconnected"
    
    # Test MongoDB connection
    mongodb_status = "disconnected"
    try:
        from database import sync_mongodb
        sync_mongodb.list_collection_names()
        mongodb_status = "connected"
    except Exception:
        mongodb_status = "disconnected"
    
    return {
        "status": "healthy",
        "api_version": "1.0.0",
        "postgresql": db_status,
        "mongodb": mongodb_status,
        "api_docs": "/docs",
        "endpoints": {
            "trades": "/api/trades",
            "positions": "/api/positions",
            "market": "/api/market",
            "account": "/api/account"
        }
    }


# ============================================================================
# Error Handlers
# ============================================================================

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler"""
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": "Internal server error",
            "details": str(exc) if os.getenv("DEBUG") == "true" else None
        }
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )


