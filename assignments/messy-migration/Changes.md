# CHANGES.md - Task 1: User Management System Refactor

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

# CHANGES.md - Task 2: URL Shortener Service

## Summary of Changes

### Core Features Implemented
- `POST /api/shorten`: Shortens a valid URL and stores it in-memory with a 6-character code.
- `GET /<short_code>`: Redirects to the original URL and tracks click count.
- `GET /api/stats/<short_code>`: Returns JSON with click count, created timestamp, and original URL.

### Validation & Error Handling
- Ensures URL is valid (starts with http/https).
- Returns 400 for invalid URLs, 404 for unknown short codes.
- Thread-safe dictionary used for concurrency-safe storage.

### Testing
- Created `tests/test_basic.py` with 5+ tests:
  - Health check
  - Valid/invalid shortening
  - Redirect and click count
  - Analytics data check

### Tech Used
- Python 3.11
- Flask (no external DB, using in-memory store)
- Pytest for testing

---

## AI Usage Declaration

- Tool Used: ChatGPT (GPT-4o)
- AI was used for:
  - Designing route structure and logic

## Some Of The Events Done By Me 
  - Writing this `CHANGES.md` summary 
  - Manually tested using `postman` web application
  

###  Author

Refactored by: Venkat (Help of chatGpt)
Date: [2025-08-04]
