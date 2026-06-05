from sqlalchemy import Column, Integer, String, Date
from database.database import Base

from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship


class Customer(Base):
    __tablename__ = "customers"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(String)

    email = Column(String)

    company = Column(String)

    lead_stage = Column(String)

    owner_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    owner = relationship(
        "User",
        back_populates="customers"
    )

    notes = relationship(
        "Note",
        back_populates="customer"
    )
    tasks = relationship(
        "Task",
        back_populates="customer"
   ) 

class Note(Base):
    __tablename__ = "notes"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    content = Column(String)

    customer_id = Column(
        Integer,
        ForeignKey("customers.id")
    )

    customer = relationship(
        "Customer",
        back_populates="notes"
    )

class Task(Base):
    __tablename__ = "tasks"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    title = Column(String)

    description = Column(String)

    status = Column(String)

    priority = Column(String)

    customer_id = Column(
        Integer,
        ForeignKey("customers.id")
    )

    due_date = Column(Date)

    customer = relationship(
        "Customer",
        back_populates="tasks"
    )    

class User(Base):
    __tablename__ = "users"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    full_name = Column(String)

    email = Column(
        String,
        unique=True
    )

    hashed_password = Column(String)

    is_active = Column(
        String,
        default="True"
    )    

    customers = relationship(
    "Customer",
    back_populates="owner"
)