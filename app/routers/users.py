from app import models, schemas
from app.routers.crud import build_crud_router

router = build_crud_router(
    name="users",
    model=models.User,
    create_schema=schemas.UserCreate,
    update_schema=schemas.UserUpdate,
    read_schema=schemas.UserRead,
)
