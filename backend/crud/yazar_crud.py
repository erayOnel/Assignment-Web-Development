from uuid import UUID
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from modeller import Yazar
from semalar.semalar import YazarOlustur, YazarGuncelle

class YazarCRUD:
    async def get(self, vt: AsyncSession, id: UUID) -> Yazar | None:
        return await vt.get(Yazar, id)

    async def get_all(self, vt: AsyncSession) -> list[Yazar]:
        sorgu = select(Yazar)
        sonuc = await vt.execute(sorgu)
        return sonuc.scalars().all()

    async def create(self, vt: AsyncSession, sema: YazarOlustur) -> Yazar:
        # **sema.model_dump() sayesinde ad ve soyad otomatik eşleşir
        yeni_yazar = Yazar(**sema.model_dump())
        vt.add(yeni_yazar)
        await vt.commit()
        await vt.refresh(yeni_yazar)
        return yeni_yazar

    async def update(self, vt: AsyncSession, db_yazar: Yazar, sema: YazarGuncelle) -> Yazar:
        for key, value in sema.model_dump(exclude_unset=True).items():
            setattr(db_yazar, key, value)
        await vt.commit()
        await vt.refresh(db_yazar)
        return db_yazar

    async def delete(self, vt: AsyncSession, db_yazar: Yazar):
        await vt.delete(db_yazar)
        await vt.commit()

yazar_crud = YazarCRUD()