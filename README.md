# Workout Tracker Backend

## Project Description

Workout Tracker Backend is a Flask and SQLAlchemy REST API designed for tracking workouts and exercises. The application allows users to create workouts, manage reusable exercises, and link exercises to workouts with sets, reps, and duration information.

This project demonstrates the use of Flask, SQLAlchemy ORM, Flask-Migrate, and Marshmallow for building a RESTful backend with relationships, validations, serialization, and database migrations.

---

## Features

- Create, view, and delete workouts
- Create, view, and delete exercises
- Link exercises to workouts
- Store sets, reps, and duration for each exercise
- SQLAlchemy relationships using a join table
- Model validations
- Schema validations with Marshmallow
- SQLite database with Flask-Migrate

---

## Technologies Used

- Python 3.12
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Marshmallow
- SQLite
- Pipenv

---

## Project Structure

```text
workout-backend/
│
├── migrations/
├── server/
│   ├── app.py
│   ├── models.py
│   ├── schemas.py
│   ├── seed.py
│   └── instance/
│       └── app.db
│
├── Pipfile
├── Pipfile.lock
├── README.md
└── .gitignore
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/mburutabitha373-creator/Workout-Backend.git
cd Workout-Backend
```

### 2. Install dependencies

```bash
pipenv install
```

### 3. Activate the virtual environment

```bash
pipenv shell
```

---

## Database Setup

Export the Flask application (if needed):

```bash
export FLASK_APP=server/app.py
```

Initialize migrations:

```bash
flask db init
```

Create the migration:

```bash
flask db migrate -m "Initial migration"
```

Apply the migration:

```bash
flask db upgrade
```

Seed the database:

```bash
python server/seed.py
```

---

## Running the Application

Start the server:

```bash
python server/app.py
```

The API will be available at:

```
http://127.0.0.1:5555
```

---

# API Endpoints

## Workouts

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/workouts` | Retrieve all workouts |
| GET | `/workouts/<id>` | Retrieve a specific workout |
| POST | `/workouts` | Create a new workout |
| DELETE | `/workouts/<id>` | Delete a workout |

### Example Request

```json
{
  "date": "2026-07-27",
  "duration_minutes": 60,
  "notes": "Full body workout"
}
```

---

## Exercises

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/exercises` | Retrieve all exercises |
| GET | `/exercises/<id>` | Retrieve a specific exercise |
| POST | `/exercises` | Create a new exercise |
| DELETE | `/exercises/<id>` | Delete an exercise |

### Example Request

```json
{
  "name": "Squat",
  "category": "Strength",
  "equipment_needed": false
}
```

---

## Workout Exercises

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Link an exercise to a workout |

### Example Request

```json
{
  "reps": 10,
  "sets": 4,
  "duration_seconds": 0
}
```

---

## Validation Rules

### Database Constraints

- Exercise names must be unique.
- Workout duration must be greater than 0.
- WorkoutExercise sets must be at least 1.
- Reps cannot be negative.
- Duration seconds cannot be negative.

### Model Validations

- Exercise name must contain at least 3 characters.
- Exercise category must be one of:
  - Strength
  - Cardio
  - Flexibility
  - Mobility
  - Balance
- Workout duration must be between 1 and 300 minutes.
- WorkoutExercise values are validated before being saved.

### Schema Validations

- Exercise name length validation.
- Exercise category validation.
- Workout duration range validation.
- WorkoutExercise reps, sets, and duration validation.

---

## Example Success Response

```json
{
  "id": 1,
  "date": "2026-07-27",
  "duration_minutes": 60,
  "notes": "Full body workout",
  "exercises": [
    {
      "id": 1,
      "name": "Squat",
      "category": "Strength",
      "equipment_needed": false
    }
  ]
}
```

---

## Example Validation Error

```json
{
  "errors": {
    "duration_minutes": [
      "Must be greater than or equal to 1 and less than or equal to 300."
    ]
  }
}
```

---

## Future Improvements

- Add PUT/PATCH endpoints.
- Add authentication.
- Add search and filtering.
- Add pagination.
- Add automated tests.
- Dockerize the application.

---

## Author

**Tabitha Mburu**