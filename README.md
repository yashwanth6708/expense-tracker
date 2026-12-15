# Expense Tracker

A web-based Expense Tracker application built using Python, FastAPI, PostgreSQL, HTML, CSS, and JavaScript.

This application helps users manage their income and expenses, track transaction history, and monitor their financial balance.

## Features

- User registration and login
- JWT-based authentication
- Secure password hashing
- Add income and expense transactions
- View transaction history
- Update and delete transactions
- View income, expense, and balance summaries
- Multi-user data isolation
- Protected API endpoints

## Technologies Used

### Backend
- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- JWT Authentication
- Argon2 Password Hashing

### Frontend
- HTML
- CSS
- JavaScript

### Testing
- Pytest
- FastAPI TestClient
- SQLite for automated tests

## Project Structure

```text
expense-tracker/
├── app/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── auth.py
│   ├── database.py
│   └── main.py
├── frontend/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── script.js
│   └── style.css
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   └── test_transactions.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yashwanth6708/expense-tracker
cd expense-tracker
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up PostgreSQL Database

Create a PostgreSQL database named:

`expense_tracker_db`

Make sure PostgreSQL is running before starting the application.

### 5. Configure Environment Variables

Create a `.env` file using `.env.example` as a reference.

Add your own database credentials and generate a secure JWT secret key.

Never upload your actual `.env` file to GitHub.

### 6. Run the Backend

```bash
uvicorn app.main:app --reload
```

Backend: `http://127.0.0.1:8000`

API Documentation: `http://127.0.0.1:8000/docs`

### 7. Run the Frontend

Open another terminal:

```bash
python3 -m http.server 5500
```

Registration Page: `http://127.0.0.1:5500/frontend/register.html`

### 8. Run Automated Tests

```bash
python -m pytest -v
```

## Test Results

17 automated tests passed, covering authentication, transactions, authorization, and multi-user data isolation.
