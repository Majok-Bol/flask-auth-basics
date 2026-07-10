# flask-auth-basics
# Flask Authentication Fundamentals

A deliberately vulnerable Flask authentication application built with Flask, SQLAlchemy, and SQLite to demonstrate how user authentication works before implementing security best practices.

> ⚠️ Educational Project Only
>
> This application intentionally contains multiple security weaknesses and must never be deployed to a production environment. Its purpose is to help learners understand authentication workflows, identify common security mistakes, and later implement proper security controls.

---

# Project Goal

This project focuses on understanding the fundamentals of authentication in Flask before introducing security features such as:

* Password hashing
* Strong password policies
* Account lockout mechanisms
* Session security
* JWT authentication
* Rate limiting
* Access control

By building and studying this application, learners can understand:

* User registration workflows
* User login workflows
* Flask Forms
* SQLAlchemy models
* SQLite databases
* Authentication concepts
* Common authentication vulnerabilities
* Secure coding improvements

---

# Features

### User Registration

* Create new user accounts
* Store user information in a local database
* Basic registration form

### User Login

* Login form
* Authentication workflow demonstration

### User Logout

* Logout page

### Dashboard

* Demonstrates a protected application area

### Database Integration

* SQLAlchemy ORM
* SQLite database
* Flask-Migrate support

---

# Technology Stack

* Python
* Flask
* Flask-WTF
* SQLAlchemy
* SQLite
* Flask-Migrate

---

# Database

The application uses SQLAlchemy as the ORM and SQLite as the local development database.

User information is stored in a simple `Users` table containing:

* ID
* Username
* Email
* Password

The database design intentionally lacks several security controls such as:

* Unique username constraints
* Unique email constraints
* Password hashing
* Field length restrictions

These weaknesses are included for educational purposes and will be addressed in future secure versions of the project.

---

# Intentionally Vulnerable Design

This repository is designed as an insecure authentication system.

The vulnerabilities below are deliberately included so learners can identify them, understand their risks, and later implement secure solutions.

---

## 1. Plaintext Password Storage

### Vulnerability

Passwords are stored directly in the database without hashing.

Example:

```text
username: john
password: password123
```

### Risk

If the database is compromised:

* Attackers immediately obtain user passwords.
* Password reuse attacks become possible.
* User accounts on other platforms may be compromised.

### Secure Fix

Use password hashing with:

```python
from werkzeug.security import generate_password_hash
```

or:

```python
bcrypt
```

---

## 2. No Password Strength Policy

### Vulnerability

Users can register weak passwords such as:

```text
123
password
admin
qwerty
```

### Risk

Weak passwords are vulnerable to:

* Brute-force attacks
* Dictionary attacks
* Credential stuffing

### Secure Fix

Require:

* Minimum length
* Uppercase letters
* Lowercase letters
* Numbers
* Special characters

---

## 3. No Password Confirmation Validation

### Vulnerability

The application collects a password and confirmation password but never checks whether they match.

### Risk

Users can accidentally create accounts with passwords different from what they intended.

### Secure Fix

Use:

```python
EqualTo("password")
```

validator.

---

## 4. No Email Validation

### Vulnerability

Any email value can be submitted.

Examples:

```text
abc
123
not-an-email
```

### Risk

* Invalid user records
* Poor data quality
* Impossible account recovery

### Secure Fix

Use:

```python
Email()
```

validator.

---

## 5. No Username Validation

### Vulnerability

Usernames have no restrictions.

Examples:

```text
a
!!!!
<script>
```

### Risk

Potential:

* Stored XSS risks
* Inconsistent data
* Application errors

### Secure Fix

Apply:

* Length validation
* Character restrictions
* Input sanitization

---

## 6. No Unique Username Constraint

### Vulnerability

Multiple users can register the same username.

### Risk

* User confusion
* Identification problems
* Authorization issues

### Secure Fix

```python
username = db.Column(db.String(), unique=True)
```

---

## 7. No Unique Email Constraint

### Vulnerability

Multiple accounts can share the same email address.

### Risk

* Duplicate accounts
* Recovery issues
* Identity confusion

### Secure Fix

```python
email = db.Column(db.String(), unique=True)
```

---

## 8. No Authentication Verification

### Vulnerability

The login route does not verify:

* Whether the username exists
* Whether the password is correct

Any submitted login form redirects directly to the dashboard.

### Risk

Anyone can gain access to protected functionality.

### Secure Fix

Verify credentials against records stored in the database before granting access.

---

## 9. No Session Management

### Vulnerability

The application does not maintain authenticated user sessions.

### Risk

* No real login state
* No user tracking
* Weak access control

### Secure Fix

Implement:

* Flask-Login
* Secure session handling

---

## 10. No Authorization Checks

### Vulnerability

The dashboard route can be accessed directly.

Example:

```text
/dashboard
```

### Risk

Unauthenticated users can access resources intended for logged-in users.

### Secure Fix

Protect routes with authentication requirements.

---

## 11. No Account Lockout

### Vulnerability

Unlimited login attempts are allowed.

### Risk

Attackers can perform:

* Password guessing attacks
* Brute-force attacks

### Secure Fix

Implement:

* Failed login tracking
* Temporary account lockouts
* Progressive delays

---

## 12. No Rate Limiting

### Vulnerability

Requests can be submitted without restrictions.

### Risk

* Automated attacks
* Credential stuffing
* Resource exhaustion

### Secure Fix

Use:

```python
Flask-Limiter
```

to restrict request frequency.

---

## Learning Objectives

After completing this project, you should understand:

* How registration works
* How login works
* How forms interact with Flask
* How SQLAlchemy models work
* How data is stored in SQLite
* How authentication systems are structured
* Why secure authentication controls are important

---

## Future Security Improvements

The next repositories in this learning path will introduce:

* Password hashing (bcrypt)
* Strong password policies
* Session security
* Flask-Login
* JWT authentication
* Access and refresh tokens
* Token expiration
* Token revocation
* Rate limiting
* Account lockout
* Secure cookies
* CSRF protection
* Role-based access control (RBAC)

---

## Warning

This application is intentionally insecure.

Do **not** deploy it to:

* Production environments
* Public servers
* Internet-facing systems

Use it only in local development environments or isolated labs for educational and security training purposes.

