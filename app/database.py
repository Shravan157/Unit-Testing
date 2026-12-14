from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,DeclarativeBase


engine = create_engine(
    url="postgresql://YOUR_USERNAME:YOUR_PASSWORD@localhost:5432/user_db",
    pool_pre_ping=True
)


SessionLocal = sessionmaker(
    autoflush=False,autocommit=False,bind=engine
)

class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
        
