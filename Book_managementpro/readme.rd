# Book Management System

A Django and Django REST Framework application for managing books.

## Features

- Create, view, update, and delete books
- Django admin interface
- REST API for book management
- Bootstrap-based web interface

## Requirements

- Python 3
- Django
- Django REST Framework
- MySQL database
- mysqlclient

## Setup

1. Create and activate a virtual environment.
2. Install the required packages:

   ```bash
   pip install django djangorestframework mysqlclient
   ```

3. Create a MySQL database named `books_db`.
4. Update the database settings in `book_management/book_management/settings.py` if needed.
5. Apply migrations:

   ```bash
   cd book_management
   python manage.py migrate
   ```

6. Start the development server:

   ```bash
   python manage.py runserver
   ```

## URLs

- Web application: `http://127.0.0.1:8000/`
- Django admin: `http://127.0.0.1:8000/admin/`
- REST API: `http://127.0.0.1:8000/api/books/`

## Book Fields

- Name
- Author
- Publisher
- Publication year
