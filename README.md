# Popbox | Django Toy Store

[Open the live store](https://popbox-yamuna.onrender.com/) · [Source code](https://github.com/Yamuna052005/Toy-Store-Django)

Popbox is a Django e-commerce project by [Palepogu Yamuna](https://github.com/Yamuna052005). Both roles use the same homepage and **Login** button. Django checks the account's permissions on each protected request.

| Role | Features |
| --- | --- |
| Guest | Search by name or category, view toy details and build a cart |
| Customer | Register, sign in, change quantities, remove items, place cash-on-delivery orders and view personal order history |
| Admin (staff) | Open **Manage toys**, add products, view stock, edit details and prices, and confirm deletions |

## Try the two roles

1. **Customer** — Select **Register**, create an account and sign in. Add a toy to the cart, enter a sample address and place an order. Check **My orders**.
2. **Admin** — Log out and select **Login**. Use the staff account shared privately by the project owner. Open **Manage toys**, add a test toy, edit its price or stock, then delete that test toy.

Registration creates customer accounts only. Staff credentials are never included in the repository.

## Technology

Python 3.12, Django 5.2, Django REST Framework, Simple JWT, HTML, CSS, SQLite locally and PostgreSQL on Render. Gunicorn serves Django and WhiteNoise serves static files.

## Run locally on Windows

Clone the repository in Command Prompt. If you extracted the ZIP, open its folder containing manage.py and skip these first two commands.

```bat
git clone https://github.com/Yamuna052005/Toy-Store-Django.git
cd Toy-Store-Django
```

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

Open [localhost](http://127.0.0.1:8000/) and use the superuser login for local inventory management. Load the sample data only on a fresh database. Repeating the fixture command can overwrite the eight sample products.

## Project structure

| Location | Purpose |
| --- | --- |
| myproject/settings.py | Database, JWT, static files and deployment settings |
| toys/models.py | Toy, Order and OrderItem |
| toys/views.py and toys/urls.py | Class-based page views, API views and routes |
| toys/forms.py and toys/serializers.py | Form validation, API data and transactional checkout |
| toys/authentication.py and toys/permissions.py | Token verification, refresh and staff permissions |
| toys/templates/toys/ | Separate pages for product CRUD, inventory, login, registration, cart and orders |
| toys/static/toys/style.css | Responsive styling |
| render.yaml | Render service and PostgreSQL configuration |

## API

Use the same site address as the base URL. Send JSON and use the access token as a Bearer token for protected API requests.

| Method | Endpoint | Purpose |
| --- | --- | --- |
| POST | /api/register/ | Create a customer with username, email and password |
| POST | /api/login/ | Obtain access and refresh tokens |
| POST | /api/refresh/ or /api/logout/ | Renew access or blacklist a refresh token |
| GET, POST | /api/toys/ | List toys or create a toy as staff |
| GET, PUT, PATCH, DELETE | /api/toys/{id}/ | View a toy or modify it as staff |
| GET, POST | /api/orders/ | List personal orders or check out |

Checkout calculates prices on the server and rolls back stock changes if an item is unavailable. Order lines preserve the original name and purchase price.

## Tests and deployment

Run `python manage.py test` to check role permissions, CRUD, JWT renewal, logout, cart behavior, stock rollback and order privacy.

Render uses the Blueprint in render.yaml. The live database is separate from local SQLite. The optional instructor setup command runs only when configured with a username and encoded password hash. It never promotes an existing customer.

This is a demonstration store. Checkout records an order without collecting payment or arranging delivery. Sample toys use emoji placeholders. The free hosting service may take a minute to wake up after inactivity.
