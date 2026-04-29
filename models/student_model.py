
from extensions import db

class Student(db.Model):
    __tablename__ = 'student'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    marks = db.Column(db.Integer)

    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

