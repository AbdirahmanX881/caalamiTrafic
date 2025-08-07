
# 🛡️ Safe Transport Alert System API

A secure backend API built with Django, Django REST Framework, and GeoDjango to support a real-time transport alert mobile application.

---

## 🔐 Authentication Endpoints

| Method | Endpoint               | Description            |
|--------|------------------------|------------------------|
| POST   | `/api/auth/register/` | Register new user      |
| POST   | `/api/token/`         | Login and get JWT token |
| POST   | `/api/token/refresh/` | Refresh access token   |

---

## 👤 User Profile

| Method | Endpoint         | Description              |
|--------|------------------|--------------------------|
| GET    | `/api/users/me/` | Get current user profile |
| PUT    | `/api/users/me/` | Update user profile      |

---

## 🚨 Reports API

| Method | Endpoint                        | Description                         |
|--------|----------------------------------|-------------------------------------|
| POST   | `/api/reports/`                | Submit new alert                    |
| GET    | `/api/reports/nearby/?lat=...&lng=...` | Get nearby alerts            |
| GET    | `/api/reports/my/`             | Get alerts reported by user         |
| GET    | `/api/reports/all/`            | Admin: view all alerts              |
| PUT    | `/api/reports/<id>/resolve/`   | Resolve alert (authority/admin)     |

---

## 🔐 Roles and Permissions

- **Driver**: Can report and view nearby alerts
- **Authority**: Can resolve/verify alerts
- **Admin**: Can access all reports

---

## ⚙️ Technologies Used

- Django + Django REST Framework
- GeoDjango + PostGIS
- JWT Authentication (SimpleJWT)
- Django Channels + Redis (for real-time updates)
- Celery + Redis (for background tasks)

---

## 📦 Setup Instructions

1. Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

2. Setup PostGIS and Redis.

3. Run migrations:
    ```bash
    python manage.py migrate
    ```

4. Run the development server:
    ```bash
    python manage.py runserver
    ```

---

## 📬 Contact

For issues or contributions, please contact the backend maintainer.

