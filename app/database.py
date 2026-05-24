from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import declarative_base
import psycopg2
from psycopg2.extras import RealDictCursor
from .config import Settings


SQLALCHEMY_DATABASE_URL = Settings().SQLALCHEMY_DATABASE_URL

engine = create_engine(SQLALCHEMY_DATABASE_URL)

sessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base = declarative_base()
def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()


"""
while True:

    try:
        conn = psycopg2.connect(
            host=Settings().database_hostname,
            database=Settings().database_name,
            user=Settings().database_username,
            password=Settings().database_password,
            cursor_factory = RealDictCursor
        )
        cursor = conn.cursor()
        print("Database connection was successful")
        break
    except Exception as e:
        print("Database connection failed:", e)
"""