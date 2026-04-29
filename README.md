#  Student Management System (v2.0)

A full-stack web application built using Flask, SQLAlchemy, and JWT Authentication.

## 🚀 Features
- User Registration & Login (JWT Authentication)
- Secure Password Hashing
- Add, View, Update, Delete Students (CRUD)
- User-specific data (each user sees their own students)
- Frontend with HTML, CSS, JavaScript (Fetch API)

## 🛠️ Tech Stack
- Python (Flask)
- Flask-SQLAlchemy
- Flask-JWT-Extended
- SQLite
- HTML, JavaScript

## 🔐 Security Features
- JWT Authentication
- Password Hashing (Werkzeug)

## 📂 Project Structure
- models → Database models
- routes → API endpoints
- templates → Frontend
- db.py → Database config

## ▶️ How to Run

1. Clone repo
2. Install dependencies:
   pip install -r requirements.txt

3. Run app:
   python app.py

4. Open:
   http://127.0.0.1:5000

## 📌 Version
v2.0 → Added Authentication + SQLAlchemy + Full CRUD + Security

---

💡 Future Improvements:
- Role-based access
- Better UI (React)
- Deployment