from flask import Flask
from flask_restful import Resource, Api
from flask_restful import reqparse, marshal_with, fields, marshal
from flask_sqlalchemy import SQLAlchemy
from werkzeug.exceptions import HTTPException
from flask import make_response
import json

app = Flask(__name__)
api = Api(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///api_database.sqlite3'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# Model Part

class Student(db.Model):
    __tablename__ = "student"

    student_id = db.Column(db.Integer, primary_key=True)
    roll_number = db.Column(db.String, unique=True, nullable=False)
    first_name = db.Column(db.String, nullable=False)
    last_name = db.Column(db.String)


class Course(db.Model):
    __tablename__ = "course"

    course_id = db.Column(db.Integer, primary_key=True)
    course_name = db.Column(db.String, nullable=False)
    course_code = db.Column(db.String, unique=True, nullable=False)
    course_description = db.Column(db.String)


class Enrollment(db.Model):
    __tablename__ = "enrollment"

    enrollment_id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("student.student_id"), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey("course.course_id"), nullable=False)



#Error Part

class InternalServerError(HTTPException):
    def __init__(self,status_code):
        self.response = make_response('Internal Server Error', status_code)

class ManualError(HTTPException):
    def __init__(self, status_code, error_code, error_message):
        data = {"error_code" : error_code, "error_message" : error_message}
        self.response = make_response(json.dumps(data), status_code)

class BusinessError(HTTPException):
    def __init__(self, status_code, message):
        self.response = make_response(message, status_code)


# Course APIs

create_course_parser = reqparse.RequestParser()
create_course_parser.add_argument('course_name')
create_course_parser.add_argument('course_code')
create_course_parser.add_argument('course_description')

update_course_parser = reqparse.RequestParser()
update_course_parser.add_argument('course_name')
update_course_parser.add_argument('course_code')
update_course_parser.add_argument('course_description')

course_field = {
    'course_id' : fields.Integer,
    'course_code' : fields.String,
    'course_name' : fields.String,
    'course_description' : fields.String
}


class CourseAPI(Resource):
    @marshal_with(course_field)
    def get(self, course_id):
        try :
            course = db.session.query(Course).filter(Course.course_id==course_id).first()
        except :
            raise InternalServerError(status_code=500)
        
        if course is None:
            raise BusinessError(message="Course not found", status_code=404)
        
        return course, 200
    

    @marshal_with(course_field)
    def put(self, course_id):
        args = update_course_parser.parse_args()
        course_code = args.get('course_code', None)
        course_name = args.get('course_name', None)
        course_description = args.get('course_description', None)

        if course_code is None:
            raise ManualError(status_code=400, error_code='COURSE002', error_message='Course Code is required')
        
        if course_name is None:
            raise ManualError(status_code=400, error_code='COURSE001', error_message='Course Name is required')
        

        try : 
            course = db.session.query(Course).filter(Course.course_id==course_id).first()
        except :
            raise InternalServerError(status_code=500)
        
        if course is None:
            raise BusinessError(message="Course not found", status_code=404)
        
        if course :
            course.course_name = course_name
            course.course_code = course_code
            course.course_description = course_description

        db.session.commit()

        return course, 200
        

    
    def delete(self, course_id):
        try :
            course = db.session.query(Course).filter(Course.course_id==course_id).first()
        except :
            raise InternalServerError(status_code=500)
        
        if course is None:
            raise BusinessError(message="Course not found", status_code=404)
        
        try :
            db.session.delete(course)
            db.session.commit()
        except:
            raise InternalServerError(status_code=500)
        
        return "Successfully Deleted",200



    @marshal_with(course_field)
    def post(self):
        args = create_course_parser.parse_args()
        course_code = args.get('course_code', None)
        course_name = args.get('course_name', None)
        course_description = args.get('course_description', None)

        if course_code is None :
            raise ManualError(status_code=400, error_code='COURSE002', error_message='Course Code is required')
        
        if course_name is None:
            raise ManualError(status_code=400, error_code='COURSE001', error_message='Course Name is required')

        try : 
            course = db.session.query(Course).filter(Course.course_code==course_code).first()
        except :
            raise InternalServerError(status_code=500)
        
        if course:
            raise BusinessError(message="course code already exist", status_code=409)
        
        try :
            new_course=Course(course_code=course_code, course_name=course_name, course_description=course_description)
            db.session.add(new_course)
            db.session.commit()

            return new_course, 201

        except :
            raise InternalServerError(status_code=500)



# Student APIs
create_student_parser = reqparse.RequestParser()
create_student_parser.add_argument('roll_number')
create_student_parser.add_argument('first_name')
create_student_parser.add_argument('last_name')

update_student_parser = reqparse.RequestParser()
update_student_parser.add_argument('roll_number')
update_student_parser.add_argument('first_name')
update_student_parser.add_argument('last_name')

student_field = {
    'student_id' : fields.Integer,
    'roll_number' : fields.String,
    'first_name' : fields.String,
    'last_name' : fields.String
}


