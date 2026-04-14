# Student Course REST API

RESTful API built using Flask-RESTful and SQLAlchemy to manage students, courses, and enrollments with proper validation and structured error handling.

---

## Features

- CRUD operations for students and courses
- Enrollment management (many-to-many relationship)
- RESTful API design with proper HTTP status codes
- Input validation with custom error responses
- Structured JSON responses

---

## Tech Stack

- Python
- Flask
- Flask-RESTful
- SQLAlchemy
- SQLite

---

## Database

- Uses SQLite (`api_database.sqlite3`)
- Database file is not included in the repository
- Database tables are automatically created on first run
- Requires Python with built-in SQLite support (default in most installations)

---

## API Endpoints

### Course
- `GET /api/course/<id>` → Get course
- `POST /api/course` → Create course
- `PUT /api/course/<id>` → Update course
- `DELETE /api/course/<id>` → Delete course

### Student
- `GET /api/student/<id>` → Get student
- `POST /api/student` → Create student
- `PUT /api/student/<id>` → Update student
- `DELETE /api/student/<id>` → Delete student

### Enrollment
- `GET /api/student/<id>/course` → Get enrollments
- `POST /api/student/<id>/course` → Enroll student 
- `DELETE /api/student/<id>/course/<course_id>` → Remove enrollment 

---

## Project Structure
```
.
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```


---

## Installation and Setup

```bash
git clone https://github.com/24f3002643/student-course-rest-api
cd student-course-rest-api

python3 -m venv venv

# Linux / Mac
source venv/bin/activate

# Windows
venv\Scripts\activate

pip install -r requirements.txt

python app.py
```

API runs on: http://127.0.0.1:5000/

---

## Error Handling

- Custom error responses with structured JSON
- Example error codes:
  - `COURSE001` → Course name required
  - `COURSE002` → Course code required
  - `STUDENT001` → Roll number required
  - `STUDENT002` → First name required
  - `ENROLLMENT001` → Course does not exist
  - `ENROLLMENT002` → Student does not exist
