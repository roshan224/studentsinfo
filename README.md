# 🎓 Student Information Management System (CRUD Full Stack)

## 📌 Project Overview

The Student Information Management System is a full-stack web
application that allows users to perform CRUD operations (Create, Read,
Update, Delete) on student records.

This project demonstrates full-stack development using:

-   Frontend: React
-   Backend: Flask (Python)
-   Database: PostgreSQL
-   ORM: SQLAlchemy

------------------------------------------------------------------------

## 🚀 Features

-   ➕ Add new student
-   📄 View all students
-   🔍 View single student details
-   ✏ Update student information
-   ❌ Delete student record
-   🌐 REST API integration
-   🔐 Structured backend architecture

------------------------------------------------------------------------

## 🏗 Project Architecture

Frontend (React) ↓ Flask API (app.py) ↓ Service Layer (services.py) ↓
Model Layer (models.py) ↓ PostgreSQL Database

------------------------------------------------------------------------

## 🛠 Tech Stack

### Backend

-   Python
-   Flask
-   SQLAlchemy
-   Flask-CORS
-   PostgreSQL

### Frontend

-   React
-   Axios
-   HTML / CSS

------------------------------------------------------------------------

## 📂 Backend Folder Structure

backend/ │ ├── app.py ├── config.py ├── models.py ├── services.py ├──
requirements.txt

------------------------------------------------------------------------

## ⚙ Installation & Setup

### 1️⃣ Clone the Repository

git clone `<repository-url>`{=html} cd project-folder

### 2️⃣ Setup Backend

Create virtual environment:

python -m venv venv

Activate environment:

Windows: venv`\Scripts`{=tex}`\activate`{=tex}

Mac/Linux: source venv/bin/activate

Install dependencies:

pip install -r requirements.txt

### 3️⃣ Configure Database

Update your config.py file:

SQLALCHEMY_DATABASE_URI =
"postgresql://username:password@localhost/dbname"

### 4️⃣ Run Backend Server

python app.py

Server will start at: http://127.0.0.1:5000

------------------------------------------------------------------------

## 🔗 API Endpoints

  Method   Endpoint                  Description
  -------- ------------------------- --------------------
  POST     /students                 Create new student
  GET      /students                 Get all students
  GET      /students/`<id>`{=html}   Get single student
  PUT      /students/`<id>`{=html}   Update student
  DELETE   /students/`<id>`{=html}   Delete student

------------------------------------------------------------------------

## 📌 Example Student JSON

{ "name": "Roshan", "age": 23, "email": "roshan@gmail.com" }

------------------------------------------------------------------------

## 🧠 Key Concepts Implemented

-   REST API development
-   CRUD operations
-   Object Relational Mapping (ORM)
-   Database integration
-   Service-layer architecture
-   HTTP methods and status codes
-   CORS handling
-   Modular backend structure

------------------------------------------------------------------------

## 🔐 Future Improvements

-   Add authentication (JWT)
-   Add role-based access control
-   Add pagination
-   Add search functionality
-   Deploy using Docker
-   Host on cloud

------------------------------------------------------------------------

## 👩‍💻 Author

Roshan\
Aspiring Full Stack Developer 🚀
