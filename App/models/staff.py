from werkzeug.security import check_password_hash, generate_password_hash
from App.database import db

class Staff(db.Model):
    staff_id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(256), nullable=False)
    password = db.Column(db.String(256), nullable=False)

    requests = db.relationship('Request', back_populates='staff', lazy=True)

    def __init__(self, staff_id, username, password): 
        self.staff_id = staff_id
        self.username = username
        self.set_password(password)

    def get_json(self):
        return{
            'username': self.username,
        }
    
    def log_hours(self):{
        # find student with id then add their hours
    }

    def set_password(self, password):
        """Create hashed password."""
        self.password = generate_password_hash(password)
    
    def check_password(self, password):
        """Check hashed password."""
        return check_password_hash(self.password, password)

    def __repr__(self):
        return f"<Staff {self.username}>"