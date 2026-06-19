========================================
  Little Lemon - Back-End Capstone Project
  GitHub: https://github.com/muskanagrawal13/LITTLELEMON
========================================

SETUP INSTRUCTIONS
------------------
1. Make sure MySQL is running and create the database:
   CREATE DATABASE littlelemon;

2. Default MySQL credentials used:
   User:     root
   Password: (empty)
   If your password is different, update it in:
   littlelemon/settings.py → DATABASES → PASSWORD

3. Install dependencies and run:
   cd LittleLemon
   pipenv shell
   pipenv install
   python manage.py makemigrations
   python manage.py migrate
   python manage.py runserver

4. Create superuser (optional for admin panel):
   python manage.py createsuperuser

========================================
  API ENDPOINTS TO TEST (with Insomnia)
========================================

BASE URL: http://127.0.0.1:8000

---- USER REGISTRATION & AUTH ----

POST   /auth/users/
       Register a new user
       Body: { "username": "john", "email": "john@test.com", "password": "Pass@1234" }

POST   /auth/token/login/
       Get auth token
       Body: { "username": "john", "password": "Pass@1234" }
       Returns: { "auth_token": "your-token-here" }

GET    /auth/users/me/
       Get current user info
       Header: Authorization: Token <your-token>

POST   /auth/token/logout/
       Logout / invalidate token
       Header: Authorization: Token <your-token>

---- MENU API (Token required) ----

GET    /api/menu/
       List all menu items
       Header: Authorization: Token <your-token>

POST   /api/menu/
       Create new menu item
       Header: Authorization: Token <your-token>
       Body: { "title": "Pasta", "price": 15.00, "inventory": 10 }

GET    /api/menu/<id>/
       Get single menu item
       Header: Authorization: Token <your-token>

PUT    /api/menu/<id>/
       Update a menu item
       Header: Authorization: Token <your-token>
       Body: { "title": "Pasta", "price": 16.00, "inventory": 10 }

PATCH  /api/menu/<id>/
       Partially update a menu item
       Header: Authorization: Token <your-token>

DELETE /api/menu/<id>/
       Delete a menu item
       Header: Authorization: Token <your-token>

---- TABLE BOOKING API (Token required) ----

GET    /api/tables/
       List all bookings
       Header: Authorization: Token <your-token>

POST   /api/tables/
       Create a new booking
       Header: Authorization: Token <your-token>
       Body: { "name": "Alice", "no_of_guests": 4, "booking_date": "2024-12-25T19:00:00Z" }

GET    /api/tables/<id>/
       Get single booking
       Header: Authorization: Token <your-token>

PUT    /api/tables/<id>/
       Update a booking
       Header: Authorization: Token <your-token>

PATCH  /api/tables/<id>/
       Partially update a booking
       Header: Authorization: Token <your-token>

DELETE /api/tables/<id>/
       Delete a booking
       Header: Authorization: Token <your-token>

---- STATIC HTML PAGES ----

GET    /             Homepage
GET    /about/       About page
GET    /reservations/ Reservations page (login required)

---- DJANGO ADMIN ----

GET    /admin/       Admin panel

========================================
  RUNNING UNIT TESTS
========================================

python manage.py test restaurant

========================================
  INSOMNIA TESTING STEPS
========================================

Step 1: Register a user
  POST /auth/users/ with username, email, password

Step 2: Get your token
  POST /auth/token/login/ with username, password

Step 3: Copy the auth_token value

Step 4: Add to every request header:
  Key:   Authorization
  Value: Token <paste-token-here>

Step 5: Test menu and booking endpoints

========================================
  GIT REPOSITORY
========================================

https://github.com/muskanagrawal13/LITTLELEMON

========================================
