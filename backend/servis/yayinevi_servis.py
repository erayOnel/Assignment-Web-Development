from uuid import UUID
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from crud.yayinevi_crud import yayinevi_crud
from semalar.semalar import YayineviOlustur, YayineviGuncelle

class YayineviServis:
    async def yayinevi_getir(self, vt: AsyncSession, id: UUID):
        kayit = await yayinevi_crud.get(vt, id)
        if not kayit:
            raise HTTPException(status_code=404, detail="Yayınevi bulunamadı")
        return kayit

    async def tumunu_getir(self, vt: AsyncSession):
        return await yayinevi_crud.get_all(vt)

    async def ekle(self, vt: AsyncSession, veri: YayineviOlustur):
        return await yayinevi_crud.create(vt, veri)

    async def guncelle(self, vt: AsyncSession, id: UUID, veri: YayineviGuncelle):
        db_kayit = await self.yayinevi_getir(vt, id)
        return await yayinevi_crud.update(vt, db_kayit, veri)

    async def sil(self, vt: AsyncSession, id: UUID):
        db_kayit = await self.yayinevi_getir(vt, id)
        await yayinevi_crud.delete(vt, db_kayit)
        return {"islem_basarili": True, "mesaj": "Yayınevi silindi"}

yayinevi_servis = YayineviServis()