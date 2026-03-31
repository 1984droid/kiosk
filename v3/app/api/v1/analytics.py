"""Analytics API endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/test")
async def test_endpoint(db: AsyncSession = Depends(get_db)):
    """Test endpoint to verify database connection."""
    return {"message": "Analytics API working!", "database": "connected"}
