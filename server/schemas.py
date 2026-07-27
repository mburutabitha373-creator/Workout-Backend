from marshmallow import Schema, fields, validate, validates, ValidationError


class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(
        required=True,
        validate=validate.Length(min=3)
    )
    category = fields.Str(required=True)
    equipment_needed = fields.Bool(required=True)

    @validates("category")
    def validate_category(self, value):
        allowed = [
            "Strength",
            "Cardio",
            "Flexibility",
            "Mobility",
            "Balance"
        ]

        if value not in allowed:
            raise ValidationError(
                f"Category must be one of: {', '.join(allowed)}"
            )


class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)

    workout_id = fields.Int(required=True)
    exercise_id = fields.Int(required=True)

    reps = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    sets = fields.Int(
        required=True,
        validate=validate.Range(min=1)
    )

    duration_seconds = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )


class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)

    date = fields.Date(required=True)

    duration_minutes = fields.Int(
        required=True,
        validate=validate.Range(min=1, max=300)
    )

    notes = fields.Str()

    exercises = fields.List(
        fields.Nested(ExerciseSchema),
        dump_only=True
    )