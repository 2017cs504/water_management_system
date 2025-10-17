# app/crud.py
from sqlalchemy.orm import Session
from . import models, schemas

# --- Customer CRUD ---

def get_customer(db: Session, customer_id: int):
    """
    Retrieves a single customer by their ID.
    """
    return db.query(models.Customer).filter(models.Customer.CustomerID == customer_id).first()

def get_customer_by_email(db: Session, email: str):
    """
    Retrieves a single customer by their email address.
    """
    return db.query(models.Customer).filter(models.Customer.CustomerEmail == email).first()

def get_customers(db: Session, skip: int = 0, limit: int = 100):
    """
    Retrieves a list of all customers with pagination.
    """
    return db.query(models.Customer).offset(skip).limit(limit).all()

def create_customer(db: Session, customer: schemas.CustomerCreate):
    """
    Creates a new customer after checking for duplicate emails.
    """
    # Check if a customer with this email already exists
    db_customer = get_customer_by_email(db, email=customer.CustomerEmail)
    if db_customer:
        # If found, return None to indicate a duplicate
        return None 
    
    # If no duplicate, create the new customer
    db_customer = models.Customer(**customer.dict())
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    return db_customer

# --- Product CRUD ---

def get_products(db: Session, skip: int = 0, limit: int = 100):
    """
    Retrieves a list of all products.
    """
    return db.query(models.Product).offset(skip).limit(limit).all()

# --- Employee CRUD ---

def get_employees(db: Session, skip: int = 0, limit: int = 100):
    """
    Retrieves a list of all employees.
    """
    return db.query(models.Employee).offset(skip).limit(limit).all()

# --- Order CRUD ---

def create_order(db: Session, order: schemas.OrderCreate):
    """
    Creates a new order and its associated details.
    """
    db_order = models.Order(
        CustomerID=order.CustomerID,
        EmployeeID=order.EmployeeID,
        OrderDate=order.OrderDate,
        DeliveryDate=order.DeliveryDate,
        OrderStatus=order.OrderStatus
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)

    # Create the order detail records
    for detail in order.details:
        db_order_detail = models.OrderDetail(
            OrderID=db_order.OrderID,
            ProductID=detail.ProductID,
            QuantityDelivered=detail.QuantityDelivered,
            QuantityReturned=detail.QuantityReturned
        )
        db.add(db_order_detail)
    db.commit()
    return db_order

def get_orders(db: Session, skip: int = 0, limit: int = 100):
    """
    Retrieves a list of all orders.
    """
    return db.query(models.Order).offset(skip).limit(limit).all()