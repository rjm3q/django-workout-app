from django.db import models
from django.contrib.auth.models import User

class MuscleGroup(models.TextChoices):
    CHEST = 'CH', 'Chest'
    BACK = 'BK', 'Back'
    LEGS = 'LG', 'Legs'
    SHOULDERS = 'SH', 'Shoulders'

class Exercise(models.Model):
    name = models.CharField(max_length=100)
    muscle_group = models.CharField(max_length=2, choices=MuscleGroup.choices)

class Workout(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)

class LoggedExercise(models.Model):
    workout = models.ForeignKey(Workout, related_name="exercises", on_delete=models.CASCADE)
    exercise = models.ForeignKey(Exercise, on_delete=models.CASCADE)

class Set(models.Model):
    logged_exercise = models.ForeignKey(LoggedExercise, related_name="sets", on_delete=models.CASCADE)
    weight = models.FloatField()
    reps = models.IntegerField()
    order = models.PositiveIntegerField() # To keep track of 1st, 2nd, 3rd set