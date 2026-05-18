from faker import Faker
import random

from database import SessionLocal
from models import Product


fake = Faker()

session = SessionLocal()


# Optional: clear existing records first
session.query(Product).delete()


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
        product_name=fake.word().title(),
        category=random.choice(categories),
        quantity=random.randint(0, 200),
        price=round(random.uniform(5.0, 500.0), 2),
        supplier=random.choice(suppliers),
        reorder_level=random.randint(5, 25),
        discontinued=random.choice([True, False])
    )

    session.add(product)


session.commit()

print("100 fake inventory records inserted successfully!")