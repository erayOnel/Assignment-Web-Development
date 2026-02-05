from uuid import UUID
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from modeller import Yayinevi
from semalar.semalar import YayineviOlustur, YayineviGuncelle

class YayineviCRUD:
    async def get(self, vt: AsyncSession, id: UUID) -> Yayinevi | None:
        return await vt.get(Yayinevi, id)

    async def get_all(self, vt: AsyncSession) -> list[Yayinevi]:
        sorgu = select(Yayinevi)
        sonuc = await vt.execute(sorgu)
        return sonuc.scalars().all()

    async def create(self, vt: AsyncSession, sema: YayineviOlustur) -> Yayinevi:
        yeni_kayit = Yayinevi(**sema.model_dump())
        vt.add(yeni_kayit)
        await vt.commit()
        await vt.refresh(yeni_kayit)
        return yeni_kayit

    async def update(self, vt: AsyncSession, db_obj: Yayinevi, sema: YayineviGuncelle) -> Yayinevi:
        for key, value in sema.model_dump(exclude_unset=True).items():
            setattr(db_obj, key, value)
        await vt.commit()
        await vt.refresh(db_obj)
        return db_obj

    async def delete(self, vt: AsyncSession, db_obj: Yayinevi):
        await vt.delete(db_obj)
        await vt.commit()

yayinevi_crud = YayineviCRUD()