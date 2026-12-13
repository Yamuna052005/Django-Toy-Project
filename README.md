# Popbox | Django Toy Store

[Live demo](https://popbox-yamuna.onrender.com/) · [GitHub repository](https://github.com/Yamuna052005/Django-Toy-Project)

Popbox is a Django e-commerce application where customers can shop for toys and staff can manage inventory. Both roles use the same login page. Django checks permissions on the server before allowing changes to the catalogue.

## Features

| Role | What you can do |
| --- | --- |
| Guest | Search by toy name or category, view product details and add items to the cart |
| Customer | Register, sign in, adjust quantities, remove items, place cash-on-delivery orders and view personal order history |
| Admin (staff) | Add toys, update descriptions, prices, images and stock, and delete products after confirmation |

## Try the live demo

1. **Customer** — Select **Register** and sign in. Add a toy to your cart, enter a sample address and place an order. Open **My orders** to check the total and purchased items.
2. **Admin** — Sign out and select **Login**. Use the staff credentials shared privately by the project owner. Open **Manage toys**, create a test product, update its price or stock and delete only that test product.

Public registration creates customer accounts only. The demo records orders without processing payments or arranging deliveries. The first visit after inactivity may take about a minute.

## Tech stack

| Component | Technologies |
| --- | --- |
| Frontend | HTML, CSS, Django Templates |
| Backend | Python 3.12, Django 5.2, Django REST Framework |
| Authentication | Simple JWT, access and refresh tokens |
| Database | SQLite locally, PostgreSQL on Render |
| Deployment | Render, Gunicorn, WhiteNoise |

## Run locally on Windows

Install Python 3.12 and Git. In Command Prompt, clone the repository and enter the project folder.

```bat
git clone https://github.com/Yamuna052005/Django-Toy-Project.git
cd Django-Toy-Project
```

If you downloaded the ZIP, start in the extracted folder containing `manage.py` and skip the clone step.

```bat
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py loaddata sample_toys
python manage.py createsuperuser
python manage.py runserver
```

Open [the local store](http://127.0.0.1:8000/). Sign in with your local superuser account to manage toys.

> Load `sample_toys` only once on a fresh database. Running it again can overwrite changes to the eight sample products.

## Project structure

| File or folder | Purpose |
| --- | --- |
| [myproject/settings.py](myproject/settings.py) | Database, authentication and static file settings |
| [toys/models.py](toys/models.py) | Toy, Order and OrderItem models |
| [toys/views.py](toys/views.py) | Class-based views for product CRUD, shopping and checkout |
| [toys/urls.py](toys/urls.py) | Storefront and API routes |
| [toys/forms.py](toys/forms.py) | Registration, product and address forms |
| [toys/serializers.py](toys/serializers.py) | API validation, price calculations and stock updates |
| [toys/authentication.py](toys/authentication.py) | Storefront token validation and renewal |
| [toys/permissions.py](toys/permissions.py) | Staff permissions for catalogue changes |
| [Templates](toys/templates/toys/) | Storefront, inventory, account, cart and order pages |
| [Stylesheet](toys/static/toys/style.css) | Responsive layout and styling |
| [render.yaml](render.yaml) | Render service and database configuration |

## REST API

Use the live demo URL or your local server as the base URL. Send JSON request bodies. For protected endpoints, include `Authorization: Bearer <access_token>`.

| Method | Endpoint | Purpose |
| --- | --- | --- |
| POST | `/api/register/` | Register a customer |
| POST | `/api/login/` | Obtain access and refresh tokens |
| POST | `/api/refresh/` | Renew the access token |
| POST | `/api/logout/` | Blacklist the refresh token |
| GET | `/api/toys/` | List all toys |
| GET | `/api/toys/{id}/` | View one toy |
| POST | `/api/toys/` | Add a toy as staff |
| PUT, PATCH | `/api/toys/{id}/` | Replace or update a toy as staff |
| DELETE | `/api/toys/{id}/` | Delete a toy as staff |
| GET | `/api/orders/` | View your orders |
| POST | `/api/orders/` | Place an order |

### Example order

Send a POST request to `/api/orders/` with an available toy ID.

```json
{
  "address": "12 Example Road, Hyderabad",
  "items": [
    { "toy": 1, "quantity": 2 }
  ]
}
```

The server calculates the total using current database prices. If any item has insufficient stock, Django rolls back the entire order. Each order line keeps the original toy name and purchase price even if staff later edit or delete the product.

## Tests

```bat
python manage.py test
```

The [test suite](toys/tests.py) covers role permissions, product CRUD, registration, JWT renewal, logout, cart updates, stock rollback and order privacy.

## Author

**Palepogu Yamuna** · [GitHub](https://github.com/Yamuna052005) · [LinkedIn](https://www.linkedin.com/in/palepogu-yamuna-61945430b/) · [Portfolio](https://palepogu-yamuna-portfolio.vercel.app/)
