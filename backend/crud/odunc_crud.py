from uuid import UUID
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from modeller import OduncIslemi
from semalar.semalar import OduncOlustur

class OduncCRUD:
    async def get_aktif_odunc(self, vt: AsyncSession, kitap_id: UUID) -> OduncIslemi | None:
        sorgu = select(OduncIslemi).where(
            OduncIslemi.kitap_id == kitap_id,
            OduncIslemi.iade_tarihi == None
        )
        sonuc = await vt.execute(sorgu)
        return sonuc.scalars().first()

    async def create(self, vt: AsyncSession, sema: OduncOlustur) -> OduncIslemi:
        yeni_odunc = OduncIslemi(**sema.model_dump())
        vt.add(yeni_odunc)
        await vt.commit()
        await vt.refresh(yeni_odunc)
        return yeni_odunc

    async def iade_et(self, vt: AsyncSession, db_odunc: OduncIslemi, iade_tarihi) -> OduncIslemi:
        db_odunc.iade_tarihi = iade_tarihi
        await vt.commit()
        await vt.refresh(db_odunc)
        return db_odunc

odunc_crud = OduncCRUD()