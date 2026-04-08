import uuid
from datetime import datetime

class User:
    def __init__(self, name, email):
        self.id = str(uuid.uuid4())
        self.name = name
        self.email = email
        self.rating = 0.0
        self.reviews = []

    def add_review(self, score):
        self.reviews.append(score)
        self.rating = sum(self.reviews) / len(self.reviews)

    def to_dict(self):
        return {"id": self.id, "name": self.name, "email": self.email, "rating": self.rating}

class Student(User):
    def __init__(self, name, email, skills_wanted):
        super().__init__(name, email)
        self.skills_wanted = skills_wanted 

class Tutor(User):
    def __init__(self, name, email, skills_offered):
        super().__init__(name, email)
        self.skills_offered = skills_offered 
        self.availability = True

class Session:
    def __init__(self, student_id, tutor_id, skill):
        self.session_id = str(uuid.uuid4())
        self.student_id = student_id
        self.tutor_id = tutor_id
        self.skill = skill
        self.status = "Booked"
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {
            "session_id": self.session_id,
            "student_id": self.student_id,
            "tutor_id": self.tutor_id,
            "skill": self.skill,
            "status": self.status
        }

class Platform:
    def __init__(self):
        self.users = {}
        self.sessions = {}
        self.skill_catalog = ["Python", "C++", "Machine Learning", "Data Structures"]

    def register_tutor(self, name, email, skills):
        tutor = Tutor(name, email, skills)
        self.users[tutor.id] = tutor
        return tutor

    def register_student(self, name, email, skills_wanted):
        student = Student(name, email, skills_wanted)
        self.users[student.id] = student
        return student

    def find_match(self, skill):
        matches = [user for user in self.users.values() if isinstance(user, Tutor) and skill in user.skills_offered]
        return matches

    def book_session(self, student_id, tutor_id, skill):
        session = Session(student_id, tutor_id, skill)
        self.sessions[session.session_id] = session
        return session