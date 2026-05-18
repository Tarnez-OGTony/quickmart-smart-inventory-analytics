import random
import uuid

from database import Base
from database import engine
from database import SessionLocal
from models import Product


session = SessionLocal()


# Rebuild database tables to match current models
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)


products_by_category = {
    "Dairy": [
        "Whole Milk",
        "Greek Yogurt",
        "Cheddar Cheese",
        "Salted Butter",
        "Cage-Free Eggs",
        "Sour Cream"
    ],
    "Meat": [
        "Ground Beef",
        "Chicken Breast",
        "Turkey Bacon",
        "Pork Chops",
        "Italian Sausage",
        "Deli Turkey"
    ],
    "Produce": [
        "Bananas",
        "Gala Apples",
        "Roma Tomatoes",
        "Fresh Spinach",
        "Russet Potatoes",
        "Romaine Lettuce"
    ],
    "Bakery": [
        "Wheat Bread",
        "Sourdough Loaf",
        "Bagels",
        "Croissants",
        "Dinner Rolls",
        "Blueberry Muffins"
    ],
    "Beverages": [
        "Orange Juice",
        "Bottled Water",
        "Sparkling Water",
        "Iced Tea",
        "Cola",
        "Coffee Grounds"
    ],
    "Frozen": [
        "Frozen Pizza",
        "Ice Cream",
        "Frozen Vegetables",
        "Frozen Waffles",
        "Chicken Nuggets",
        "Frozen French Fries"
    ],
    "Seafood": [
        "Shrimp",
        "Tilapia",
        "Lobster Tails",
        "Scallops",
        "Trout",
        "Blue Crab",
        "Crawfish",
        "Porgies",
        "Sea Bass",
        "Salmon Fillets"
    ],
    "Kitchen Housewares": [
        "Blender",
        "Chef Knife",
        "Can Opener",
        "Measuring Cups",
        "Dinner Plates",
        "Coffee Mugs",
        "Pot Holders",
        "Cutting Board",
        "Spatula Set",
        "Storage Containers"
    ],
    "Dry Goods": [
        "Rice",
        "Pasta",
        "Flour",
        "Sugar",
        "Saltine Crackers",
        "Ritz Crackers",
        "Oats",
        "Lentils",
        "Cornmeal",
        "Spices",
        "Coffee",
        "Tea"
    ]
}


suppliers_by_category = {
    "Dairy": [
        "Fresh Valley Dairy",
        "DairyBest Foods",
        "Metro Wholesale"
    ],
    "Meat": [
        "Tyson Foods Distribution",
        "Prime Retail Supply",
        "Metro Wholesale"
    ],
    "Produce": [
        "GreenHarvest Produce",
        "Northside Distributors",
        "Metro Wholesale"
    ],
    "Bakery": [
        "Shaunya Baked Goods",
        "Golden Crust Bakery Supply",
        "Prime Retail Supply"
    ],
    "Beverages": [
        "PepsiCo Beverage Supply",
        "Coca-Cola Distribution",
        "QuickStock Inc"
    ],
    "Frozen": [
        "Arctic Foods Distribution",
        "QuickStock Inc",
        "Northside Distributors"
    ],
    "Seafood": [
        "OGTony's Food Emporium"
    ],
    "Kitchen Housewares": [
        "Alex Gonzalez Housewares"
    ],
    "Dry Goods": [
        "Jose Ortiz Dry Goods"
    ]
}


product_count = 0

for category, product_names in products_by_category.items():
    for product_name in product_names:
        product = Product(
            product_uuid=str(uuid.uuid4()),
            product_name=product_name,
            category=category,
            base_sale_rate=random.randint(8, 40),
            weekend_multiplier=round(random.uniform(1.2, 2.5), 2),
            supplier=random.choice(suppliers_by_category[category])
        )

        session.add(product)
        product_count += 1


session.commit()
session.close()

print(f"{product_count} realistic grocery products inserted successfully!")