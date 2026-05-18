from datetime import timedelta
from datetime import date
import random

from database import SessionLocal
from models import Product
from models import Sale


session = SessionLocal()


# Clear previous sales data
session.query(Sale).delete()


products = session.query(Product).all()


start_date = date.today() - timedelta(days=90)


holiday_days = [
    5,
    25,
    50,
    75
]


for day_offset in range(90):

    current_date = start_date + timedelta(days=day_offset)

    day_name = current_date.strftime("%A")

    is_weekend = day_name in ["Saturday", "Sunday"]

    holiday_boost = day_offset in holiday_days

    for product in products:

        base_units = product.base_sale_rate

        if is_weekend:
            base_units *= product.weekend_multiplier

        if holiday_boost:
            base_units *= 1.5

        units_sold = max(
            0,
            int(random.gauss(base_units, 3))
        )

        sale = Sale(
            sales_date=current_date,
            day_of_week=day_name,
            product_id=product.id,
            product_name=product.product_name,
            category=product.category,
            units_sold=units_sold,
            is_weekend=is_weekend,
            holiday_boost_applied=holiday_boost
        )

        session.add(sale)


session.commit()

print("90 days of sales history generated successfully!")