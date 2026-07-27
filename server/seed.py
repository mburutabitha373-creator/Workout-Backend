#!/usr/bin/env python3

from datetime import date

from app import app
from models import db, Exercise, Workout, WorkoutExercise

with app.app_context():

    print("Deleting old data...")

    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    db.session.commit()

    print("Creating exercises...")

    squat = Exercise(
        name="Squat",
        category="Strength",
        equipment_needed=False
    )

    push_up = Exercise(
        name="Push Up",
        category="Strength",
        equipment_needed=False
    )

    running = Exercise(
        name="Running",
        category="Cardio",
        equipment_needed=False
    )

    plank = Exercise(
        name="Plank",
        category="Balance",
        equipment_needed=False
    )

    stretching = Exercise(
        name="Hamstring Stretch",
        category="Flexibility",
        equipment_needed=False
    )

    db.session.add_all([
        squat,
        push_up,
        running,
        plank,
        stretching
    ])

    db.session.commit()

    print("Creating workouts...")

    workout1 = Workout(
        date=date(2026, 7, 27),
        duration_minutes=60,
        notes="Full body workout"
    )

    workout2 = Workout(
        date=date(2026, 7, 28),
        duration_minutes=45,
        notes="Cardio session"
    )

    db.session.add_all([
        workout1,
        workout2
    ])

    db.session.commit()

    print("Linking workouts and exercises...")

    links = [
        WorkoutExercise(
            workout=workout1,
            exercise=squat,
            sets=4,
            reps=10,
            duration_seconds=0
        ),
        WorkoutExercise(
            workout=workout1,
            exercise=push_up,
            sets=3,
            reps=15,
            duration_seconds=0
        ),
        WorkoutExercise(
            workout=workout2,
            exercise=running,
            sets=1,
            reps=0,
            duration_seconds=1800
        ),
        WorkoutExercise(
            workout=workout2,
            exercise=plank,
            sets=3,
            reps=0,
            duration_seconds=60
        )
    ]

    db.session.add_all(links)
    db.session.commit()

    print("Database seeded successfully!")