import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shopease.settings')
django.setup()

from django.core.files import File
from django.contrib.auth.models import User
from store.models import Category, Product

# Superuser
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@shopease.com', 'admin123')
    print("Superuser created: admin / admin123")

# Categories
cats = [
    ('Electronics',    'electronics'),
    ('Clothing',       'clothing'),
    ('Books',          'books'),
    ('Home & Kitchen', 'home-kitchen'),
]
cat_objs = {}
for name, slug in cats:
    c, _ = Category.objects.get_or_create(slug=slug, defaults={'name': name})
    cat_objs[slug] = c
    print(f"Category: {name}")

# Products — images are pre-generated in media/products/
products = [
    ('Wireless Earbuds',     'electronics',  1299, 'High quality wireless earbuds with noise cancellation and 24hr battery life.', 20, 'earbuds.jpg'),
    ('Smart Watch',          'electronics',  2499, 'Feature-packed smartwatch with health tracking, GPS and 7-day battery.',       15, 'smartwatch.jpg'),
    ('Bluetooth Speaker',    'electronics',   999, 'Portable waterproof speaker with 360 degree sound and deep bass.',             25, 'speaker.jpg'),
    ('USB-C Hub',            'electronics',   799, '7-in-1 USB-C hub with HDMI, USB 3.0, SD card reader and PD charging.',        30, 'usbhub.jpg'),
    ("Men's T-Shirt",        'clothing',      349, '100% cotton round-neck t-shirt. Available in multiple colors.',                50, 'tshirt.jpg'),
    ("Women's Kurti",        'clothing',      599, 'Elegant printed cotton kurti. Perfect for casual and semi-formal wear.',       40, 'kurti.jpg'),
    ('Denim Jeans',          'clothing',      899, 'Slim-fit stretch denim jeans for all-day comfort and style.',                  35, 'jeans.jpg'),
    ('Cotton Hoodie',        'clothing',      699, 'Warm and cozy fleece-lined hoodie. Unisex design.',                           28, 'hoodie.jpg'),
    ('Python Programming',   'books',         449, 'Complete guide to Python programming for beginners to advanced.',              60, 'python_book.jpg'),
    ('Django Web Dev',       'books',         499, 'Learn Django by building real-world web applications step by step.',           45, 'django_book.jpg'),
    ('Data Science Handbook','books',         599, 'Master data science with Python, Pandas, NumPy and machine learning.',         38, 'datascience_book.jpg'),
    ('Coffee Maker',         'home-kitchen', 1599, 'Automatic drip coffee maker with programmable timer and thermal carafe.',      12, 'coffeemaker.jpg'),
    ('Non-stick Pan Set',    'home-kitchen', 1199, 'Set of 3 granite-coated non-stick pans. Dishwasher safe.',                    20, 'panset.jpg'),
    ('Air Purifier',         'home-kitchen', 3499, 'HEPA air purifier for rooms up to 400 sq ft. Removes 99.97% pollutants.',      8, 'airpurifier.jpg'),
]

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

for name, cat_slug, price, desc, stock, img_filename in products:
    p, created = Product.objects.get_or_create(
        name=name,
        defaults={
            'category': cat_objs[cat_slug],
            'price': price,
            'description': desc,
            'stock': stock,
            'available': True,
        }
    )
    if not p.image:
        img_path = os.path.join(BASE_DIR, 'media', 'products', img_filename)
        if os.path.exists(img_path):
            with open(img_path, 'rb') as f:
                p.image.save(img_filename, File(f), save=True)
            print(f"Image set for: {name}")
        else:
            print(f"Warning: image not found for {name} ({img_path})")
    elif created:
        print(f"Product created: {name} - Rs.{price}")

print("\nSeed data loaded successfully!")
print("Admin: http://127.0.0.1:8000/admin/ (admin / admin123)")
print("Site:  http://127.0.0.1:8000/")