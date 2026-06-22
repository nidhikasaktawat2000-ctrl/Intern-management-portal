# TESRECO Intern Management Portal

A professional, beginner-friendly Web Application designed for managing interns, mentors, projects, attendance, and performance records at **TESRECO Technologies**. This project implements 24 core tasks divided into Advanced Python programming and Flask Web/API development.

---

## 🚀 Features

### Part A: Advanced Python
1. **Intern Class Design (`intern_class.py`)**: Object-oriented implementation of an intern profile with property getters and setters.
2. **Performance Calculator (`performance_calculator.py`)**: Computes scores and grades with a custom execution logging decorator.
3. **Custom ID Iterator (`custom_iterator.py`)**: Generates sequential TESRECO Intern IDs (`TES001`, `TES002`, ...).
4. **Certificate Generator (`certificate_generator.py`)**: Yields certificates on-demand using a Python generator.
5. **Exception Handling (`exceptions.py`)**: Custom exceptions for `InvalidEmailError` and `InvalidDurationError` to validate inputs.
6. **Shallow vs Deep Copy (`copy_demo.py`)**: Compares memory reference sharing using an intern's project list.
7. **Multiple Inheritance (`multiple_inheritance.py`)**: Implements MRO (Method Resolution Order) across `Person`, `Employee`, and `Mentor` parent classes.
8. **Abstract Classes (`abstract_reports.py`)**: Defines abstract `Report` layout subclassed by `AttendanceReport` and `PerformanceReport`.
9. **Functional Programming (`functional_programming.py`)**: Performs analysis on intern scores using `map()`, `filter()`, and `reduce()`.
10. **CSV File Handling (`file_handling.py`)**: Reads, searches, and deletes intern rows inside a local CSV file backup.
11. **Multithreading (`multithreading_demo.py`)**: Simultaneously logs attendance data and generates internship certificates.
12. **Multiprocessing (`multiprocessing_demo.py`)**: Utilizes worker pools to generate performance summaries in parallel.
13. **Logging System (`logging_setup.py`)**: Manages real-time application logs inside `tesreco.log`.

### Part B: Flask & Database Integration
* **Home Page (`/`)**: A sleek modern dashboard showing live intern and mentor counts.
* **About Page (`/about`)**: Lists organization vision and description of various technical domains.
* **REST APIs**: Full CRUD capabilities (`POST /register`, `GET /interns`, `PUT /intern/<id>`, `DELETE /intern/<id>`).
* **Attendance Tracking (`/attendance`)**: Forms and API endpoints to log and display daily attendance.
* **Mentor Assignment (`/assign-mentor`)**: Links mentors to active interns based on their training specialization.
* **Interactive Python Demo (`/demo`)**: A dedicated interface to view outputs of all Advanced Python tasks in real-time.

---

## 📁 Project Structure

```
intern/
├── app.py                          # Unified Flask app entry point (no blueprints)
├── config.py                       # Configuration settings
├── requirements.txt                # Project dependencies
├── README.md                       # Documentation
├── interns.db                      # SQLite database file
├── tesreco.log                     # Application activity logs
│
├── advanced_python/                # Part A: Advanced Python tasks
│   ├── __init__.py
│   ├── intern_class.py
│   ├── performance_calculator.py
│   ├── custom_iterator.py
│   ├── certificate_generator.py
│   ├── exceptions.py
│   ├── copy_demo.py
│   ├── multiple_inheritance.py
│   ├── abstract_reports.py
│   ├── functional_programming.py
│   ├── file_handling.py
│   └── logging_setup.py
│
├── static/                         # Assets
│   ├── css/
│   │   └── style.css               # Modern glassmorphism UI styles
│   ├── js/
│   │   └── main.js                 # Frontend form validation & interactions
│   └── images/
│       └── logo.png                # TESRECO company logo
│
└── templates/                      # Jinja2 HTML templates
    ├── base.html
    ├── home.html
    ├── about.html
    ├── add_intern.html
    ├── view_interns.html
    ├── edit_intern.html
    ├── attendance.html
    ├── assign_mentor.html
    └── demo.html
```

---

## 💽 Database Schema

The SQLite database file `interns.db` contains the following schema mapping:

```sql
-- Interns table
CREATE TABLE interns(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE,
    domain TEXT,
    duration INTEGER
);

-- Attendance logging
CREATE TABLE attendance(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    intern_id INTEGER,
    date TEXT,
    status TEXT,
    FOREIGN KEY (intern_id) REFERENCES interns(id)
);

-- Mentors details
CREATE TABLE mentors(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    specialization TEXT NOT NULL
);

-- Mentor assignments tracking
CREATE TABLE mentor_assignments(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    intern_id INTEGER,
    mentor_id INTEGER,
    assigned_date TEXT,
    FOREIGN KEY (intern_id) REFERENCES interns(id),
    FOREIGN KEY (mentor_id) REFERENCES mentors(id)
);
```

---

## 🛠️ Installation & Setup

1. **Clone or Open the Project Directory**:
   Ensure you are in the directory containing `app.py`.

2. **Install Dependencies**:
   Install the required python packages using pip:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**:
   Start the Flask local development server:
   ```bash
   python app.py
   ```

4. **Access the Portal**:
   Open your browser and navigate to:
   [http://127.0.0.1:5000/](http://127.0.0.1:5000/)

---

## 🔌 API Documentation

| Endpoint | Method | Description | Request Body Example |
|---|---|---|---|
| `/register` | `POST` | Register a new intern | `{"name": "Vaibhav", "email": "Vaibhav@gmail.com", "domain": "Data Science", "duration": 3}` |
| `/interns` | `GET` | Retrieve list of all interns | *None* |
| `/intern/<id>` | `PUT` | Update details of an intern | `{"domain": "Artificial Intelligence", "duration": 6}` |
| `/intern/<id>` | `DELETE` | Remove an intern record | *None* |
| `/attendance` | `POST` | Log attendance | `{"intern_id": 1, "date": "2026-06-22", "status": "Present"}` |
| `/assign-mentor` | `POST` | Assign a mentor | `{"intern_id": 1, "mentor_id": 2}` |
