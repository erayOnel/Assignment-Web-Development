from contextlib import asynccontextmanager

import fastapi
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.api_endpoints import api_router
from vt.baglanti import engine
from modeller.temel_model import Temel
from modeller import *

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Temel.metadata.create_all)

    print("Veritabanı tabloları olusturuldu.")

    yield

    print("Uygulama kapatılıyor")

app = FastAPI(
    title="Kütüphane Yönetim Sistemi",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"]
)

app.include_router(api_router)

@app.get("/")
async def root():
    return {"mesaj": "Kütühane sistemi back-end çalışıyor"}
