from sqlalchemy import BigInteger, String
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.db.database import Base


class Empresas(Base):
    __tablename__ = "empresas"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, index=True)
    empresa: Mapped[str] = mapped_column(String(150), nullable=False, unique=True)
    codigo: Mapped[str] = mapped_column(String(20), nullable=False, unique=True)
