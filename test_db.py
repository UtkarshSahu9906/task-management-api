from app.database.connection import engine

try:
    with engine.connect() as connection:
        print("MySQL database connected successfully!")
except Exception as e:
    print("Database connection failed:", e)

