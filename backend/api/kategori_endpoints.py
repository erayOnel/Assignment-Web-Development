from uuid import UUID
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from semalar.semalar import KategoriSema, KategoriOlustur, SilmeSonucu
from servis.kategori_servis import kategori_servis
from vt.baglanti import get_db

router = APIRouter()

@router.get("/", response_model=list[KategoriSema])
async def kategorileri_getir(db: AsyncSession = Depends(get_db)):
    return await kategori_servis.tumunu_getir(db)

@router.post("/", response_model=KategoriSema, status_code=status.HTTP_201_CREATED)
async def kategori_ekle(veri: KategoriOlustur, db: AsyncSession = Depends(get_db)):
    return await kategori_servis.ekle(db, veri)

@router.delete("/{id}", response_model=SilmeSonucu)
async def kategori_sil(id: UUID, db: AsyncSession = Depends(get_db)):
    return await kategori_servis.sil(db, id)