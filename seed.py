from database import engine
from database import Base

from models import Product


Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")