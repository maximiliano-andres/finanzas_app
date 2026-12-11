from sqlalchemy import BigInteger, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.db.database import Base


class UsuariosObras(Base):
    __tablename__ = "usuarios_obras"

    usuario_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("usuarios.id", ondelete="CASCADE"), primary_key=True
    )
    obra_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("procesos_auxiliares.id", ondelete="CASCADE"),
        primary_key=True,
    )
