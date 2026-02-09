# Lab Report: CRUD Application Using Django



## 1. Objective

The primary objective of this laboratory exercise is to develop a fully functional CRUD (Create, Read, Update, Delete) application using the Django web framework. This lab aims to demonstrate proficiency in:

- Setting up a Django project and application
- Designing and implementing database models using Django ORM
- Creating views to handle business logic
- Developing templates for user interface
- Implementing URL routing
- Performing Create, Read, Update, and Delete operations on database records

---

## 2. Introduction

### 2.1 What is Django?
Django is a high-level Python web framework that encourages rapid development and clean, pragmatic design. It follows the Model-View-Template (MVT) architectural pattern and comes with built-in features for database management, URL routing, authentication, and administration.

### 2.2 What is CRUD?
CRUD represents the four basic operations for persistent storage:
- **Create:** Add new records to the database
- **Read:** Retrieve and display existing records
- **Update:** Modify existing records
- **Delete:** Remove records from the database

### 2.3 Purpose
This lab demonstrates how Django simplifies database operations and web development by providing an abstraction layer over SQL and automating common web development tasks.

---

## 3. System Requirements

### 3.1 Hardware Requirements
- Processor: Intel Core i3 or equivalent
- RAM: 4GB minimum (8GB recommended)
- Storage: 500MB free space

### 3.2 Software Requirements
- Operating System: Windows 10/11, macOS, or Linux
- Python: Version 3.8 or higher
- Django: Version 4.0 or higher
- Database: SQLite (default) or PostgreSQL/MySQL
- Text Editor/IDE: VS Code, PyCharm, or Sublime Text
- Web Browser: Chrome, Firefox, or Edge

---

## 4. Theoretical Background

### 4.1 Django Architecture (MVT Pattern)

**Model:** Defines the data structure and handles database operations
**View:** Contains business logic and processes user requests
**Template:** Handles the presentation layer (HTML)

### 4.2 Django ORM (Object-Relational Mapping)
Django's ORM allows developers to interact with databases using Python code instead of SQL queries, providing database abstraction and portability.

### 4.3 URL Routing
Django uses a URL dispatcher to direct incoming requests to appropriate view functions based on URL patterns.


## 5. Conclusion

This laboratory exercise successfully demonstrated the implementation of a complete CRUD application using Django framework. All four basic operations (Create, Read, Update, Delete) were implemented and tested successfully.

Key learnings include:
- Understanding Django's MVT architecture
- Working with Django ORM for database operations
- Creating forms and validating user input
- Implementing URL routing and view functions
- Using Django's template system for dynamic HTML generation
- Utilizing Django's admin interface for data management

The exercise highlighted Django's power as a web framework, offering robust tools for rapid web application development while maintaining security and scalability.



### A. Project Structure
```
crud_project/
├── crud_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── myapp/
│   ├── migrations/
│   ├── templates/
│   │   └── myapp/
│   │       ├── base.html
│   │       ├── student_list.html
│   │       ├── student_form.html
│   │       ├── student_detail.html
│   │       └── student_confirm_delete.html
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── db.sqlite3
└── manage.py
```

### B. Key Commands Reference
```bash
# Create project
django-admin startproject project_name

# Create app
python manage.py startapp app_name

# Make migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run server
python manage.py runserver

# Run shell
python manage.py shell

# Collect static files
python manage.py collectstatic
```

---

