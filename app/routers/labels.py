from app import models, schemas
from app.routers.crud import build_crud_router

router = build_crud_router(
    name="labels",
    model=models.Label,
    create_schema=schemas.LabelCreate,
    update_schema=schemas.LabelUpdate,
    read_schema=schemas.LabelRead,
)
