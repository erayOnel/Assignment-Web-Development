from datetime import date
from uuid import UUID
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from crud.odunc_crud import odunc_crud
from crud.kitap_crud import kitap_crud
# Yeni eklenen crud importu:
from crud.uye_crud import uye_crud
from semalar.semalar import OduncOlustur, KitapGuncelle


class OduncServis:
    async def odunc_ver(self, vt: AsyncSession, veri: OduncOlustur):
        # 1. Kitap Kontrolü
        kitap = await kitap_crud.get(vt, veri.kitap_id)
        if not kitap:
            raise HTTPException(status_code=404, detail="Kitap bulunamadı")
        if not kitap.musait_mi:
            raise HTTPException(status_code=400, detail="Bu kitap şu an başkasında.")

        # 2. ÜYE KONTROLÜ (YENİ EKLENEN KISIM)
        uye = await uye_crud.get(vt, veri.uye_id)
        if not uye:
            raise HTTPException(status_code=404, detail="Böyle bir üye bulunamadı! Lütfen önce üye kaydı oluşturun.")

        if not veri.verilis_tarihi:
            veri.verilis_tarihi = date.today()

        yeni_odunc = await odunc_crud.create(vt, veri)
        await kitap_crud.update(vt, kitap, KitapGuncelle(musait_mi=False))
        return yeni_odunc

    async def iade_al(self, vt: AsyncSession, kitap_id: UUID):
        kitap = await kitap_crud.get(vt, kitap_id)
        if not kitap:
            raise HTTPException(status_code=404, detail="Kitap bulunamadı")

        aktif_odunc = await odunc_crud.get_aktif_odunc(vt, kitap_id)
        if not aktif_odunc:
            raise HTTPException(status_code=400, detail="Bu kitap zaten kütüphanede.")

        bugun = date.today()
        await odunc_crud.iade_et(vt, aktif_odunc, bugun)
        await kitap_crud.update(vt, kitap, KitapGuncelle(musait_mi=True))

        return {"islem_basarili": True, "mesaj": "Kitap başarıyla iade alındı"}


odunc_servis = OduncServis()