from uuid import UUID
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from semalar.semalar import YazarSema, YazarOlustur, YazarGuncelle, SilmeSonucu
from servis.yazar_servis import yazar_servis
from vt.baglanti import get_db

router = APIRouter()

@router.get("/", response_model=list[YazarSema])
async def tum_yazarlari_getir(db: AsyncSession = Depends(get_db)):
    return await yazar_servis.tum_yazarlari_getir(db)

@router.get("/{id}", response_model=YazarSema)
async def yazar_getir(id: UUID, db: AsyncSession = Depends(get_db)):
    return await yazar_servis.kitap_yazari_getir(db, id)

@router.post("/", response_model=YazarSema, status_code=status.HTTP_201_CREATED)
async def yazar_ekle(yazar: YazarOlustur, db: AsyncSession = Depends(get_db)):
    return await yazar_servis.yazar_ekle(db, yazar)

@router.put("/{id}", response_model=YazarSema)
async def yazar_guncelle(id: UUID, yazar: YazarGuncelle, db: AsyncSession = Depends(get_db)):
    return await yazar_servis.yazar_guncelle(db, id, yazar)

@router.delete("/{id}", response_model=SilmeSonucu)
async def yazar_sil(id: UUID, db: AsyncSession = Depends(get_db)):
    return await yazar_servis.yazar_sil(db, id)