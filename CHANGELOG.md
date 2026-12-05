# Changelog

## [1.0.0] — 2026-12-05

### Добавлено
- TaskFlow API: CRUD для users, projects, labels, tasks, comments
- Фильтры задач (`project_id`, `status`) и комментариев (`task_id`), `GET /health`
- Миграция Alembic `0001` со всеми таблицами и ограничениями
- Docker Compose (api + PostgreSQL 16, volume для данных)
- Онбординг по Git Flow: `students/digym02/`, ДЗ `pages/`

## [0.1.1] — 2026-12-05

### Исправлено
- Опечатка в `sandbox/hello.txt` (hotfix)
