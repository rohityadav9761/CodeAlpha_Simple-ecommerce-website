from app import app, db
from models import Product

with app.app_context():
    print(f"Database URI: {app.config['SQLALCHEMY_DATABASE_URI']}")
    db.create_all()
    
    first_p = Product.query.first()
    print(f"First product check: {first_p}")
    
    if not first_p:
        print("Adding products...")
        p1 = Product(name='Laptop', description='High performance laptop', price=999.99)
        p2 = Product(name='Smartphone', description='Latest smartphone', price=699.99)
        p3 = Product(name='Headphones', description='Noise cancelling headphones', price=199.99)
        db.session.add_all([p1, p2, p3])
        db.session.commit()
        print("Committed products.")
    
    products = Product.query.all()
    print(f"Products in DB: {len(products)}")
    for p in products:
        print(f"- {p.name}: ${p.price}")
