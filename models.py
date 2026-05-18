from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import Boolean

from database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)

    product_name = Column(String, nullable=False)

    category = Column(String, nullable=False)

    quantity = Column(Integer, nullable=False)

    price = Column(Float, nullable=False)

    supplier = Column(String, nullable=False)

    reorder_level = Column(Integer, nullable=False)

    discontinued = Column(Boolean, default=False)