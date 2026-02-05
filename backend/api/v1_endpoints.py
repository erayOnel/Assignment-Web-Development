from fastapi import APIRouter
from api.yazar_endpoints import router as yazar_router
from api.yayinevi_endpoints import router as yayinevi_router
from api.kategori_endpoints import router as kategori_router
from api.kitap_endpoints import router as kitap_router
from api.odunc_endpoints import router as odunc_router
# Yeni eklenen:
from api.uye_endpoints import router as uye_router

api_v1_router = APIRouter()

api_v1_router.include_router(yazar_router, prefix="/yazar", tags=["Yazarlar"])
api_v1_router.include_router(yayinevi_router, prefix="/yayinevi", tags=["Yayınevleri"])
api_v1_router.include_router(kategori_router, prefix="/kategori", tags=["Kategoriler"])
api_v1_router.include_router(kitap_router, prefix="/kitap", tags=["Kitaplar"])
api_v1_router.include_router(odunc_router, prefix="/odunc", tags=["Ödünç İşlemleri"])
# Yeni eklenen:
api_v1_router.include_router(uye_router, prefix="/uye", tags=["Üyeler"])