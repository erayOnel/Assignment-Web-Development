from uuid import UUID, uuid4
from datetime import datetime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import func

class Temel(DeclarativeBase):
    __abstract__ = True
    
    # "mapped_column(UUID...)" yerine sadece parantez içi ayarlar:
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    olusturma_tarihi: Mapped[datetime] = mapped_column(default=func.now())
    guncelleme_tarihi: Mapped[datetime] = mapped_column(default=func.now(), onupdate=func.now(), nullable=True)