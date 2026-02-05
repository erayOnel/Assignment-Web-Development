from uuid import UUID
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from crud.uye_crud import uye_crud
from semalar.semalar import UyeOlustur


class UyeServis:
    async def tumunu_getir(self, vt: AsyncSession):
        return await uye_crud.get_all(vt)

    async def ekle(self, vt: AsyncSession, veri: UyeOlustur):
        return await uye_crud.create(vt, veri)

    async def sil(self, vt: AsyncSession, id: UUID):
        db_uye = await uye_crud.get(vt, id)
        if not db_uye:
            raise HTTPException(status_code=404, detail="Üye bulunamadı")

        await uye_crud.delete(vt, db_uye)
        return {"islem_basarili": True, "mesaj": "Üye silindi"}


uye_servis = UyeServis()