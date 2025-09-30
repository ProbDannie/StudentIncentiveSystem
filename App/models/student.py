from werkzeug.security import check_password_hash, generate_password_hash
from App.database import db

class Student(db.Model):
    student_id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(256), nullable=False)
    hours = db.Column(db.Integer, nullable = False)
    accolade = db.Column(db.String, default="No Accolade Yet")
    password = db.Column(db.String(256), nullable=False)

    requests = db.relationship('Request', back_populates='student', lazy=True)




    def __init__(self, student_id, username, hours, password): 
        self.student_id = student_id
        self.username = username
        self.hours = hours
        self.set_password(password)

    def get_json(self):
        return{
            'student_id': self.student_id,
        }
    def get_hours(self):
        return{
            'hours': self.hours,
        }
    
    def get_accolades(self):
        return{
            'accolades' : self.accolades,
        }
    
    def update_accolades(self):
        if self.hours >= 50:
            self.accolade = "Gold"
        elif self.hours >= 25:
            self.accolade = "Silver"
        elif self.hours >= 10:
            self.accolade = "Bronze"
        else:
            self.accolade = "No Accolade Yet"

    def set_password(self, password):
        """Create hashed password."""
        self.password = generate_password_hash(password)
    
    def check_password(self, password):
        """Check hashed password."""
        return check_password_hash(self.password, password)

    def __repr__(self):
        return f'Student {self.student_id}   Name: {self.username}   Hours: {self.hours}\n'
