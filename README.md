# Flask Login & Registration System

A simple Flask web application that demonstrates user registration and login functionality using Flask, HTML forms, Jinja2 templates, redirects, and flash messages.

## Features

- User Registration
- User Login
- Logout Functionality
- Flash Messages
- Form Handling
- Redirects
- Jinja2 Templates
- Flask Routing

## Technologies Used

- Python
- Flask
- HTML
- Jinja2

## Project Structure

```text
flask-login-system/
│
├── app.py
│
└── templates/
    │
    ├── login.html
    ├── register.html
    └── home.html
```

## How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/flask-login-system.git
cd flask-login-system
```

### 2. Install Flask

```bash
pip install flask
```

### 3. Run the Application

```bash
python app.py
```

### 4. Open Your Browser

```text
http://127.0.0.1:5000
```

## Login Flow

1. Open Login Page
2. Click "Create New Account"
3. Register with Username and Password
4. Login using Registered Credentials
5. Redirect to Home Page
6. Logout and Return to Login Page

## Important Note

This project stores users in a Python dictionary:

```python
users = {}
```

This means:

- User data is stored only in memory.
- Data is lost when the Flask server stops.
- This project is intended for learning purposes only.

For real applications, use:

- SQLite
- MySQL
- PostgreSQL

and store passwords securely using password hashing.

## Learning Concepts Covered

- Flask Application Structure
- Routes
- GET Requests
- POST Requests
- HTML Forms
- Redirects
- url_for()
- Flash Messages
- Jinja2 Templates
- Basic Authentication Logic
