from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
import os
from dotenv import load_dotenv

load_dotenv()

DATEBASE_URL = os.getenv("DATABASE_URL")

#Motor asincrono
engine = create_async_engine(DATEBASE_URL, echo=True)

# Fabrica de sesiones
SessionLocal = async_sessionmaker(
    bind=engine, 
    class_=AsyncSession,
    expire_on_commit=False
)

# Base para los modelos 
class Base(DeclarativeBase):
    pass

# funcion util para obetener la DB  en las rutas(Dependency Injection)
async def get_db():
    async with SessionLocal() as session:
        yield session