from uuid import UUID
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from modeller.uye_model import Uye
from semalar.semalar import UyeOlustur

class UyeCRUD:
    async def get(self, vt: AsyncSession, id: UUID) -> Uye | None:
        return await vt.get(Uye, id)

    async def get_all(self, vt: AsyncSession) -> list[Uye]:
        sorgu = select(Uye)
        sonuc = await vt.execute(sorgu)
        return sonuc.scalars().all()

    async def create(self, vt: AsyncSession, sema: UyeOlustur) -> Uye:
        yeni_uye = Uye(**sema.model_dump())
        vt.add(yeni_uye)
        await vt.commit()
        await vt.refresh(yeni_uye)
        return yeni_uye

    async def delete(self, vt: AsyncSession, db_uye: Uye):
        await vt.delete(db_uye)
        await vt.commit()

uye_crud = UyeCRUD()