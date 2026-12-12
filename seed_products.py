from app import create_app, db
from app.models import Product, ProductImage

app = create_app()
with app.app_context():
    if Product.query.count() == 0:
        p1 = Product(
            name="Wireless Headphones",
            description="High quality noise‑cancelling wireless headphones",
            price=89.99
        )
        p2 = Product(
            name="Smart Watch",
            description="Fitness tracking smart watch",
            price=149.99
        )
        db.session.add(p1)
        db.session.add(p2)
        db.session.commit()

        # Add 10 images for headphones
        for i in range(1, 11):
            img = ProductImage(
                product_id=p1.id,
                image_filename=f"headphones{i}.jpg",
                is_main=(i == 1)
            )
            db.session.add(img)

        # Add 10 images for smart watch
        for i in range(1, 11):
            img = ProductImage(
                product_id=p2.id,
                image_filename=f"smartwatch{i}.jpg",
                is_main=(i == 1)
            )
            db.session.add(img)

        db.session.commit()
        print("✅ Products + 10 images each added!")
    else:
        print("Products already exist!")
