from uuid import UUID
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from crud.kitap_crud import kitap_crud
from semalar.semalar import KitapOlustur, KitapGuncelle
# İlişkili servisleri çağırıp varlık kontrolü yapabiliriz
from servis.yazar_servis import yazar_servis
from servis.yayinevi_servis import yayinevi_servis
from servis.kategori_servis import kategori_servis


class KitapServis:
    async def kitap_getir(self, vt: AsyncSession, id: UUID):
        kitap = await kitap_crud.get(vt, id)
        if not kitap:
            raise HTTPException(status_code=404, detail="Kitap bulunamadı")
        return kitap

    async def tum_kitaplari_getir(self, vt: AsyncSession):
        return await kitap_crud.get_all(vt)

    async def kitap_ekle(self, vt: AsyncSession, veri: KitapOlustur):
        # 1. Yazar, Yayınevi ve Kategori gerçekten var mı kontrol et
        await yazar_servis.kitap_yazari_getir(vt, veri.yazar_id)
        await yayinevi_servis.yayinevi_getir(vt, veri.yayinevi_id)
        await kategori_servis.kategori_getir(vt, veri.kategori_id)
        # "await" ile fonksiyonların çalışıp bitmesini beklemeden kodun, veritabanının çalışmaya devam etmesini belirttik

        # 2. Her şey tamamsa kitabı oluştur
        return await kitap_crud.create(vt, veri)

    async def kitap_guncelle(self, vt: AsyncSession, id: UUID, veri: KitapGuncelle):
        db_kitap = await self.kitap_getir(vt, id)
        return await kitap_crud.update(vt, db_kitap, veri)

    async def kitap_sil(self, vt: AsyncSession, id: UUID):
        db_kitap = await self.kitap_getir(vt, id)
        await kitap_crud.delete(vt, db_kitap)
        return {"islem_basarili": True, "mesaj": "Kitap silindi"}


kitap_servis = KitapServis()
