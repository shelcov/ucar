# UCAR Incidents API

REST API для управления инцидентами с использованием FastAPI, PostgreSQL и Alembic.

### Важно! .env добавлен только для быстрого запуска проекта, в реальном проекте не грузиться в репозиторий.

## Возможности

- CRUD операции с инцидентами
- Фильтрация по статусу и источнику
- Пагинация результатов
- Валидация данных через Pydantic
- Миграции базы данных через Alembic
- Контейнеризация через Docker

## Сборка и развертывание

### Docker Compose (рекомендуется)

```bash
# Сборка
docker-compose build

# Запуск всех сервисов
docker-compose up -d

# Остановка
docker-compose down
```

### Локальная разработка

```bash
# Установка зависимостей
poetry install

# Запуск миграций
alembic upgrade head

# Запуск сервера
uvicorn src.main:app --reload
```

## API Endpoints

### Создать инцидент
```
POST /incidents
{
  "description": "Описание инцидента",
  "source": "operator" | "monitoring" | "partner"
}
```

### Получить список инцидентов
```
GET /incidents?status=open&source=operator&page=1&size=10
```

### Обновить статус инцидента
```
PATCH /incidents/{id}
{
  "status": "open" | "in_progress" | "resolved" | "closed"
}
```

## Доступ к API

- API: http://localhost:8000
- SwaggerUI: http://localhost:8000/docs

## Что можно улучшить:
1. Можно доработать логику последовательной смены статусов и тд. 
2. Добавить ruff или flake8, editorconfig.
3. Добавить pre-commit.
4. Доработать Dockerfile, docker-compose.
5. Унифицировать некоторые части кода.
6. Разделить зависимости по dev, lint и тд.# ucar
