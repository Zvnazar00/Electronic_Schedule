from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError
from DataAccessLayer.models.db_models import Base
from config import DATABASE_URL

def create_tables():
    try:
        # Простий підхід без додаткових параметрів кодування
        engine = create_engine(DATABASE_URL, echo=True)
        Base.metadata.create_all(bind=engine)
        print("✅ Таблиці створено успішно!")
    except OperationalError as e:
        print(f"❌ Помилка підключення до бази даних: {e}")
        print("Перевірте:")
        print("1. Чи запущений PostgreSQL сервер")
        print("2. Чи існує база даних 'electrodaily'")
        print("3. Чи правильні дані підключення в .env файлі")
    except UnicodeDecodeError as e:
        print(f"❌ Помилка кодування: {e}")
        print("Спробуйте змінити пароль на простий (без спеціальних символів)")
        print("Або використовуйте config_psycopg2.py як альтернативу")
    except Exception as e:
        print(f"❌ Неочікувана помилка: {e}")
        print(f"Тип помилки: {type(e).__name__}")

def drop_tables():
    try:
        engine = create_engine(DATABASE_URL)
        Base.metadata.drop_all(bind=engine)
        print("Таблиці видалено успішно!")
    except Exception as e:
        print(f"Помилка видалення таблиць: {e}")

if __name__ == "__main__":
    create_tables()
