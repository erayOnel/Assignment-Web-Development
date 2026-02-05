from uuid import UUID
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from semalar.semalar import YayineviSema, YayineviOlustur, YayineviGuncelle, SilmeSonucu
from servis.yayinevi_servis import yayinevi_servis
from vt.baglanti import get_db

router = APIRouter()

@router.get("/", response_model=list[YayineviSema])
async def yayinevleri_getir(db: AsyncSession = Depends(get_db)):
    return await yayinevi_servis.tumunu_getir(db)

@router.post("/", response_model=YayineviSema, status_code=status.HTTP_201_CREATED)
async def yayinevi_ekle(veri: YayineviOlustur, db: AsyncSession = Depends(get_db)):
    return await yayinevi_servis.ekle(db, veri)

@router.delete("/{id}", response_model=SilmeSonucu)
async def yayinevi_sil(id: UUID, db: AsyncSession = Depends(get_db)):
    return await yayinevi_servis.sil(db, id)