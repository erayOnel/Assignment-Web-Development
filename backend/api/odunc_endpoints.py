from uuid import UUID
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from semalar.semalar import OduncSema, OduncOlustur, SilmeSonucu
from servis.odunc_servis import odunc_servis
from vt.baglanti import get_db

router = APIRouter()

@router.post("/ver", response_model=OduncSema, status_code=status.HTTP_201_CREATED)
async def kitap_odunc_ver(veri: OduncOlustur, db: AsyncSession = Depends(get_db)):
    return await odunc_servis.odunc_ver(db, veri)

@router.post("/iade/{kitap_id}", response_model=SilmeSonucu)
async def kitap_iade_al(kitap_id: UUID, db: AsyncSession = Depends(get_db)):
    return await odunc_servis.iade_al(db, kitap_id)