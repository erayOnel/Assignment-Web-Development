from uuid import UUID
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .temel_model import Temel

class Kitap(Temel):
    __tablename__ = "kitaplar"

    # Tablodaki sütunlar
    ad: Mapped[str] = mapped_column(nullable=False)
    sayfa_sayisi: Mapped[int] = mapped_column(nullable=False)
    musait_mi: Mapped[bool] = mapped_column(default=True)

    # Nesnelerin ID'lerinin tutulduğu sütunlar
    yazar_id: Mapped[UUID] = mapped_column(ForeignKey("yazarlar.id"))
    yayinevi_id: Mapped[UUID] = mapped_column(ForeignKey("yayinevleri.id"))
    kategori_id: Mapped[UUID] = mapped_column(ForeignKey("kategoriler.id"))

    # Kitap nesnesinin ilgili diğer nesnelerle ilişkilendirildiği kısım
    yazar = relationship("Yazar", back_populates="kitaplar")
    yayinevi = relationship("Yayinevi", back_populates="kitaplar")
    kategori = relationship("Kategori", back_populates="kitaplar")