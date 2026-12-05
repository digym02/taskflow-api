# Отчёт по Git (ДЗ 1)

## Настройка

```bash
git config --global user.name "Дмитрий Акшенцев"
git config --global user.email "dima9378400097@gmail.com"
git clone https://github.com/digym02/taskflow-api.git
cd taskflow-api
git branch -a          # видны main и develop
```

## Работа над ДЗ по Git Flow

```bash
git switch develop
git pull                                   # актуальный develop
git switch -c feature/digym02-hw1          # фича только от develop
# ... создал pages/index.html и pages/styles.css
git add pages/index.html
git commit -m "feat: add personal page pages/index.html"
git add pages/styles.css
git commit -m "style: add styles.css for personal page"
git add students/digym02/GIT_REPORT.md
git commit -m "docs: add GIT_REPORT.md"
git push -u origin feature/digym02-hw1
```

Дальше на GitHub открыт Pull Request: **base = `develop`, compare = `feature/digym02-hw1`**.
В `main` напрямую ничего не отправлялось.

## Что ещё сделано в репозитории

| Упражнение | Ветки | Результат |
|---|---|---|
| Онбординг | `feature/digym02-intro` → `develop` | ABOUT.md, NOTES.md, GIT_FLOW.md, .env.example |
| Конфликт слияния | `feature/digym02-sandbox` и `feature/digym02-intro` | Обе поменяли строку в `sandbox/team.md`; конфликт разрешён вручную, маркеров нет |
| Hotfix | `hotfix/digym02-typo` от `main` | Опечатка `Welcom` → `Welcome` в `sandbox/hello.txt`; влит в `main` (тег `v0.1.1`) и в `develop` |
| Практика TaskFlow API | `feature/digym02-taskflow-api` → `develop` | FastAPI + PostgreSQL + Alembic + Docker |
| Релиз | `release/1.0.0` от `develop` | Влит в `main` с тегом `v1.0.0` и обратно в `develop` |

## Как разрешал конфликт

```bash
git merge develop
# CONFLICT (content): Merge conflict in sandbox/team.md
# открыл файл, оставил нужную строку, удалил маркеры <<<<<<< ======= >>>>>>>
git add sandbox/team.md
git commit -m "fix: resolve merge conflict in sandbox/team.md"
```

## Как делал hotfix

```bash
git switch main
git switch -c hotfix/digym02-typo
# исправил опечатку
git commit -am "fix: typo in sandbox/hello.txt"
git switch main    && git merge --no-ff hotfix/digym02-typo && git tag -a v0.1.1 -m "Hotfix"
git switch develop && git merge --no-ff hotfix/digym02-typo
```

## Что не попадает в Git

`.env` (секреты), `.venv`, `__pycache__`, дампы БД — всё перечислено в `.gitignore`.
В репозитории лежит только `.env.example` без настоящих паролей.

## Граф

```bash
git log --oneline --graph --all
```