class StudentAPI(Resource):
    @marshal_with(student_field)
    def get(self, student_id):
        try :
            student = db.session.query(Student).filter(Student.student_id==student_id).first()
        except :
            raise InternalServerError(status_code=500)
        
        if student is None:
            raise BusinessError(message="Student not found", status_code=404)
        
        return student, 200
    

    @marshal_with(student_field)
    def put(self, student_id):
        args = update_student_parser.parse_args()
        roll_number = args.get('roll_number', None)
        first_name = args.get('first_name', None)
        last_name = args.get('last_name', None)

        if roll_number is None:
            raise ManualError(status_code=400, error_code='STUDENT001', error_message='Roll Number required')
        
        if first_name is None:
            raise ManualError(status_code=400, error_code='STUDENT002', error_message='First Name is required')
        

        try : 
            student = db.session.query(Student).filter(Student.student_id==student_id).first()
        except :
            raise InternalServerError(status_code=500)
        
        if student is None:
            raise BusinessError(message="Student not found", status_code=404)
        
        if student :
            student.roll_number = roll_number
            student.first_name = first_name
            student.last_name = last_name

        db.session.commit()

        return student, 200
        

    
    def delete(self, student_id):
        try :
            student = db.session.query(Student).filter(Student.student_id==student_id).first()
        except :
            raise InternalServerError(status_code=500)
        
        if student is None:
            raise BusinessError(message="Student not found", status_code=404)
        
        try :
            db.session.delete(student)
            db.session.commit()
        except:
            raise InternalServerError(status_code=500)
        
        return "Successfully Deleted",200



    @marshal_with(student_field)
    def post(self):
        args = create_student_parser.parse_args()
        roll_number = args.get('roll_number', None)
        first_name = args.get('first_name', None)
        last_name = args.get('last_name', None)

        if roll_number is None:
            raise ManualError(status_code=400, error_code='STUDENT001', error_message='Roll Number required')
        
        if first_name is None:
            raise ManualError(status_code=400, error_code='STUDENT002', error_message='First Name is required')

        try : 
            student = db.session.query(Student).filter(Student.roll_number==roll_number).first()
        except :
            raise InternalServerError(status_code=500)
        
        if student:
            raise BusinessError(message="student already exist", status_code=409)
        
        try :
            new_student=Student(roll_number=roll_number, first_name=first_name, last_name=last_name)
            db.session.add(new_student)
            db.session.commit()

            return new_student, 201

        except :
            raise InternalServerError(status_code=500)


#Enrollment API

create_enrollment_parser = reqparse.RequestParser()
create_enrollment_parser.add_argument('course_id', type=int)


enrollment_field={
    "enrollment_id" : fields.Integer,
    "student_id" : fields.Integer,
    "course_id" : fields.Integer
}

class EnrollmentAPI(Resource):
    
    def get(self,student_id):
        try :
            student = db.session.query(Student).filter(Student.student_id==student_id).first()
        except :
            raise InternalServerError(status_code=500)
        
        if student is None:
            raise ManualError(status_code=400, error_code='ENROLLMENT002', error_message='Student does not exist.')
        
        try :
            enrollment = db.session.query(Enrollment).filter(Enrollment.student_id==student_id).all()
        except :
            raise InternalServerError(status_code=500)
        
        if not enrollment :
             raise BusinessError(message="Student is not enrolled in any course", status_code=404)
        
        return marshal(enrollment, enrollment_field), 200
    
    def post(self, student_id):
        args = create_enrollment_parser.parse_args()
        course_id = args.get('course_id', None)

        try :
            course = db.session.query(Course).filter(Course.course_id==course_id).first()
        except :
            raise InternalServerError(status_code=500)
        
        if course is None:
            raise ManualError(status_code=400, error_code='ENROLLMENT001', error_message='Course does not exist')

        try :
            student = db.session.query(Student).filter(Student.student_id==student_id).first()
        except :
            raise InternalServerError(status_code=500)
        
        if student is None:
            raise BusinessError(status_code=404, message='Student does not exist')
        
        try :
            new_enrollment=Enrollment(student_id=student_id, course_id=course_id)
            db.session.add(new_enrollment)
            db.session.commit()

            enrollment = db.session.query(Enrollment).filter(Enrollment.student_id==student_id).all()
            return marshal(enrollment, enrollment_field), 201
        except :
            raise InternalServerError(status_code=500)

    def delete(self,student_id, course_id):
        try :
            course = db.session.query(Course).filter(Course.course_id==course_id).first()
        except :
            raise InternalServerError(status_code=500)
        
        if course is None:
            raise ManualError(status_code=400, error_code='ENROLLMENT001', error_message='Course does not exist')

        try :
            student = db.session.query(Student).filter(Student.student_id==student_id).first()
        except :
            raise InternalServerError(status_code=500)
        
        if student is None:
            raise ManualError(status_code=400, error_code='ENROLLMENT002', error_message='Student does not exist.')

        try :
            enrollment = db.session.query(Enrollment).filter(Enrollment.student_id==student_id, Enrollment.course_id==course_id).first()
        except :
            raise InternalServerError(status_code=500)
        
        if enrollment is None:
             raise BusinessError(message="Enrollment for the student not found", status_code=404)

        try :
            db.session.delete(enrollment)
            db.session.commit()
        except:
            raise InternalServerError(status_code=500)
        
        return "Successfully Deleted",200

api.add_resource(CourseAPI, '/api/course','/api/course/<int:course_id>')
api.add_resource(StudentAPI, '/api/student','/api/student/<int:student_id>')
api.add_resource(EnrollmentAPI, '/api/student/<int:student_id>/course','/api/student/<int:student_id>/course/<int:course_id>')

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run()