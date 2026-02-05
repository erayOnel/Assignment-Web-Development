from uuid import UUID
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from modeller import Kategori
from semalar.semalar import KategoriOlustur, KategoriGuncelle

class KategoriCrud:
    async def get(self, vt: AsyncSession, id: UUID) -> Kategori | None:
        return await vt.get(Kategori, id)

    async def get_all(self, vt: AsyncSession) -> list[Kategori]:
        sorgu = select(Kategori)
        sonuc = await vt.execute(sorgu)
        return sonuc.scalars().all()

    async def create(self, vt: AsyncSession, sema: KategoriOlustur) -> Kategori:
        yeni_kayit = Kategori(**sema.model_dump())
        vt.add(yeni_kayit)
        await vt.commit()
        await vt.refresh(yeni_kayit)
        return yeni_kayit

    async def update(self, vt: AsyncSession, db_obj: Kategori, sema: KategoriGuncelle) -> Kategori:
        for key, value in sema.model_dump(exclude_none=True).items():
            setattr(db_obj, key, value)
        await vt.commit()
        await vt.refresh(db_obj)
        return db_obj

    async def delete(self, vt: AsyncSession, db_obj: Kategori):
        await vt.delete(db_obj)
        await vt.commit()

kategori_crud = KategoriCrud()
