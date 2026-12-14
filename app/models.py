from sqlalchemy import String,Integer
from app.database import Base
from sqlalchemy.orm import Mapped,mapped_column
from uuid import UUID
import uuid

class UserORM(Base):
    __tablename__ = "users"
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name : Mapped[str] = mapped_column(String,nullable=False)
    age : Mapped[int] = mapped_column(Integer)