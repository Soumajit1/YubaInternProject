# Week 2 Mini Software Module – User Authentication

## 1. Project Overview

This project implements a small **User Authentication Module** using Python, Flask, and SQLite.

The module demonstrates the execution phase of software development by providing a functional, modular, documented, and tested authentication feature.

### Main Features

- User registration
- Username and email validation
- Password confirmation
- Secure password hashing
- User login and logout
- Session-based authentication
- Protected dashboard
- SQLite database
- Error and validation messages
- Automated tests using pytest
- Responsive HTML/CSS interface

---

## 2. Technology Stack

- **Python 3.10+**
- **Flask** – lightweight web framework
- **SQLite** – embedded relational database
- **Werkzeug** – password hashing utilities included with Flask
- **pytest** – automated testing
- **HTML5/CSS3** – user interface

---

## 3. System Architecture

```text
User
  |
  v
HTML/CSS Interface
  |
  v
Flask Routes (routes/auth.py)
  |
  +--> Validation
  |
  +--> Session Management
  |
  v
Database Layer (database/db.py)
  |
  v
SQLite (database/users.db)
```

### Component Responsibilities

**app.py**
- Creates the Flask application.
- Registers authentication routes.

**config.py**
- Stores application configuration such as the secret key and database path.

**routes/auth.py**
- Handles registration, login, logout, and dashboard functionality.
- Performs validation.
- Uses secure password hashing.
- Protects authenticated routes.

**database/db.py**
- Creates the database table.
- Provides database connections.

**templates/**
- Contains the HTML interface.

**static/style.css**
- Provides presentation and responsive styling.

**tests/**
- Contains automated functional tests.

---

## 4. Development Decisions

### Password Security

Passwords are never stored as plain text. Flask/Werkzeug's password hashing utilities are used to generate and verify password hashes.

### SQL Safety

Database queries use parameterized SQL values rather than string concatenation. This helps reduce SQL injection risk.

### Modular Design

Database logic and route logic are separated so that each component has a clear responsibility.

### Session Authentication

After successful login, the user's ID and username are stored in the Flask session. The `login_required` decorator prevents unauthenticated users from accessing the dashboard.

### Validation

The registration process checks:
- Username length
- Email format
- Minimum password length
- Password confirmation
- Duplicate username/email

---

## 5. Installation

### Step 1 – Install Python

Install Python 3.10 or newer.

Verify:

```bash
python --version
```

On some Windows systems, use:

```bash
py --version
```

### Step 2 – Extract the ZIP

Extract the project folder to a convenient location.

### Step 3 – Open the project folder

```bash
cd Week2_Mini_Software_Module
```

### Step 4 – Create a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 5 – Install dependencies

```bash
pip install -r requirements.txt
```

---

## 6. Running the Application

Run:

```bash
python app.py
```

The Flask development server will start.

Open the displayed local address in a browser, normally:

```text
http://127.0.0.1:5000
```

---

## 7. Usage

### Register

1. Open the Register page.
2. Enter a username.
3. Enter an email address.
4. Enter a password of at least 8 characters.
5. Confirm the password.
6. Submit the form.

### Login

1. Open the Login page.
2. Enter the registered username.
3. Enter the correct password.
4. The dashboard will be displayed after successful authentication.

### Logout

Click **Logout** to terminate the current session.

### Protected Dashboard

Trying to access `/dashboard` without logging in redirects the user to the login page.

---

## 8. Running Tests

Install the dependencies first, then run:

```bash
pytest -q
```

The test suite covers:

- Successful registration
- Duplicate registration
- Password mismatch
- Successful login
- Failed login
- Dashboard access protection
- Logout

---

## 9. Database

The application automatically creates:

```text
database/users.db
```

The database contains a `users` table with:

- `id`
- `username`
- `email`
- `password_hash`
- `created_at`

The database file is generated automatically when the application starts.

---

## 10. Project Limitations

This project is designed as a small academic software module rather than a production authentication service.

For a production system, additional features would be appropriate, such as:

- CSRF protection
- Email verification
- Password reset
- Rate limiting
- Account lockout
- Secure production secret management
- HTTPS
- Stronger password policies
- Security logging
- Production-grade database configuration

---

## 11. Conclusion

The completed module demonstrates a complete mini software development cycle:

1. Requirement identification
2. Architecture design
3. Modular implementation
4. Input validation
5. Secure password handling
6. Database integration
7. Automated testing
8. Documentation

The project is self-contained and uses publicly available tools and libraries.
