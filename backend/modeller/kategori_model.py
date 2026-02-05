from sqlalchemy.orm import Mapped, mapped_column, relationship
from .temel_model import Temel

class Kategori(Temel):
    __tablename__ = "kategoriler"
    
    ad: Mapped[str] = mapped_column(nullable=False)
    aciklama: Mapped[str] = mapped_column(nullable=True)
    
    kitaplar = relationship("Kitap", back_populates="kategori")