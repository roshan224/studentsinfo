from models import db, Student

class StudentService:

    @staticmethod
    def create_student(name, age, email):
        if age <= 0:
            return {"error": "Invalid age"}

        if Student.query.filter_by(email=email).first():
            return {"error": "Email already exists"}

        student = Student(name=name, age=age, email=email)
        db.session.add(student)
        db.session.commit()

        return student.to_dict()

    @staticmethod
    def get_all_students():
        students = Student.query.all()
        return [s.to_dict() for s in students]

    @staticmethod
    def get_student(student_id):
        student = Student.query.get(student_id)
        if not student:
            return {"error": "Student not found"}
        return student.to_dict()

    @staticmethod
    def update_student(student_id, name=None, age=None, email=None):
        student = Student.query.get(student_id)
        if not student:
            return {"error": "Student not found"}

        if age and age <= 0:
            return {"error": "Invalid age"}

        if email:
            existing = Student.query.filter_by(email=email).first()
            if existing and existing.id != student_id:
                return {"error": "Email already used"}

        if name:
            student.name = name
        if age:
            student.age = age
        if email:
            student.email = email

        db.session.commit()
        return student.to_dict()

    @staticmethod
    def delete_student(student_id):
        student = Student.query.get(student_id)
        if not student:
            return {"error": "Student not found"}

        db.session.delete(student)
        db.session.commit()
        return {"message": "Deleted successfully"}
