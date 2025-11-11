from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    first_name = db.Column(db.String(255), nullable=False)
    last_name = db.Column(db.String(255), nullable=False)
    grade_level = db.Column(db.String(255))
    gpa = db.Column(db.Float)

    def __repr__(self):
        return f'<Student {self.first_name} {self.last_name}>'
