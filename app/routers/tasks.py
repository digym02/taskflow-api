from app import models, schemas
from app.routers.crud import ListParams, build_crud_router


class TaskFilters(ListParams):
    """GET /v1/tasks?project_id=1&status=open"""

    project_id: int | None = None
    status: schemas.Status | None = None


router = build_crud_router(
    name="tasks",
    model=models.Task,
    create_schema=schemas.TaskCreate,
    update_schema=schemas.TaskUpdate,
    read_schema=schemas.TaskRead,
    list_params=TaskFilters,
)
