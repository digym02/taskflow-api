# TaskFlow API

REST API для управления задачами команды.
Стек: Python 3.12, FastAPI, PostgreSQL 16, SQLAlchemy 2, Alembic, Docker Compose.

## Запуск

```bash
cp .env.example .env        # при желании поменяйте пароль
docker compose up --build
```

Что происходит при старте:
1. поднимается `db` (PostgreSQL 16), данные лежат в именованном volume `pgdata`;
2. когда БД готова (healthcheck), стартует `api`;
3. `api` сам применяет миграции (`alembic upgrade head`) и запускает сервер на `0.0.0.0:8000`.

После запуска:
- API: http://localhost:8000
- Документация Swagger: http://localhost:8000/docs
- Проверка: `curl http://localhost:8000/health`

Остановить: `docker compose down` (данные сохраняются).
Удалить вместе с данными: `docker compose down -v`.

## Модель данных

| Таблица | Связи |
|---|---|
| `users` | email уникален, роль `operator` / `admin` |
| `projects` | — |
| `labels` | имя уникально, цвет `#RRGGBB` |
| `tasks` | `project_id` → projects (**CASCADE**), `assignee_id` → users (**SET NULL**), `label_id` → labels (**SET NULL**) |
| `comments` | `task_id` → tasks (**CASCADE**), `author_id` → users (**RESTRICT**: автора с комментариями удалить нельзя) |

Схема создаётся только миграцией `alembic/versions/0001_initial_schema.py`
(`Base.metadata.create_all()` не используется).

## API

Для каждого ресурса `users`, `projects`, `labels`, `tasks`, `comments`:

| Метод | URL | Ответ |
|---|---|---|
| GET | `/v1/{resource}` | 200, список (`limit`, `offset`) |
| GET | `/v1/{resource}/{id}` | 200 / 404 |
| POST | `/v1/{resource}` | 201 / 409 / 422 |
| PATCH | `/v1/{resource}/{id}` | 200 / 404 / 409 / 422 |
| DELETE | `/v1/{resource}/{id}` | 204 / 404 / 409 |

Фильтры: `GET /v1/tasks?project_id=1&status=open`, `GET /v1/comments?task_id=1`.

Коды ошибок: 404 — записи нет; 422 — неверные данные или лишние/служебные поля
(`id`, `created_at`…); 409 — дубликат уникального значения или нарушение внешнего ключа.

## Примеры запросов

```bash
# создать пользователя
curl -X POST http://localhost:8000/v1/users \
  -H "Content-Type: application/json" \
  -d '{"email": "dima@example.com", "display_name": "Дмитрий"}'

# создать проект и задачу в нём
curl -X POST http://localhost:8000/v1/projects \
  -H "Content-Type: application/json" -d '{"name": "TaskFlow"}'
curl -X POST http://localhost:8000/v1/tasks \
  -H "Content-Type: application/json" \
  -d '{"project_id": 1, "assignee_id": 1, "title": "Сделать API", "priority": "high"}'

# открытые задачи проекта 1
curl "http://localhost:8000/v1/tasks?project_id=1&status=open"

# закрыть задачу
curl -X PATCH http://localhost:8000/v1/tasks/1 \
  -H "Content-Type: application/json" -d '{"status": "done"}'

# повторный email -> 409
curl -i -X POST http://localhost:8000/v1/users \
  -H "Content-Type: application/json" \
  -d '{"email": "dima@example.com", "display_name": "Дубль"}'
```

## Проверка миграций (без Docker)

```bash
export DATABASE_URL=postgresql+psycopg://taskflow:taskflow@localhost:5432/taskflow
alembic upgrade head
alembic downgrade base
alembic upgrade head
```

Внутри контейнера:
```bash
docker compose exec api alembic downgrade base
docker compose exec api alembic upgrade head
```

## Структура

```
app/
  main.py        приложение, /health
  config.py      настройки (DATABASE_URL)
  database.py    engine, сессия
  models.py      модели SQLAlchemy
  schemas.py     модели Pydantic
  routers/       crud.py (общий CRUD) + по файлу на ресурс
alembic/versions/0001_initial_schema.py
Dockerfile, docker-compose.yml, .dockerignore, .env.example
```

## Git Flow

Репозиторий ведётся по Git Flow: `main` — релизы, `develop` — интеграция,
`feature/*` → PR в `develop`, `hotfix/*` от `main` → в `main` и `develop`.
Подробнее: `students/digym02/GIT_FLOW.md`.
