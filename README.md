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
git clone https://github.com/yourusername/student-course-rest-api.git
cd student-course-rest-api

python3 -m venv venv

# Linux / Mac
source venv/bin/activate

# Windows
venv\Scripts\activate

pip install -r requirements.txt

python app.py
