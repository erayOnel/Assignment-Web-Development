from uuid import UUID
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from crud.yazar_crud import yazar_crud
from semalar.semalar import YazarOlustur, YazarGuncelle

class YazarServis:
    async def kitap_yazari_getir(self, vt: AsyncSession, id: UUID):
        yazar = await yazar_crud.get(vt, id)
        if not yazar:
            raise HTTPException(status_code=404, detail="Yazar bulunamadı")
        return yazar

    async def tum_yazarlari_getir(self, vt: AsyncSession):
        return await yazar_crud.get_all(vt)

    async def yazar_ekle(self, vt: AsyncSession, veri: YazarOlustur):
        return await yazar_crud.create(vt, veri)

    async def yazar_guncelle(self, vt: AsyncSession, id: UUID, veri: YazarGuncelle):
        db_yazar = await self.kitap_yazari_getir(vt, id)
        return await yazar_crud.update(vt, db_yazar, veri)

    async def yazar_sil(self, vt: AsyncSession, id: UUID):
        db_yazar = await self.kitap_yazari_getir(vt, id)
        await yazar_crud.delete(vt, db_yazar)
        return {"islem_basarili": True, "mesaj": "Yazar silindi"}

yazar_servis = YazarServis()
