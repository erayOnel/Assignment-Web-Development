from sqlalchemy.orm import Mapped, mapped_column, relationship
from .temel_model import Temel

class Yazar(Temel):
    __tablename__ = "yazarlar"
    
    ad: Mapped[str] = mapped_column(nullable=False)
    soyad: Mapped[str] = mapped_column(nullable=False)
    biyografi: Mapped[str] = mapped_column(nullable=True)
    
    kitaplar = relationship("Kitap", back_populates="yazar")