import os
import urllib
from typing import List, Optional
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel, Field

DB_SERVER = os.getenv("DB_SERVER", "localhost")
DB_NAME = os.getenv("DB_NAME", "InventoryDB")
DB_USER = os.getenv("DB_USER", "sa")
DB_PASS = os.getenv("DB_PASS", "YourStrong@Passw0rd")

params = urllib.parse.quote_plus(
    f"DRIVER={{ODBC Driver 18 for SQL Server}};"
    f"SERVER={DB_SERVER};"
    f"DATABASE={DB_NAME};"
    f"UID={DB_USER};"
    f"PWD={DB_PASS};"
    f"Encrypt=yes;TrustServerCertificate=yes;"
)
SQLALCHEMY_DATABASE_URL = f"mssql+pyodbc:///?odbc_connect={params}"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class ProductDB(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    sku = Column(String(50), unique=True, index=True)
    price = Column(Float)
    stock = Column(Integer)

Base.metadata.create_all(bind=engine)

class ProductBase(BaseModel):
    name: str = Field(..., min_length=2)
    sku: str = Field(..., pattern=r"^[A-Z]{3}-\d{3}$")
    price: float = Field(..., gt=0)
    stock: int = Field(..., ge=0)

class ProductResponse(ProductBase):
    id: int
    class Config:
        from_attributes = True

app = FastAPI(title="MSSQL Inventory System")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/products", response_model=List[ProductResponse])
def list_products(db: Session = Depends(get_db)):
    return db.query(ProductDB).all()

@app.post("/products", response_model=ProductResponse, status_code=201)
def add_product(product: ProductBase, db: Session = Depends(get_db)):
    if db.query(ProductDB).filter(ProductDB.sku == product.sku).first():
        raise HTTPException(status_code=400, detail="SKU already exists")
    
    db_item = ProductDB(**product.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item