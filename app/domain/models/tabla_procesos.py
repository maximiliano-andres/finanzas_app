from sqlalchemy import BigInteger, String
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.db.database import Base


class Procesos(Base):
    __tablename__ = "procesos"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, index=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False)
    proceso: Mapped[str] = mapped_column(String(150), nullable=False)
    cuenta_objeto: Mapped[str] = mapped_column(String(20), nullable=False)
    auxiliar: Mapped[str | None] = mapped_column(String(20), nullable=True)
    estado: Mapped[str] = mapped_column(String(20), nullable=False)
