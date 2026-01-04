# CodeAlpha_Simple-ecommerce-website


## 📌 Project Overview
This is a **basic e-commerce web application** that allows users to browse products, view product details, add items to a shopping cart, and place orders.  
The project is built using **HTML, CSS, and JavaScript for the frontend**, and **Django (Python) or Express.js (Node.js)** for the backend.  
It includes **user authentication, order processing, and database integration**.

---

## ✨ Features
- User Registration & Login
- Product Listing Page
- Product Details Page
- Shopping Cart Functionality
- Order Placement & Processing
- Secure Authentication
- Database Storage for Users, Products & Orders

---

## 🛠️ Tech Stack

### Frontend
- HTML
- CSS
- JavaScript

### Backend (Choose One)
- **Django (Python)**  
  OR  
- **Express.js (Node.js)**

### Database
- SQLite / MySQL / PostgreSQL / MongoDB (based on backend choice)

---

## 📂 Project Structure

### For Django


### For Express.js
ecommerce/
│── ecommerce/
│── store/
│── users/
│── templates/
│── static/
│── db.sqlite3
│── manage.py

ecommerce/
│── models/
│── routes/
│── controllers/
│── views/
│── public/
│── app.js
│── package.json


🌐 Frontend Usage

Open the website in browser

Register or Login

Browse products

View product details

Add products to cart

Place an order

🗄️ Database Design
User Table

id

name

email

password

Product Table

id

product_name

price

description

image

Order Table

id

user_id

total_price

order_date

order_status
