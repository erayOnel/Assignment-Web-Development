from sqlalchemy.orm import Mapped, mapped_column
from .temel_model import Temel


class Uye(Temel):
    __tablename__ = "uyeler"

    ad: Mapped[str] = mapped_column(nullable=False)
    soyad: Mapped[str] = mapped_column(nullable=False)