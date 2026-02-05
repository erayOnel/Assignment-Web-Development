from uuid import UUID
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from semalar.semalar import KitapSema, KitapOlustur, KitapGuncelle, SilmeSonucu, KitapBase
from servis.kitap_servis import kitap_servis
from vt.baglanti import get_db

router = APIRouter()


@router.get("/", response_model=list[KitapSema])
async def kitaplari_listele(db: AsyncSession = Depends(get_db)):
    return await kitap_servis.tum_kitaplari_getir(db)


@router.get("/{id}", response_model=KitapSema)
async def kitap_detay(id: UUID, db: AsyncSession = Depends(get_db)):
    return await kitap_servis.kitap_getir(db, id)


@router.post("/", response_model=KitapBase, status_code=status.HTTP_201_CREATED)
async def kitap_ekle(kitap: KitapOlustur, db: AsyncSession = Depends(get_db)):
    return await kitap_servis.kitap_ekle(db, kitap)


@router.put("/{id}", response_model=KitapSema)
async def kitap_guncelle(id: UUID, kitap: KitapGuncelle, db: AsyncSession = Depends(get_db)):
    return await kitap_servis.kitap_guncelle(db, id, kitap)


@router.delete("/{id}", response_model=SilmeSonucu)
async def kitap_sil(id: UUID, db: AsyncSession = Depends(get_db)):
    return await kitap_servis.kitap_sil(db, id)
