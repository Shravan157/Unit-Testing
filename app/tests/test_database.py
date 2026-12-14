from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,DeclarativeBase
from app.database import get_db
from app.main import app


test_engine = create_engine(
    url="postgresql://YOUR_USERNAME:YOUR_PASSWORD@localhost:5432/test_user_db",
    pool_pre_ping=True
)


TestSessionLocal = sessionmaker(
    autoflush=False,autocommit=False,bind=test_engine
)

class Base(DeclarativeBase):
    pass


def override_get_db():
    db = TestSessionLocal()
    try:
        yield db
    finally:
        db.close()
        
   
app.dependency_overrides[get_db] = override_get_db