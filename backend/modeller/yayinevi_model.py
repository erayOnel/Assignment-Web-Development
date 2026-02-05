from sqlalchemy.orm import Mapped, mapped_column, relationship
from .temel_model import Temel

class Yayinevi(Temel):
    __tablename__ = "yayinevleri"
    
    ad: Mapped[str] = mapped_column(nullable=False)
    web_sitesi: Mapped[str] = mapped_column(nullable=True)
    
    kitaplar = relationship("Kitap", back_populates="yayinevi")