# Django Todo Master

A fast, multi-user task management web application built from scratch with Django. Each user can create an account, log in securely, and manage their own private to-do list.

## Completed Features
- [x] Project setup and modular `tasks` app architecture
- [x] `Task` database model linked to `User` via `ForeignKey` (`on_delete=models.CASCADE`)
- [x] Django Admin integration for backend data management
- [x] Full CRUD functionality (Create, Read, Update/Toggle Complete, Delete)
- [x] User authentication (Signup, Login, secure POST Logout) and per-user data isolation
- [x] Template inheritance (`base.html`) and fast local CSS styling

## Core Django Concepts Practiced
- **MVT Architecture:** Separating database logic (`models.py`), request handling (`views.py`), routing (`urls.py`), and presentation (`templates/`).
- **ORM & Security:** Filtering queries per user (`Task.objects.filter(user=request.user)`), protecting routes with `@login_required`, `{% csrf_token %}`, and preventing unauthorized access via `get_object_or_404`.
- **Forms & Post/Redirect/Get:** Using `ModelForm` and `form.save(commit=False)` to attach `request.user` safely before saving.

## How to Run Locally
1. Clone the repository:
   ```bash
   git clone https://github.com
   cd django-todo-master
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Mac/Linux: source venv/bin/activate
   ```
3. Install Django, run migrations, and start the server:
   ```bash
   pip install django
   python manage.py migrate
   python manage.py runserver
   ```
