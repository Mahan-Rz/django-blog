# Django Blog Application

A fully featured blog application built with Django.

The project allows users to create, edit, and manage blog posts while interacting through comments and likes. It was developed to practice Django authentication, authorization, class-based views, relational database design, and CRUD operations.

---

## Features

- User registration and authentication
- Secure authentication using Cookie-based JWT
- REST API endpoints using Django REST Framework
- Create, update, and delete blog posts
- Post ownership permissions
- Comment system
- Like system
- Dashboard with user statistics
- Image upload
- Pagination
- Responsive interface

---

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite
- Bootstrap
- HTML
- CSS
- JavaScript

## Screenshots

### Home

![Home](screenshots/homepage.png)
![Home](screenshots/posts.png)

### Login

![Login](screenshots/login.png)

### Signup

![Signup](screenshots/signup.png)

### Dashboard

![Dashboard](screenshots/dashboard.png)

### Post Detail

![Post Detail](screenshots/detail.png)

### Create Post

![Create Post](screenshots/create.png)

## Project Structure

```text
.
├── accounts/
│   ├── authentication.py
│   ├── middleware.py
│   ├── serializers.py
│   └── views.py
│
├── posts/
│   ├── api_views.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── templates/
│
├── media/
├── blog/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
├── requirements.txt
└── .env
```

## Installation

Clone the repository

```bash
git clone https://github.com/Mahan-Rz/django-blog.git
```

Go to project directory

```bash
cd django-blog
```

Create virtual environment

```bash
python -m venv .venv
```

Activate virtual environment

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Apply migrations

```bash
python manage.py migrate
```

Run development server

```bash
python manage.py runserver
```

## Environment Variables

Create a `.env` file in the project root.

```env
SECRET_KEY=your_secret_key
DEBUG=True
```

For production:

```env
DEBUG=False
```

## What I Learned

During this project I practiced:

- Django authentication and authorization
- Django REST Framework basics
- Cookie-based JWT Authentication
- CRUD operations
- Class-Based Views
- Model relationships
- File uploads with ImageField
- User permissions
- Pagination
- Django template inheritance

## Future Improvements

- Add search functionality
- Add tags and categories
- Email verification
- User profile page
