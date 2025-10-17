# app/models.py
from sqlalchemy import Column, Integer, String, Date, DECIMAL, ForeignKey, TIMESTAMP, Enum, text
from sqlalchemy.orm import relationship
from .database import Base
import enum

# --- Enum Classes ---

class CustomerType(str, enum.Enum):
    Home = "Home"
    Shop = "Shop"
    Office = "Office"

class StatusType(str, enum.Enum):
    Active = "Active"
    InActive = "InActive"

class OrderStatus(str, enum.Enum):
    Pending = "Pending"
    Delivered = "Delivered"
    Cancelled = "Cancelled"

class InvoiceStatus(str, enum.Enum):
    Paid = "Paid"
    Unpaid = "Unpaid"
    Partially_Paid = "Partially Paid"

class PaymentMethod(str, enum.Enum):
    Cash = "Cash"
    Credit = "Credit"
    Online = "Online"

# --- Model Classes ---

class Customer(Base):
    __tablename__ = "customers"

    CustomerID = Column(Integer, primary_key=True, index=True)
    CustomerName = Column(String, nullable=False)
    CustomerPhone = Column(String, unique=True, index=True)
    CustomerEmail = Column(String, unique=True, index=True)
    CustomerAddress = Column(String)
    CustomerType = Column(Enum(CustomerType))
    Status = Column(Enum(StatusType), default=StatusType.Active)

    # Relationships
    orders = relationship("Order", back_populates="customer")
    invoices = relationship("Invoice", back_populates="customer")

class Employee(Base):
    __tablename__ = "employees"

    EmployeeID = Column(Integer, primary_key=True, index=True)
    EmployeeName = Column(String, nullable=False)
    EmployeeEmail = Column(String, unique=True, index=True)
    EmployeePhone = Column(String, unique=True, index=True)
    Role = Column(String)

    # Relationship
    orders = relationship("Order", back_populates="employee")

class Product(Base):
    __tablename__ = "products"

    ProductID = Column(Integer, primary_key=True, index=True)
    ProductName = Column(String, nullable=False, unique=True)
    UnitPrice = Column(DECIMAL(10, 2), nullable=False)

    # Relationships
    inventory = relationship("Inventory", back_populates="product", uselist=False)
    order_details = relationship("OrderDetail", back_populates="product")

class Inventory(Base):
    __tablename__ = "inventory"

    InventoryID = Column(Integer, primary_key=True, index=True)
    ProductID = Column(Integer, ForeignKey("products.ProductID"))
    QuantityAvailable = Column(Integer, nullable=False)
    LastUpdated = Column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))

    # Relationship
    product = relationship("Product", back_populates="inventory")

class Order(Base):
    __tablename__ = "orders"

    OrderID = Column(Integer, primary_key=True, index=True)
    CustomerID = Column(Integer, ForeignKey("customers.CustomerID"))
    EmployeeID = Column(Integer, ForeignKey("employees.EmployeeID"))
    OrderDate = Column(Date, nullable=False)
    DeliveryDate = Column(Date)
    OrderStatus = Column(Enum(OrderStatus))

    # Relationships
    customer = relationship("Customer", back_populates="orders")
    employee = relationship("Employee", back_populates="orders")
    order_details = relationship("OrderDetail", back_populates="order")
    invoice = relationship("Invoice", uselist=False, back_populates="order")

class OrderDetail(Base):
    __tablename__ = "order_details"

    OrderDetailID = Column(Integer, primary_key=True, index=True)
    OrderID = Column(Integer, ForeignKey("orders.OrderID"))
    ProductID = Column(Integer, ForeignKey("products.ProductID"))
    QuantityDelivered = Column(Integer, nullable=False)
    QuantityReturned = Column(Integer)
    UnitPrice = Column(DECIMAL(10, 2))

    # Relationships
    order = relationship("Order", back_populates="order_details")
    product = relationship("Product", back_populates="order_details")

class Invoice(Base):
    __tablename__ = "invoices"

    InvoiceID = Column(Integer, primary_key=True, index=True)
    OrderID = Column(Integer, ForeignKey("orders.OrderID"))
    CustomerID = Column(Integer, ForeignKey("customers.CustomerID"))
    InvoiceDate = Column(Date, nullable=False)
    TotalAmount = Column(DECIMAL(10, 2), nullable=False)
    DueDate = Column(Date)
    InvoiceStatus = Column(Enum(InvoiceStatus), default=InvoiceStatus.Unpaid)

    # Relationships
    customer = relationship("Customer", back_populates="invoices")
    order = relationship("Order", back_populates="invoice")
    payments = relationship("Payment", back_populates="invoice")

class Payment(Base):
    __tablename__ = "payments"

    PaymentID = Column(Integer, primary_key=True, index=True)
    InvoiceID = Column(Integer, ForeignKey("invoices.InvoiceID"))
    PaymentDate = Column(Date, nullable=False)
    Amount = Column(DECIMAL(10, 2), nullable=False)
    PaymentMethod = Column(Enum(PaymentMethod))

    # Relationship
    invoice = relationship("Invoice", back_populates="payments")