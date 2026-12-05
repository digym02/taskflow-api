from app import models, schemas
from app.routers.crud import build_crud_router

router = build_crud_router(
    name="projects",
    model=models.Project,
    create_schema=schemas.ProjectCreate,
    update_schema=schemas.ProjectUpdate,
    read_schema=schemas.ProjectRead,
)
