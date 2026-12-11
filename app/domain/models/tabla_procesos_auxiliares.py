from sqlalchemy import BigInteger, String
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.db.database import Base


class ProcesosAuxiliares(Base):
    __tablename__ = "procesos_auxiliares"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, index=True)
    numero: Mapped[str] = mapped_column(String(20), nullable=False)
    detalle: Mapped[str] = mapped_column(String(150), nullable=False)
    auxiliar: Mapped[str | None] = mapped_column(String(20), nullable=True)
    estado: Mapped[str] = mapped_column(String(20), nullable=False)
