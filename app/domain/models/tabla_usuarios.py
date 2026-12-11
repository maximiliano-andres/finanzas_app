from datetime import datetime

from sqlalchemy import BigInteger, Boolean, DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.domain.models.tabla_procesos_auxiliares import ProcesosAuxiliares
from app.domain.models.tabla_roles import Roles
from app.domain.models.tabla_usuarios_obras import (  # noqa: F401  # pylint: disable=unused-import
    UsuariosObras,
)
from app.infrastructure.db.database import Base


class Usuarios(Base):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, index=True)
    cargo: Mapped[str] = mapped_column(String(150), nullable=False, index=True)
    nombre_1: Mapped[str] = mapped_column(String(150), nullable=False, index=True)
    nombres_2: Mapped[str | None] = mapped_column(String(150), nullable=True)
    apellido_1: Mapped[str] = mapped_column(String(150), nullable=False, index=True)
    apellido_2: Mapped[str | None] = mapped_column(String(150), nullable=True)
    email: Mapped[str] = mapped_column(String(150), nullable=False, unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    rol_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("roles.id"), nullable=False)
    rut: Mapped[str] = mapped_column(String(12), nullable=False, unique=True, index=True)

    # --- Campos 2FA y seguridad ---
    mfa_enabled: Mapped[bool] = mapped_column(
        Boolean, default=False, nullable=False, server_default="false"
    )
    mfa_secret_encrypted: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )  # TOTP secret cifrado con Fernet
    mfa_backup_codes: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )  # JSON array de hashes bcrypt
    mfa_verified_at: Mapped[datetime | None] = mapped_column(
        DateTime, nullable=True
    )  # Última verificación 2FA exitosa
    must_change_password: Mapped[bool] = mapped_column(
        Boolean, default=False, nullable=False, server_default="false"
    )
    password_changed_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    rol: Mapped["Roles"] = relationship("Roles", lazy="joined")  # <-- esto es clave
    obras: Mapped[list["ProcesosAuxiliares"]] = relationship(
        "ProcesosAuxiliares", secondary="usuarios_obras"
    )
