# app/schemas.py
from pydantic import BaseModel
from typing import List, Optional
from datetime import date
from decimal import Decimal
from .models import CustomerType, StatusType, OrderStatus, InvoiceStatus, PaymentMethod

# --- Base Schemas (for creation) ---

class CustomerBase(BaseModel):
    CustomerName: str
    CustomerPhone: Optional[str] = None
    CustomerEmail: Optional[str] = None
    CustomerAddress: Optional[str] = None
    CustomerType: Optional[CustomerType] = None
    Status: Optional[StatusType] = StatusType.Active

class EmployeeBase(BaseModel):
    EmployeeName: str
    EmployeeEmail: Optional[str] = None
    EmployeePhone: Optional[str] = None
    Role: Optional[str] = None

class ProductBase(BaseModel):
    ProductName: str
    UnitPrice: Decimal

class OrderDetailBase(BaseModel):
    ProductID: int
    QuantityDelivered: int
    QuantityReturned: Optional[int] = 0

class OrderBase(BaseModel):
    CustomerID: int
    EmployeeID: int
    OrderDate: date
    DeliveryDate: Optional[date] = None
    OrderStatus: OrderStatus = OrderStatus.Pending

# --- Create Schemas (for receiving data from API) ---

class CustomerCreate(CustomerBase):
    pass

class OrderCreate(OrderBase):
    details: List[OrderDetailBase]


# --- Read Schemas (for sending data from API) ---

class Customer(CustomerBase):
    CustomerID: int

    class Config:
        from_attributes = True

class Employee(EmployeeBase):
    EmployeeID: int

    class Config:
        from_attributes = True

class Product(ProductBase):
    ProductID: int

    class Config:
        from_attributes = True
        
class Order(OrderBase):
    OrderID: int
    
    class Config:
        from_attributes = True