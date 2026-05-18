from faker import Faker
import random
import uuid

from database import Base
from database import engine
from database import SessionLocal
from models import Product


fake = Faker()

session = SessionLocal()


# Rebuild database tables to match current models
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)


categories = [
    "Dairy",
    "Meat",
    "Produce",
    "Bakery",
    "Beverages",
    "Frozen"
]

suppliers = [
    "Metro Wholesale",
    "City Supply Co",
    "Northside Distributors",
    "QuickStock Inc",
    "Prime Retail Supply",
    "OGTony Food Emporium",
    "J. Ortiz Dry Goods",
    "Alex G Housewares Inc.",
    "Shaunya Baked Goods"
]


for _ in range(100):

    product = Product(
        product_uuid=str(uuid.uuid4()),
        product_name=fake.word().title(),
        category=random.choice(categories),
        base_sale_rate=random.randint(5, 40),
        weekend_multiplier=round(random.uniform(1.2, 2.5), 2),
        supplier=random.choice(suppliers)
    )

    session.add(product)


session.commit()

print("100 fake products inserted successfully!")