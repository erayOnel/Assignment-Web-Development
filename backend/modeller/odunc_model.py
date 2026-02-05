from uuid import UUID
from datetime import date
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from .temel_model import Temel


class OduncIslemi(Temel):
    __tablename__ = "odunc_islemleri"

    kitap_id: Mapped[UUID] = mapped_column(ForeignKey("kitaplar.id", ondelete="CASCADE"))

    uye_id: Mapped[UUID] = mapped_column(nullable=False)
    verilis_tarihi: Mapped[date] = mapped_column(nullable=False)
    iade_tarihi: Mapped[date] = mapped_column(nullable=True)