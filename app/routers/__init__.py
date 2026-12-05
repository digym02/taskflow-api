from app.routers.comments import router as comments_router
from app.routers.labels import router as labels_router
from app.routers.projects import router as projects_router
from app.routers.tasks import router as tasks_router
from app.routers.users import router as users_router

all_routers = [users_router, projects_router, labels_router, tasks_router, comments_router]
