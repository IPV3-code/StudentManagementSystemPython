from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from app.models.base_model import Base
from sqlalchemy import String


class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    age: Mapped[int] = mapped_column(nullable=False)
    email: Mapped[str] = mapped_column(
        String(100), unique=True, nullable=False)
    course: Mapped[str] = mapped_column(String(100), nullable=False)
