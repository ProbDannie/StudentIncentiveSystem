from werkzeug.security import check_password_hash, generate_password_hash
from App.database import db

class Accolade(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, default=None)  # e.g., "Gold", "Silver"
    student_id = db.Column(db.Integer, db.ForeignKey('student.student_id'), nullable=False)

    def __repr__(self):
        return f"<Accolade {self.name} for Student {self.student_id}>"

   

    def get_json(self):
        return{
            'student_id': self.student_id,
        }

    
    def get_accolades(self):
        return{
            'accolades' : self.accolades,
        }
