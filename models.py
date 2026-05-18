from sqlalchemy import Boolean
from sqlalchemy import Column
from sqlalchemy import Date
from sqlalchemy import Float
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy.orm import relationship

from database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    product_uuid = Column(String, nullable=False, unique=True)
    product_name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    base_sale_rate = Column(Integer, nullable=False)
    weekend_multiplier = Column(Float, nullable=False)
    supplier = Column(String, nullable=False)

    sales = relationship("Sale", back_populates="product")


class Sale(Base):
    __tablename__ = "sales"

    id = Column(Integer, primary_key=True)
    sales_date = Column(Date, nullable=False)
    day_of_week = Column(String, nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    product_name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    units_sold = Column(Integer, nullable=False)
    is_weekend = Column(Boolean, nullable=False)
    holiday_boost_applied = Column(Boolean, nullable=False)

    product = relationship("Product", back_populates="sales")