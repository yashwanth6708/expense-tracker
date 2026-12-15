# 💰 Expense Tracker

A full-stack web application built to manage personal income and expenses. Users can securely register, log in, track transactions, and monitor their financial activity through an interactive dashboard.

## 🚀 Features

- User registration and login
- JWT-based authentication
- Secure password hashing using Argon2
- Add income and expense transactions
- View transaction history
- Edit and delete transactions
- Categorize transactions
- Dashboard with income, expenses, and balance summaries
- Multi-user data isolation
- RESTful API built with FastAPI
- Automated testing using Pytest

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| PostgreSQL | Database |
| SQLAlchemy | ORM |
| HTML | Frontend structure |
| CSS | Styling and responsive design |
| JavaScript | Frontend functionality |
| JWT | Authentication |
| Argon2 | Password hashing |
| Pytest | Automated testing |
| Git & GitHub | Version control |

## 📸 Application Screenshots

### Login Page
![Login Page](screenshots/login.png)

### Registration Page
![Registration Page](screenshots/register.png)

### Dashboard
![Expense Tracker Dashboard](screenshots/dashboard.png)

## 📂 Project Structure

```text
expense-tracker/
│
├── app/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── auth.py
│   ├── database.py
│   └── main.py
│
├── frontend/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── script.js
│   ├── login.js
│   ├── register.js
│   ├── style.css
│   ├── login.css
│   └── dashboard.css
│
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   └── test_transactions.py
│
├── screenshots/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/yashwanth6708/expense-tracker.git
cd expense-tracker
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database:

```sql
CREATE DATABASE expense_tracker_db;
```

### 5. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Configure:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/expense_tracker_db
SECRET_KEY=your_secure_secret_key
```

Replace the example credentials with your local PostgreSQL credentials and generate a secure secret key.

### 6. Start the backend

```bash
uvicorn app.main:app --reload
```

Backend runs at:

`http://127.0.0.1:8000`

### 7. Access API documentation

Open:

`http://127.0.0.1:8000/docs`

### 8. Start the frontend

Open another terminal:

```bash
python3 -m http.server 5500
```

Open the application:

`http://127.0.0.1:5500/frontend/login.html`

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Authenticate user |
| GET | `/transactions/` | Get transactions |
| POST | `/transactions/` | Add a transaction |
| GET | `/transactions/summary` | Get financial summary |
| PUT | `/transactions/{transaction_id}` | Update a transaction |
| DELETE | `/transactions/{transaction_id}` | Delete a transaction |

Transaction endpoints require JWT authentication.

## 🧪 Automated Testing

Run the test suite:

```bash
python -m pytest -v
```

The project test suite currently contains 17 passing tests covering authentication, transaction operations, authorization, and user data isolation.

## 🔐 Security

- Passwords are hashed using Argon2.
- JWT tokens protect authenticated endpoints.
- User-specific transaction access is enforced.
- Environment variables are used for sensitive configuration.
- `.env` and virtual environment files are excluded from Git.

## 👨‍💻 Developer

**B Yashwanth Kumar**

B.Tech – Computer Science and Data Science

GitHub: [yashwanth6708](https://github.com/yashwanth6708)

## 📌 Repository

[Expense Tracker – GitHub](https://github.com/yashwanth6708/expense-tracker)
