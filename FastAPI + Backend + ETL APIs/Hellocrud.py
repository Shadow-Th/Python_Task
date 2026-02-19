from fastapi import FastAPI, HTTPException, Depends, UploadFile, File, Form
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship, Session
from pydantic import BaseModel
import urllib, io
import pandas as pd
from typing import List
 
params = urllib.parse.quote_plus(
    r'DRIVER={ODBC Driver 17 for SQL Server};'
    r'SERVER=KNIGHT\SQLEXPRESS;'
    r'DATABASE=InventoryDB;'
    r'Trusted_Connection=yes;')

engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}")
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    user_id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True)
    role = Column(String(50))
    products = relationship("Product", back_populates="owner")

class Product(Base):
    __tablename__ = "products"
    product_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    price = Column(Float)
    quantity = Column(Integer)
    user_id = Column(Integer, ForeignKey("users.user_id"))
    owner = relationship("User", back_populates="products")

Base.metadata.create_all(bind=engine)

class ProductUpdate(BaseModel):
    name: str | None = None
    price: float | None = None
    quantity: int | None = None

class ProductCreate(BaseModel):
    name: str
    price: float
    quantity: int
    user_id: int

class UserCreate(BaseModel):
    username: str
    role: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

app = FastAPI()

@app.get("/")
def read():
    return {"Hello World"}

@app.post("/analytics/process-csv")
async def process_csv_data(target_columns: List[str] = Form(...), file: UploadFile = File(...)):
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="Only CSV files are allowed")
    try:
        contents = await file.read()
        df = pd.read_csv(io.BytesIO(contents))
        existing_cols = [col for col in target_columns if col in df.columns]
        if not existing_cols:
            return {"error": "Not found"}
        analytics_summary = df[existing_cols].describe(include='all').to_dict()
        return {
            "filename": file.filename,
            "columns_processed": existing_cols,
            "rows_count": len(df),
            "analytics": analytics_summary}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing file: {str(e)}")

@app.post("/user/")
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    new_user = User(username=user.username, role=user.role)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.post("/product/")
def add_product(product: ProductCreate, db: Session = Depends(get_db)):
    new_product = Product(
        name=product.name,
        price=product.price,
        quantity=product.quantity,
        user_id=product.user_id )
    db.add(new_product)
    db.commit()
    db.refresh(new_product) 
    return new_product

@app.patch("/product/{product_id}")
def patch_item(product_id: int, product_data: ProductUpdate, db: Session = Depends(get_db)):
    db_product = db.query(Product).filter(Product.product_id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    update_dict = product_data.dict(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(db_product, key, value)
    db.commit() 
    db.refresh(db_product)
    return {"message": "Update successful", "product": db_product}

@app.delete("/product/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    db_product = db.query(Product).filter(Product.product_id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    db.delete(db_product)
    db.commit()  
    return {"message": f"Product {product_id} deleted"}