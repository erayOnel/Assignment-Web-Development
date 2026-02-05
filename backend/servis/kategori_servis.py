from uuid import UUID
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from crud.kategori_crud import kategori_crud
from semalar.semalar import KategoriOlustur, KategoriGuncelle

class KategoriServis:
    async def kategori_getir(self, vt: AsyncSession, id: UUID):
        kayit = await kategori_crud.get(vt, id)
        if not kayit:
            raise HTTPException(status_code=404, detail="Kategori bulunamadı")
        return kayit

    async def tumunu_getir(self, vt: AsyncSession):
        return await kategori_crud.get_all(vt)

    async def ekle(self, vt: AsyncSession, veri: KategoriOlustur):
        return await kategori_crud.create(vt, veri)

    async def guncelle(self, vt: AsyncSession, id: UUID, veri: KategoriGuncelle):
        db_kayit = await self.kategori_getir(vt, id)
        return await kategori_crud.update(vt, db_kayit, veri)

    async def sil(self, vt: AsyncSession, id: UUID):
        db_kayit = await self.kategori_getir(vt, id)
        await kategori_crud.delete(vt, db_kayit)
        return {"islem_basarili": True, "mesaj": "Kategori silindi"}

kategori_servis = KategoriServis()