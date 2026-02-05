from uuid import UUID
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession
from modeller.kitap_model import Kitap
from semalar.semalar import KitapOlustur, KitapGuncelle


class KitapCrud:

    # 1. Kitap Ekleme
    async def create(self, vt: AsyncSession, sema: KitapOlustur) -> Kitap:
        db_objesi = Kitap(**sema.dict())
        vt.add(db_objesi)
        await vt.commit()
        await vt.refresh(db_objesi)
        return db_objesi

    # 2. Tüm Kitapları Getir (Yazar detaylarıyla birlikte)
    async def get_all(self, vt: AsyncSession):
        # Eager Loading: Yazarı, Yayınevini ve Kategoriyi peşin yükle
        sorgu = select(Kitap).options(
            selectinload(Kitap.yazar),
            selectinload(Kitap.yayinevi),
            selectinload(Kitap.kategori)
        )
        sonuc = await vt.execute(sorgu)
        return sonuc.scalars().all()

    # 3. Tek Bir Kitap Getir
    async def get(self, vt: AsyncSession, id: UUID):
        sorgu = select(Kitap).where(Kitap.id == id).options(
            selectinload(Kitap.yazar),
            selectinload(Kitap.yayinevi),
            selectinload(Kitap.kategori)
        )
        sonuc = await vt.execute(sorgu)
        return sonuc.scalars().first()

    # 4. Kitap Silme (DÜZELTİLDİ)
    # Artık 'id' değil 'db_kitap' nesnesi bekliyor, böylece servis ile uyumlu oldu.
    async def delete(self, vt: AsyncSession, db_kitap: Kitap):
        await vt.delete(db_kitap)
        await vt.commit()
        return True

    # 5. Kitap Güncelleme
    async def update(self, vt: AsyncSession, db_kitap: Kitap, sema: KitapGuncelle):
        guncel_veri = sema.dict(exclude_unset=True)
        for anahtar, deger in guncel_veri.items():
            setattr(db_kitap, anahtar, deger)

        vt.add(db_kitap)
        await vt.commit()
        await vt.refresh(db_kitap)
        return db_kitap

kitap_crud = KitapCrud()