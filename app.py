from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from models import db, User

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///ecommerce.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Import and register blueprints
from auth import auth as auth_blueprint
from main import main as main_blueprint
app.register_blueprint(auth_blueprint)
app.register_blueprint(main_blueprint)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        from models import Product
        if not Product.query.first():
            p1 = Product(name='Laptop', description='High performance laptop', price=999.99)
            p2 = Product(name='Smartphone', description='Latest smartphone', price=699.99)
            p3 = Product(name='Headphones', description='Noise cancelling headphones', price=199.99)
            db.session.add_all([p1, p2, p3])
            db.session.commit()
    app.run(debug=True)
