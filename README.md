# 🧸 Popbox - Django Toy Store

A full-stack e-commerce web application developed using Django, Django REST Framework, Class-Based Views (CBVs), and JWT Authentication. The application provides a common login system with role-based access control for administrators and customers.

## 🌐 Live Demo

- **Live Website:** [Visit Popbox](https://popbox-yamuna.onrender.com/)
- **GitHub Repository:** [Django Toy Project](https://github.com/Yamuna052005/Django-Toy-Project)

## 📌 Project Overview

Popbox is an online toy shopping platform where customers can browse products, manage their shopping cart, and place orders. Administrators can manage products, update inventory, modify prices, and perform CRUD operations through a dedicated inventory dashboard.

Both administrators and customers access the application through the same login page.

## 🚀 Features

### 👤 Customer Features

- User Registration and Login
- JWT Authentication
- Browse Available Toys
- Search Products by Name and Category
- View Product Details
- Add Products to Shopping Cart
- Increase and Decrease Product Quantities
- Remove Products from Cart
- Automatic Price Calculation
- Place Orders
- Cash on Delivery
- View Personal Order History
- Logout Functionality

### 🛠️ Admin Features

- Admin Login
- Dedicated Product Management Dashboard
- Add New Products
- View All Products
- Edit Product Details
- Update Product Prices
- Manage Stock Availability
- Delete Products with Confirmation
- Role-Based Access Control

## 💻 Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Django | Backend Development |
| Django REST Framework | REST API Development |
| Simple JWT | Authentication |
| HTML5 | Frontend Structure |
| CSS3 | Responsive Styling |
| Django Templates | Dynamic Content Rendering |
| SQLite | Local Database |
| PostgreSQL | Production Database |
| Gunicorn | Application Server |
| WhiteNoise | Static File Management |
| Render | Deployment |
| Git & GitHub | Version Control |

## 🔐 Authentication and Authorization

The application implements JWT authentication and role-based authorization to control access to different features.

- **Access Token** - Authenticates user requests.
- **Refresh Token** - Generates a new access token when the existing token expires.
- **Token Blacklisting** - Prevents refresh token reuse after logout.
- **Custom Permissions** - Restricts product management operations to administrators.
- **Role-Based Access Control** - Determines available features based on user permissions.

### Access Permissions

| Functionality | Guest | Customer | Admin |
|---------------|:-----:|:--------:|:-----:|
| View Products | ✅ | ✅ | ✅ |
| Search Products | ✅ | ✅ | ✅ |
| View Product Details | ✅ | ✅ | ✅ |
| Add to Cart | ✅ | ✅ | ✅ |
| Place Orders | ❌ | ✅ | ✅ |
| View Personal Orders | ❌ | ✅ | ✅ |
| Add Products | ❌ | ❌ | ✅ |
| Edit Products | ❌ | ❌ | ✅ |
| Update Stock | ❌ | ❌ | ✅ |
| Delete Products | ❌ | ❌ | ✅ |
| Manage Toys Dashboard | ❌ | ❌ | ✅ |

## 📂 Project Structure

```text
Django-Toy-Project/
│
├── myproject/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── toys/
│   ├── fixtures/
│   │   └── sample_toys.json
│   │
│   ├── management/
│   │   └── commands/
│   │       └── create_demo_admin.py
│   │
│   ├── migrations/
│   │
│   ├── static/
│   │   └── toys/
│   │       └── style.css
│   │
│   ├── templates/
│   │   └── toys/
│   │       ├── base.html
│   │       ├── toy_list.html
│   │       ├── toy_detail.html
│   │       ├── add_toy.html
│   │       ├── edit_toy.html
│   │       ├── delete_toy.html
│   │       ├── inventory.html
│   │       ├── login.html
│   │       ├── register.html
│   │       ├── cart.html
│   │       ├── orders.html
│   │       ├── actions.html
│   │       ├── picture.html
│   │       └── error.html
│   │
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── authentication.py
│   ├── forms.py
│   ├── models.py
│   ├── permissions.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── manage.py
├── requirements.txt
├── render.yaml
├── .gitignore
└── README.md
```

## ⚙️ CRUD Operations

The application implements CRUD operations using Django Generic Class-Based Views.

| Operation | Class-Based View | Description |
|-----------|------------------|-------------|
| Create | CreateView | Add a new toy |
| Read | ListView | Display all toys |
| Read | DetailView | Display individual toy details |
| Update | UpdateView | Modify existing toy details |
| Delete | DeleteView | Remove a toy |

## 🗄️ Database Models

### Toy Model

| Field | Data Type |
|-------|-----------|
| id | BigAutoField |
| name | CharField |
| category | CharField |
| description | TextField |
| price | DecimalField |
| stock | PositiveIntegerField |
| image | URLField |

### Order Model

| Field | Data Type |
|-------|-----------|
| user | ForeignKey |
| address | CharField |
| total | DecimalField |
| created | DateTimeField |

### OrderItem Model

| Field | Data Type |
|-------|-----------|
| order | ForeignKey |
| toy | ForeignKey |
| name | CharField |
| price | DecimalField |
| quantity | PositiveIntegerField |

Django's built-in User model is used for user authentication and account management.

## 📥 Installation and Setup

### Prerequisites

- Python 3.12
- Git
- pip
- VS Code or any preferred IDE

### Step 1: Clone the Repository

```bash
git clone https://github.com/Yamuna052005/Django-Toy-Project.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Django-Toy-Project
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Apply Database Migrations

```bash
python manage.py migrate
```

### Step 7: Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### Step 8: Load Sample Products

```bash
python manage.py loaddata sample_toys
```

Run this command only once on a fresh database.

### Step 9: Create an Administrator

```bash
python manage.py createsuperuser
```

### Step 10: Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser.

http://127.0.0.1:8000/

## 🌍 REST API Endpoints

### Authentication APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/register/` | Register a new user |
| POST | `/api/login/` | Generate JWT tokens |
| POST | `/api/refresh/` | Refresh access token |
| POST | `/api/logout/` | Blacklist refresh token |

### Product APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/toys/` | Retrieve all products |
| GET | `/api/toys/{id}/` | Retrieve individual product |
| POST | `/api/toys/` | Create a new product |
| PUT | `/api/toys/{id}/` | Update product details |
| PATCH | `/api/toys/{id}/` | Partially update product |
| DELETE | `/api/toys/{id}/` | Delete product |

### Order APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/orders/` | Retrieve personal order history |
| POST | `/api/orders/` | Place a new order |

## 🛒 Order Management

- Calculates order totals using database prices.
- Validates available stock before checkout.
- Automatically reduces inventory after successful orders.
- Prevents purchases that exceed available stock.
- Uses atomic database transactions to prevent incomplete orders.
- Preserves product names and purchase prices in order history.
- Restricts customers to their own order details.

## 🧪 Testing

Run the following command to execute automated test cases.

```bash
python manage.py test
```

The application includes 11 automated tests covering:

- User Registration
- JWT Authentication
- Admin CRUD Operations
- Customer Access Restrictions
- Inventory Dashboard Permissions
- Token Refresh and Logout
- Shopping Cart Management
- REST API Permissions
- Order Placement
- Stock Validation
- Order Privacy

## ☁️ Deployment

The application is deployed on Render using:

- PostgreSQL Database
- Gunicorn Application Server
- WhiteNoise Static File Management
- Environment Variables
- GitHub Integration
- HTTPS

### Live Application

[https://popbox-yamuna.onrender.com/](https://popbox-yamuna.onrender.com/)

> The application is hosted on Render's free tier. Please allow approximately 60 seconds for the initial loading after a period of inactivity.

## 📚 Concepts Implemented

- Django MVT Architecture
- Object-Oriented Programming
- Class-Based Views
- CRUD Operations
- Django ORM
- Database Relationships
- Django Forms and ModelForms
- Django REST Framework
- Serializers
- JWT Authentication
- Role-Based Authorization
- Custom Permissions
- Template Inheritance
- URL Routing
- Database Transactions
- Automated Testing
- Cloud Deployment

## 🔮 Future Enhancements

- Online Payment Gateway Integration
- Product Ratings and Reviews
- Wishlist Functionality
- Email Verification
- Password Reset Functionality
- Order Tracking
- Product Image Uploads
- Advanced Product Filtering
- Sales Analytics Dashboard

## 👩‍💻 Author

### Palepogu Yamuna

Python Full-Stack Developer | MERN Stack | AI/ML Enthusiast

- [GitHub](https://github.com/Yamuna052005)
- [LinkedIn](https://www.linkedin.com/in/palepogu-yamuna-61945430b/)
- [Portfolio](https://palepogu-yamuna-portfolio.vercel.app/)
- [LeetCode](https://leetcode.com/u/BZujnnDGkS/)

---

⭐ If you find this project useful, consider giving it a star!
