import logging, urllib, io, jwt
from typing import List
import pandas as pd
from fastapi import FastAPI, HTTPException, Depends, UploadFile, File, Request
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship, Session
from pydantic import BaseModel
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

SECRET_KEY = "XbR0GhYuwdw3YGd04YcNSDzqpbFyiTdxMR4KglPEgDp" 
ALGORITHM = "HS256"
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="v1/login")
    
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[logging.FileHandler("api_log.log"), logging.StreamHandler()])
logger = logging.getLogger("InventoryAPI")

limiter = Limiter(key_func=get_remote_address)
app = FastAPI(title="Inventory System V1")
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

params = urllib.parse.quote_plus(
    r'DRIVER={ODBC Driver 17 for SQL Server};'
    r'SERVER=KNIGHT\SQLEXPRESS;'
    r'DATABASE=InventoryDB;'
    r'Trusted_Connection=yes;')

engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}")
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
pwd_context = CryptContext(schemes=["bcrypt"])

class User(Base):
    __tablename__ = "users"
    user_id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True)
    password = Column(String(255))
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

class UserCreate(BaseModel):
    username: str
    role: str
    password: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        user = db.query(User).filter(User.username == username).first()
        if not user:
            raise Exception
        return user
    except:
        raise HTTPException(status_code=401, detail="Invalid token")


@app.get("/")
def read():
    return {"Hello World"}

@app.get("/v1/")
def read_root():
    return {"version": "1.0", "status": "active"}

@app.post("/v1/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == form_data.username).first()
    if not user or not verify_password(form_data.password, user.password):
        raise HTTPException(status_code=400, detail="Wrong username or password")
    token = jwt.encode({"sub": user.username}, SECRET_KEY, algorithm=ALGORITHM)
    return {"access_token": token, "token_type": "bearer"}

@app.post("/v1/analytics/bulk-import")
@limiter.limit("5/minute") 
async def bulk_import_products(file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not file.filename.endswith('.csv'):
        logger.warning(f"Failed upload attempt: {file.filename} is not a CSV.")
        raise HTTPException(status_code=400, detail="Please upload a CSV file.")
    try:
        contents = await file.read()
        df = pd.read_csv(io.BytesIO(contents))
        required = ["name", "price", "quantity", "user_id"]
        if not all(col in df.columns for col in required):
            raise HTTPException(status_code=400, detail=f"CSV must contain: {required}")
        df['stock_value'] = df['price'] * df['quantity']
        total_portfolio_value = df['stock_value'].sum()
        new_products = [Product(**row) for row in df.to_dict('records')]
        db.add_all(new_products) 
        db.commit()
        logger.info(f"ETL Success: {len(new_products)} items imported.")
        return {
            "status": "ETL Success",
            "kpi_metrics": {
                "total_inventory_value": round(total_portfolio_value, 2),
                "total_units_stocked": int(df['quantity'].sum())}}
    except Exception as e:
        db.rollback()
        logger.error(f"ETL Failure: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal ETL Error")

@app.post("/v1/user/")
@limiter.limit("10/minute")
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.username == user.username).first()
    if existing_user:
        logger.warning(f"Signup failed: {user.username} already exists")
        raise HTTPException(status_code=400, detail="Username already exists")
    try:
        hashed_pwd = hash_password(user.password)
        new_user = User(username=user.username, role=user.role, password=hashed_pwd)
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        logger.info(f"New user created: {user.username}")
        return {
            "user_id": new_user.user_id,
            "username": new_user.username,
            "role": new_user.role,
            "message": "User created successfully"}
    except Exception as e:
        db.rollback()
        logger.error(f"Database error: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")
    
@app.post("/v1/product/")
def add_product(product: ProductCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    new_product = Product(**product.dict(), user_id=user.user_id)
    db.add(new_product)
    db.commit()
    return {"message": "Product added by " + user.username}

@app.patch("/v1/product/{product_id}")
def patch_item(product_id: int, product_data: ProductUpdate, db: Session = Depends(get_db)):
    db_product = db.query(Product).filter(Product.product_id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    update_dict = product_data.dict(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(db_product, key, value)
    db.commit()
    logger.info(f"Product {product_id} updated.")
    return {"message": "Update successful"}


@app.delete("/v1/product/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    db_product = db.query(Product).filter(Product.product_id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    db.delete(db_product)
    db.commit()
    logger.info(f"Product {product_id} deleted.")
    return {"message": f"Product {product_id} deleted"}



