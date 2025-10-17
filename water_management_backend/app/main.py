# app/main.py
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from . import crud, models, schemas
from .database import engine, get_db
from fastapi.middleware.cors import CORSMiddleware

# This line creates the database tables based on your SQLAlchemy models
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Water Management System API")

# Define the list of allowed origins for CORS
origins = [
    "http://localhost:3000",  # React default port
    "http://localhost",
]

# Configure CORS Middleware correctly
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods (GET, POST, etc.)
    allow_headers=["*"],  # Allows all headers
)

# --- Customer Endpoints ---

@app.post("/customers/", response_model=schemas.Customer, tags=["Customers"])
def create_customer(customer: schemas.CustomerCreate, db: Session = Depends(get_db)):
    """
    Create a new customer, with duplicate email handling.
    """
    # FIX: Changed parameter name from 'customers' to 'customer'
    db_customer = crud.create_customer(db=db, customer=customer)
    if db_customer is None:
        raise HTTPException(
            status_code=400, 
            detail="A customer with this email already exists."
        )
    return db_customer

@app.get("/customers/", response_model=List[schemas.Customer], tags=["Customers"])
def read_customers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Retrieve all customers.
    """
    # FIX: Changed get_customer to get_customers
    customers = crud.get_customers(db, skip=skip, limit=limit)
    return customers

@app.get("/customers/{customer_id}", response_model=schemas.Customer, tags=["Customers"])
def read_customer(customer_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a single customer by ID.
    """
    db_customer = crud.get_customer(db, customer_id=customer_id)
    if db_customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return db_customer

# --- Product Endpoints ---

@app.get("/products/", response_model=List[schemas.Product], tags=["Products"])
def read_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Retrieve all products.
    """
    products = crud.get_products(db, skip=skip, limit=limit)
    return products

# --- Employee Endpoints ---

@app.get("/employees/", response_model=List[schemas.Employee], tags=["Employees"])
def read_employees(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Retrieve all employees.
    """
    employees = crud.get_employees(db, skip=skip, limit=limit)
    return employees

# --- Order Endpoints ---

@app.post("/orders/", response_model=schemas.Order, tags=["Orders"])
def create_order(order: schemas.OrderCreate, db: Session = Depends(get_db)):
    """
    Create a new order with details.
    """
    return crud.create_order(db=db, order=order)

@app.get("/orders/", response_model=List[schemas.Order], tags=["Orders"])
def read_orders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Retrieve all orders.
    """
    orders = crud.get_orders(db, skip=skip, limit=limit)
    return orders