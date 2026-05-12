# ShopEase - Django E-Commerce Project

A complete e-commerce web application built with Django and Bootstrap 5.

## Features
- Product listing with search & category filter
- Product detail page with related products
- Shopping cart (session-based, no login needed)
- User registration & login
- Checkout with delivery form
- Order history & order detail page
- Django Admin panel for managing products/orders

## Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run migrations
```bash
python manage.py migrate
```

### 3. Load sample data (optional)
```bash
python seed_data.py
```
This creates:
- Admin user: `admin` / `admin123`
- 4 categories (Electronics, Clothing, Books, Home & Kitchen)
- 14 sample products

### 4. Start server
```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000/

## Project Structure
```
shopease/
├── shopease/           # Project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── store/              # Main app
│   ├── models.py       # Category, Product, Order, OrderItem
│   ├── views.py        # All views
│   ├── urls.py         # URL patterns
│   ├── forms.py        # CheckoutForm, RegisterForm
│   ├── admin.py        # Admin config
│   └── context_processors.py
├── templates/
│   ├── store/          # All HTML templates
│   └── registration/   # Login template
├── static/             # CSS, JS, images
├── media/              # Uploaded product images
├── seed_data.py        # Sample data loader
├── requirements.txt
└── manage.py
```

## Admin Panel
URL: http://127.0.0.1:8000/admin/
- Username: `admin`
- Password: `admin123`

Manage products, categories, and orders from the admin panel.
