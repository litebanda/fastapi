# FastAPI Student Management API

A simple **FastAPI backend project** that provides authentication using **JWT tokens** and CRUD operations for managing student records.

---

## 🚀 Features

* FastAPI REST API
* JWT Authentication
* MySQL Database
* SQLAlchemy ORM
* Pydantic Validation
* CRUD Operations for Students
* Protected Routes using OAuth2

---

## 📁 Project Structure

```
fastapi-prj2
│
├── core
│   └── security.py          # JWT token creation & verification
│
├── models
│   └── student.py           # SQLAlchemy database models
│
├── routes
│   ├── auth.py              # Login authentication route
│   └── student.py           # Student CRUD routes
│
├── schemas
│   └── student.py           # Pydantic request/response schemas
│
├── database.py              # Database connection setup
├── dependencies.py          # Authentication dependencies
├── main.py                  # FastAPI application entry point
├── .env                     # Environment variables
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```
git clone https://github.com/yourusername/fastapi-prj2.git
cd fastapi-prj2
```

---

### 2️⃣ Create virtual environment

```
python -m venv venv
```

Activate it:

**Windows**

```
venv\Scripts\activate
```

**Linux / Mac**

```
source venv/bin/activate
```

---

### 3️⃣ Install dependencies

```
pip install fastapi uvicorn sqlalchemy pymysql python-dotenv passlib[bcrypt] python-jose
```

---

## 🗄 Database Setup

Create a MySQL database:

```
CREATE DATABASE final;
```

Update `.env` file:

```
DATABASE_USER=root
DATABASE_PASSWORD=
DATABASE_HOST=localhost
DATABASE_PORT=3306
DATABASE_NAME=final

SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

---

## ▶️ Run the Server

```
uvicorn main:app --reload
```

Server will start at:

```
http://127.0.0.1:8000
```

---

## 🔐 Authentication

Login using the `/login` endpoint to receive a **JWT token**.

Example response:

```json
{
  "access_token": "your_jwt_token",
  "token_type": "bearer"
}
```

Use the token in requests:

```
Authorization: Bearer <your_token>
```

---

## 📌 API Endpoints

### Authentication

| Method | Endpoint | Description                         |
| ------ | -------- | ----------------------------------- |
| POST   | `/login` | User login and JWT token generation |

---

### Students

| Method | Endpoint          | Description        |
| ------ | ----------------- | ------------------ |
| GET    | `/students`       | Get all students   |
| POST   | `/students`       | Create new student |
| PUT    | `/students/{usn}` | Update student     |
| DELETE | `/students/{usn}` | Delete student     |

---

## 🧪 Example Request

Create Student

```json
{
  "usn": "1si24xxxx",
  "name": "any name",
  "age": 20,
  "email": "any@gmail.com"
}
```

---

## 🛠 Technologies Used

* FastAPI
* SQLAlchemy
* MySQL
* Pydantic
* JWT Authentication
* Python

---