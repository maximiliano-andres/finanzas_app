from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import (
    BigInteger,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
    String,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.db.database import Base


# esta tabla hace referencia a Recepcionados
class TablaHistorico(Base):
    __tablename__ = "tabla_historico"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, index=True, unique=True)
    usuario_id: Mapped[int | None] = mapped_column(
        BigInteger, ForeignKey("usuarios.id"), nullable=True, index=True
    )
    id_solicitud_origen: Mapped[int] = mapped_column(
        BigInteger, nullable=False, index=True
    )  # Referencia a la solicitud original
    solicitante: Mapped[str] = mapped_column(String(150), nullable=False, index=True)
    fecha_emision: Mapped[date] = mapped_column(Date, nullable=False)
    fecha_solicitud: Mapped[date] = mapped_column(Date, nullable=False)

    empresa: Mapped[str] = mapped_column(String(150), nullable=False, index=True)
    obra: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    proceso: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    monto: Mapped[Decimal] = mapped_column(Numeric(18, 2), nullable=False)
    estado: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    reviso: Mapped[str] = mapped_column(String(255), nullable=False)
    fecha_aprobacion: Mapped[date | None] = mapped_column(Date, nullable=True)
    fecha_registro_historico: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )  # Timestamp automático del registro

    mes_de_proceso: Mapped[str] = mapped_column(String(10), nullable=False, index=True)
    anio: Mapped[int] = mapped_column(Integer, nullable=False, index=True)
    cuenta_contable: Mapped[str] = mapped_column(String(255), nullable=False)
    auxiliar: Mapped[str] = mapped_column(String(255), nullable=False)
    fecha_de_pago: Mapped[date | None] = mapped_column(Date, index=True, nullable=True)
    unidad_de_negocio: Mapped[str] = mapped_column(String(50), nullable=False)
    glosa: Mapped[str | None] = mapped_column(String(50), nullable=True)
    observaciones: Mapped[str | None] = mapped_column(String(500), nullable=True)
    observaciones_devolucion: Mapped[str | None] = mapped_column(
        String(500), nullable=True
    )

    folio: Mapped[str] = mapped_column(
        String(1000), nullable=False, index=True
    )  # Puede ser un string único o un JSON serializado de folios

    ## Detalle por folios (para visualización y búsqueda específica)
    folio_uno: Mapped[str | None] = mapped_column(String(1000), nullable=True, index=True)
    monto_por_folio_uno: Mapped[Decimal | None] = mapped_column(
        Numeric(18, 2), nullable=True
    )
    pdf_folio_uno: Mapped[str | None] = mapped_column(String(1000), nullable=True)
    forma_pago_folio_uno: Mapped[str | None] = mapped_column(String(50), nullable=True)

    folio_dos: Mapped[str | None] = mapped_column(
        String(1000), nullable=True, index=True
    )  # Puede ser un string único o un JSON serializado de folios
    monto_por_folio_dos: Mapped[Decimal | None] = mapped_column(
        Numeric(18, 2), nullable=True
    )  # JSON string: [{"folio": "F1", "monto": 100}, ...]
    pdf_folio_dos: Mapped[str | None] = mapped_column(
        String(1000), nullable=True
    )  # Almacena rutas de PDFs (puede ser JSON string)
    forma_pago_folio_dos: Mapped[str | None] = mapped_column(String(50), nullable=True)

    folio_tres: Mapped[str | None] = mapped_column(
        String(1000), nullable=True, index=True
    )  # Puede ser un string único o un JSON serializado de folios
    monto_por_folio_tres: Mapped[Decimal | None] = mapped_column(
        Numeric(18, 2), nullable=True
    )  # JSON string: [{"folio": "F1", "monto": 100}, ...]
    pdf_folio_tres: Mapped[str | None] = mapped_column(
        String(1000), nullable=True
    )  # Almacena rutas de PDFs (puede ser JSON string)
    forma_pago_folio_tres: Mapped[str | None] = mapped_column(String(50), nullable=True)

    folio_cuatro: Mapped[str | None] = mapped_column(
        String(1000), nullable=True, index=True
    )  # Puede ser un string único o un JSON serializado de folios
    monto_por_folio_cuatro: Mapped[Decimal | None] = mapped_column(
        Numeric(18, 2), nullable=True
    )  # JSON string: [{"folio": "F1", "monto": 100}, ...]
    pdf_folio_cuatro: Mapped[str | None] = mapped_column(
        String(1000), nullable=True
    )  # Almacena rutas de PDFs (puede ser JSON string)
    forma_pago_folio_cuatro: Mapped[str | None] = mapped_column(String(50), nullable=True)

    folio_cinco: Mapped[str | None] = mapped_column(
        String(1000), nullable=True, index=True
    )  # Puede ser un string único o un JSON serializado de folios
    monto_por_folio_cinco: Mapped[Decimal | None] = mapped_column(
        Numeric(18, 2), nullable=True
    )  # JSON string: [{"folio": "F1", "monto": 100}, ...]
    pdf_folio_cinco: Mapped[str | None] = mapped_column(
        String(1000), nullable=True
    )  # Almacena rutas de PDFs (puede ser JSON string)
    forma_pago_folio_cinco: Mapped[str | None] = mapped_column(String(50), nullable=True)

    tipo_solicitud: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    pdf_firmado: Mapped[str | None] = mapped_column(String(1000), nullable=True)
    pdf_registro_autorizacion: Mapped[str | None] = mapped_column(
        String(1000), nullable=True
    )
