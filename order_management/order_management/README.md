# 🛒 Order Management System (Django + DRF)

A backend **Order Management System** built using **Django REST Framework** with **JWT authentication** and **role-based access control (RBAC)**.

This project is implemented as an **API-only application** (no Django Admin panel usage).

---

## 📌 Features

- JWT-based authentication (Admin & Customer)
- Role-based access control enforced at backend
- Admin can manage users and products
- Customers can place nested orders
- Automatic stock validation and total calculation
- DRF pagination enabled
- Secure password handling

---

## 🧰 Tech Stack

- **Backend:** Django, Django REST Framework
- **Authentication:** JWT (SimpleJWT)
- **Database:** SQLite (default)
- **API Testing:** Postman

---

# ⚙️ Setup Instructions

## 1️⃣ Clone the Project
```bash
git clone <repository-url>
cd order_management


1 Create Virtual Environment
python -m venv venv

2 Windows Activate:
venv\Scripts\activate


3 Install Dependencies
pip install -r requirements.txt

4 Run Migrations
python manage.py makemigrations
python manage.py migrate

5️ Create First Admin (One-Time Only)
python manage.py shell

from users.models import User

User.objects.create_user(
    username="vaisakh",
    email="vaisakh@gmail.com",
    password="vaisakkh@123",
    role="ADMIN"
)

6️ Run the Server
python manage.py runserver
Server URL:
http://127.0.0.1:8000





🚀 Basic Usage Guide

Customer registers

Admin / Customer logs in

JWT access token is returned

Token must be sent in headers:

Authorization: Bearer <access_token>

Access APIs based on role





📡 API Documentation
🔐 USERS APP
1️⃣ Register Customer

Method: POST
Endpoint: /api/users/register/

Request Body

{
  "username": "customer1",
  "email": "customer1@gmail.com",
  "password": "Test@123",
  "confirm_password": "Test@123"
}


Response

{
  "message": "User registered successfully"
}

2️⃣ Login (Admin / Customer)

Method: POST
Endpoint: /api/users/login/

Request Body

{
  "username": "admin",
  "password": "Admin@123"
}


Response

{
  "access": "<jwt_access_token>",
  "refresh": "<jwt_refresh_token>",
  "user": {
    "id": 1,
    "username": "admin",
    "email": "admin@gmail.com",
    "role": "ADMIN"
  }
}

3️⃣ View All Customers (Admin Only)

Method: GET
Endpoint: /api/users/customers/

Headers

Authorization: Bearer <ADMIN_ACCESS_TOKEN>


Response

[
  {
    "id": 2,
    "username": "customer1",
    "email": "customer1@gmail.com"
  }
]

4️⃣ Create Admin (Admin Only)

Method: POST
Endpoint: /api/users/admin/create/

Headers

Authorization: Bearer <ADMIN_ACCESS_TOKEN>


Request Body

{
  "username": "admin2",
  "email": "admin2@gmail.com",
  "password": "Admin@123",
  "confirm_password": "Admin@123"
}


Response

{
  "message": "Admin created successfully"
}




🛒 STORE APP

5️⃣ Create Product (Admin Only)

Method: POST
Endpoint: /api/store/products/

Headers

Authorization: Bearer <ADMIN_ACCESS_TOKEN>


Request Body

{
  "name": "iPhone 15",
  "description": "Latest Apple smartphone",
  "price": 120000,
  "stock": 10
}


Response

{
  "id": 1,
  "name": "iPhone 15",
  "description": "Latest Apple smartphone",
  "price": "120000.00",
  "stock": 10
}

6️⃣ List Products (Admin / Customer)

Method: GET
Endpoint: /api/store/products/

Response

{
  "count": 6,
  "next": "/api/store/products/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "iPhone 15",
      "price": "120000.00",
      "stock": 10
    }
  ]
}

7️⃣ Update Product (Admin Only)

Method: PATCH
Endpoint: /api/store/products/{id}/

Headers

Authorization: Bearer <ADMIN_ACCESS_TOKEN>


Request Body

{
  "price": 125000,
  "stock": 8
}

8️⃣ Place Order (Customer Only – Nested)

Method: POST
Endpoint: /api/store/orders/

Headers

Authorization: Bearer <CUSTOMER_ACCESS_TOKEN>


Request Body

{
  "items": [
    { "product_id": 1, "quantity": 2 }
  ]
}


Response

{
  "id": 1,
  "total_amount": "240000.00",
  "created_at": "2026-01-17T10:30:00Z"
}


✔ Stock reduced
✔ Total calculated on backend

9️⃣ View Orders

Customer: Own orders only

Admin: All orders

Method: GET
Endpoint: /api/store/orders/

Headers

Authorization: Bearer <ACCESS_TOKEN>




🔒 Security Notes

Roles enforced at backend only

No role passed from client

Passwords hashed using create_user()

JWT tokens are short-lived

Orders handled using database transactions

✅ Conclusion

This project demonstrates:

Clean REST API design

Secure authentication and authorization

Real-world order processing logic

Backend-enforced business rules