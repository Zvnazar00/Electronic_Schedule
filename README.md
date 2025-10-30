# Електронний розклад

Web-застосунок для управління розкладом занять з багатошаровою архітектурою.

## Технологічний стек

- **Web Framework**: FastAPI
- **База даних**: PostgreSQL
- **ORM**: SQLAlchemy
- **Валідація**: Pydantic
- **Тестування**: pytest

## Структура проекту

```
ElectroDaily/
├── PresentationLayer/          # Шар презентації (FastAPI)
│   ├── routers/               # API роутери
│   ├── dtos/                  # Data Transfer Objects
│   └── main.py               # Головний файл додатку
├── BusinessLogicLayer/        # Шар бізнес-логіки
│   ├── services/             # Сервіси бізнес-логіки
│   ├── models/               # Бізнес-моделі
│   └── exceptions/           # Кастомні винятки
├── DataAccessLayer/          # Шар доступу до даних
│   ├── models/               # SQLAlchemy моделі
│   ├── repositories/         # Репозиторії
│   └── unit_of_work.py       # Unit of Work
├── Tests/                    # Модульні тести
└── requirements.txt          # Залежності
```

## Встановлення

1. Встановіть залежності:
```bash
pip install -r requirements.txt
```

2. Налаштуйте конфігурацію:
   - Скопіюйте `env.example` в `.env`
   - Відредагуйте `.env` файл з вашими налаштуваннями бази даних:
   ```env
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=electrodaily
   DB_USER=postgres
   DB_PASSWORD=your_password_here
   ```

3. Налаштуйте базу даних PostgreSQL:
   - Створіть базу даних `electrodaily`
   - Встановіть пароль для користувача `postgres`

4. Створіть таблиці:
```bash
python database.py
```

5. Запустіть сервер:
```bash
uvicorn PresentationLayer.main:app --reload
```

## Розв'язання проблем

Якщо виникають проблеми з кодуванням UTF-8, дивіться файл `TROUBLESHOOTING.md` для детальних інструкцій.

### Швидке рішення проблеми з кодуванням:

1. Встановіть простий пароль для PostgreSQL (без спеціальних символів)
2. Оновіть `config.py` з новим паролем
3. Використовуйте `config_alternative.py` як альтернативу

## API Endpoints

### Розклад
- `GET /api/schedule/` - Отримати всі записи розкладу
- `GET /api/schedule/teacher/{teacher_id}` - Розклад викладача
- `GET /api/schedule/group/{group_id}` - Розклад групи
- `POST /api/schedule/` - Створити запис розкладу
- `PUT /api/schedule/{entry_id}` - Оновити запис розкладу
- `DELETE /api/schedule/{entry_id}` - Видалити запис розкладу

### Користувачі
- `GET /api/users/` - Отримати всіх користувачів
- `GET /api/users/{user_id}` - Отримати користувача за ID
- `POST /api/users/` - Створити користувача
- `PUT /api/users/{user_id}` - Оновити користувача
- `DELETE /api/users/{user_id}` - Видалити користувача
- `GET /api/users/teacher/{teacher_id}/load` - Навантаження викладача

## Ролі користувачів

- **administrator** - Повний доступ до всіх функцій
- **editor** - Створення/редагування/видалення сутностей
- **management** - Перегляд всього розкладу
- **teacher** - Перегляд свого розкладу та розкладу груп
- **student** - Перегляд розкладу своєї групи

## Тестування

Запустіть тести:
```bash
pytest Tests/ -v
```

## Архітектурні принципи

1. **Розділення відповідальностей**: Кожен шар має чітко визначену відповідальність
2. **Dependency Injection**: Використання DI для ізоляції шарів
3. **Repository Pattern**: Абстракція доступу до даних
4. **Unit of Work**: Управління транзакціями
5. **Custom Exceptions**: Обробка бізнес-помилок
6. **Mocking в тестах**: Ізоляція тестів від DAL
