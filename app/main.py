from fastapi import FastAPI, HTTPException
from sqlalchemy import text

from app.database import engine
from app.routers import all_routers

# Таблицы здесь НЕ создаются (никакого Base.metadata.create_all):
# схема БД меняется только миграциями Alembic.
app = FastAPI(
    title="TaskFlow API",
    description="REST API для управления задачами команды",
    version="1.0.0",
)

for router in all_routers:
    app.include_router(router)


@app.get("/health", tags=["health"])
def health():
    """Проверяет соединение с PostgreSQL."""
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
    except Exception as exc:  # БД недоступна
        raise HTTPException(status_code=503, detail="database unavailable") from exc
    return {"status": "ok", "database": "ok"}
