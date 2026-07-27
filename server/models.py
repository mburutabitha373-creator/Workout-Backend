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

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="exercise",
        cascade="all, delete-orphan"
    )

    workouts = db.relationship(
        "Workout",
        secondary="workout_exercises",
        back_populates="exercises",
        viewonly=True
    )

    @validates("name")
    def validate_name(self, key, value):
        if not value or len(value.strip()) < 3:
            raise ValueError("Exercise name must be at least 3 characters long.")
        return value.strip()

    @validates("category")
    def validate_category(self, key, value):
        allowed = [
            "Strength",
            "Cardio",
            "Flexibility",
            "Mobility",
            "Balance"
        ]

        if value not in allowed:
            raise ValueError(
                f"Category must be one of: {', '.join(allowed)}"
            )
        return value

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

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="workout",
        cascade="all, delete-orphan"
    )

    exercises = db.relationship(
        "Exercise",
        secondary="workout_exercises",
        back_populates="workouts",
        viewonly=True
    )

    @validates("duration_minutes")
    def validate_duration(self, key, value):
        if value < 1 or value > 300:
            raise ValueError(
                "Workout duration must be between 1 and 300 minutes."
            )
        return value

    def __repr__(self):
        return f"<Workout {self.id}>"


class WorkoutExercise(db.Model):
    __tablename__ = "workout_exercises"

    id = db.Column(db.Integer, primary_key=True)

    workout_id = db.Column(
        db.Integer,
        db.ForeignKey("workouts.id"),
        nullable=False
    )

    exercise_id = db.Column(
        db.Integer,
        db.ForeignKey("exercises.id"),
        nullable=False
    )

    reps = db.Column(db.Integer, default=0)
    sets = db.Column(db.Integer, default=1)
    duration_seconds = db.Column(db.Integer, default=0)

    __table_args__ = (
        CheckConstraint(
            "sets > 0",
            name="check_sets_positive"
        ),
        CheckConstraint(
            "reps >= 0",
            name="check_reps_non_negative"
        ),
        CheckConstraint(
            "duration_seconds >= 0",
            name="check_duration_seconds_non_negative"
        ),
    )

    workout = db.relationship(
        "Workout",
        back_populates="workout_exercises"
    )

    exercise = db.relationship(
        "Exercise",
        back_populates="workout_exercises"
    )

    @validates("sets")
    def validate_sets(self, key, value):
        if value < 1:
            raise ValueError("Sets must be at least 1.")
        return value

    @validates("reps")
    def validate_reps(self, key, value):
        if value < 0:
            raise ValueError("Reps cannot be negative.")
        return value

    @validates("duration_seconds")
    def validate_duration_seconds(self, key, value):
        if value < 0:
            raise ValueError("Duration cannot be negative.")
        return value

    def __repr__(self):
        return (
            f"<WorkoutExercise Workout={self.workout_id} "
            f"Exercise={self.exercise_id}>"
        )