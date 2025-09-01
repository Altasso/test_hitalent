# Q&A Service API

Простой REST API сервис для работы с вопросами и ответами, построенный на FastAPI с PostgreSQL.

## Функционал

- Создание, получение и удаление вопросов
- Добавление ответов к вопросам
- Получение и удаление отдельных ответов
- Каскадное удаление ответов при удалении вопроса
- Валидация входных данных
- Логгирование
- Тесты

## Технологический стек

- **FastAPI** - веб-фреймворк
- **PostgreSQL** - база данных
- **SQLAlchemy** - ORM
- **Alembic** - миграции БД
- **Pydantic** - валидация данных
- **pytest** - тестирование
- **Docker** - контейнеризация

## Запуск проекта

### С помощью Docker Compose (рекомендуется)

1. Клонируйте репозиторий:
```bash
git clone <your-repo-url>
cd qa_service
```

2. Запустите проект:
```bash
docker-compose up --build
```

3. Выполните миграции:
```bash
docker-compose exec web alembic upgrade head
```

API будет доступно по адресу: http://localhost:8000

Документация API: http://localhost:8000/docs

### Локальный запуск

1. Установите зависимости:
```bash
pip install -r requirements.txt
```

2. Настройте PostgreSQL и обновите DATABASE_URL в config.py

3. Выполните миграции:
```bash
alembic upgrade head
```

4. Запустите сервер:
```bash
uvicorn app.main:app --reload
```

## API Endpoints

### Вопросы
- `GET /questions/` - получить все вопросы
- `POST /questions/` - создать новый вопрос
- `GET /questions/{id}` - получить вопрос с ответами
- `DELETE /questions/{id}` - удалить вопрос

### Ответы
- `POST /questions/{id}/answers/` - добавить ответ к вопросу
- `GET /answers/{id}` - получить ответ
- `DELETE /answers/{id}` - удалить ответ

## Тестирование

Запуск тестов:
```bash
pytest
```

Или в Docker:
```bash
docker-compose exec web pytest
```

## Миграции

Создание новой миграции:
```bash
alembic revision --autogenerate -m "Description"
```

Применение миграций:
```bash
alembic upgrade head
```

## Структура проекта

```
qa_service/
├── app/                # Основное приложение
│   ├── api/           # API роутеры
│   ├── core/          # Конфигурация
│   ├── database.py    # Настройки БД
│   ├── models.py      # SQLAlchemy модели
│   ├── schemas.py     # Pydantic схемы
│   ├── crud.py        # CRUD операции
│   └── main.py        # FastAPI приложение
├── tests/             # Тесты
├── alembic/           # Миграции
└── docker-compose.yml # Docker конфигурация
```

## Примеры использования

### Создание вопроса
```bash
curl -X POST "http://localhost:8000/questions/" \
     -H "Content-Type: application/json" \
     -d '{"text": "Что такое Python?"}'
```

### Добавление ответа
```bash
curl -X POST "http://localhost:8000/questions/1/answers/" \
     -H "Content-Type: application/json" \
     -d '{"user_id": "user123", "text": "Python - язык программирования"}'
```