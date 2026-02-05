from uuid import UUID
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from semalar.semalar import UyeSema, UyeOlustur, SilmeSonucu
from servis.uye_servis import uye_servis
from vt.baglanti import get_db

router = APIRouter()

@router.get("/", response_model=list[UyeSema])
async def uyeleri_getir(db: AsyncSession = Depends(get_db)):
    return await uye_servis.tumunu_getir(db)

@router.post("/", response_model=UyeSema, status_code=status.HTTP_201_CREATED)
async def uye_ekle(veri: UyeOlustur, db: AsyncSession = Depends(get_db)):
    return await uye_servis.ekle(db, veri)

@router.delete("/{id}", response_model=SilmeSonucu)
async def uye_sil(id: UUID, db: AsyncSession = Depends(get_db)):
    return await uye_servis.sil(db, id)