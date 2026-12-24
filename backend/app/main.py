import psycopg
from fastapi import FastAPI, HTTPException, status

from app.database import get_connection

app = FastAPI(
    title="AI-Powered Configuration Management Database",
    description="API for inventory management and dependency analysis.",
    version="0.1.0",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    try:
        with get_connection() as connection:
            connection.execute("SELECT 1").fetchone()

    except psycopg.Error as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database unavailable",
        ) from exc

    return {
        "status": "healthy",
        "database": "connected",
    }
