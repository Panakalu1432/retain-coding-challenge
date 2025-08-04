# CHANGES.md

## Project: messy-migration - Code Refactoring Challenge

###  Summary of Refactoring

This document outlines the changes made to refactor and improve the structure, security, and maintainability of the legacy Flask-based user management API.

---

###  1. Code Structure Improvements

- Separated the project into **modular components** using folders:
  - `controllers/` – all business logic
  - `routes/` – API routes using Flask Blueprints
  - `db.py` – centralized database connection helper
  - `app.py` – minimal application entry point

---

###  2. Security Improvements

- Replaced **unsafe SQL queries** (string interpolation) with **parameterized queries** using `?` placeholders to prevent **SQL injection**.
  - Example:
    ```python
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    ```

---

###  3. API Consistency

- Unified all API responses to return **JSON** instead of raw strings.
- Added proper **HTTP status codes** for success and failure (e.g., 201 for created, 404 for not found).

---

###  4. Usability Enhancements

- `/search` endpoint now uses `LIKE '%name%'` properly for partial matching.
- Added error handling for missing query parameters and request body issues.

---

###  5. Development Best Practices

- Enabled `conn.row_factory = sqlite3.Row` to simplify row-to-dict conversion.
- Closed all DB connections properly after use to avoid leaks or locks.
- Used Flask Blueprints for route organization (`user_bp`).

---

###  Example Refactored Folder Structure

messy-migration/
│
├── app.py
├── db.py
├── requirements.txt
├── users.db
│
├── routes/
│ └── user_routes.py
│
├── controllers/
│ └── user_controller.py



---

###  Author

Refactored by: Venkat (Help by chatgpt)
Date: [2025-08-03]
