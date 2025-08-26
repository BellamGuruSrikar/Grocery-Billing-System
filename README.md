# Grocery Billing System 🛒  

A full-stack **Billing & Inventory Management System** built with **Django**.  
This project allows shopkeepers/admins to manage products, categories, and customer purchases efficiently while generating bills in real time.

---

## 🚀 Features
- ✅ User Authentication (Sign Up / Login)
- ✅ Product Catalog (Fruits, Vegetables, Dairy, Staples, Essentials, etc.)
- ✅ Category-wise Product Browsing
- ✅ Dynamic Shopping Cart
- ✅ Quantity Selection & Validation
- ✅ Real-time Billing Calculation
- ✅ Admin Panel for Product/Inventory Management
- ✅ CRUD Operations on Products & Categories

---

## 🛠️ Tech Stack
- **Backend**: Django (Python)
- **Frontend**: HTML, CSS, JavaScript (with Bootstrap / React if used)
- **Database**: SQLite (default), extendable to PostgreSQL/MySQL
- **Version Control**: Git & GitHub
- **Deployment**: Heroku / PythonAnywhere / Vercel (for static frontend + API backend)

---

## 📂 Project Structure

roject_root/
│── manage.py # Django entry point
│── requirements.txt # Dependencies
│── db.sqlite3 # Database (SQLite)
│── README.md # Project documentation
│
├── mktapp/ # Main app (products, cart, billing)
│ ├── models.py # Product, CartItem, Useradd, Contact models
│ ├── views.py # Core business logic
│ ├── urls.py # Routes for app
│ ├── templates/ # HTML templates (UI)
│ └── static/ # App-level static files
│
├── webmkt/ # Project configuration
│ ├── settings.py # Project settings
│ ├── urls.py # Root URLs
│ ├── wsgi.py # WSGI for deployment
│ └── asgi.py # ASGI for async
│
├── assets/ # Admin/static assets
└── static/ # Project-wide static files

---

## ⚡ Installation & Setup

Follow these steps to run the project locally:

```bash
# Clone repo
git clone https://github.com/your-username/grocery-billing-system.git
cd grocery-billing-system

# Create virtual environment
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run server
python manage.py runserver

