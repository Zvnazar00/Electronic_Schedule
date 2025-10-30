# Розв'язання проблем

## Проблема з кодуванням UTF-8

Якщо виникає помилка `'utf-8' codec can't decode byte 0xd4 in position 61: invalid continuation byte`, це означає, що пароль або рядок підключення містить символи, які не можуть бути правильно декодовані.

### Рішення 1: Зміна пароля

1. Відкрийте `config.py`
2. Змініть пароль на простий без спеціальних символів:
```python
DB_PASSWORD = os.getenv("DB_PASSWORD", "password123")
```

### Рішення 2: Використання змінних середовища

Встановіть змінні середовища перед запуском:

**Windows (PowerShell):**
```powershell
$env:DB_PASSWORD="password123"
$env:DB_HOST="localhost"
$env:DB_PORT="5432"
$env:DB_NAME="electrodaily"
$env:DB_USER="postgres"
```

**Windows (Command Prompt):**
```cmd
set DB_PASSWORD=password123
set DB_HOST=localhost
set DB_PORT=5432
set DB_NAME=electrodaily
set DB_USER=postgres
```

### Рішення 3: Створення бази даних

1. Підключіться до PostgreSQL як суперкористувач:
```sql
psql -U postgres
```

2. Створіть базу даних:
```sql
CREATE DATABASE electrodaily;
```

3. Створіть користувача (опціонально):
```sql
CREATE USER electrodaily_user WITH PASSWORD 'password123';
GRANT ALL PRIVILEGES ON DATABASE electrodaily TO electrodaily_user;
```

### Рішення 4: Перевірка підключення

Створіть файл `test_db.py`:
```python
import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        port="5432",
        database="electrodaily",
        user="postgres",
        password="password123"
    )
    print("✅ Підключення успішне!")
    conn.close()
except Exception as e:
    print(f"❌ Помилка: {e}")
```

### Рішення 5: Альтернативна конфігурація

Якщо проблеми з кодуванням продовжуються, використовуйте цю конфігурацію в `config.py`:

```python
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Пряме підключення без URL
def get_database_url():
    return {
        'host': 'localhost',
        'port': '5432',
        'database': 'electrodaily',
        'user': 'postgres',
        'password': 'password123'
    }

def create_engine_with_params():
    params = get_database_url()
    return create_engine(
        f"postgresql://{params['user']}:{params['password']}@{params['host']}:{params['port']}/{params['database']}",
        connect_args={"client_encoding": "utf8"}
    )

engine = create_engine_with_params()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
```

## Запуск проекту

1. Встановіть залежності:
```bash
pip install -r requirements.txt
```

2. Створіть таблиці:
```bash
python database.py
```

3. Запустіть сервер:
```bash
uvicorn PresentationLayer.main:app --reload
```

4. Відкрийте браузер: http://localhost:8000

## Тестування

Запустіть тести:
```bash
pytest Tests/ -v
```

## Додаткова допомога

Якщо проблеми продовжуються:

1. Перевірте, чи запущений PostgreSQL сервер
2. Перевірте, чи існує база даних `electrodaily`
3. Перевірте права доступу користувача `postgres`
4. Спробуйте підключитися через pgAdmin або інший клієнт PostgreSQL
