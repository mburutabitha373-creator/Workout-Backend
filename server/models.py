from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates
from sqlalchemy import CheckConstraint

db = SQLAlchemy()


class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False, unique=True)

    category = db.Column(db.String(50), nullable=False)

    equipment_needed = db.Column(db.Boolean, nullable=False, default=False)

    def __repr__(self):
        return f"<Exercise {self.name}>"

class Workout(db.Model):
    __tablename__ = "workouts"

    id = db.Column(db.Integer, primary_key=True)

    date = db.Column(db.Date, nullable=False)

    duration_minutes = db.Column(db.Integer, nullable=False)

    notes = db.Column(db.Text)

    __table_args__ = (
        CheckConstraint(
            "duration_minutes > 0",
            name="check_duration_positive"
        ),
    )

    def __repr__(self):
        return f"<Workout {self.id}>"