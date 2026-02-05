import os
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://adres_defteri:Deneme123@db:5432/adres_defteri")

engine = create_async_engine(DATABASE_URL, echo=True)

async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

async def get_db():
    async with async_session() as session:
        yield session
        # Veri tabanıyla iletişime geçtiğimiz Session bağlantısının sağlandığı yer
        # Depends veritabanının pratik olmayan manuel işlemlerinden kurtarır


