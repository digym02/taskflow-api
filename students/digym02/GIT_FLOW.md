# Git Flow: ветки

| Ветка | Откуда создаётся | Куда вливается | Зачем |
|---|---|---|---|
| `main` | — (основная) | — | Стабильный код, который выпущен. Каждый релиз и hotfix помечается тегом (`v1.0.0`) |
| `develop` | от `main` один раз | в `main` только через `release/*` | Интеграция готовых фич, следующая версия |
| `feature/*` | от актуального `develop` | в `develop` через Pull Request | Разработка одной задачи изолированно от других |
| `release/*` | от `develop` | в `main` (+ тег) и обратно в `develop` | Подготовка релиза: версия, changelog, мелкие правки, без новых фич |
| `hotfix/*` | от `main` | в `main` (+ тег) и в `develop` | Срочное исправление ошибки в выпущенной версии |

## Что сделано в этом репозитории

- `feature/digym02-intro` → PR в `develop` (этот онбординг);
- учебный конфликт: `feature/digym02-sandbox` и `feature/digym02-intro` поменяли одну строку в `sandbox/team.md`, конфликт разрешён вручную;
- `hotfix/digym02-typo` от `main`: исправлена опечатка в `sandbox/hello.txt`, влит в `main` (тег `v0.1.1`) и в `develop`;
- `feature/digym02-taskflow-api` → PR в `develop` (практическое задание TaskFlow API);
- `feature/digym02-hw1` → PR в `develop` (ДЗ: страница + отчёт);
- `release/1.0.0` от `develop` → `main` (тег `v1.0.0`) и обратно в `develop`.

Граф истории: `git log --oneline --graph --all`.
