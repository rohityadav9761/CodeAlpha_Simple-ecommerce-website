from flask import Blueprint, render_template, url_for, flash, redirect, session, request
from models import Product, Order, db
from flask_login import current_user, login_required

main = Blueprint('main', __name__)

@main.route("/")
@main.route("/home")
def index():
    products = Product.query.all()
    return render_template('index.html', products=products)

@main.route("/product/<int:product_id>")
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template('product_detail.html', product=product)

@main.route("/add_to_cart/<int:product_id>")
def add_to_cart(product_id):
    if 'cart' not in session:
        session['cart'] = []
    
    session['cart'].append(product_id)
    session.modified = True
    flash('Product added to cart!', 'success')
    return redirect(url_for('main.index'))

@main.route("/cart")
def cart():
    if 'cart' not in session or not session['cart']:
        return render_template('cart.html', display_cart=[], total=0)
    
    display_cart = []
    total = 0
    for item_id in session['cart']:
        product = Product.query.get(item_id)
        if product:
            display_cart.append(product)
            total += product.price
            
    return render_template('cart.html', display_cart=display_cart, total=total)

@main.route("/checkout")
@login_required
def checkout():
    if 'cart' not in session or not session['cart']:
        flash('Your cart is empty!', 'warning')
        return redirect(url_for('main.index'))
    
    for item_id in session['cart']:
        order = Order(user_id=current_user.id, product_id=item_id)
        db.session.add(order)
    
    db.session.commit()
    session.pop('cart', None)
    flash('Order placed successfully!', 'success')
    return redirect(url_for('main.index'))
