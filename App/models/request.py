from werkzeug.security import check_password_hash, generate_password_hash
from App.database import db

class Request(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.student_id'), nullable=False)
    staff_id = db.Column(db.Integer, db.ForeignKey('staff.staff_id'), nullable=False)
    hours = db.Column(db.Integer, nullable=True)  # hours being requested for confirmation
    student = db.relationship("Student", back_populates="requests")
    staff = db.relationship("Staff", back_populates="requests")
    status = db.Column(db.String(50), default="Pending")  # Pending, Approved, Rejected

    student = db.relationship("Student", back_populates="requests")
    staff = db.relationship("Staff", back_populates="requests")