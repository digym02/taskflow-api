from app import models, schemas
from app.routers.crud import ListParams, build_crud_router


class CommentFilters(ListParams):
    """GET /v1/comments?task_id=1"""

    task_id: int | None = None


router = build_crud_router(
    name="comments",
    model=models.Comment,
    create_schema=schemas.CommentCreate,
    update_schema=schemas.CommentUpdate,
    read_schema=schemas.CommentRead,
    list_params=CommentFilters,
)
