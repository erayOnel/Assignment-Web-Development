from uuid import UUID
from datetime import date, datetime
from pydantic import BaseModel, Field, ConfigDict

# Back-end girdilerinin düzenlendiği
# ve sorunsuz çalışması için kontrol edildiği kısım.

# --- ORTAK ---
class TemelSema(BaseModel):
    id: UUID
    olusturma_tarihi: datetime
    guncelleme_tarihi: datetime | None = None
    model_config = ConfigDict(from_attributes=True)
#Çoğu şemada bulunmasını istediğimiz ve kod kalabalığını önlemek için yazdığımız kısım

# --- YAZAR ---
class YazarBase(BaseModel):
    ad: str = Field(min_length=2, max_length=50)
    soyad: str = Field(min_length=2, max_length=50)
    biyografi: str | None = None

class YazarOlustur(YazarBase):
    pass

class YazarGuncelle(YazarBase):
    ad: str | None = None
    soyad: str | None = None

class YazarSema(TemelSema, YazarBase):
    pass

# --- YAYINEVİ ---
class YayineviBase(BaseModel):
    ad: str = Field(min_length=2, max_length=100)
    web_sitesi: str | None = None

class YayineviOlustur(YayineviBase):
    pass

class YayineviGuncelle(YayineviBase):
    ad: str | None = None

class YayineviSema(TemelSema, YayineviBase):
    pass

# --- KATEGORİ ---
class KategoriBase(BaseModel):
    ad: str = Field(min_length=2, max_length=50)
    aciklama: str | None = None

class KategoriOlustur(KategoriBase):
    pass

class KategoriGuncelle(KategoriBase):
    ad: str | None = None

class KategoriSema(TemelSema, KategoriBase):
    pass

# --- KİTAP ---
class KitapBase(BaseModel):
    ad: str = Field(min_length=2, max_length=150)
    sayfa_sayisi: int = Field(gt=0)
    musait_mi: bool = True
    yazar_id: UUID
    yayinevi_id: UUID
    kategori_id: UUID

class KitapOlustur(KitapBase):
    pass

class KitapGuncelle(BaseModel):
    ad: str | None = None
    sayfa_sayisi: int | None = None
    musait_mi: bool | None = None
    yazar_id: UUID | None = None
    yayinevi_id: UUID | None = None
    kategori_id: UUID | None = None

class KitapSema(TemelSema, KitapBase):
    yazar: YazarSema | None = None
    yayinevi: YayineviSema | None = None
    kategori: KategoriSema | None = None

# --- ÖDÜNÇ ---
class OduncBase(BaseModel):
    kitap_id: UUID
    uye_id: UUID 
    verilis_tarihi: date | None = None
    iade_tarihi: date | None = None

class OduncOlustur(OduncBase):
    pass

class OduncIade(BaseModel):
    iade_tarihi: date | None = None

class OduncSema(TemelSema, OduncBase):
    pass

class SilmeSonucu(BaseModel):
    islem_basarili: bool
    mesaj: str
    

# --- ÜYE ---
class UyeBase(BaseModel):
    ad: str = Field(min_length=2, max_length=50)
    soyad: str = Field(min_length=2, max_length=50)

class UyeOlustur(UyeBase):
    pass

class UyeSema(TemelSema, UyeBase):
    pass
